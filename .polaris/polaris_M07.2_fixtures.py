import json, copy, yaml
import importlib.util
from pathlib import Path
p=Path(__file__).parent
spec=importlib.util.spec_from_file_location('loader',p/'polaris_M07.2_loader.py'); m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
base=dict(schema_version='1.0.0',mode='audit_only',repository='example/repo',commit='a'*40,repository_write=False,external_fetch=False,rules=['POL-META-001'],created='2026-12-31')
audit={k:base[k] for k in ('schema_version','repository','commit','repository_write','created')};audit.update(path='example.md',blob='b'*40,content_sha256='c'*64,profile='unknown',lifecycle='unknown',findings=[dict(rule_id='POL-META-001',status='review_required',observation='synthetic',line_start=1,line_end=2)],publication_authorised=False)
exc=dict(rule_id='POL-META-001',document_scope='example.md',reason='synthetic',authorisation_reference='fixture only',duration_or_expiry='review',review_condition='fixture only')
results=[]
def test(name,kind,data,expected):
    raw=data if isinstance(data,bytes) else yaml.safe_dump(data).encode()
    try:m.load(raw,kind);actual=True;error=None
    except Exception as e:actual=False;error=type(e).__name__
    results.append(dict(name=name,kind=kind,expected_accept=expected,actual_accept=actual,matched=actual==expected,error=error))
for kind,obj in [('configuration',base),('audit',audit),('exception',exc)]:test('valid '+kind,kind,obj,True)
for k,v in [('repository_write',True),('external_fetch',True),('mode','publish'),('created','2026-02-30'),('commit','main'),('rules',['POL-FAKE-001']),('rules',['POL-META-001']*2),('extra',1),('repository_write',0)]:test(k+repr(v),'configuration',dict(base,**{k:v}),False)
raw=yaml.safe_dump(base).encode()
for name,b in [('duplicate',raw+b'\nmode: audit_only\n'),('unsafe tag',b'!!python/object:foo {}'),('alias',b'a: &x [1]\nb: *x'),('oversize',b' '*65537),('depth',b'['*33+b'0'+b']'*33),('invalid utf8',b'\xff'),('multiple documents',raw+b'\n---\n{}'),('ambiguous boolean',raw.replace(b'repository_write: false',b'repository_write: off')),('nonstring key',b'1: x'),('event limit',b'['+b'0,'*10001+b']')]:test(name,'configuration',b,False)
for k in exc:test('missing '+k,'exception',{a:b for a,b in exc.items() if a!=k},False)
for k,v in [('publication_authorised',True),('profile','invented'),('content_sha256','bad')]:test(k,'audit',dict(audit,**{k:v}),False)
for k,v in [('status','unknown'),('line_start',3),('line_end',0)]:test(k,'audit',dict(audit,findings=[dict(audit['findings'][0],**{k:v})]),False)
test('unquoted ISO date','configuration',raw.replace(b"'2026-12-31'",b'2026-12-31'),True)
print(json.dumps(results,indent=2));assert all(r['matched'] for r in results)
