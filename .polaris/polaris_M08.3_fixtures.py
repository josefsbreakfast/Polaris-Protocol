from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import json
D=Path(__file__).parent
s=spec_from_file_location('u',D/'polaris_M08.3_unicode.py'); U=module_from_spec(s);s.loader.exec_module(U)
base='# 🧿 Example\n**First created:** 2026-01-01 | **Last updated:** 2026-12-31\n*Summary.*\n\n## 🌌 Constellations\n🧿 🛰️ — example.\n\n---\n\n## ✨ Stardust\nexample, test, routing, metadata, links\n\n---\n\n## 🏮 Footer\n'
results=[]
def check(label,actual,expected):
    results.append(dict(label=label,actual=actual,expected=expected,matched=actual==expected))
def run(text=base,name='🧿_example.md',**kw):return U.inspect(text.encode(),name,**kw)
def obs(r,k):return next(x['structural_match'] for x in r['unicode_observations'] if x['rule_id']==k)
check('palette count',len(U.palette()),171)
for name,expected,dated in [('🧿_example.md',True,False),('🛰️_metadata_ghosts_2025-08-12.md',True,True),('🛰️_metadata_ghosts_2025-08-12.md',False,False),('🛰️_log_2025-02-30.md',False,True),('🧿_Upper.md',False,False),('🧿_two words.md',False,False),('README.md',None,False),('🧿_a__b.md',False,False),('🧿_a/b.md',False,False),('🐦‍🔥_fire.md',True,False),('plain.md',False,False)]:check(name+str(dated),U.filename(name,dated),expected)
for symbols,expected in [('🧿 🛰️',True),('🧿🛰️',True),('🧿 🛰',False),('🧿 🪞',False),('🧿',False),('🧿 🛰️ ✨ 🌌 🌃 🌕',False),('🐦‍🔥 🧞‍♀️',True)]:check('const '+symbols,obs(run(base.replace('🧿 🛰️',symbols)),'POL-CONST-001'),expected)
for terms,expected in [('example, test',True),('Example, test',False),('example,, test',False),('example, 🧿',False),('example; test',False),('café, as gaeilge',True)]:check('star '+terms,obs(run(base.replace('example, test, routing, metadata, links',terms)),'POL-STAR-001'),expected)
check('count advisory',run(base.replace('example, test, routing, metadata, links','example, test'))['unicode_diagnostics']['stardust_count_advisory'],True)
check('non NFC diagnostic',run(name='🧿_cafe\u0301.md')['unicode_diagnostics']['filename_non_nfc'],True)
check('replacement character',run(base+'\ufffd')['unicode_diagnostics']['replacement_character_present'],True)
check('scaffolding deferred',run(profile='manuscript_node',lifecycle='scaffolding')['unicode_observations'][0]['outcome'],'deferred')
check('no enforcement',any(x['enforcement'] for x in run()['unicode_observations']),False)
for f in D.glob('*md.txt'):
    r=U.inspect(f.read_bytes(),f.name,profile='governance_node',lifecycle='integrity_review');check('governance '+f.name,all(x['outcome']=='deferred' for x in r['unicode_observations']),True)
(D/'polaris_M08.3_results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
assert all(x['matched'] for x in results),[x for x in results if not x['matched']]
print(len(results),'matched')
