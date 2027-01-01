import re, json, copy
from pathlib import Path
import yaml
from jsonschema import Draft202012Validator, FormatChecker
ROOT=Path(__file__).parent
class StrictLoader(yaml.SafeLoader):
    yaml_implicit_resolvers=copy.deepcopy(yaml.SafeLoader.yaml_implicit_resolvers)
    def construct_mapping(self,node,deep=False):
        out={}
        for k,v in node.value:
            key=self.construct_object(k,deep=deep)
            if not isinstance(key,str) or key in out: raise ValueError('non-string or duplicate key')
            out[key]=self.construct_object(v,deep=deep)
        return out
for k, entries in StrictLoader.yaml_implicit_resolvers.items():
    StrictLoader.yaml_implicit_resolvers[k]=[(t,r) for t,r in entries if t not in ('tag:yaml.org,2002:bool','tag:yaml.org,2002:timestamp')]
StrictLoader.add_implicit_resolver('tag:yaml.org,2002:bool',re.compile(r'^(?:true|false)$'),list('tf'))
def load(raw,kind):
    if kind not in ('configuration','audit','exception','rule'): raise ValueError('unknown schema')
    if len(raw)>65536: raise ValueError('size limit')
    s=raw.decode('utf-8',errors='strict'); depth=0; count=0
    for event in yaml.parse(s,Loader=StrictLoader):
        count+=1
        if count>10000: raise ValueError('event limit')
        if isinstance(event,yaml.AliasEvent) or getattr(event,'anchor',None) or getattr(event,'tag',None): raise ValueError('aliases, anchors and explicit tags prohibited')
        if isinstance(event,(yaml.MappingStartEvent,yaml.SequenceStartEvent)): depth+=1
        if depth>32: raise ValueError('depth limit')
        if isinstance(event,(yaml.MappingEndEvent,yaml.SequenceEndEvent)): depth-=1
    obj=yaml.load(s,Loader=StrictLoader)
    schema=json.loads((ROOT/f'polaris_M07.1_{kind}.schema.json').read_text())
    Draft202012Validator(schema,format_checker=FormatChecker()).validate(obj)
    if kind=='audit':
        for f in obj['findings']:
            if ('line_start' in f)!=('line_end' in f) or f.get('line_start',0)>f.get('line_end',0): raise ValueError('invalid line range')
    return obj
