"""Theorem 2 (t = 1), second method: plain exhaustive backtracking, no SAT solver, no symmetry reduction, written separately
from step1_sat.py.  Y is built one vertex at a time.  Conditions (T1), (T2), triangle-freeness and (A) for the sets L contained
in the part already built depend only on that part, so a branch is cut as soon as one of them fails.
The 12 configurations use only traces of size 1 and 2; step1_extend.py also uses larger ones.  usage: python3 step1_backtrack.py"""
import sys
from itertools import combinations
def alpha_table(n,adj):
    a=[0]*(1<<n)
    for m in range(1,1<<n):
        v=m.bit_length()-1; r=m^(1<<v); a[m]=max(a[r],1+a[r&~adj[v]])
    return a
def solve(n,edges,copies,n0,t=1,alltraces=False):
    """number of labelled solutions (Y,Phi) with copies[x] vertices of label x and n0 unlabelled ones; also one solution.
    Traces of size 1 and 2, or all traces if alltraces is set"""
    adj=[0]*n
    for a,b in edges: adj[a]|=1<<b; adj[b]|=1<<a
    al=alpha_table(n,adj)
    pairs=[c for r in range(2,(n if alltraces else 2)+1) for c in combinations(range(n),r) if not any(adj[a]>>b&1 for a,b in combinations(c,2))]
    through=[sum(1<<i for i,p in enumerate(pairs) if x in p) for x in range(n)]
    def families(lab):                                              # admissible sets of pair-traces of one vertex, by (T2)
        if lab is not None: base=[i for i in range(len(pairs)) if lab in pairs[i]]
        else: base=list(range(len(pairs)))
        for r in range(len(base)+1):
            for c in combinations(base,r):
                if all(set(pairs[i])&set(pairs[j]) for i,j in combinations(c,2)): yield sum(1<<i for i in c)
    labs=[x for x in range(n) for _ in range(copies[x])]+[None]*n0
    fam=[list(families(l)) for l in labs]; N=len(labs); nodes=0; count=0; first=None
    F=[]; A=[]
    def rec(k,ind):
        """ind: list of (L, labels in L, pairs attached to L) over independent L in the part already built"""
        nonlocal nodes,count,first
        nodes+=1
        if k==N:
            count+=1
            if first is None: first=(list(labs),list(A),list(F))
            return
        l=labs[k]
        for f in fam[k]:
            forb=0
            for j in range(k):
                if F[j]&f or (l is not None and labs[j]==l): forb|=1<<j                       # (T1)
            free=[j for j in range(k) if not forb>>j&1]
            for r in range(len(free)+1):
                for nb in combinations(free,r):
                    if any(A[i]>>j&1 for i,j in combinations(nb,2)): continue                 # triangle
                    N1=sum(1<<j for j in nb); new=[]; ok=True
                    for L,lb,att in ind:
                        if L&N1: continue
                        lb2=lb|(1<<l if l is not None else 0); at2=att|f
                        cap=sum(1<<x for x in range(n) if lb2>>x&1 and not through[x]&~at2)
                        if bin(L).count('1')+1>al[cap]+t: ok=False; break                     # (A)
                        new.append((L|1<<k,lb2,at2))
                    if not ok: continue
                    for j in nb: A[j]|=1<<k
                    A.append(N1); F.append(f); rec(k+1,ind+new); A.pop(); F.pop()
                    for j in nb: A[j]&=~(1<<k)
    rec(0,[(0,0,0)])
    return count,nodes,first,pairs
def triangle_free(n):
    P=list(combinations(range(n),2)); reps={}
    from itertools import permutations
    for m in range(1<<len(P)):
        E=[P[i] for i in range(len(P)) if m>>i&1]; s=set(E)
        if any((a,b) in s and (b,c) in s and (a,c) in s for a,b,c in combinations(range(n),3)): continue
        reps.setdefault(min(tuple(sorted(tuple(sorted((p[a],p[b]))) for a,b in E)) for p in permutations(range(n))),None)
    return sorted(reps,key=lambda e:(len(e),e))
if __name__=='__main__':
    good=[]
    for n in (2,3,4):
        for E in triangle_free(n):
            c,nodes,first,pairs=solve(n,E,[2]*n,4-n)
            print(f'X: {n} vertices, edges {list(E)}  unlabelled {4-n}  solutions {c}  nodes {nodes}',flush=True)
            if c: good.append((n,E)); print('   example: labels',first[0],'edges',[(i,j) for i in range(len(first[1])) for j in range(i) if first[1][i]>>j&1],'attached pairs',[[pairs[q] for q in range(len(pairs)) if f>>q&1] for f in first[2]])
    if len(good)!=1 or good[0][0]!=4 or len(good[0][1])!=4: sys.exit('unexpected classification')
    print('only the 4-cycle, every vertex doubled, no unlabelled vertex')
