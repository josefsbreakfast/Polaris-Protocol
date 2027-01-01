"""Pure in-memory patch proposals; no filesystem or repository writes."""
import hashlib, re, json, difflib

def digest(b): return hashlib.sha256(b).hexdigest()
def propose(raw, *, repository, commit, path, expected_sha256, edits):
    raw.decode('utf-8', 'strict')
    if not re.fullmatch(r'[\w.-]+/[\w.-]+', repository) or not re.fullmatch(r'[0-9a-f]{40}',commit): raise ValueError('invalid identity')
    if not path or any(x in ('','.','..') for x in path.split('/')) or '\\' in path or any(ord(c)<32 for c in path): raise ValueError('unsafe path')
    if digest(raw)!=expected_sha256: raise ValueError('stale source')
    if not isinstance(edits,list) or not edits: raise ValueError('edits required')
    cursor=0; previous=None; pieces=[]; records=[]
    for e in edits:
        if set(e)!= {'start','end','before','after','reason'}: raise ValueError('invalid fields')
        a,b=e['start'],e['end']
        if type(a)!=int or type(b)!=int or not cursor<=a<=b<=len(raw) or a==previous: raise ValueError('invalid or overlapping range')
        if not all(isinstance(e[k],str) for k in ('before','after','reason')) or not e['reason'].strip(): raise ValueError('invalid edit text')
        raw[:a].decode('utf-8'); raw[:b].decode('utf-8')
        before=e['before'].encode(); after=e['after'].encode()
        if raw[a:b]!=before or before==after: raise ValueError('preimage mismatch or no-op')
        pieces.extend((raw[cursor:a],after)); cursor=b; previous=a; records.append(dict(e))
    pieces.append(raw[cursor:]); result=b''.join(pieces); result.decode('utf-8')
    if result==raw: raise ValueError('net no-op')
    record={'repository':repository,'commit':commit,'path':path,'original_sha256':digest(raw),'original_blob_sha1':hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest(),'result_sha256':digest(result),'edits':records,'status':'proposal_only','edit_authorised':False,'publication_authorised':False}
    record['patch_digest']=digest(json.dumps(record,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
    return record,result
