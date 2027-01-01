"""Read-only structural observations; no enforcement or path resolution."""
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import re
from datetime import date
spec=spec_from_file_location('polaris_parser',Path(__file__).with_name('polaris_M08.1_parser.py'))
P=module_from_spec(spec); spec.loader.exec_module(P)
S='*Survivor authorship is sovereign. Containment is never neutral.*'
NAMES=['🌌 Constellations','✨ Stardust','🏮 Footer']
def inspect(raw, *, profile=None, lifecycle=None):
    base=P.inspect(raw,profile=profile,lifecycle=lifecycle)
    lines=raw.decode('utf-8').splitlines(); tokens=P.MD.parse(raw.decode('utf-8'))
    h=base['headings']; groups=[[x for x in h if x['level']==2 and x['text']==n] for n in NAMES]
    unique=all(len(g)==1 for g in groups)
    starts=[g[0]['lines'][0] for g in groups] if unique else []
    ordered=unique and starts==sorted(starts) and h[-1]==groups[-1][0]
    hrs={t.map[0]+1 for t in tokens if t.type=='hr' and t.level==0 and t.map}
    def preceding(n):
        return next((i for i in range(n-1,0,-1) if lines[i-1].strip()),0) in hrs
    foot=groups[-1][0]['lines'][1] if len(groups[-1])==1 else len(lines)
    pars=[p for p in base['paragraphs'] if p['lines'][0]>foot]
    sovereignty=[p for p in pars if p['text']==S]
    final=re.fullmatch(r'_Last updated: (\d{4}-\d{2}-\d{2})_',lines[-1]) if lines else None
    final_ok=False
    if final and base['dates'] and any(p['lines']==[len(lines),len(lines)] for p in pars):
        try: final_ok=date.fromisoformat(final[1])==date.fromisoformat(base['dates'][1])
        except ValueError: pass
    # Only real Markdown paragraphs inside blockquotes; never fenced text.
    markers=[]; links=[]; quote=0; block=0
    for i,t in enumerate(tokens):
        if t.type=='blockquote_open':
            if quote==0: block+=1
            quote+=1
        elif t.type=='blockquote_close': quote-=1
        elif t.type=='inline' and quote==1 and t.map and t.map[0]+1>foot:
            if t.content.strip() in ('📡 Cross-references:','🏮 Return To:'): markers.append((t.content.strip(),t.map[0]+1,block))
            if any(c.type=='link_open' for c in t.children or []): links.append((t.map[0]+1,block))
    cross=[m for m in markers if m[0]=='📡 Cross-references:']; ret=[m for m in markers if m[0]=='🏮 Return To:']
    cross_ok=len(cross)==1 and any(n>cross[0][1] and b==cross[0][2] and (not ret or n<ret[0][1]) for n,b in links)
    ret_ok=len(ret)==1 and len(cross)==1 and ret[0][1]>cross[0][1] and any(n>ret[0][1] and b==ret[0][2] for n,b in links)
    checks={'POL-STRUCT-003':ordered,'POL-STRUCT-004':bool(ordered and preceding(starts[1]) and preceding(starts[2])),'POL-FOOT-002':cross_ok,'POL-FOOT-003':ret_ok,'POL-FOOT-004':len(sovereignty)==1,'POL-FOOT-005':final_ok}
    eligible=profile=='manuscript_node' and lifecycle in ('integrity_review','author_approved_publication')
    base['footer_observations']=[{'rule_id':k,'structural_match':v,'outcome':'review_required' if eligible or profile is None or lifecycle is None else 'deferred','enforcement':False} for k,v in checks.items()]
    return base
