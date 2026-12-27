# How much can a universal replacement rule gain? Limits for a method on Erdős Problem 544

## 1. Problem and result in brief

Problem 544 (Erdős, Sós) asks whether R(3,k+1) − R(3,k) → ∞, and whether it is o(k). **This note proves no new lower bound for R(3,k) or for its
differences, and does not answer the problem.** It is about the limits of a method.

The bounds R(3,k+t) − R(3,k) ≥ g_t with fixed t that we know (section 2) come from *replacement rules*: an induced copy of a small pattern X in a
critical graph is replaced by a larger graph Y. Some of these rules are valid in every host graph (*universal* rules); others need restrictions on how outside
vertices meet the pattern. Our theorems limit only the first kind.

* **Theorem 1** (by hand). For each t the largest gain u(t) of a replacement rule raising α by at most t satisfies
  R(3,t+1) + t ≤ u(t) ≤ R(3,4t+1) + R(3,t+1) − 2, so u(t) = Θ(t²/log t), for patterns of any size. The upper bound is ours; the lower bound is a
  construction of Yang, read as a rule.
* **Theorem 2** (by hand plus a small finite check). u(1) = 4, and the only rule that gains 4 is, up to vertices that are
  not changed, the known replacement of a 4-cycle by the Wagner graph. So no single application of a rule valid in every host can prove
  R(3,k+1) − R(3,k) ≥ 5 for any k, even if the pattern is chosen depending on k.
* **Theorem 4** (by computation). For the pattern X₁ (a 4-cycle with a pendant vertex) the largest gains with t = 2, 3, 4 are 8, 13, 18. In particular there
  is no rule with (t, gain) = (2,9), (3,14) or (4,19), three cases left open in Beltran's submission.

Proposition 3 (section 6) restates a known construction, to show that a hypothesis of Theorem 1 cannot be weakened.

## 2. What was known (sources opened)

**Bounds.** The best values we know for t = 1,…,6 are 4, 8, 13, 18, 24, 30, for all k ≥ 4.

* General t. R(3,k+t) − R(3,k) ≥ R(3,t+1) + t − 1 for k ≥ t+1: Xu, Xie and Radziszowski, as quoted in Radziszowski, *Small Ramsey Numbers*, DS1.18 (24 April 2026),
  §2.3(h), and in Gyárfás, Sebő and Trotignon, arXiv:1108.3444, Proposition 3.17(5), who tabulate it up to t = 14 (we did not open the original paper). One more, R(3,t+1) + t for k ≥ max(4, t+1):
  Z. Yang, doi:10.5281/zenodo.25314089 (v1.1, 17 Dec 2026). This is 4, 8, 12, 18, 23, 29, 35 for t = 1,…,7.
* t = 1, bound 4: 1337isnot1337, `solved-conjectures`, `results/erdos-544-ramsey-gaps/PROOF.md`, and Yang. t = 2, bound 8: Yang for k ≥ 4; Martini (submission 6kuwwg, `rolottr/erdos-544-ramsey-p4-gadgets`)
  also for k = 3. t = 3, bound 13: Txena (submission gzhkvd, `iamtxena/erdos-544-partial`). t = 4, bound 18: Yang for k ≥ 5, and exact values for k = 4, as Txena remarks. t = 5, bound 24: Beltran (submission ggk4sq).
  t = 6, bound 30: Martini; also Txena.
* Rules that need restrictions: the corona construction (1337isnot1337, Open Math Agents; section 6), Yang's construction when his vertices w₀, w₁ are not adjacent, and Beltran's rule for the pattern X₂ (K_{2,3} with twins).
  Beltran's Lemma 1 is the general form of replacement used here. His section 7 says that rules for X₁ with t = 2, 3, 4 and gains 9, 14, 19 would give those bounds for all k ≥ 4, that he did not
  find them, and that his search inside one 35-vertex graph did not finish.

**Earlier limits.**

