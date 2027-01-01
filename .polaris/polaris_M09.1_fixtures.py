import importlib.util,json
from pathlib import Path
p=Path(__file__).parent
s=importlib.util.spec_from_file_location('nav',p/'polaris_M09.1_navigation.py'); n=importlib.util.module_from_spec(s);s.loader.exec_module(n)
paths={'a/README.md':'blob','README.md':'blob','a/🛰️.md':'blob','a/node.md':'blob','a/%20.md':'blob','a/private.md':'inaccessible','a/sym':'symlink','a/café.md':'blob'}
results=[]
def check(name,actual,expected): results.append(dict(name=name,actual=actual,expected=expected,matched=actual==expected))
for href,status in [('./README.md','destination_present'),('../README.md','destination_present'),('../../README.md','outside_repository'),('🛰️.md','destination_present'),('%F0%9F%9B%B0%EF%B8%8F.md','destination_present'),('🛰.md','missing_from_complete_inventory'),('cafe\u0301.md','missing_from_complete_inventory'),('missing.md','missing_from_complete_inventory'),('private.md','inaccessible'),('sym','symlink_review'),('#heading','fragment_unverified'),('https://example.com','external_unchecked'),('//example.com','external_unchecked'),('/README.md','root_relative_review'),('README.md?q=1','query_review'),('%ZZ','encoding_review'),('%FF','encoding_review'),('%2FREADME.md','encoding_review'),('%5CREADME.md','encoding_review'),('%2520.md','destination_present'),('%00','invalid_destination')]:
    check(href,n.resolve('a/node.md',href,revision='r',inventory_revision='r',paths=paths,complete=True)['status'],status)
check('partial inventory',n.resolve('a/node.md','missing',revision='r',inventory_revision='r',paths=paths)['status'],'unknown_destination')
check('stale revision',n.resolve('a/node.md','README.md',revision='r',inventory_revision='s',paths=paths)['status'],'revision_unverified')
check('unicode candidate',n.resolve('a/node.md','🛰.md',revision='r',inventory_revision='r',paths=paths)['unicode_candidates'],['a/🛰️.md'])
check('ancestry',n.ancestry('a/b/node.md'),[{'target':'a/b/README.md','href':'README.md','label':'1up'},{'target':'a/README.md','href':'../README.md','label':'2up'},{'target':'README.md','href':'../../README.md','label':'root'}])
check('markdown code exclusion',len(n.links(b'[yes](README.md)\n\n`[no](x)`\n\n```\n[no](x)\n```')),1)
check('fallback manual last',n.retrieval_plan()[-1],'manual_upload_with_provenance_review')
(p/'polaris_M09.1_results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2));print(sum(r['matched'] for r in results),len(results));assert all(r['matched'] for r in results)
