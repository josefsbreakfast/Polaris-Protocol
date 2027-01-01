"""Offline approval consistency check. No authentication or write capability."""
import runpy, re
from pathlib import Path
from datetime import datetime, timezone
p=runpy.run_path(str(Path(__file__).with_name('polaris_M11.1_patch.py')))

def check(proposal, raw, observed, approval, *, now):
    def require(ok, reason):
        if not ok: raise ValueError(reason)
    require(isinstance(now,datetime) and now.tzinfo is not None,'clock required')
    rebuilt,_=p['propose'](raw,repository=proposal['repository'],commit=proposal['commit'],path=proposal['path'],expected_sha256=proposal['original_sha256'],edits=proposal['edits'])
    require(rebuilt==proposal,'proposal mismatch')
    require(set(observed)=={'repository','destination_ref','commit','path','blob'},'observation fields')
    require(set(approval)=={'operation','repository','destination_ref','exact_paths','expected_commit','expected_blob','patch_digest','authorisation_reference','expires_at'},'approval fields')
    require(approval['operation']=='apply_patch','operation mismatch')
    require(isinstance(observed['destination_ref'],str) and re.fullmatch(r'refs/heads/[A-Za-z0-9_/-]+',observed['destination_ref']) and '..' not in observed['destination_ref'] and '//' not in observed['destination_ref'] and not observed['destination_ref'].endswith('/'),'invalid destination')
    for key,pk in [('repository','repository'),('commit','commit'),('path','path'),('blob','original_blob_sha1')]:
        require(observed[key]==proposal[pk], 'stale or mismatched '+key)
    for key,value in {'repository':observed['repository'],'destination_ref':observed['destination_ref'],'exact_paths':[observed['path']],'expected_commit':observed['commit'],'expected_blob':observed['blob'],'patch_digest':proposal['patch_digest']}.items():
        require(approval[key]==value,'approval mismatch '+key)
    require(isinstance(approval['authorisation_reference'],str) and bool(approval['authorisation_reference'].strip()),'missing reference')
    expiry=datetime.fromisoformat(approval['expires_at'])
    require(expiry.tzinfo is not None and now<expiry,'expired or ambiguous expiry')
    return {'status':'consistent_unverified_authority','edit_authorised':False,'publication_authorised':False,'repository_write':False}