* The working report on the problem page (erdosproblemaday.com/report/544, §3): with one interface (one set of new vertices attached to the outside) the gain is at most 3.
* Martini's Theorem 1: *additive* gadgets, where a vertex with trace S is joined to the union of fixed sets A_x, x ∈ S, gain at most 3 for t = 1 and at most 8 for t = 2, for any pattern. The gain-4 rule is not additive, so that
  bound does not cover it. Step (iii) of our Theorem 1 extends his "irreducible case".
* Applying a rule to one small host bounds its gain by a Ramsey number. Martini does this with C₅ for the path P₄ (gain ≤ R(3,t+3) − 6). Txena notes that his lemma for the 4-cycle gains at most R(3,t+3) − 5. Beltran applies X₁ to the Wagner
  graph for t = 5 (gain ≤ 27). For X₁ and t = 2, 3, 4 the same step gives gain ≤ 9, 14, 19; what Theorem 4 adds is that equality is impossible.
* R. M. Wijaya, doi:10.5281/zenodo.25559396 (23 Dec 2026): ceilings for rules that replace one marked clique, or a bounded number of cliques, in two-colourings without large cliques. For s = 3 his Theorem 1.2 covers the pattern K₂ with t = 1
  (at most 6 new vertices, gain ≤ 4). Arbitrary patterns and t > 1 are not covered.

**Data.** R(3,k) = 3, 6, 9, 14, 18, 23, 28, 36 for k = 2,…,9, and R(3,k) = Θ(k²/log k): DS1.18. Catalogues of triangle-free graphs with given α: B. McKay's page users.cecs.anu.edu.au/~bdm/data/ramsey.html; the complete list with 27 vertices and
α ≤ 7 (477,142 graphs) was determined by G. Brinkmann and J. Goedgebeur in 2012, as that page states.

## 3. Definitions

Graphs are finite. Let X be a graph. A *trace* is a non-empty independent set of X; a *pair-trace* is a trace of size 1 or 2.
A host is a triangle-free graph G containing X as an induced subgraph. An outside vertex z ∈ G − X has trace S_z = N(z) ∩ X, which
is empty or a trace.

A *replacement rule with step t* is a triple (X, Y, Φ), Φ assigning a set Φ(S) ⊆ V(Y) to each trace. Applied to G it gives H: delete X, add
Y, join each outside z to Φ(S_z) (to nothing if S_z = ∅). The rule is *valid* if for **every** host G the graph H is
triangle-free and α(H) ≤ α(G) + t. Its *gain* is |Y| − |X|.

A *pair-rule* is the same with Φ defined on pair-traces only, and validity required only for hosts in which all outside vertices have
at most two neighbours in X. A valid rule restricts to a valid pair-rule with the same gain, so upper bounds for pair-rules
are stronger. Let u(t) be the largest gain of a valid pair-rule and u*(t) ≤ u(t) that of a valid rule. The empty pattern is allowed.

**Lemma 0.** If (X,Y,Φ) is a valid pair-rule then Y is triangle-free and, for all pair-traces S, S' and every family F of pair-traces,

* (T1) Φ(S) is independent in Y;
* (T2) if S ∩ S' = ∅ then Φ(S) ∩ Φ(S') = ∅;
* (A) α(Y − ∪_{S∈F} Φ(S)) ≤ α(X − ∪_{S∈F} S) + t.

