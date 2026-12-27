# Written by a separate referee agent (another instance of Claude, not the author of code/); it shares no code with code/.
# Changed afterwards by the author of code/ only in this: this header, and the function need used instead of assert (one assert, n < 63 in the graph6 reader, was removed).
# referee's own library, written from the text of PROOF.md only
import itertools, sys
def need(ok,what):
    if not ok: sys.exit('CHECK FAILED: '+str(what))
def adj_from_edges(n,edges):
    a=[0]*n
    for u,v in edges: a[u]|=1<<v; a[v]|=1<<u
    return a
def bits(m):
    while m:
        b=m&-m; yield b.bit_length()-1; m^=b
def trianglefree(a):
    return all(not(a[u]&a[v]) for u in range(len(a)) for v in bits(a[u]) if v>u)
def indsets(a,mask=None):
    n=len(a); mask=(1<<n)-1 if mask is None else mask
    out=[]
    def rec(cur,cand):
        out.append(cur)
        while cand:
            b=cand&-cand; v=b.bit_length()-1; cand^=b
            rec(cur|b,cand&~a[v])
    rec(0,mask); return out
def alpha(a,mask=None):
    n=len(a); mask=(1<<n)-1 if mask is None else mask
    def f(m):
        if not m: return 0
        b=m&-m; v=b.bit_length()-1
        if not a[v]&m: return 1+f(m^b)
        return max(f(m^b),1+f(m&~a[v]&~b))
    return f(mask)
def g6(s):
    s=s.strip(); d=[ord(c)-63 for c in s]; n=d[0]
    bs=[(x>>(5-i))&1 for x in d[1:] for i in range(6)]; a=[0]*n; k=0
    for j in range(1,n):
        for i in range(j):
            if bs[k]: a[i]|=1<<j; a[j]|=1<<i
            k+=1
    return a
def check_rule(X,Y,Phi,t,traces):
    """T1,T2,A over all families, plus Y triangle-free; from the definition"""
    if not trianglefree(Y): return 'triangle'
    for S in traces:
        for y in bits(Phi[S]):
            if Y[y]&Phi[S]: return 'T1'
    for S in traces:
        for T in traces:
            if not S&T and Phi[S]&Phi[T]: return 'T2'
    fx=(1<<len(X))-1; fy=(1<<len(Y))-1
    for r in range(1<<len(traces)):
        us=up=0
        for i,S in enumerate(traces):
            if r>>i&1: us|=S; up|=Phi[S]
        if alpha(Y,fy&~up)>alpha(X,fx&~us)+t: return 'A'
    return None
