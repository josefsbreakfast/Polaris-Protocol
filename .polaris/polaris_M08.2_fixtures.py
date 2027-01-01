import json
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
D=Path(__file__).parent
s=spec_from_file_location('footer',D/'polaris_M08.2_footer.py'); F=module_from_spec(s);s.loader.exec_module(F)
valid='''# 🧿 Example
**First created:** 2026-01-01 | **Last updated:** 2026-12-31
*Summary.*

## 🌌 Constellations
🧿 🛰️ — example.

---

## ✨ Stardust
example, test

---

## 🏮 Footer

Archival framing.

> 📡 Cross-references:
>
> - [Node](./node.md) — example
>
> 🏮 Return To:
>
> - [Parent](./README.md) — 1up

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2026-12-31_
'''
cases=[('valid',valid,None,True),('duplicate',valid.replace('## ✨ Stardust','## ✨ Stardust\n\n## ✨ Stardust'),'POL-STRUCT-003',False),('missing',valid.replace('## 🌌 Constellations','## Other'),'POL-STRUCT-003',False),('later heading',valid+'\n### Extra\n','POL-STRUCT-003',False),('missing divider',valid.replace('---\n\n## ✨','## ✨'),'POL-STRUCT-004',False),('missing cross link',valid.replace('[Node](./node.md)','Node'),'POL-FOOT-002',False),('missing return link',valid.replace('[Parent](./README.md)','Parent'),'POL-FOOT-003',False),('changed sovereignty',valid.replace('never neutral','neutral'),'POL-FOOT-004',False),('quoted sovereignty',valid.replace(F.S,'> '+F.S),'POL-FOOT-004',False),('fenced sovereignty',valid.replace(F.S,'```\n'+F.S+'\n```'),'POL-FOOT-004',False),('date mismatch',valid.replace('_Last updated: 2026-12-31_','_Last updated: 2026-12-30_'),'POL-FOOT-005',False),('trailing content',valid+'\nextra\n','POL-FOOT-005',False),('quoted date',valid.replace('_Last updated:', '> _Last updated:'),'POL-FOOT-005',False),('fenced heading',valid.replace('## 🌌 Constellations','```\n## 🌌 Constellations\n```'),'POL-STRUCT-003',False),('CRLF',valid.replace('\n','\r\n'),None,True)]
results=[]
for name,doc,rule,expected in cases:
    obs=F.inspect(doc.encode(),profile='manuscript_node',lifecycle='integrity_review')['footer_observations']; actual=next(x['structural_match'] for x in obs if x['rule_id']==rule) if rule else all(x['structural_match'] for x in obs);results.append({'name':name,'matched':actual==expected})
for name in ['_house_style.md.txt','_template_node.md.txt','_visual_palette.md.txt','️_protocol_integrity_sop.md.txt','️_polaris_drafting_rules_survivor_voice_fidelity.md.txt']:
    obs=F.inspect((D/name).read_bytes(),profile='governance_node',lifecycle='integrity_review')['footer_observations'];results.append({'name':name,'matched':all(x['outcome']=='deferred' and not x['enforcement'] for x in obs)})
obs=F.inspect(b'# Draft',profile='manuscript_node',lifecycle='scaffolding')['footer_observations'];results.append({'name':'scaffolding','matched':all(x['outcome']=='deferred' for x in obs)})
(D/'polaris_M08.2_results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2));print(len(results),sum(x['matched'] for x in results));assert all(x['matched'] for x in results),results
