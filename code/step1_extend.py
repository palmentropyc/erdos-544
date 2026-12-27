"""Theorem 2, last part of the proof: rules of gain 4 (t = 1) on a pattern with one or two vertices besides the 4-cycle.  The four cycle vertices have
two copies, the others one, nothing is unlabelled.  Each of the 64 labelled solutions for the 4-cycle alone extends in the trivial way (the other
vertices stay as they are), so a count of exactly 64 means that there are only trivial extensions.  Same exhaustive search as step1_backtrack.py, no SAT
solver.  With two further vertices only one pattern of each class under the symmetries of the cycle and the exchange of the two vertices is searched;
independent/unique6.py goes through all 84.   usage: python3 step1_extend.py"""
import sys
from step1_backtrack import solve
C=[(0,1),(1,2),(2,3),(0,3)]; T=[(),(0,),(1,),(2,),(3,),(0,2),(1,3)]; bad=0
SYM=[lambda v,s=s,r=r:(s*v+r)%4 for s in (1,3) for r in range(4)]
if solve(4,C,[2]*4,0)[0]!=64: sys.exit('4-cycle: expected 64 solutions')
for alltr in (False,True):
    r=[solve(5,C+[(v,4) for v in S],[2]*4+[1],0,1,alltr)[:2] for S in T]; bad+=sum(c!=64 for c,_ in r)
    print('one more vertex,','all traces: ' if alltr else 'pair-traces:',len(r),'patterns, numbers of solutions',sorted({c for c,_ in r}),'nodes',sum(k for _,k in r),flush=True)
classes={}
for S in T:
    for R in T:
        for e in (0,1):
            if e and set(S)&set(R): continue
            key=min((tuple(sorted(map(f,A))),tuple(sorted(map(f,B))),e) for f in SYM for A,B in ((S,R),(R,S))); classes[key]=classes.get(key,0)+1
r=[solve(6,C+[(v,4) for v in S]+[(v,5) for v in R]+([(4,5)] if e else []),[2]*4+[1,1],0)[:2] for S,R,e in sorted(classes)]
bad+=sum(c!=64 for c,_ in r); print('two more vertices, pair-traces:',sum(classes.values()),'patterns in',len(classes),'classes, numbers of solutions',sorted({c for c,_ in r}),'nodes',sum(k for _,k in r))
c=solve(5,C,[2]*5,0)[0]; print('control, five vertices with two copies each (gain 5): solutions',c)
if bad or c or sum(classes.values())!=84: sys.exit('unexpected count')
