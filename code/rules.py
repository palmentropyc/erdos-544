"""Checks from the definitions, standard library only.
1. The rule of gain 4 for the 4-cycle (found by step1_backtrack.py; it is the known replacement of 1337isnot1337 / Yang) satisfies
   (T1), (T2), (A) on all traces, and really adds 4 vertices and at most 1 to alpha in concrete host graphs.
2. Controls: every rule obtained from it by deleting one attachment, or one edge of Y, is judged by the same function; the
   deletions that break (A) must be rejected.  A rule with a non-independent Phi(S) must be rejected.
3. Theorem 1 is tested on the rule: the sets used in the proof (unlabelled, bad, good) obey the inequalities of the proof.
4. Proposition 3 is checked for m = 1,...,6.
usage: python3 rules.py"""
import random, sys
from itertools import combinations
from rules_core import alpha, graph, need, triangle_free
def traces(X): return [m for m in range(1,1<<len(X)) if not any(m>>i&1 and X[i]&m for i in range(len(X)))]
def is_rule(X,Y,Phi,t):
    T=traces(X); ny=len(Y); nx=len(X)
    if not triangle_free(Y) or set(Phi)!=set(T): return False
    if any(Phi[S]>>i&1 and Y[i]&Phi[S] for S in T for i in range(ny)): return False              # (T1)
    if any(not S&R and Phi[S]&Phi[R] for S in T for R in T): return False                          # (T2)
    for F in range(1<<len(T)):                                                                     # (A), every family of traces
        u=w=0
        for i,S in enumerate(T):
            if F>>i&1: u|=S; w|=Phi[S]
        if alpha(Y,(1<<ny)-1&~w)>alpha(X,(1<<nx)-1&~u)+t: return False
    return True
def apply(G,emb,Y,Phi):
    n=len(G); out=[v for v in range(n) if v not in emb]; k=len(out); H=[0]*(k+len(Y))
    for i,v in enumerate(out):
        for j,w in enumerate(out):
            if G[v]>>w&1: H[i]|=1<<j
        S=sum(1<<x for x,e in enumerate(emb) if G[v]>>e&1)
        for y in range(len(Y)):
            if S and Phi[S]>>y&1: H[i]|=1<<(k+y); H[k+y]|=1<<i
    for y in range(len(Y)): H[k+y]|=Y[y]<<k
    return H
X=graph(4,[(0,1),(0,2),(1,3),(2,3)])                      # the 4-cycle 0-1-3-2; its traces are 4 singletons, {0,3}, {1,2}
Y=graph(8,[(2,0),(3,1),(4,0),(4,1),(5,1),(5,2),(6,0),(6,3),(6,5),(7,2),(7,3),(7,4)]); lab=[0,0,1,1,2,2,3,3]
att=[0,1,0,2,2,2,1,1]                                      # bit 0: attached to {0,3}; bit 1: attached to {1,2}
Phi={1<<x:sum(1<<y for y in range(8) if lab[y]==x) for x in range(4)}
Phi[0b1001]=sum(1<<y for y in range(8) if att[y]&1); Phi[0b0110]=sum(1<<y for y in range(8) if att[y]&2)
def main():
    need(is_rule(X,Y,Phi,1) and len(Y)-len(X)==4,'rule of gain 4'); print('accepted: 4-cycle rule, t = 1, gain 4;  degrees in Y',[bin(a).count('1') for a in Y])
    rej=acc=0
    for S in Phi:
        for y in range(8):
            if Phi[S]>>y&1:
                P=dict(Phi); P[S]&=~(1<<y); r=is_rule(X,Y,P,1); acc+=r; rej+=not r
    print('one attachment deleted: rejected',rej,'accepted',acc); need(acc==0 and rej==14,'attachment controls')
    rej=acc=0
    for i,j in combinations(range(8),2):
        if Y[i]>>j&1:
            Z=list(Y); Z[i]&=~(1<<j); Z[j]&=~(1<<i); r=is_rule(X,Z,Phi,1); acc+=r; rej+=not r
    print('one edge of Y deleted: rejected',rej,'accepted',acc); need(acc==0 and rej==12,'edge controls')
    P=dict(Phi); P[0b1001]|=1; need(not is_rule(X,Y,P,1),'(T1) control'); print('vertex 0 (adjacent to 6) added to Phi({0,3}): rejected by (T1)')
    random.seed(544); tests=0
    for _ in range(400):
        n=random.randint(8,22); G=[0]*n; prs=list(combinations(range(n),2)); random.shuffle(prs)
        for i,j in prs:
            if random.random()<random.choice([.3,1]) and not G[i]&G[j]: G[i]|=1<<j; G[j]|=1<<i
        c=[(a,b,d,e) for a in range(n) for b in range(n) if G[a]>>b&1 for d in range(n) if d!=b and G[a]>>d&1 for e in range(n) if e!=a and G[b]>>e&1 and G[d]>>e&1]
        if not c: continue
        H=apply(G,random.choice(c),Y,Phi); tests+=1
        if not triangle_free(H) or len(H)!=n+4 or alpha(H,(1<<len(H))-1)>alpha(G,(1<<n)-1)+1: sys.exit('replacement failed in a concrete host')
    print('concrete hosts tested:',tests); need(tests>300,'number of hosts')
    # quantities of the proof of Theorem 1 (t = 1)
    t=1; non=lambda x:[z for z in range(4) if z!=x and not X[x]>>z&1]
    good=[y for y in range(8) if all(Phi[1<<lab[y]|1<<z]>>y&1 for z in non(lab[y]))]; bad=[y for y in range(8) if y not in good]
    m=sum(1<<y for y in bad); need(alpha(Y,m)<=4*t,'Theorem 1 (ii)'); ex=sum(max(0,sum(lab[y]==x for y in good)-1) for x in range(4)); need(ex<=2,'Theorem 1 (iii)')
    print('good copies',good,'bad copies',bad,'alpha(bad) =',alpha(Y,m),'<= 4; surplus of good copies',ex,'<= R(3,2)-1 = 2')
def singletons():
    """Proposition 3 for m = 1..6: condition (A) for families of singletons, gain m+1"""
    for m in range(1,7):
        X=graph(m+1,[(0,i) for i in range(1,m+1)]); x,y=2*m,2*m+1                     # u_i = i, u'_i = m+i, i = 0..m-1
        Y=graph(2*m+2,[(i,m+j) for i in range(m) for j in range(m) if i!=j]+[(x,y)]+[(x,i) for i in range(m)]+[(y,m+i) for i in range(m)])
        P=[1<<x]+[1<<i|1<<(m+i) for i in range(m)]; need(triangle_free(Y),'Proposition 3')
        for F in range(1<<(m+1)):
            w=sum(P[i] for i in range(m+1) if F>>i&1); need(alpha(Y,(1<<(2*m+2))-1&~w)<=alpha(X,(1<<(m+1))-1&~F)+1,'Proposition 3')
        print('Proposition 3, m =',m,': gain',len(Y)-len(X),'with singleton traces, t = 1')
if __name__=='__main__': main(); singletons()
