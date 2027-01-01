import importlib.util,json
from pathlib import Path
p=Path(__file__).parent
s=importlib.util.spec_from_file_location('ethics',p/'polaris_M10.2_ethics.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
raw=b'Original testimony.\nA second line.\n'; proposal=b'Edited testimony.\nA second line.\n'
base=dict(original_sha256=m.digest(raw),proposal_sha256=m.digest(proposal),rule_id='POL-VOICE-001',evidence_ranges=[[1,1]],observation='Review wording.',uncertainty='Intent not established.',option='retain')
results=[]
def test(name,fn):
    try: ok=bool(fn()); error=None
    except Exception as e: ok=False; error=type(e).__name__
    results.append(dict(name=name,matched=ok,error=error))
def rejects(**kw):
    try: m.review(raw,dict(base,**kw),proposal)
    except ValueError: return True
    return False
test('change span',lambda:m.packet(raw,proposal)['changes_zero_based_half_open']==[dict(operation='replace',original_span=[0,1],proposal_span=[0,1])])
test('no proposal',lambda:m.packet(raw)['proposal_sha256'] is None)
test('unchanged',lambda:not m.packet(raw,raw)['changes_zero_based_half_open'])
for option in sorted(m.OPTIONS): test(option,lambda option=option:m.review(raw,dict(base,option=option),proposal)['edit_authorised'] is False)
for name,kw in [('stale original',dict(original_sha256='x')),('stale proposal',dict(proposal_sha256=None)),('unknown rule',dict(rule_id='invented')),('invalid range',dict(evidence_ranges=[[2,1]])),('empty evidence',dict(evidence_ranges=[])),('boolean range',dict(evidence_ranges=[[True,1]])),('missing uncertainty',dict(uncertainty='')),('write injection',dict(repository_write=True)),('unknown option',dict(option='publish'))]: test(name,lambda kw=kw:rejects(**kw))
report=dict(total=len(results),matched=sum(r['matched'] for r in results),results=results)
(p/'polaris_M10.2_results.json').write_text(json.dumps(report,indent=2)+'\n'); print(report['matched'],report['total']); assert report['matched']==report['total']
