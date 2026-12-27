"""Small bit-mask graph helpers: vertex i has neighbour mask a[i]."""
import sys
from itertools import combinations
def need(ok,what):
    """all checks go through this function; they do not depend on assert, so they also work under python -O"""
    if not ok: sys.exit("CHECK FAILED: "+what)
def alpha(adj,mask):
    if not mask: return 0
    v=max((i for i in range(mask.bit_length()) if mask>>i&1),key=lambda i:bin(adj[i]&mask).count('1'))
    if not adj[v]&mask: return bin(mask).count('1')
    return max(alpha(adj,mask&~(1<<v)),1+alpha(adj,mask&~(1<<v)&~adj[v]))
def graph(n,E):
    a=[0]*n
    for i,j in E: a[i]|=1<<j; a[j]|=1<<i
    return a
def triangle_free(a): return not any(a[i]>>j&1 and a[i]&a[j] for i in range(len(a)) for j in range(i))
