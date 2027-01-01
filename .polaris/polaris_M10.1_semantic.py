"""Local evidence-linked review packet; no model calls, edits or publication."""
import hashlib, re
from markdown_it import MarkdownIt
MD=MarkdownIt('commonmark').enable('table')
QUESTIONS={
'POL-META-002':'Does the scope summary accurately describe the manuscript?',
'POL-CONST-002':'Does the routing explanation reflect the manuscript and its conceptual relationships?',
'POL-STAR-001':'Do keywords progress from broad themes to specific technical terms?',
'POL-STAR-002':'Do keywords support discovery without inventing themes?',
'POL-FOOT-001':'Does archival framing explain purpose, role and continuity without promotional claims?',
'POL-FOOT-002':'Do cross-references explain their function and relevance?',
'POL-LINK-002':'Do link descriptions explain function rather than repeat filenames?',
'POL-ROUTE-001':'Is conceptual routing supported by the manuscript and verified destination context?'}
def packet(raw, *, profile, lifecycle):
    s=raw.decode('utf-8','strict'); lines=re.split(r"\r\n|\r|\n",s); lines=lines[:-1] if lines[-1]=="" else lines; tokens=MD.parse(s)
    sections={}; current='body'; headings=[]
    for i,t in enumerate(tokens):
        if t.type=='heading_open' and t.level==0 and t.map:
            title=tokens[i+1].content
            if t.tag=='h2':
                current=next((x for x in ('Constellations','Stardust','Footer') if title=={'Constellations':'🌌 Constellations','Stardust':'✨ Stardust','Footer':'🏮 Footer'}[x]),'body')
            headings.append((current,t.map[0]+1))
        if t.type=='paragraph_open' and t.level==0 and t.map:
            sections.setdefault(current,[]).append([t.map[0]+1,t.map[1]])
        if t.type=='blockquote_open' and t.level==0 and t.map and current=='Footer':
            sections.setdefault('navigation',[]).append([t.map[0]+1,t.map[1]])
    eligible=profile=='manuscript_node' and lifecycle in ('integrity_review','author_approved_publication')
    mapping={'POL-META-002':'body','POL-CONST-002':'Constellations','POL-STAR-001':'Stardust','POL-STAR-002':'Stardust','POL-FOOT-001':'Footer','POL-FOOT-002':'navigation','POL-LINK-002':'navigation','POL-ROUTE-001':'body'}
    return {'schema_version':'1.0.0','content_sha256':hashlib.sha256(raw).hexdigest(),'line_count':len(lines),'profile':profile,'lifecycle':lifecycle,'questions':[{'rule_id':r,'question':q,'status':'not_evaluated' if eligible else 'deferred','candidate_ranges':sections.get(mapping[r],[])} for r,q in QUESTIONS.items()], 'repository_write':False,'publication_authorised':False}

def validate_review(record, raw, packet_record, schema, *, profile, lifecycle):
    canonical=packet(raw,profile=profile,lifecycle=lifecycle)
    if packet_record != canonical: raise ValueError("noncanonical semantic packet")
    packet_record=canonical
    from jsonschema import Draft202012Validator
    Draft202012Validator(schema).validate(record)
    if record['content_sha256']!=hashlib.sha256(raw).hexdigest() or record['content_sha256']!=packet_record['content_sha256']: raise ValueError('stale content')
    allowed={q['rule_id'] for q in packet_record['questions'] if q['status']=='not_evaluated'}
    seen=set()
    for f in record['findings']:
        if f['rule_id'] not in allowed or f['rule_id'] in seen: raise ValueError('unavailable or duplicate review')
        seen.add(f['rule_id'])
        for a,b in f['evidence_ranges']:
            if not 1<=a<=b<=packet_record['line_count']: raise ValueError('invalid evidence range')
        if f['status']=='review_required' and not f['evidence_ranges']: raise ValueError('evidence required')
    return True
