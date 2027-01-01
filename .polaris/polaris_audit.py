"""Local observation CLI; no repository or network writes."""
import argparse, pathlib, runpy, json, hashlib
D=pathlib.Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('source',type=pathlib.Path); p.add_argument('--name',required=True); p.add_argument('--expected-blob',required=True); p.add_argument('--profile',default='unknown',choices=['unknown','manuscript_node','cluster_readme','governance_node','template','evidence_asset','machine_infrastructure']); p.add_argument('--lifecycle',default='unknown',choices=['unknown','scaffolding','incubation','manuscript_development','integrity_review','author_approved_publication','archived']); a=p.parse_args()
with a.source.open('rb') as f: raw=f.read(1048577)
if len(raw)>1048576: p.error('source exceeds 1 MiB pilot limit')
blob=hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()
if blob!=a.expected_blob: p.error('Git blob mismatch')
u=runpy.run_path(str(D/'polaris_M08.3_unicode.py')); n=runpy.run_path(str(D/'polaris_M09.1_navigation.py'))
r=u['inspect'](raw,a.name,profile=a.profile,lifecycle=a.lifecycle)
# Do not emit manuscript paragraphs or headings in the CLI report.
r.pop('paragraphs',None); r.pop('headings',None)
print(json.dumps(dict(blob=blob,profile=a.profile,lifecycle=a.lifecycle,observations=r,link_count=len(n['links'](raw)),repository_write=False,publication_authorised=False),ensure_ascii=False,indent=2))
