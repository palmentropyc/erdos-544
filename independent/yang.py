# Written by a separate referee agent (another instance of Claude, not the author of code/); it shares no code with code/.
# Changed afterwards by the author of code/ only in this: this header and the check of the result in the last line.
# Yang's construction (Section 3 of his paper) in the case w0~w1, read as a replacement rule on X = C4 + (t-1) vertices
from lib import *
import networkx as nx, sys, gzip, itertools
crit={1:'A_',2:None,3:None}
def ramsey(a):  # triangle-free graph with alpha<=a on R(3,a+1)-1 vertices
    if a==1: return adj_from_edges(2,[(0,1)])
    if a==2: return adj_from_edges(5,[(i,(i+1)%5) for i in range(5)])
    if a==3: return adj_from_edges(8,[(i,(i+1)%8) for i in range(8)]+[(i,i+4) for i in range(4)])
    if a==4: return adj_from_edges(13,[(i,(i+d)%13) for i in range(13) for d in(1,5)])
def edge_min(K,a):
    n=len(K); ch=True
    while ch:
        ch=False
        for u in range(n):
            for v in list(bits(K[u])):
                if v>u:
                    K[u]^=1<<v; K[v]^=1<<u
                    if alpha(K)<=a: ch=True
                    else: K[u]^=1<<v; K[v]^=1<<u
    return K
def rule(t,zadj):
    """zadj[j] in (None,'w0','w1','both'?) ; X vertices x0,x1,w0,w1,z_j ; edges x0x1,x0w0,w0w1,w1x1"""
    a=t; X=adj_from_edges(4+t-1,[(0,1),(0,2),(2,3),(3,1)]+[(4+j,{'w0':2,'w1':3}[c]) for j,c in enumerate(zadj) if c])
    K=edge_min(ramsey(a),a); n=len(K)
    # edge u0u1 and a-1 independent remote vertices
    for u0 in range(n):
        for u1 in bits(K[u0]):
            rem=((1<<n)-1)&~(K[u0]|K[u1])
            for I in indsets(K,rem):
                if bin(I).count('1')==a-1: break
            else: continue
            break
        else: continue
        break
    else: raise SystemExit('no edge')
    ys=list(bits(I)); nX=len(X)
    # vertices of Y: X itself, then copies
    names=[('X',i) for i in range(nX)]; 
    for v in range(n): names+= [('K',v,0)]+([('K',v,1)] if v in(u0,u1) or v in ys else [])
    idx={m:i for i,m in enumerate(names)}
    # neighbours in H of each copy as predicate on (vertex trace on X, vertex itself if in X)
    D=[2,3]; x=[0,1]
    def inL(tr,me): return me not in(0,1) and not tr>>0&1 and not tr>>1&1
    def cross(name,tr,me):   # is H-vertex with X-neighbourhood tr (and identity me in X or None) joined to name
        _,v,c=name
        if v in(u0,u1):
            i=0 if v==u0 else 1
            inX_i = tr>>x[i]&1 and me!=x[1-i]
            inD_i = inL(tr,me) and tr>>D[i]&1
            return inX_i if c==0 else (me==x[i] or inD_i)
        if v in ys:
            j=4+ys.index(v)
            if c==0: return bool(tr>>j&1)
            if me==j: return True
            for i in(0,1):
                if me==x[1-i] and X[j]>>D[i]&1: return True   # z_j in D_i -> x_{1-i}
            return False
        return False
    E=[(i,j) for i in range(nX) for j in bits(X[i]) if j>i]
    for p in names[nX:]:
        for q in names[nX:]:
            if idx[p]<idx[q] and K[p[1]]>>q[1]&1: E.append((idx[p],idx[q]))
        for i in range(nX):
            if cross(p,X[i],i): E.append((i,idx[p]))
    Y=adj_from_edges(len(names),E)
    tr=[s for s in indsets(X) if s]
    Phi={S:S|sum(1<<idx[p] for p in names[nX:] if cross(p,S,None)) for S in tr}
    return X,Y,Phi,tr
def fastcheck(X,Y,Phi,t,tr):
    if not trianglefree(Y): return 'triangle'
    for S in tr:
        for y in bits(Phi[S]):
            if Y[y]&Phi[S]: return 'T1'
        for T in tr:
            if not S&T and Phi[S]&Phi[T]: return 'T2'
    for L in indsets(Y):
        k=bin(L).count('1')
        if k<=t: continue
        cap=(1<<len(X))-1
        for S in tr:
            if not Phi[S]&L: cap&=~S
        if k>t+alpha(X,cap): return 'A'
    return None
if __name__=='__main__':
    for t in(1,2,3,4):
        for z in itertools.combinations_with_replacement([None,'w0','w1'],t-1):
            X,Y,Phi,tr=rule(t,z); v=fastcheck(X,Y,Phi,t,tr); print('t',t,'z attached',z,'|X|',len(X),'|Y|',len(Y),'gain',len(Y)-len(X),'violation:',v,flush=True); need(v is None and len(Y)-len(X)=={1:4,2:8,3:12,4:18}[t],'rule')
