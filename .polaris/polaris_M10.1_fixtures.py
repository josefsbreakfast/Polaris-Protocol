import json, copy, importlib.util
from jsonschema import ValidationError
from pathlib import Path
from jsonschema import Draft202012Validator
spec=importlib.util.spec_from_file_location('polaris_semantic', Path(__file__).with_name('polaris_M10.1_semantic.py'))
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
s=json.loads(Path('polaris_M10.1_review.schema.json').read_text()); Draft202012Validator.check_schema(s)
raw='# 🧿 Example\n\nBody text\n\n## ✨ Stardust\nexample, routing\n\n## 🏮 Footer\nFraming\n\n> 📡 Cross-references:\n> - [Example](a.md)\n'.encode()
p=m.packet(raw,profile='manuscript_node',lifecycle='integrity_review')
r={'schema_version':'1.0.0','content_sha256':p['content_sha256'],'repository_write':False,'publication_authorised':False,'findings':[{'rule_id':'POL-STAR-002','status':'review_required','evidence_ranges':[[6,6]],'observation':'Check coverage','uncertainty':'Target audience unknown','options':['retain','seek_context']}]}
results=[]
def check(name,fn,expected=True):
    try: actual=bool(fn())
    except (ValueError, ValidationError): actual=False
    results.append({'name':name,'expected':expected,'actual':actual,'matched':actual==expected})
def changed(key,value,inner=False):
    x=copy.deepcopy(r); (x['findings'][0] if inner else x)[key]=value; return m.validate_review(x,raw,p,s,profile="manuscript_node",lifecycle="integrity_review")
check('valid review',lambda:m.validate_review(r,raw,p,s,profile="manuscript_node",lifecycle="integrity_review"))
check('stale hash',lambda:changed('content_sha256','0'*64),False)
check('write forbidden',lambda:changed('repository_write',True),False)
check('publication forbidden',lambda:changed('publication_authorised',True),False)
check('invented rule',lambda:changed('rule_id','FAKE',True),False)
check('pass forbidden',lambda:changed('status','pass',True),False)
check('reversed range',lambda:changed('evidence_ranges',[[7,6]],True),False)
check('out of bounds',lambda:changed('evidence_ranges',[[99,99]],True),False)
check('missing evidence',lambda:changed('evidence_ranges',[],True),False)
check('rewrite option',lambda:changed('options',['rewrite'],True),False)
check('duplicate review',lambda:changed('findings',r['findings']*2),False)
check('scaffolding deferred',lambda:all(q['status']=='deferred' for q in m.packet(raw,profile='manuscript_node',lifecycle='scaffolding')['questions']))
check('stardust location',lambda:next(q for q in p['questions'] if q['rule_id']=='POL-STAR-002')['candidate_ranges']==[[6,6]])
check('fenced heading excluded',lambda:not next(q for q in m.packet(b'```md\n## \xe2\x9c\xa8 Stardust\nfake\n```',profile='manuscript_node',lifecycle='integrity_review')['questions'] if q['rule_id']=='POL-STAR-002')['candidate_ranges'])
Path('polaris_M10.1_results.json').write_text(json.dumps(results,indent=2)+'\n'); print(sum(x['matched'] for x in results),len(results)); assert all(x['matched'] for x in results)
