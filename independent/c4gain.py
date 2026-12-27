# Written by a separate referee agent (another instance of Claude, not the author of code/); it shares no code with code/.
# Changed afterwards by the author of code/ only in this: this header, the check of the result in the last line, and one import line removed.
# C4 rule of gain 13 (t=3) and 18 (t=4) from Txena's certificates, as rules on C4 and on X1
from yang import fastcheck
from lib import *
data="""1 47 1 5 345/235/46/7/-/6/7/-
2 01 35 8a 47b/269/37a/48b/59/6a/7b/8/9/a/b/-
3 12 07c 36g 46afg/45ef/9abd/47abc/9d/8adg/8bce/8def/9/cg/e/fg/df/-/g/-/-
4 6l 09bf 35ch 1257gi/346hj/39ael/8bfk/5ail/bjk/8aek/9bfkl/9dg/ch/cdf/cde/gij/hij/fi/j/hl/k/k/l/-/-"""
d=lambda s:[int(c,36) for c in s]
for l in data.splitlines():
    t,pq,WB,WD,rows=l.split(); t=int(t); p,q=d(pq); rows=rows.split('/'); n=len(rows)
    E=[(i,j) for i,r in enumerate(rows) for j in (d(r) if r!='-' else [])]; F=adj_from_edges(n,E)
    # cycle a,c,b,d ; delete a,c, glue F-{p,q}; b,d stay and see c/a: b in C (->N(q)), d in A (->N(p)); so Y=F with q... = F-{p,q}+{b,d}, b~N(q), d~N(p), b~d
    Y=F[:]; Y[p]|=1<<q; Y[q]|=1<<p        # d:=p, b:=q, bd an edge
    N=lambda v:F[v]
    WBm=sum(1<<x for x in d(WB)); WDm=sum(1<<x for x in d(WD)); dd,bb=1<<p,1<<q
    for name,extra in(('C4',[]),('X1',[4])):
        X=adj_from_edges(4+len(extra),[(0,2),(2,1),(1,3),(3,0)]+([(4,0)] if extra else []))
        def base(S):   # S subset of {a0,b1,c2,d3}: first applicable row, plus the kept vertices b,d
            m=0
            if S&1: m|=N(p)
            elif S&4: m|=N(q)
            elif S&2: m|=WBm
            elif S&8: m|=WDm
            if S&2: m|=bb
            if S&8: m|=dd
            return m
        Yx=Y[:]
        if extra:
            Yx=Y+[base(1)]
            for y in bits(base(1)): Yx[y]|=1<<n
        tr=[s for s in indsets(X) if s]; Phi={S:base(S&15)|((1<<n) if S>>4&1 else 0) for S in tr}
        v=fastcheck(X,Yx,Phi,t,tr); print('t',t,name,'gain',len(Yx)-len(X),'violation',v,flush=True); need(v is None and len(Yx)-len(X)=={1:4,2:8,3:13,4:18}[t],'rule for '+name)
