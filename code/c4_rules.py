"""Rules of gain 4, 8, 13, 18 for t = 1, 2, 3, 4 on the 4-cycle and on X1 (4-cycle and pendant vertex).  The certificates (F, p, q, W_B, W_D) are Txena's
(github.com/iamtxena/erdos-544-partial, SUBMISSION_DRAFT.md, Lemma 1); here they are written as rules (X,Y,Phi) and checked from the definitions,
all families of traces, with the function is_rule of rules.py.  For the cycle a,c,b,d his construction deletes a and c and glues F-{p,q}; the vertices b, d
stay.  The rule for X1 is the one for the cycle, the pendant vertex e staying as it is.   usage: python3 c4_rules.py"""
from rules import is_rule, traces
from rules_core import graph, need
DATA="""1 47 1 5 345/235/46/7/-/6/7/-
2 01 35 8a 47b/269/37a/48b/59/6a/7b/8/9/a/b/-
3 12 07c 36g 46afg/45ef/9abd/47abc/9d/8adg/8bce/8def/9/cg/e/fg/df/-/g/-/-
4 6l 09bf 35ch 1257gi/346hj/39ael/8bfk/5ail/bjk/8aek/9bfkl/9dg/ch/cdf/cde/gij/hij/fi/j/hl/k/k/l/-/-"""
num=lambda s:[] if s=='-' else [int(c,36) for c in s]; mask=lambda v:sum(1<<i for i in v)
a,c,b,d,e=range(5); CYCLE=[(a,c),(c,b),(b,d),(d,a)]
for line in DATA.splitlines():
    t,pq,wb,wd,rows=line.split(); t=int(t); p,q=num(pq); rows=rows.split('/'); n=len(rows); F=graph(n,[(i,j) for i,r in enumerate(rows) for j in num(r)])
    # Y on F's vertices: position p is the kept vertex d (adjacent to a, so joined to N(p)), position q the kept vertex b (adjacent to c, so to N(q)), and b~d
    Y=list(F); Y[p]|=1<<q; Y[q]|=1<<p
    def phi(S): return (F[p] if S>>a&1 else F[q] if S>>c&1 else mask(num(wb)) if S>>b&1 else mask(num(wd)) if S>>d&1 else 0)|(S>>b&1)<<q|(S>>d&1)<<p
    X=graph(4,CYCLE); P={S:phi(S) for S in traces(X)}; g=n-4; need(is_rule(X,Y,P,t),'4-cycle, t = %d'%t); need(g=={1:4,2:8,3:13,4:18}[t],'gain')
    k=min(y for y in range(n) if P[1<<a]>>y&1); Q=dict(P); Q[1<<a]&=~(1<<k); need(not is_rule(X,Y,Q,t),'control, t = %d'%t)
    X1=graph(5,CYCLE+[(a,e)]); Y1=Y+[phi(1<<a)]
    for y in range(n):
        if phi(1<<a)>>y&1: Y1[y]|=1<<n
    P1={S:phi(S&15)|(S>>e&1)<<n for S in traces(X1)}; need(len(P1)==11 and is_rule(X1,Y1,P1,t),'X1, t = %d'%t)
    print('t =',t,': valid rules of gain',g,'for the 4-cycle and for X1; with one attachment removed: rejected',flush=True)
