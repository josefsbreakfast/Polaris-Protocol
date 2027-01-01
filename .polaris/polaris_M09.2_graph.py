"""Read-only cluster graph. Explicit scope and revision; no inferred obligations."""
from collections import defaultdict

def report(*, revision, inventory_revision, nodes, observations, inventory_complete=False, scanned=(), reciprocal_pairs=(), index_requirements=()):
    nodes=set(nodes); scanned=set(scanned); edges=set(); unresolved=[]
    consistent=bool(revision and revision==inventory_revision)
    for source, obs in observations:
        if consistent and source in nodes and obs.get('revision')==revision and obs.get('status') in ('destination_present','fragment_unverified') and obs.get('target') in nodes:
            edges.add((source,obs['target']))
        else: unresolved.append({'source':source,**obs})
    complete=consistent and inventory_complete and nodes<=scanned and not unresolved
    incoming=defaultdict(set); outgoing=defaultdict(set)
    for a,b in edges:
        if a!=b: incoming[b].add(a); outgoing[a].add(b)
    def obligation(a,b):
        return 'observed' if (a,b) in edges else ('review_required' if complete and a in nodes and b in nodes else 'not_evaluated')
    return {'revision':revision,'coverage_complete':complete,'node_count':len(nodes),'scanned_count':len(nodes&scanned),'edges':sorted(edges),'unresolved':unresolved,
      'no_incoming_candidates':sorted(n for n in nodes if not incoming[n]) if complete else [],
      'no_outgoing_candidates':sorted(n for n in nodes if not outgoing[n]) if complete else [],
      'reciprocal_review':[{'pair':[a,b],'forward':obligation(a,b),'reverse':obligation(b,a)} for a,b in reciprocal_pairs],
      'index_review':[{'index':a,'node':b,'status':obligation(a,b)} for a,b in index_requirements], 'enforcement':False}
