import runpy,json
from pathlib import Path
p=runpy.run_path(str(Path(__file__).with_name('polaris_M11.1_patch.py'))); propose=p['propose']; digest=p['digest']
raw='🛰️ Title\r\nOriginal  \r\nKeep 🐦‍🔥\n'.encode(); a=raw.index(b'Original'); b=a+8
base=dict(repository='josefsbreakfast/Polaris-Protocol',commit='a'*40,path='🧿/node.md',expected_sha256=digest(raw)); edit=dict(start=a,end=b,before='Original',after='Revised',reason='synthetic fixture')
results=[]
def test(name,edits,expected=None,**kw):
    try:
        rec,out=propose(raw,**(base|kw),edits=edits); ok=expected is not None and out==expected and not rec['edit_authorised'] and not rec['publication_authorised'] and rec['result_sha256']==digest(out)
    except (ValueError,TypeError,UnicodeError): ok=expected is None
    results.append(dict(name=name,matched=ok))
test('replacement preserves whitespace and Unicode',[edit],raw[:a]+b'Revised'+raw[b:]); test('insertion',[edit|dict(end=a,before='',after='X')],raw[:a]+b'X'+raw[a:]); test('deletion',[edit|dict(after='')],raw[:a]+raw[b:]); test('multiple edits',[edit,dict(start=len(raw),end=len(raw),before='',after='X',reason='fixture')],raw[:a]+b'Revised'+raw[b:]+b'X'); test('stale',[edit],expected_sha256='0'*64); test('overlap',[edit,edit]); test('wrong preimage',[edit|dict(before='Wrong')]); test('split UTF8',[edit|dict(start=1,end=1,before='')]); test('no-op',[edit|dict(after='Original')]); test('empty',[]); test('path traversal',[edit],path='../node.md'); test('absolute path',[edit],path='/node.md'); test('bad revision',[edit],commit='main'); test('authority injection',[edit|dict(edit_authorised=True)]); test('negative offset',[edit|dict(start=-1)]); test('boolean offset',[edit|dict(start=True)]); test('missing reason',[edit|dict(reason='')]); test('out of bounds',[edit|dict(end=len(raw)+1)]); test('reverse range',[edit|dict(end=a-1)])
print(json.dumps({'total':len(results),'matched':sum(x['matched'] for x in results),'results':results},indent=2)); assert all(x['matched'] for x in results)
