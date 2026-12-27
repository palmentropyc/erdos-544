"""Theorem 2 (t = 1), first method: one static CNF per configuration, decided by CaDiCaL; UNSAT answers carry a DRAT proof
checked by drat-trim.  A configuration is (X, n0): every vertex x of X has exactly two copies in Y, and n0 vertices of Y have no label.
usage: python3 step1_sat.py CADICAL DRAT_TRIM OUTDIR"""
import itertools as it, subprocess, sys, os
def subsets(V): return [frozenset(c) for r in range(len(V)+1) for c in it.combinations(V,r)]
def cnf(n,E,n0,maxtrace,t=1):
    E={frozenset(e) for e in E}; ind=lambda S: not any(frozenset(p) in E for p in it.combinations(S,2))
    T=[S for S in subsets(range(n)) if S and ind(S) and len(S)<=maxtrace]; I=[S for S in subsets(range(n)) if ind(S)]
    lab=[x for x in range(n) for _ in range(2)]+[None]*n0; m=len(lab); cl=[]; cnt=[0]
    def new(): cnt[0]+=1; return cnt[0]
    e={frozenset(p):new() for p in it.combinations(range(m),2)}; ph={(S,y):new() for S in T for y in range(m)}
    for y in range(m):                                            # labels: y in Phi({x}) iff lab[y]=x
        for x in range(n): cl.append([ph[frozenset([x]),y] if lab[y]==x else -ph[frozenset([x]),y]])
    for a,b,c in it.combinations(range(m),3): cl.append([-e[frozenset(p)] for p in ((a,b),(a,c),(b,c))])     # Y triangle-free
    for S in T:
        for a,b in it.combinations(range(m),2): cl.append([-ph[S,a],-ph[S,b],-e[frozenset((a,b))]])           # (T1)
    for S,R in it.combinations(T,2):
        if not S&R:
            for y in range(m): cl.append([-ph[S,y],-ph[R,y]])                                                # (T2)
    for L in subsets(range(m)):                                                                              # (A)
        need=len(L)-t
        if need<=0: continue
        cap=[new() for _ in range(n)]
        for x in range(n):
            for S in T:
                if x in S: cl.append([-cap[x]]+[ph[S,y] for y in L])
        opts=[]
        for C in I:
            if len(C)==need:
                o=new(); opts.append(o); cl+= [[-o,cap[x]] for x in C]
        cl.append([e[frozenset(p)] for p in it.combinations(sorted(L),2)]+opts)
    return cnt[0],cl,T,lab,e,ph
def graphs(n):
    """triangle-free graphs on n vertices up to isomorphism"""
    P=list(it.combinations(range(n),2)); seen=set(); out=[]
    for k in range(len(P)+1):
        for E in it.combinations(P,k):
            s=set(E)
            if any((a,b) in s and (a,c) in s and (b,c) in s for a,b,c in it.combinations(range(n),3)): continue
            key=min(tuple(sorted(tuple(sorted((p[a],p[b]))) for a,b in E)) for p in it.permutations(range(n)))
            if key not in seen: seen.add(key); out.append(E)
    return out
CONFIGS=[(n,E,4-n) for n in (2,3,4) for E in graphs(n)]
if __name__=='__main__':
    cad,drat,out=sys.argv[1:4]; os.makedirs(out,exist_ok=True); feas=[]
    for mt in (2,4):
        for i,(n,E,n0) in enumerate(CONFIGS):
            nv,cl,T,lab,e,ph=cnf(n,E,n0,mt); f=f'{out}/c{i}_m{mt}'
            open(f+'.cnf','w').write(f'p cnf {nv} {len(cl)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in cl))
            r=subprocess.run([cad,'-q',f+'.cnf',f+'.drat'],capture_output=True,text=True); res={10:'SAT',20:'UNSAT'}[r.returncode]; ok=''
            if res=='UNSAT':
                d=subprocess.run([drat,f+'.cnf',f+'.drat'],capture_output=True,text=True); ok='DRAT verified' if 's VERIFIED' in d.stdout else 'DRAT FAILED'
                if 'FAILED' in ok: sys.exit('proof rejected')
            else: feas.append((mt,n,E,n0)); os.remove(f+'.drat')          # satisfiable: there is nothing to refute, the trace is not a proof
            print(f'traces<= {mt}  X: {n} vertices, edges {list(E)}  unlabelled {n0}  |Y|={2*n+n0}  {res} {ok}',flush=True)
    print('feasible:',feas)
