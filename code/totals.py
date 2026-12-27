"""Adds up the logs of the t = 4 case: both programs must have covered all 477142 graphs, found no rule, and agree on the candidates."""
import glob, os, re, sys
L=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','logs'); tot={}
for p in 'AB':
    s=[0,0,0,0]
    for f in glob.glob(f'{L}/x1_t4_{p}_*.log'):
        m=re.search(r't=4 graphs (\d+) candidates (\d+) rules (\d+) refuted (\d+)',open(f).read())
        if not m: sys.exit('incomplete log '+os.path.basename(f))
        s=[a+int(b) for a,b in zip(s,m.groups())]
    print('t = 4, program',p,': graphs %d candidates %d rules %d refuted %d'%tuple(s)); tot[p]=s
ok=all(s[0]==477142 and s[2]==0 and s[1]==s[3]>0 for s in tot.values()) and tot['A']==tot['B']
sys.exit(0 if ok else 'totals do not match')
