# Written by a separate referee agent (another instance of Claude, not the author of code/); it shares no code with code/.
# Changed afterwards by the author of code/ only in this: this header, need instead of assert, a list of results with a check for the Wagner graph and the exit code at the end, and no pickle file.
# own check of Theorem 2: SAT with glucose, free edges of Y, model enumeration
from lib import *
import itertools, sys, networkx as nx
from pysat.solvers import Solver
def build(X,copies,v0,t,traces,Yfix=None):
    """copies[x]=number of copies of x; v0 unlabelled. returns solver, evar, pvar, labels"""
    lab=[x for x in range(len(X)) for _ in range(copies[x])]+[None]*v0
    n=len(lab); nv=[0]
    def new(): nv[0]+=1; return nv[0]
    e={}; p={}; cl=[]
    for i in range(n):
        for j in range(i+1,n): e[i,j]=e[j,i]=new()
    for S in traces:
        for y in range(n): p[S,y]=new()
    for S in traces:
        for y in range(n):
            if S&(S-1)==0:   # singleton
                x=S.bit_length()-1; cl.append([p[S,y] if lab[y]==x else -p[S,y]])
        for i in range(n):
            for j in range(i+1,n): cl.append([-p[S,i],-p[S,j],-e[i,j]])   # T1
    for S in traces:
        for T in traces:
            if S<T and not S&T:
                for y in range(n): cl.append([-p[S,y],-p[T,y]])          # T2
    for i,j,k in itertools.combinations(range(n),3): cl.append([-e[i,j],-e[j,k],-e[i,k]])
    ind=indsets(X)
    for r in range(t+1,n+1):
        for L in itertools.combinations(range(n),r):
            notind=[e[i,j] for i,j in itertools.combinations(L,2)]
            opts=[]
            for C in ind:
                if bin(C).count('1')==r-t:
                    o=new(); opts.append(o)
                    for S in traces:
                        if S&C: cl.append([-o]+[p[S,y] for y in L])
            cl.append(notind+opts)
    s=Solver(name='g4'); 
    for c in cl: s.add_clause(c)
    return s,e,p,lab,n
def enum(X,copies,v0,t,traces,limit=10**6):
    s,e,p,lab,n=build(X,copies,v0,t,traces)
    pv=[e[i,j] for i in range(n) for j in range(i+1,n)]+[p[S,y] for S in traces for y in range(n)]
    out=[]
    while len(out)<limit and s.solve():
        m=set(v for v in s.get_model() if v>0)
        Y=[0]*n
        for i in range(n):
            for j in range(n):
                if i!=j and e[i,j] in m: Y[i]|=1<<j
        Phi={S:sum(1<<y for y in range(n) if p[S,y] in m) for S in traces}
        out.append((Y,Phi)); s.add_clause([-v if v in m else v for v in pv])
    return out,lab
def pairtr(X): return [s for s in indsets(X) if 1<=bin(s).count('1')<=2]
def graphs(k):
    seen=[]
    P=list(itertools.combinations(range(k),2))
    for r in range(1<<len(P)):
        a=adj_from_edges(k,[P[i] for i in range(len(P)) if r>>i&1])
        if not trianglefree(a): continue
        G=nx.Graph(); G.add_nodes_from(range(k)); G.add_edges_from([P[i] for i in range(len(P)) if r>>i&1])
        if any(nx.is_isomorphic(G,H) for H,_ in seen): continue
        seen.append((G,a))
    return seen
def canon(X,sols,lab,traces):
    """classes under iso of Y with automorphism of X carrying Phi"""
    n=len(lab); classes=[]
    def enc(Y,Phi):
        G=nx.Graph()
        for i in range(n): G.add_node(('y',i),c='y')
        for x in range(len(X)): G.add_node(('x',x),c='x')
        for S in traces:
            G.add_node(('S',S),c='S')
            for x in bits(S): G.add_edge(('S',S),('x',x))
            for y in bits(Phi[S]): G.add_edge(('S',S),('y',y))
        for i in range(n):
            for j in bits(Y[i]): G.add_edge(('y',i),('y',j))
        for i in range(len(X)):
            for j in bits(X[i]): G.add_edge(('x',i),('x',j))
        return G
    for Y,Phi in sols:
        G=enc(Y,Phi)
        if not any(nx.is_isomorphic(G,H,node_match=lambda a,b:a['c']==b['c']) for H in classes): classes.append(G)
    return classes
if __name__=='__main__':
    tot=0; feas=[]
    for v0 in(0,1,2):
        for G,a in graphs(4-v0):
            tot+=1
            tr=pairtr(a); sols,lab=enum(a,[2]*len(a),v0,1,tr)
            bad=[check_rule(a,Y,Phi,1,tr) for Y,Phi in sols]; need(all(b is None for b in bad),'solution breaks a condition')
            print('v0',v0,'edges',sorted(G.edges),'solutions',len(sols),'classes',len(canon(a,sols,lab,tr)) if sols else 0,flush=True)
            if sols:
                feas.append((v0,len(G.edges),len(sols),len(canon(a,sols,lab,tr))))
                Y=sols[0][0]; H=nx.Graph([(i,j) for i in range(8) for j in bits(Y[i])])
                w=nx.is_isomorphic(H,nx.circulant_graph(8,[1,4])); print('  Wagner?',w); need(w,'Wagner graph')
    print('configurations',tot)
    need(tot==12 and feas==[(0,4,64,1)],'classification of the 12 configurations')
