import importlib.util,json,pathlib
p=pathlib.Path(__file__).parent
spec=importlib.util.spec_from_file_location('parser',p/'polaris_M08.1_parser.py'); mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
base='# 🧿 Title\n**First created:** 2026-01-01 | **Last updated:** 2026-12-31  \n*Scope summary*\n\n## Analysis\n'
cases=[('valid',base,[True,True,True]),('fence',base+'\n```md\n# Fake\n```\n',[True,True,True]),('quote',base+'\n> # Fake\n',[True,True,True]),('list',base+'\n- # Fake\n',[True,True,True]),('duplicate',base+'\n# 🧿 Duplicate\n',[False,True,True]),('no emoji',base.replace('🧿 ',''),[False,True,True]),('invalid date',base.replace('2026-01-01','2026-02-30'),[True,False,True]),('reverse date',base.replace('2026-01-01','2027-01-01'),[True,False,True]),('plain summary',base.replace('*Scope summary*','Scope summary'),[True,True,False]),('bold summary',base.replace('*Scope summary*','**Scope summary**'),[True,True,False]),('separate summary',base.replace('  \n*','\n\n*'),[True,True,True]),('CRLF',base.replace('\n','\r\n'),[True,True,True]),('quoted metadata',base.replace('**First created:', '> **First created:'),[True,False,False]),('missing metadata','# 🧿 Title\n\n*Scope*\n',[True,False,False]),('fenced only','```md\n'+base+'```\n',[False,False,False])]
results=[]
for name,s,expected in cases:
    got=mod.inspect(s.encode(),profile='manuscript_node',lifecycle='integrity_review'); actual=[x['structural_match'] for x in got['observations']]; results.append({'case':name,'expected':expected,'actual':actual,'matched':actual==expected and all(x['outcome']=='review_required' and not x['enforcement'] for x in got['observations'])})
for name in ['_house_style.md.txt','_template_node.md.txt','_visual_palette.md.txt','️_protocol_integrity_sop.md.txt','️_polaris_drafting_rules_survivor_voice_fidelity.md.txt']:
    raw=(p/name).read_bytes(); got=mod.inspect(raw,profile='governance_node',lifecycle='integrity_review'); results.append({'case':name,'heading_count':len(got['headings']),'matched':all(x['outcome']=='deferred' for x in got['observations'])})
try: mod.inspect(b'\xff'); rejected=False
except UnicodeDecodeError: rejected=True
results.append({'case':'invalid UTF8','matched':rejected})
(p/'polaris_M08.1_results.json').write_text(json.dumps(results,indent=2,ensure_ascii=False)); print(sum(x['matched'] for x in results),len(results)); assert all(x['matched'] for x in results)
