import runpy,json,copy
from pathlib import Path
from datetime import datetime,timezone
p=runpy.run_path(str(Path(__file__).with_name('polaris_M11.1_patch.py'))); check=runpy.run_path(str(Path(__file__).with_name('polaris_M11.2_guard.py')))['check']
raw=b'original'; proposal,_=p['propose'](raw,repository='josefsbreakfast/Polaris-Protocol',commit='a'*40,path='node.md',expected_sha256=p['digest'](raw),edits=[dict(start=0,end=8,before='original',after='revised',reason='fixture')]); obs=dict(repository=proposal['repository'],destination_ref='refs/heads/main',commit=proposal['commit'],path=proposal['path'],blob=proposal['original_blob_sha1']); approval=dict(operation='apply_patch',repository=obs['repository'],destination_ref=obs['destination_ref'],exact_paths=[obs['path']],expected_commit=obs['commit'],expected_blob=obs['blob'],patch_digest=proposal['patch_digest'],authorisation_reference='synthetic only',expires_at='2027-01-02T00:00:00+00:00'); now=datetime(2027,1,1,tzinfo=timezone.utc)
results=[]
def test(name,expected=False,**kw):
    args=dict(proposal=copy.deepcopy(proposal),raw=raw,observed=copy.deepcopy(obs),approval=copy.deepcopy(approval),now=now); args.update(kw)
    try:
        r=check(**args); actual=r['status']=='consistent_unverified_authority' and not any(r[k] for k in ('edit_authorised','publication_authorised','repository_write'))
    except (ValueError,TypeError,KeyError,UnicodeError): actual=False
    results.append(dict(name=name,matched=actual==expected))
test('consistent but no authority',True)
for k,v in [('commit','b'*40),('blob','b'*40),('path','other.md'),('repository','other/repo'),('destination_ref','refs/heads/other')]: test('observed '+k,observed=obs|{k:v})
for k,v in [('operation','publish'),('repository','other/repo'),('destination_ref','refs/heads/other'),('exact_paths',['node.md','other.md']),('expected_commit','b'*40),('expected_blob','b'*40),('patch_digest','0'*64),('authorisation_reference',' '),('expires_at','2027-01-01T00:00:00+00:00'),('expires_at','2027-01-02T00:00:00'),('edit_authorised',True)]: test('approval '+k+' '+str(v),approval=approval|{k:v})
test('changed bytes',raw=b'changed'); test('tampered result',proposal=proposal|{'result_sha256':'0'*64}); test('tampered authority',proposal=proposal|{'edit_authorised':True}); test('missing reference',approval={k:v for k,v in approval.items() if k!='authorisation_reference'}); test('naive clock',now=datetime(2027,1,1))
print(json.dumps(dict(total=len(results),matched=sum(x['matched'] for x in results),results=results),indent=2)); assert all(x['matched'] for x in results)
