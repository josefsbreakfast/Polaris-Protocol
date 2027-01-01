import csv, re, pathlib, collections
# Constructed challenge set, not independently labelled or held out.
rows=[('broadcast','BBC Radio 4 schedule'),('broadcast','BBC News bulletin'),('broadcast','British Broadcasting Corporation annual report'),('broadcast','British Broadcasting Company 1922 archive'),('broadcast','BBC Cymru programme'),('broadcast','BBC medical documentary'),('broadcast','BBC adult education programme'),('broadcast','BBC reports on adult-content classification'),('other','BBC British-born Chinese association'),('other','BBC building contractor'),('other','ABC broadcasting schedule'),('other','Hospital radio schedule'),('commercial','BBC adult-content category'),('commercial','BBC pornography taxonomy'),('commercial','Adult-content category BBC'),('commercial','BBC commercial explicit-content tag'),('ambiguous','BBC'),('ambiguous','BBC archive'),('ambiguous','BBC programme'),('ambiguous','BBC category')]
def baseline(s): return 'commercial' if re.search(r'\bBBC\b',s,re.I) else 'other'
def contextual(s):
 s=s.lower(); b=bool(re.search(r'\bbbc\b|british broadcasting (?:corporation|company)',s));
 if not b:return 'other'
 if 'british-born chinese' in s or 'contractor' in s:return 'other'
 if re.search(r'\b(news|radio|cymru|documentary|education|reports|corporation|company)\b',s):return 'broadcast'
 if re.search(r'adult-content|pornography|explicit-content',s):return 'commercial'
 return 'ambiguous'
def main():
 p=pathlib.Path(__file__).with_name('SI_C28_constructed_observations.csv')
 with p.open('w',newline='',encoding='utf-8') as f:
  w=csv.writer(f);w.writerow(['id','reference','text','keyword_rule','context_rule']);
  for i,(label,s) in enumerate(rows,1):w.writerow([f'C28-{i:02}',label,s,baseline(s),contextual(s)])
 for fn in (baseline,contextual):
  print(fn.__name__,sum(fn(s)==l for l,s in rows),len(rows),dict(collections.Counter((l,fn(s)) for l,s in rows)))
if __name__=='__main__':main()
