"""Read-only revision-pinned link observations. No network or filesystem traversal."""
import re, posixpath, unicodedata
from urllib.parse import urlsplit, unquote
from markdown_it import MarkdownIt
MD=MarkdownIt('commonmark').enable('table')

def resolve(source, href, *, revision, inventory_revision, paths, complete=False):
    result={'href':href,'revision':revision,'enforcement':False}
    def done(status, **kw): return dict(result,status=status,**kw)
    if not revision or revision!=inventory_revision: return done('revision_unverified')
    try: u=urlsplit(href)
    except ValueError: return done('invalid_destination')
    if u.scheme or u.netloc: return done('external_unchecked')
    if u.query: return done('query_review')
    if u.path.startswith('/'): return done('root_relative_review')
    if re.search(r'%(?![0-9a-fA-F]{2})|%2f|%5c',u.path,re.I): return done('encoding_review')
    try: p=unquote(u.path,errors='strict')
    except UnicodeError: return done('encoding_review')
    if '\\' in p or any(ord(c)<32 or ord(c)==127 for c in p): return done('invalid_destination')
    if not source or source.startswith('/') or any(x in ('','.','..') for x in source.split('/')): return done('invalid_source')
    parts=source.split('/')[:-1]
    if not p: target=source
    else:
        for part in p.split('/'):
            if part in ('','.'): continue
            if part=='..':
                if not parts: return done('outside_repository')
                parts.pop()
            else: parts.append(part)
        target='/'.join(parts)
    if target in paths:
        kind=paths[target]
        if kind=='symlink': return done('symlink_review',target=target)
        if kind=='inaccessible': return done('inaccessible',target=target)
        return done('fragment_unverified' if u.fragment else 'destination_present',target=target,fragment=u.fragment)
    # Diagnostic only: never substitute a visually similar path.
    def key(s): return unicodedata.normalize('NFC',s).replace('\ufe0f','').replace('\ufe0e','')
    candidates=sorted(x for x in paths if key(x)==key(target))
    return done('missing_from_complete_inventory' if complete else 'unknown_destination',target=target,unicode_candidates=candidates)

def links(raw):
    """Parser-normalised hrefs, not exact original lexical spellings."""
    out=[]
    for t in MD.parse(raw.decode('utf-8','strict')):
        if t.type=='inline':
            for c in t.children or []:
                if c.type=='link_open': out.append({'href':c.attrGet('href'),'lines':[t.map[0]+1,t.map[1]] if t.map else None})
    return out

def ancestry(source):
    parts=source.split('/')[:-1]; out=[]
    for n in range(len(parts)+1):
        parent=parts[:len(parts)-n]; target='/'.join(parent+['README.md'])
        out.append({'target':target,'href':posixpath.relpath(target,'/'.join(parts) or '.'),'label':'root' if not parent else f'{n+1}up'})
    return out

def retrieval_plan():
    return ['exact_path_at_pinned_revision','tree_traversal_at_pinned_revision','repository_search_then_pinned_fetch','verified_local_copy_same_revision_and_blob','manual_upload_with_provenance_review']
