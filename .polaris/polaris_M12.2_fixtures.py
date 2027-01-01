import runpy,tempfile,pathlib,subprocess,sys,json,sqlite3
m=runpy.run_path(str(pathlib.Path(__file__).with_name('polaris_M12.2_recovery.py'))); Q=m['Queue']; blob=m['blob']
results=[]
def check(name,fn):
    fn(); results.append({'test':name,'passed':True})
def eq(a,b): assert a==b,(a,b)
def reject(fn):
    try: fn()
    except ValueError: return
    raise AssertionError('accepted invalid input')
with tempfile.TemporaryDirectory() as d:
    p=str(pathlib.Path(d)/'queue.db'); rev='a'*40; inv={'🧿_a.md':blob(b'a'),'b.md':blob(b'b')}; repo='example/test'
    def openq(): return Q(p,repo,rev,inv)
    q=openq(); check('initial pending',lambda:eq(q.pending(),sorted(inv)))
    check('record',lambda:eq(q.complete('🧿_a.md',b'a',b'result'),'recorded'))
    check('identical replay',lambda:eq(q.complete('🧿_a.md',b'a',b'result'),'unchanged'))
    check('conflicting replay',lambda:reject(lambda:q.complete('🧿_a.md',b'a',b'other')))
    check('wrong source',lambda:reject(lambda:q.complete('b.md',b'x',b'result')))
    check('unknown path',lambda:reject(lambda:q.complete('c.md',b'a',b'result')))
    q.close(); q=openq(); check('reopen skips completed',lambda:eq(q.pending(),['b.md'])); q.close()
    check('changed revision',lambda:reject(lambda:Q(p,repo,'b'*40,inv)))
    check('changed repository',lambda:reject(lambda:Q(p,'other/test',rev,inv)))
    check('changed inventory',lambda:reject(lambda:Q(p,repo,rev,{})))
    # Actual abrupt process termination with an uncommitted update.
    code='import sqlite3,os,sys; c=sqlite3.connect(sys.argv[1]); c.execute("UPDATE work SET result=?,hash=? WHERE path=?",(b"partial","bad","b.md")); os._exit(17)'
    r=subprocess.run([sys.executable,'-c',code,p]); check('abrupt exit',lambda:eq(r.returncode,17))
    q=openq(); check('uncommitted update rolled back',lambda:eq(q.pending(),['b.md']))
    check('resume completion',lambda:eq(q.complete('b.md',b'b',b'finished'),'recorded')); q.close()
    q=openq(); check('completed rerun empty',lambda:eq(q.pending(),[])); q.close()
    with sqlite3.connect(p) as c: c.execute('UPDATE work SET result=? WHERE path=?',(b'tampered','b.md'))
    check('corrupt result rejected',lambda:reject(openq))
    check('unsafe path rejected',lambda:reject(lambda:Q(p,repo,rev,{'../x':blob(b'x')})))
print(json.dumps({'passed':len(results),'tests':results},indent=2))
