"""Checks the data used in Theorem 4: sizes, triangle-freeness, independence numbers and number of graphs of the small catalogues, the host graph, and
the SHA-256 and number of lines of the large one, which is not distributed here (run_all.sh downloads it).
Completeness of the lists is taken from their authors; it is not checked here.   usage: python3 catalogue.py [path of r38_27.g6.gz]"""
import gzip, hashlib, os, sys
from rules_core import alpha, need, triangle_free
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
def read(f):
    for l in (gzip.open if f.endswith('.gz') else open)(os.path.join(D,f),'rt'):
        l=l.strip(); n=ord(l[0])-63; b=[(ord(c)-63)>>(5-i)&1 for c in l[1:] for i in range(6)]; a=[0]*n; k=0
        for j in range(1,n):
            for i in range(j):
                if b[k]: a[i]|=1<<j; a[j]|=1<<i
                k+=1
        yield a
for f,n,al,num in (('r34_8.g6',8,3,3),('r35_12.g6',12,4,12),('r36_17.g6',17,5,7),('r37_22.g6',22,6,191),('r36_16.g6.gz',16,5,2576)):
    G=list(read(f)); need(len(G)==num and all(len(a)==n and triangle_free(a) and alpha(a,(1<<n)-1)<=al for a in G),f)
    print(f,num,'graphs on',n,'vertices, triangle-free, alpha <=',al)
a=list(read('r34_8.g6'))[1]; need(alpha(a,255)==3,'host'); print('host: second graph of r34_8.g6, alpha = 3, edges',sum(bin(x).count('1') for x in a)//2)
if len(sys.argv)>1:
    h=hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest(); need(h=='9a2e9723342872c95327c5bc194f5d22764b87f079047bcffcba359abf5cc7b5','SHA-256 of r38_27.g6.gz')
    m=sum(1 for _ in gzip.open(sys.argv[1])); need(m==477142,'number of graphs in r38_27.g6.gz'); print('r38_27.g6.gz',m,'graphs, SHA-256 as recorded')
