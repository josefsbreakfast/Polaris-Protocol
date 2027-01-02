#!/usr/bin/env python3
"""Read-only age audit of files tracked at HEAD; Python 3.10+, no dependencies."""
import argparse
import csv
import datetime as dt
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import quote


def git(*args):
    return subprocess.check_output(['git', *args])


def date_value(value):
    try:
        return dt.date.fromisoformat(value).isoformat()
    except (ValueError, TypeError):
        return None


def metadata(path):
    if not path.lower().endswith('.md'):
        return None, None, None, 'not_applicable'
    raw = git('show', f'HEAD:{path}').decode('utf-8-sig', errors='replace')
    def extract(pattern, text):
        match = re.search(pattern, text, re.I | re.M)
        return date_value(match.group(1)) if match else None
    created = extract(r'\*\*First created:\*\*\s*([^\s|]+)', raw[:8192])
    updated = extract(r'\*\*Last updated:\*\*\s*([^\s|]+)', raw[:8192])
    footer = extract(r'^_Last updated:\s*([^\s_]+)_\s*$', raw[-8192:])
    flags = []
    if not created: flags.append('missing_or_invalid_created')
    if not updated: flags.append('missing_or_invalid_updated')
    if not footer: flags.append('missing_or_invalid_footer')
    if updated and footer and updated != footer: flags.append('header_footer_mismatch')
    if created and updated and created > updated: flags.append('updated_before_created')
    return created, updated, footer, ';'.join(flags) or 'ok'


def age(value, today):
    return (today - dt.date.fromisoformat(value)).days if value else None


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--count', default='100', help='positive integer or all')
    p.add_argument('--scope', default='', help='repository-relative directory')
    p.add_argument('--basis', choices=['git', 'metadata', 'both'], default='both')
    p.add_argument('--separate-readmes', action=argparse.BooleanOptionalAction, default=True)
    for fmt in ('csv', 'markdown', 'json'):
        p.add_argument('--'+fmt, action=argparse.BooleanOptionalAction, default=True)
    p.add_argument('--output', default='age-audit-output')
    p.add_argument('--github-repository', default='', help='owner/repo for links')
    args = p.parse_args()
    try:
        limit = None if args.count == 'all' else int(args.count)
        if limit is not None and limit <= 0: raise ValueError
    except ValueError: p.error('--count must be a positive integer or all')
    if git('rev-parse','--is-shallow-repository').strip() == b'true':
        p.error('Full Git history required: git fetch --unshallow')
    import os
    os.chdir(os.fsdecode(git('rev-parse','--show-toplevel').rstrip(b'\n')))
    scope = args.scope.strip('/')
    if '..' in scope.split('/') or args.scope.startswith('/'):
        p.error('scope must be repository-relative')
    paths = [os.fsdecode(x) for x in git('ls-tree','-r','--name-only','-z','HEAD').split(b'\0') if x]
    paths = [x for x in paths if not scope or x.startswith(scope+'/')]
    if not paths: p.error('No tracked files found in scope')
    # One first-parent history traversal; merge diffs compare against first parent.
    # NUL-delimited names preserve spaces, tabs, newlines and emoji.
    history = git('log','--first-parent','--diff-merges=first-parent','--root',
                  '--no-renames','--name-only','-z','--format=%x00%x00AUDIT:%H:%cI%x00','HEAD')
    wanted = set(paths)
    dates = {}
    current = None
    for token in history.split(b'\0'):
        if token.startswith(b'AUDIT:') and re.fullmatch(rb'AUDIT:[0-9a-f]{40,64}:\d{4}-\d{2}-\d{2}T.*', token):
            current = token.decode().split(':',2)[2][:10]
        elif token and current:
            name = os.fsdecode(token.removeprefix(b'\n'))
            if name in wanted:
                if name not in dates: dates[name] = [current,current]
                else: dates[name][1] = current
    today = dt.datetime.now(dt.timezone.utc).date()
    sha = git('rev-parse','HEAD').decode().strip()
    rows = []
    for path in paths:
        latest, first = dates.get(path, (None,None))
        created, updated, footer, status = metadata(path)
        rows.append(dict(path=path, cluster=path.rsplit('/',1)[0] if '/' in path else '.',
                         is_readme=path.rsplit('/',1)[-1].lower() in ('readme','readme.md','readme.txt','readme.rst'),
                         git_last_updated=latest, git_first_seen=first, metadata_created=created,
                         metadata_updated=updated, metadata_footer_updated=footer, metadata_status=status,
                         git_age_days=age(latest,today), metadata_age_days=age(updated,today),
                         git_minus_metadata_days=(dt.date.fromisoformat(latest)-dt.date.fromisoformat(updated)).days if latest and updated else None,
                         url=f'https://github.com/{args.github_repository}/blob/{sha}/{quote(path)}' if args.github_repository else ''))
    out = Path(args.output); out.mkdir(parents=True, exist_ok=True)
    reports = {'inventory': rows, 'metadata_discrepancies': [r for r in rows if r['metadata_status'] not in ('ok','not_applicable') or r['git_minus_metadata_days'] not in (None,0)]}
    groups = {'files': [r for r in rows if not r['is_readme']]} if args.separate_readmes else {'files': rows}
    if args.separate_readmes: groups['readmes'] = [r for r in rows if r['is_readme']]
    for basis in ('git','metadata') if args.basis == 'both' else (args.basis,):
        key = 'git_last_updated' if basis == 'git' else 'metadata_updated'
        for group, items in groups.items():
            ranked = sorted((r for r in items if r[key]), key=lambda r:(r[key],r['path']))
            reports[f'oldest_{group}_{basis}'] = ranked[:limit]
            clusters = {}
            for r in ranked: clusters.setdefault(r['cluster'], []).append(r)
            reports[f'oldest_by_directory_{group}_{basis}'] = [r for items in clusters.values() for r in items[:limit]]
    fields = list(rows[0])
    def safe_cell(v):
        # Prevent spreadsheet formula execution on opening CSVs.
        return "'"+v if isinstance(v,str) and v.startswith(('=','+','-','@','\t','\r','\n')) else v
    def md(v):
        return str(v if v is not None else 'â').replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('|','\\|').replace('\n',' ').replace('\r',' ')
    for name, items in reports.items():
        if args.csv:
            with (out/f'{name}.csv').open('w',encoding='utf-8-sig',newline='') as f:
                w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows({k:safe_cell(v) for k,v in r.items()} for r in items)
        if args.json:
            (out/f'{name}.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        if args.markdown:
            cols=['path','git_last_updated','metadata_updated','git_age_days','metadata_age_days','metadata_status']
            lines=[f'# {name.replace("_"," ").title()}',f'\nSnapshot: {sha} Â· UTC audit date: {today} Â· Rows: {len(items)}\n','| '+' | '.join(cols)+' |','| '+' | '.join(['---']*len(cols))+' |']
            for r in items: lines.append('| '+' | '.join(md(r[k]) for k in cols)+' |')
            (out/f'{name}.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(f'Audited {len(rows)} files at {sha}; reports: {out}; missing Git dates: {sum(r["git_last_updated"] is None for r in rows)}')


if __name__ == '__main__':
    main()
