"""All gain-4 solutions for the 4-cycle (t = 1) are isomorphic, and Y is the Wagner graph.  Needs networkx."""
import networkx as nx, step1_backtrack as S
from rules_core import need
from networkx.algorithms.isomorphism import GraphMatcher, categorical_node_match
src=open(S.__file__).read(); mark="if first is None: first=(list(labs),list(A),list(F))"; need(src.count(mark)==1,"source mark")
ns={'__name__':'x','SOL':[]}; exec(src.replace(mark,"SOL.append((list(labs),list(A),list(F)))"),ns)
E=((0,1),(0,2),(1,3),(2,3)); count,_,_,pairs=ns['solve'](4,E,[2]*4,0); reps=[]
for labs,A,F in ns['SOL']:
    G=nx.Graph(); G.add_nodes_from([(('y',i),{'k':'y'}) for i in range(8)]+[(('x',i),{'k':'x'}) for i in range(4)]+[(('p',q),{'k':'p'}) for q in range(len(pairs))])
    G.add_edges_from([(('x',a),('x',b)) for a,b in E]+[(('p',q),('x',x)) for q,p in enumerate(pairs) for x in p])
    G.add_edges_from([(('y',i),('x',labs[i])) for i in range(8)]+[(('y',i),('y',j)) for i in range(8) for j in range(i) if A[i]>>j&1]+[(('y',i),('p',q)) for i in range(8) for q in range(len(pairs)) if F[i]>>q&1])
    if not any(GraphMatcher(R,G,node_match=categorical_node_match('k','')).is_isomorphic() for R in reps): reps.append(G)
    Y=nx.Graph([(i,j) for i in range(8) for j in range(i) if A[i]>>j&1]); need(nx.is_isomorphic(Y,nx.circulant_graph(8,[1,4])),'Wagner graph')
print('solutions',count,'isomorphism classes',len(reps),'; Y is the Wagner graph in all of them'); need((count,len(reps))==(64,1),'64 solutions in one class')
