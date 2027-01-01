"""Local read-only queue prototype; no repository operations."""
import sqlite3, hashlib, json, re

def digest(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
class Queue:
    def __init__(self, file, repository, revision, inventory):
        if not re.fullmatch('[0-9a-f]{40}', revision): raise ValueError('revision')
        if not repository or any(not p or p.startswith('/') or '\\' in p or any(s in ('','.','..') for s in p.split('/')) or not re.fullmatch('[0-9a-f]{40}', b) for p,b in inventory.items()): raise ValueError('inventory')
        self.db=sqlite3.connect(file)
        self.db.execute('PRAGMA synchronous=FULL')
        identity=json.dumps([repository,revision,inventory],sort_keys=True,ensure_ascii=False)
        try:
            with self.db:
                self.db.execute('CREATE TABLE IF NOT EXISTS identity (id INTEGER PRIMARY KEY CHECK(id=1), value TEXT NOT NULL)')
                self.db.execute('CREATE TABLE IF NOT EXISTS work (path TEXT PRIMARY KEY, blob TEXT NOT NULL, result BLOB, hash TEXT)')
                row=self.db.execute('SELECT value FROM identity WHERE id=1').fetchone()
                if row is None:
                    self.db.execute('INSERT INTO identity VALUES (1,?)',(identity,))
                    self.db.executemany('INSERT INTO work(path,blob) VALUES (?,?)',inventory.items())
                elif row[0]!=identity: raise ValueError('snapshot mismatch')
                rows=self.db.execute('SELECT path,blob,result,hash FROM work').fetchall()
                if {p:b for p,b,_,_ in rows}!=inventory: raise ValueError('inventory mismatch')
                for p,b,r,h in rows:
                    if (r is None)!=(h is None) or (r is not None and digest(r)!=h): raise ValueError('corrupt result')
        except BaseException:
            self.db.close(); raise
    def pending(self): return [r[0] for r in self.db.execute('SELECT path FROM work WHERE result IS NULL ORDER BY path')]
    def complete(self,path,raw,result):
        with self.db:
            self.db.execute('BEGIN IMMEDIATE')
            row=self.db.execute('SELECT blob,result,hash FROM work WHERE path=?',(path,)).fetchone()
            if row is None or blob(raw)!=row[0]: raise ValueError('source mismatch')
            if row[1] is not None:
                if row[1]!=result or row[2]!=digest(result): raise ValueError('conflicting replay')
                return 'unchanged'
            self.db.execute('UPDATE work SET result=?,hash=? WHERE path=?',(result,digest(result),path))
            return 'recorded'
    def close(self): self.db.close()