*Proof.* The host X gives H = Y. For (T1) use X plus one vertex z with trace S: an edge inside Φ(S) would form a triangle with z.
For (T2) use X plus two adjacent vertices with traces S and S'; this is triangle-free because S ∩ S' = ∅, and a common element of
Φ(S), Φ(S') would form a triangle with them. For (A) let M = |X| and add to X, for each S ∈ F, M pairwise non-adjacent vertices of trace S,
with no edges between outside vertices. An independent set that misses one of the |F| groups has at most M(|F|−1) + |X| = M|F|
vertices, and one that meets all groups has at most M|F| + α(X − ∪F); so α(G) = M|F| + α(X − ∪F). All outside
vertices with a maximum independent set of Y − ∪Φ(F) are independent in H. ∎

(For rules defined on all traces, the same conditions for all traces, together with "Y is triangle-free", are also sufficient: that is Beltran's Lemma 1. The condition on Y is needed:
Y = X plus a disjoint complete graph, with Φ(S) = S, satisfies (T1), (T2) and (A) for every t ≥ 1.)

**Labels.** Let y ∈ Y. By (T2), y ∈ Φ({x}) for at most one x ∈ X; call it the *label* of y and call y a *copy* of x. If y has label x and
y ∈ Φ(S), then x ∈ S, by (T2). Let V₀ be the set of unlabelled vertices and n_x the number of copies of x, so that

  gain = |V₀| + Σ_x (n_x − 1).  (1)

**Capture.** An independent L ⊆ Y *captures* x if every pair-trace S ∋ x has Φ(S) ∩ L ≠ ∅. With S = {x}: then L contains a copy of x.
Apply (A) to F = {S : Φ(S) ∩ L = ∅}. Then L ⊆ Y − ∪Φ(F), and X − ∪F is the set cap(L) of captured vertices. Hence

  |L| ≤ t + α(X[cap(L)]) ≤ t + |cap(L)|, and every vertex of cap(L) is the label of some vertex of L.  (2)

## 4. Theorem 1

**Theorem 1.** For every t ≥ 1, R(3,t+1) + t ≤ u*(t) ≤ u(t) ≤ R(3,4t+1) + R(3,t+1) − 2.

*Proof of the lower bound.* The construction and the argument are Yang's (his section 3, when w₀ and w₁ are adjacent). He applies it to extremal graphs; we check that it is a rule valid in every host, for all t.

*The graph K.* Among the triangle-free graphs on R(3,t+1) − 1 vertices with α ≤ t let K have the fewest edges. It has more than t vertices, so it has an edge u₀u₁. By minimality K − u₀u₁ has an
independent set of t+1 vertices, which must contain u₀ and u₁; its other vertices y₁,…,y_{t−1} are independent in K and not adjacent to u₀, u₁. Let K' be K with each of u₀, u₁, y₁,…,y_{t−1} replaced by two
non-adjacent copies: p_i, q_i for u_i, and r_j, s_j for y_j.

*The rule.* X is the 4-cycle x₀x₁w₁w₀ with t−1 isolated vertices z₁,…,z_{t−1}. Let G be a host. Put X_i = N(x_i) − {x_{1−i}} and D_i = N(w_i) − (N(x₀) ∪ N(x₁)). H consists of G (nothing is deleted), K', and these edges between them:
p_i to X_i; q_i to {x_i} ∪ D_i; r_j to N(z_j); s_j to z_j. Whether an outside vertex lies in X_i, D_i or N(z_j) depends only on its trace, so this is a rule with V(Y) = X ∪ V(K') and Φ(S) = S together with those p_i, q_i, r_j that are
joined to a vertex of trace S. Its gain is |K'| = R(3,t+1) − 1 + 2 + (t−1) = R(3,t+1) + t.

*H is triangle-free.* The neighbourhood in G of each vertex of K' is independent: X_i and N(z_j) lie in neighbourhoods, and D_i ⊆ N(w_i) contains no neighbour of x_i. So no triangle has exactly one vertex in K'. Let B_i = X_i ∪ {x_i} ∪ D_i. Then
B₀ ∩ B₁ = ∅: X₀ ∩ X₁ = ∅ because x₀x₁ is an edge, D₀ ∩ D₁ = ∅ because w₀w₁ is an edge, D_i contains no neighbour of x₀ or x₁, x_i ∉ X_{1−i} by the definition of X_{1−i}, and x_i ∉ D_{1−i} because x_i is a neighbour of x_{1−i}. The only adjacent vertices of K' that both have neighbours in G are copies of u₀ and of
u₁, with neighbours in B₀ and B₁; so no triangle has exactly two vertices in K'. A triangle in K' would give one in K.

*α(H) ≤ α(G) + t.* Let I be independent in H, T = I ∩ V(G), P the set of vertices of K with a copy in I, J the set of j with r_j, s_j ∈ I, and δ the number of i with p_i, q_i ∈ I. P is independent in K, so |P| ≤ t, and δ ≤ 1. We have |I| = |T| + |P| + |J| + δ. The set
U = T ∪ {z_j : j ∈ J} is independent in G and has |T| + |J| elements, because T contains neither z_j nor a neighbour of z_j for j ∈ J. If δ = 0 we are done. If p_i, q_i ∈ I, then T ∩ B_i = ∅, and also U ∩ B_i = ∅, since no z_j lies in B_i. It is enough to find an independent set of G with |U| + 1 elements.
If x_{1−i} ∉ U, then U contains no neighbour of x_i, and U ∪ {x_i} is independent. If x_{1−i} ∈ U, take U ∪ {w_i}: w_i ∈ X_i is not in U; a neighbour of w_i in U would not be in D_i, so it would be a neighbour of x₀ or x₁; it is not a neighbour of x_i (x_i w_i is an edge and G has no triangle), and not of x_{1−i},
which is in U. ∎

(`independent/yang.py`, a program of the referee, also checks this rule by computer for t ≤ 4, also with the z_j attached to w₀ or w₁.)

*Proof of the upper bound.* Take a valid pair-rule. Call a copy y of x *good* if y ∈ Φ({x,z}) for every z ≠ x not adjacent to x, and otherwise *bad*;
for a bad y fix w(y) = z ≠ x, not adjacent to x, with y ∉ Φ({x,z}). Let B be the set of bad copies.

*(i) If I ⊆ B is independent with distinct labels, then |I| ≤ 3t.* Let Λ be the set of labels and y_x ∈ I the copy of x ∈ Λ.
On Λ draw an edge from x to w(y_x) whenever w(y_x) ∈ Λ. Every subset of k vertices spans at most k edges, so every
subgraph has a vertex of degree at most 2 and the graph is 3-colourable. Let E ⊆ Λ be a colour class with |E| ≥ |Λ|/3 and
L = {y_x : x ∈ E}. Suppose L captures c. Then c ∈ E. Put S = {c, w(y_c)}, a pair-trace. Some y ∈ L lies in Φ(S), and
its label lies in S and in E. Since w(y_c) ∉ E, the label is c and y = y_c; but y_c ∉ Φ(S). So L captures nothing, and (2) gives |E| ≤ t.

*(ii) α(Y[V₀ ∪ B]) ≤ 4t.* Let J ⊆ V₀ ∪ B be independent. The labels occurring in J are at most 3t by (i) (choose one copy for each), and
captured vertices are among them, so |J| ≤ t + 3t by (2). As Y is triangle-free, |V₀ ∪ B| ≤ R(3,4t+1) − 1.

*(iii) Good copies.* Let c_x be the number of good copies of x and A = {x : c_x ≥ 2}. Let A' ⊆ A be independent in X. The good copies of
the labels in A' form an independent set L: two copies of x lie in Φ({x}), copies of x ≠ z both lie in Φ({x,z}), and these
sets are independent by (T1). By (2), Σ_{x∈A'} c_x ≤ t + |A'|, that is Σ_{x∈A'} (c_x − 1) ≤ t. Replace in X[A] each x by c_x − 1
independent twins: the result is triangle-free with independence number at most t. (X is triangle-free because it lies in a host.)
So Σ_{x∈A} (c_x − 1) ≤ R(3,t+1) − 1.

By (1), the gain is at most |V₀| + |B| + Σ_{x∈A} (c_x − 1) ≤ (R(3,4t+1) − 1) + (R(3,t+1) − 1). ∎

**Consequences.** (a) Since R(3,k) = Θ(k²/log k), u(t) and u*(t) are Θ(t²/log t): for large t, no rule valid in every host beats the trivial one (adding
a disjoint critical graph, gain R(3,t+1) − 1) by more than a constant factor. (b) For fixed t the gain is bounded, whatever the pattern, also if the
pattern changes with k. So single applications of such rules with a fixed step cannot show that R(3,k+t) − R(3,k) → ∞. (c) For small t: u(1) ≤ 15 and
8 ≤ u(2) ≤ 40.

## 5. The exact value for t = 1

**Theorem 2.** u(1) = u*(1) = 4. If a valid pair-rule with t = 1 has gain 4, then V₀ = ∅, four vertices of X forming an induced
4-cycle D have two copies each, and every other vertex of X has exactly one copy. Restricted to D the rule is unique up to
isomorphism, and the copies of the vertices of D induce the Wagner graph. Outside D nothing changes: if x* denotes the copy of x ∉ D and Φ_D the restriction of Φ to D (with Φ_D(∅) = ∅), then
Φ(S) = Φ_D(S ∩ D) ∪ {x* : x ∈ S − D} for every trace S on which Φ is defined; x* and z* are adjacent exactly if x and z are; and x* is adjacent to exactly the vertices Φ_D(N(x) ∩ D) among the copies of D. The same holds for valid rules defined on all traces.

Two rules for the same pattern are *isomorphic* if an automorphism of X and an isomorphism of the graphs Y carry one Φ into the other.

**Restriction Lemma.** Let Y be triangle-free and let (X,Y,Φ) satisfy (T1), (T2), (A), for pair-traces or for all traces. Let D ⊆ X, and let W ⊆ Y contain only vertices that are unlabelled or have a label in D.
Then (X[D], Y[W], S ↦ Φ(S) ∩ W for S ⊆ D) satisfies them with the same t.
*Proof.* Triangle-freeness, (T1) and (T2) are inherited. (A) is equivalent to: α(X[cap(L)]) ≥ |L| − t for every independent L (one direction is (2); for the
other, given F, take L maximum independent in Y − ∪Φ(F) and note cap(L) ⊆ X − ∪F). For L ⊆ W, cap(L) in the old rule consists of labels of
L, so it lies in D, and it is still captured in the new rule, which has fewer traces. ∎

*Proof of Theorem 2.* All copies of x form an independent set that can capture only x, so n_x ≤ t + 1 = 2; and α(Y[V₀]) ≤ 1, so |V₀| ≤ 2. Let
D = {x : n_x = 2}. By (1), gain ≤ |V₀| + |D|. Suppose |V₀| + |D| ≥ 4. For any D' ⊆ D and V' ⊆ V₀ with |D'| + |V'| = 4, restriction gives a rule in
which every pattern vertex has two copies, there are |V'| ≤ 2 unlabelled vertices, and the pattern X[D'] is a triangle-free graph on 4 − |V'|
vertices. There are 2 + 3 + 7 = 12 such configurations up to isomorphism.

**Finite check.** Of the 12 configurations only one is possible: X[D'] = C₄, V' = ∅; and it has one solution up to isomorphism.

If V₀ ≠ ∅ we could choose V' ≠ ∅, which is excluded; so V₀ = ∅. If |D| ≥ 5, five vertices of D would span a graph with e edges all of whose five
4-subsets induce C₄; counting edges, 3e = 20, impossible. So |D| = 4, D induces C₄, and gain ≤ 4 with equality only if n_x = 1 for all x ∉ D.
The gain-4 rule for C₄ is valid by Beltran's Lemma 1: C₄ has only six traces, all of them pair-traces. This gives u(1) = u*(1) = 4 and the statements about D.

*Outside D.* Let the gain be 4. The statements about adjacency and about pair-traces S involve, besides D, at most two further vertices. By the Restriction Lemma it is enough to know them for patterns made of D and one or two further vertices, where the vertices of D have
two copies, the others one, and V₀ = ∅. There are 7 and 84 such patterns with labelled vertices.

**Second finite check.** Each of them has exactly 64 labelled solutions. The rule for D alone has 64 labelled solutions, and each of these extends to the pattern by leaving the other vertices as they are, which gives a solution. So there are no others, and the statements hold. For one further
vertex the same count, 64, holds when Φ is defined on all traces.

Now let Φ be defined on all traces and let S be any trace. By (T2) and V₀ = ∅, Φ(S) contains only copies of vertices of S; so if S ⊆ D there is nothing more to prove. Let x ∈ S − D and T = S ∩ (D ∪ {x}). Restrict the rule to D ∪ {x} and then replace the value at T by the set of all copies of vertices of D ∪ {x} in Φ(S).
The conditions still hold: (T1) is clear; for (T2), a trace T' ⊆ D ∪ {x} disjoint from T is disjoint from S; for (A), in the form α(X[cap(L)]) ≥ |L| − t used in the Restriction Lemma, every vertex captured by L in the old rule is still captured, because Φ(S) meets L if S contains a captured vertex. If T = {x} and
x* ∉ Φ(S), then in the new rule x* is unlabelled while the vertices of D have two copies; this is excluded by the finite check. In every other case the labels are unchanged, and the case of one further vertex shows that the new value at T is Φ_D(S ∩ D) ∪ {x*}. As x ∈ S − D was arbitrary,
the formula for Φ(S) follows (its part in the copies of D is empty if S ∩ D = ∅). ∎

Both finite checks were done with and without a SAT solver. First check: `step1_sat.py` writes a CNF per configuration; CaDiCaL refutes 11 of them and drat-trim accepts the proofs (22 files: each of the 11 with traces of size up to 2 and up to 4)
(`certificates/`). `step1_backtrack.py` is a plain exhaustive search without a SAT solver or symmetry reduction (about 17,000 nodes): 0 solutions in
the same 11 cases and 64 labelled solutions for C₄, all isomorphic (`step1_classes.py`). Second check: `step1_extend.py` is the same kind of search (for two further vertices, one pattern from each of the 17 classes
under symmetry), and `independent/unique6.py`, written by a separate referee agent, enumerates all solutions of all patterns with another SAT solver and compares each one with the trivial extension. The referee also repeated the first check (`independent/conf.py`). `rules.py` checks the rule from the definitions, applies it to 399 random
hosts, and rejects the 14 rules obtained by deleting one attachment, the 12 obtained by deleting one edge, and one with an attachment added.

## 6. Pair-traces are needed (known construction, restated)

This is the corona construction of 1337isnot1337 and Open Math Agents (`lefttosolve2/open-math-agents`, `proofs/Erdos544.erdos_544.parts.i.R2.H2.lean`, a Lean proof for r independent vertices with gain r + 2, slightly more than what we state). Only the reading as a statement about traces is added here.

**Proposition 3.** For every m ≥ 1 there are X (the star with centre v and leaves u_1,…,u_m), Y and Φ defined on singletons, with |Y| − |X| = m + 1, such
that for every host in which outside vertices have at most one neighbour in X the replacement gives a triangle-free H with α(H) ≤ α(G) + 1.

*Proof.* Y has vertices u_i, u'_i, x, y and edges u_i u'_j (i ≠ j), xy, x u_i, y u'_i. Φ({u_i}) = {u_i, u'_i}, Φ({v}) = {x}. Y is triangle-free, and the sets Φ
are independent and disjoint. Now L captures exactly the labels it contains (x has label v, y has none). The independent sets of Y are, with J a set
of indices: {u_i : i ∈ J}; {u'_i : i ∈ J}; {u_i, u'_i}; {x} ∪ {u'_i : i ∈ J}; {y} ∪ {u_i : i ∈ J}. In each case the labels contain
an independent set of X of size at least |L| − 1, which is (A) for singletons; the sufficiency proof of Lemma 1 of Beltran applies
word for word. ∎

In a host this requires that no outside vertex sees two of the chosen vertices, so it is not a rule valid in every host; by Theorem 2 it could not be one for m ≥ 3.

## 7. The pattern X₁

**Theorem 4.** Let X₁ be a 4-cycle a,c,b,d with one more vertex e adjacent to a. For t = 2, 3, 4 there is no triple (X₁, Y, Φ) with Y triangle-free, Φ defined on all 11 traces, (T1), (T2), (A)
and |Y| − 5 ≥ 9, 14, 19 respectively. Hence the largest gain of a valid rule for X₁ is 8, 13, 18 for t = 2, 3, 4, and the same is true for the 4-cycle.

*Proof (computation).* Deleting a vertex of Y keeps all the conditions, so it is enough to exclude gain exactly 9, 14, 19.
Let G₀ be the second graph in McKay's list of the three triangle-free graphs on 8 vertices with α = 3; it contains an induced X₁. A rule
with gain g applied to G₀ gives a triangle-free H on 8 + g vertices with α(H) ≤ 3 + t. For the three cases H is in the complete catalogue of such graphs with 17 vertices
and α ≤ 5 (7 graphs), 22 and α ≤ 6 (191 graphs), 27 and α ≤ 7 (477,142 graphs). H contains G₀ − X₁ (three vertices), Y is the rest, and the three
vertices determine Φ on their traces. For every H and every embedding of G₀ − X₁ the existence of the other values of Φ is a finite satisfiability problem.
All were refuted: 16, 688 and 1,371,152 embeddings survive the conditions on the three known traces, and none extends.

Rules of gain 8, 13, 18 for the 4-cycle are contained in Txena's certificates (his Lemma 1). Leaving e as it is turns them into rules for X₁, and in the same way every rule for the 4-cycle gives one for X₁, so the upper bounds hold for the 4-cycle too. `c4_rules.py` writes the
rules down and checks them on all families of traces; `independent/c4gain.py` is the referee's check. (For the 4-cycle and t = 3, 4 the bounds 13 and 18 also follow by the same argument as Txena's remark, R(3,t+3) − 5, which is stated for their own lemma.) ∎

Two programs written separately (`x1_a.cpp`, `x1_b.cpp`, different encodings and different code for every step) give the same counts. Both use the CaDiCaL library;
these refutations have no stored proofs. The referee repeated t = 2, 3 with separate code and another SAT solver, reran program A for t = 4, and tested 6,000 random graphs for t = 4 with the separate code (17,066 candidates, all refuted); the referee's programs for this are not included. For (2,9) and (3,14) program A was also run through the other two hosts on 8 vertices, with the same answer. Controls: both programs find
rules with (t, gain) = (1,4) and (2,8), where they exist.

So Beltran's argument cannot be improved to 9, 14, 19 with X₁. This says nothing about other patterns, or about rules used only in special hosts: with t = 2, 3, 4 he has
rules of gain 9, 14, 19 for a pattern whose outside vertices are allowed only four traces.

## 8. Status of each claim, and limits

* By hand: Lemma 0, Theorem 1, Restriction Lemma, Proposition 3, the reductions in Theorem 2.
* By computation: in Theorem 2, the 12 configurations (DRAT proofs and a search without SAT) and the 7 + 84 extensions (a search without SAT and a SAT enumeration without stored proofs); Theorem 4 (two programs, same SAT library, and the completeness of the catalogues).
* The theorems limit rules valid in **every** host, and attachments that depend only on the trace. They do not limit constructions that use properties of critical graphs (few 4-cycles, large
  degree, twins), and they give no upper bound for R(3,k+1) − R(3,k) and no new lower bound. Problem 544 remains open.
* The exact value of u(2) is open here. No rule of gain 9 with t = 2 was found, which is evidence only.

## 9. Reproduction

`sh run_all.sh` (its header lists the tools) repeats everything except the case t = 4 of Theorem 4 in about two minutes and exits with an error if any
check fails; for t = 4 it adds up the stored logs. `FULL=1 sh run_all.sh` also repeats t = 4: about one hour of CPU time for each program. The catalogue with 477,142 graphs is downloaded from McKay's page and compared with a recorded SHA-256.
