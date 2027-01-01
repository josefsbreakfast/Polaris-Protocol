"""Local review-only prototype. No entity inference, editing or publication."""
import hashlib
from difflib import SequenceMatcher
QUESTIONS={
'POL-VOICE-001':'Does the proposal preserve original phrasing and emphasis?',
'POL-VOICE-002':'Does it preserve anger, humour, grief and forensic clarity?',
'POL-VOICE-003':'Has any forensic-only pass been explicitly scoped and requested?',
'POL-ETHICS-001':'Is the identified entity necessary for evidence, or could inclusion expose or misrepresent?',
'POL-ETHICS-002':'Is the phrasing necessary to meaning, testimony or tone, or could it distort or trivialise?'}
OPTIONS={'retain','clarify','seek_context','defer','propose_reword','propose_footnote','propose_redaction','propose_anonymisation','propose_neutralisation'}
def digest(raw): return hashlib.sha256(raw).hexdigest()
def packet(raw, proposal=None):
    lines=raw.decode('utf-8','strict').splitlines()
    changes=[]
    if proposal is not None:
        other=proposal.decode('utf-8','strict').splitlines()
        changes=[{'operation':op,'original_span':[a,b],'proposal_span':[c,d]} for op,a,b,c,d in SequenceMatcher(None,lines,other,autojunk=False).get_opcodes() if op!='equal']
    return {'original_sha256':digest(raw),'proposal_sha256':None if proposal is None else digest(proposal),'line_count':len(lines),'changes_zero_based_half_open':changes,'questions':QUESTIONS.copy(),'status':'not_evaluated','repository_write':False,'publication_authorised':False}
def review(raw, record, proposal=None):
    p=packet(raw,proposal)
    required={'original_sha256','proposal_sha256','rule_id','evidence_ranges','observation','uncertainty','option'}
    if set(record)!=required: raise ValueError('unexpected or missing fields')
    if any(record[k]!=p[k] for k in ('original_sha256','proposal_sha256')): raise ValueError('stale evidence')
    if record['rule_id'] not in QUESTIONS or record['option'] not in OPTIONS: raise ValueError('unknown rule or option')
    for k in ('observation','uncertainty'):
        if not isinstance(record[k],str) or not record[k].strip(): raise ValueError('review text required')
    ranges=record['evidence_ranges']
    if not isinstance(ranges,list) or not ranges: raise ValueError('evidence required')
    for r in ranges:
        if not isinstance(r,list) or len(r)!=2 or any(type(x)!=int for x in r) or not 1<=r[0]<=r[1]<=p['line_count']: raise ValueError('invalid range')
    return {'status':'review_required','option':record['option'],'authorial_decision_required':True,'edit_authorised':False,'publication_authorised':False}
