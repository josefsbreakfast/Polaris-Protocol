"""Read-only Markdown observations; not an enforcement or authorisation engine."""
import hashlib, re
from datetime import date
import regex
from markdown_it import MarkdownIt
MD=MarkdownIt('commonmark').enable('table')
META=re.compile(r'\*\*First created:\*\* (\d{4}-\d{2}-\d{2}) \| \*\*Last updated:\*\* (\d{4}-\d{2}-\d{2})')
def inspect(raw: bytes, *, profile=None, lifecycle=None):
    s=raw.decode('utf-8','strict'); lines=s.splitlines(); tokens=MD.parse(s)
    headings=[]; paragraphs=[]
    for i,t in enumerate(tokens):
        if t.level==0 and t.type in ('heading_open','paragraph_open') and t.map:
            item={'lines':[t.map[0]+1,t.map[1]],'text':tokens[i+1].content}
            if t.type=='heading_open':
                item['level']=int(t.tag[1:]); headings.append(item)
            else: paragraphs.append(item)
    h1=[h for h in headings if h['level']==1]
    title_ok=len(h1)==1 and h1[0]['lines'][0]==1 and bool(regex.match(r'\p{Extended_Pictographic}',h1[0]['text']))
    meta=None; summary=False; dates_ok=False
    if h1:
        start=h1[0]['lines'][1]+1
        p=next((p for p in paragraphs if p['lines'][0]==start),None)
        if p:
            m=META.fullmatch(lines[start-1].rstrip(' \t'))
            if m:
                meta=list(m.groups())
                try: dates_ok=date.fromisoformat(meta[0])<=date.fromisoformat(meta[1])
                except ValueError: pass
                # A separate paragraph or a hard-break line may carry the summary.
                n=start+1
                while n<=len(lines) and not lines[n-1].strip(): n+=1
                if n<=len(lines) and any(q['lines'][0]<=n<=q['lines'][1] for q in paragraphs):
                    st=MD.parseInline(lines[n-1].strip())[0].children or []
                    summary=len(st)>=3 and st[0].type=='em_open' and st[-1].type=='em_close' and sum(x.type=='em_open' for x in st)==1 and any(x.type=='text' and x.content.strip() for x in st)
    eligible=profile=='manuscript_node' and lifecycle in ('integrity_review','author_approved_publication')
    observations=[('POL-STRUCT-001',title_ok),('POL-META-001',dates_ok),('POL-META-002',summary)]
    return {'sha256':hashlib.sha256(raw).hexdigest(),'headings':headings,'paragraphs':paragraphs,'dates':meta,'observations':[{'rule_id':r,'structural_match':v,'outcome':'review_required' if eligible or profile is None or lifecycle is None else 'deferred','enforcement':False} for r,v in observations]}
