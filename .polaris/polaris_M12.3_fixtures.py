import runpy,json,tempfile,hashlib
from pathlib import Path
from datetime import datetime,timezone
root=Path(__file__).parent
def load(name): return runpy.run_path(str(root/name))
p=load('polaris_M08.1_parser.py'); n=load('polaris_M09.1_navigation.py'); s=load('polaris_M10.1_semantic.py'); e=load('polaris_M10.2_ethics.py'); w=load('polaris_M11.1_patch.py'); g=load('polaris_M11.2_guard.py'); q=load('polaris_M12.2_recovery.py')
raw='# 🧿 Example\n**First created:** 2027-01-01 | **Last updated:** 2027-01-01\n\n*Summary.*\n\nOriginal testimony.\n\n## ✨ Stardust\nexample, routing\n\n## 🏮 Footer\n[Context](README.md)\n'.encode(); rev='a'*40; repo='example/test'; path='cluster/node.md'; opts=dict(profile='manuscript_node',lifecycle='integrity_review'); results=[]
def test(name,fn):
    try: assert fn(); results.append(dict(name=name,passed=True))
    except Exception as ex: results.append(dict(name=name,passed=False,error=repr(ex)))
def reject(fn):
    try: fn()
    except ValueError: return True
    return False
parsed=p['inspect'](raw,**opts); packet=s['packet'](raw,**opts); schema=json.loads((root/'polaris_M10.1_review.schema.json').read_text()); h=w['digest'](raw)
test('parser and semantic fingerprint agree',lambda:parsed['sha256']==packet['content_sha256']==h)
link=n['links'](raw)[0]; resolved=n['resolve'](path,link['href'],revision=rev,inventory_revision=rev,paths={'cluster/README.md':'file'},complete=True)
test('navigation evidence and revision',lambda:link['lines']==[12,12] and resolved['target']=='cluster/README.md' and resolved['revision']==rev)
test('mixed revision rejected',lambda:n['resolve'](path,link['href'],revision=rev,inventory_revision='b'*40,paths={})['status']=='revision_unverified')
r=dict(schema_version='1.0.0',content_sha256=h,repository_write=False,publication_authorised=False,findings=[dict(rule_id='POL-STAR-002',status='review_required',evidence_ranges=[[9,9]],observation='Synthetic coverage check',uncertainty='Audience unknown',options=['clarify'])])
test('semantic evidence validates',lambda:s['validate_review'](r,raw,packet,schema,**opts))
a=raw.index(b'example, routing'); proposal,after=w['propose'](raw,repository=repo,commit=rev,path=path,expected_sha256=h,edits=[dict(start=a,end=a+16,before='example, routing',after='example, context',reason='Synthetic review')])
test('patch preserves outside edit',lambda:after==raw[:a]+b'example, context'+raw[a+16:])
test('old semantic review rejected on revised bytes',lambda:reject(lambda:s['validate_review'](r,after,packet,schema,**opts)))
er=dict(original_sha256=h,proposal_sha256=w['digest'](after),rule_id='POL-VOICE-001',evidence_ranges=[[9,9]],observation='Synthetic comparison',uncertainty='No authorial judgement',option='retain'); ethical=e['review'](raw,er,after)
test('ethics bound to proposal without authority',lambda:er['proposal_sha256']==proposal['result_sha256'] and not ethical['edit_authorised'])
obs=dict(repository=repo,destination_ref='refs/heads/main',commit=rev,path=path,blob=q['blob'](raw)); approval=dict(operation='apply_patch',repository=repo,destination_ref=obs['destination_ref'],exact_paths=[path],expected_commit=rev,expected_blob=obs['blob'],patch_digest=proposal['patch_digest'],authorisation_reference='synthetic only',expires_at='2027-01-02T00:00:00+00:00'); now=datetime(2027,1,1,tzinfo=timezone.utc)
guard=g['check'](proposal,raw,obs,approval,now=now)
test('guard remains non-authorising',lambda:guard['status']=='consistent_unverified_authority' and not guard['repository_write'] and not guard['edit_authorised'])
record=json.dumps(dict(repository=repo,revision=rev,path=path,parser=parsed,link=resolved,semantic=r,ethical=ethical,patch=proposal,guard=guard),sort_keys=True).encode()
with tempfile.TemporaryDirectory() as d:
    db=str(Path(d)/'queue.db'); inv={path:q['blob'](raw)}; queue=q['Queue'](db,repo,rev,inv)
    test('integrated record persisted',lambda:queue.complete(path,raw,record)=='recorded'); queue.close(); queue=q['Queue'](db,repo,rev,inv)
    test('resume and replay',lambda:queue.pending()==[] and queue.complete(path,raw,record)=='unchanged'); test('changed bytes rejected by queue',lambda:reject(lambda:queue.complete(path,after,record))); queue.close()
# Adversarial packet and context checks.
forged=dict(packet,line_count=999); bad=json.loads(json.dumps(r)); bad['findings'][0]['evidence_ranges']=[[999,999]]
test('forged line count rejected',lambda:reject(lambda:s['validate_review'](bad,raw,forged,schema,**opts)))
test('forged lifecycle rejected',lambda:reject(lambda:s['validate_review'](r,raw,packet,schema,profile='manuscript_node',lifecycle='scaffolding')))
test('forged profile rejected',lambda:reject(lambda:s['validate_review'](r,raw,packet,schema,profile='template',lifecycle='integrity_review')))
forged_questions=json.loads(json.dumps(packet)); forged_questions['questions'][0]['candidate_ranges']=[[999,999]]
test('forged candidate ranges rejected',lambda:reject(lambda:s['validate_review'](r,raw,forged_questions,schema,**opts)))
test('forged eligibility rejected',lambda:reject(lambda:s['validate_review'](r,raw,packet,schema,profile='manuscript_node',lifecycle='incubation')))
test('unicode separator not a markdown newline',lambda:s['packet']('a\u2028b\n'.encode(),**opts)['line_count']==1)
test('CRLF and CR line count',lambda:s['packet'](b'a\r\nb\rc\n',**opts)['line_count']==3)
print(json.dumps(dict(tests=results,passed=sum(t['passed'] for t in results),total=len(results)),indent=2)); assert all(t['passed'] for t in results)
