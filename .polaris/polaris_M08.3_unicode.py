"""Read-only exact Unicode and indexing observations; no normalisation or writes."""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from datetime import date
import regex as rx
import unicodedata as ud
import yaml
D=Path(__file__).parent
s=spec_from_file_location('footer',D/'polaris_M08.2_footer.py'); F=module_from_spec(s);s.loader.exec_module(F)
G=lambda s:rx.findall(r'\X',s)
def palette():
    lines=(D/'_visual_palette.md.txt').read_text(encoding='utf-8').splitlines()
    actual={g for i,l in enumerate(lines) if l.startswith('## ') for g in G(lines[i+1]) if not g.isspace()}
    registry=yaml.safe_load((D/'polaris_M06.3_registries.yaml').read_text())
    expected={x['symbol'] for r in registry['palette']['registers'] for x in r['symbols']}
    if actual!=expected: raise ValueError('Palette registry differs from source')
    return actual

def emoji(g):
    return bool(rx.search(r'\p{Extended_Pictographic}|\p{Regional_Indicator}|\u20e3',g))
def filename(name, dated=False):
    if name=='README.md': return None
    if not name.endswith('.md') or '/' in name or '\\' in name: return False
    prefix,sep,stem=name[:-3].partition('_')
    if not sep or not prefix or not all(emoji(g) for g in G(prefix)): return False
    if dated:
        m=rx.fullmatch(r'(.+)_(\d{4}-\d{2}-\d{2})',stem)
        if m:
            try: date.fromisoformat(m[2]); stem=m[1]
            except ValueError: return False
    return bool(rx.fullmatch(r'[a-z0-9]+(?:_[a-z0-9]+)*',stem)) and not bool(rx.search(r'(?:^|_)\d{4}_\d{2}_\d{2}(?:_|$)',stem))
def inspect(raw, name, *, profile=None,lifecycle=None,dated=False):
    base=F.inspect(raw,profile=profile,lifecycle=lifecycle); p=palette(); text=raw.decode('utf-8')
    def section(label):
        h=base['headings']; matches=[i for i,x in enumerate(h) if x['level']==2 and x['text']==label]
        if len(matches)!=1:return []
        i=matches[0]; end=h[i+1]['lines'][0] if i+1<len(h) else len(text.splitlines())+1
        return [x['text'] for x in base['paragraphs'] if h[i]['lines'][1]<x['lines'][0]<end]
    c=section('🌌 Constellations'); prefix,sep,explanation=(c[0] if c else '').partition(' — ')
    symbols=[g for g in G(prefix) if not g.isspace()]; unknown=[g for g in symbols if g not in p]
    star=section('✨ Stardust'); terms=[x.strip() for x in star[0].split(',')] if star else []
    star_ok=len(star)==1 and bool(terms) and all(t and rx.fullmatch(r'[\p{L}\p{M}\p{N}]+(?:[ -][\p{L}\p{M}\p{N}]+)*',t) and t==t.lower() and not any(emoji(g) for g in G(t)) for t in terms)
    checks={'POL-NAME-001':filename(name,dated),'POL-CONST-001':2<=len(symbols)<=5 and not unknown,'POL-CONST-002':bool(sep and explanation.strip() and '\n' not in explanation),'POL-STAR-001':star_ok}
    eligible=profile=='manuscript_node' and lifecycle in ('integrity_review','author_approved_publication')
    base['unicode_observations']=[{'rule_id':k,'structural_match':v,'outcome':'review_required' if eligible or profile is None or lifecycle is None else 'deferred','enforcement':False} for k,v in checks.items()]
    base['unicode_diagnostics']={'unknown_palette_symbols':unknown,'constellation_count':len(symbols),'stardust_count':len(terms),'stardust_count_advisory':not 5<=len(terms)<=10,'filename_non_nfc':ud.normalize('NFC',name)!=name,'replacement_character_present':'\ufffd' in text or '\ufffd' in name,'possible_mojibake':bool(rx.search(r'Ã[\x80-\xbf]|â[€\x80-\xbf]|ðŸ',text+' '+name))}
    return base
