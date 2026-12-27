# Written by a separate referee agent (another instance of Claude, not the author of code/); it shares no code with code/.
# Changed afterwards by the author of code/ only in this: this header, need instead of assert, the last line, and two helpers copied from another of the referee's files.
from conf import *
def traces_all(X): return [s for s in indsets(X) if s]
C4=[(0,2),(2,1),(1,3),(3,0)]
C=adj_from_edges(4,C4); TR=[0]+[s for s in indsets(C) if s]
tot=nontriv=0; res={}
def runq(X,which):
    n=len(X); tr=pairtr(X) if which=='pair' else traces_all(X)
    sols,lab=enum(X,[2]*4+[1]*(n-4),0,1,tr,limit=5000)
    ok=0
    for Y,Phi in sols:
        YD=255; PD={S:Phi[S]&YD for S in tr if S&~15==0}; good=True
        for S in tr:
            want=PD[S&15] if S&15 else 0
            for x in bits(S&~15): want|=1<<(4+x)
            good&=Phi[S]==want
        for x in range(4,n):
            want=PD[X[x]&15] if X[x]&15 else 0
            for z in bits(X[x]&~15): want|=1<<(4+z)
            good&=Y[4+x]==want
        ok+=good
    return len(sols),ok
for Se in TR:
    X=adj_from_edges(5,C4+[(4,v) for v in bits(Se)])
    for w in('pair','all'):
        r=runq(X,w); print('5 vertices',tuple(bits(Se)),w,r); need(r==(64,64),'one further vertex')
import collections; cnt=collections.Counter()
for Se in TR:
    for Sf in TR:
        for ef in(0,1):
            if ef and Se&Sf: continue
            X=adj_from_edges(6,C4+[(4,v) for v in bits(Se)]+[(5,v) for v in bits(Sf)]+([(4,5)] if ef else []))
            need(trianglefree(X),'pattern')
            for w in('pair','all'):
                s,ok=runq(X,w); cnt[(w,s,ok)]+=1
print('6 vertices: (kind, solutions, trivial extensions) -> number of patterns',dict(cnt))
need(dict(cnt)=={('pair',64,64):84,('all',64,64):84},'two further vertices')
