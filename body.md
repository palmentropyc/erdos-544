**Statement.** Problem 544 asks whether R(3,k+1) − R(3,k) → ∞ (and whether it is o(k)). This partial result limits a method. **No new lower bound for R(3,k) or for its differences is proved here**, and the problem stays open.

A *replacement rule with step t* is (X, Y, Φ): in a triangle-free graph G with an induced copy of X, delete X, add Y, and join each outside vertex with neighbourhood S in X to Φ(S) ⊆ V(Y). It is *valid* if for every such G the new graph is triangle-free and its independence number is at most α(G) + t. Its gain is |Y| − |X|. A valid rule of gain g gives R(3,k+t) ≥ R(3,k) + g whenever a critical graph contains X.

**Known.** The fixed-t bounds R(3,k+t) − R(3,k) ≥ g_t that we know come from replacement rules. Some are valid in every host; others (the corona, one case of Yang's construction, Beltran's X₂) need restrictions on how outside vertices meet the pattern. We limit only the first kind. Best values we know for t = 1,…,6: 4 (1337isnot1337; Yang, doi:10.5281/zenodo.25314089), 8 (Yang; Martini, 6kuwwg), 13 (Txena, gzhkvd), 18 (Yang), 24 (Beltran, ggk4sq), 30 (Martini). For general t: R(3,t+1) + t (Yang), after R(3,t+1) + t − 1 (Xu–Xie–Radziszowski, DS1.18 §2.3(h)).

Earlier limits: gain ≤ 3 with one interface (this site's report); gain ≤ 3 and ≤ 8 for t = 1, 2 and *additive* rules, Φ(S) = ∪ A_x (Martini; the gain-4 rule is not additive); bounds from applying a rule to one small host (Martini, Txena, Beltran); for the pattern K₂ and t = 1, gain ≤ 4 (Wijaya, doi:10.5281/zenodo.25559396). Beltran left open whether X₁ (a 4-cycle with a pendant vertex) has rules with (t, gain) = (2,9), (3,14), (4,19), which would have improved three bounds.

**Result.**

1. For every t and patterns of any size, the largest gain u(t) satisfies R(3,t+1) + t ≤ u(t) ≤ R(3,4t+1) + R(3,t+1) − 2, so u(t) = Θ(t²/log t). The upper bound is new; the lower bound is Yang's construction read as a rule. So no single application of such rules with a fixed step proves that the differences tend to infinity, even if the pattern changes with k.
2. u(1) = 4, and the only rule of gain 4 is, up to vertices that are not changed, the known replacement of a 4-cycle by the Wagner graph. So no single application of such a rule proves R(3,k+1) − R(3,k) ≥ 5 for any k.
3. For X₁ the largest gains with t = 2, 3, 4 are 8, 13, 18: (2,9), (3,14), (4,19) are impossible. The rules that attain them come from Txena's certificates. Applying a rule to the Wagner graph already gives ≤ 9, 14, 19; new is that equality fails.

**Method.** Validity in all hosts forces: Y is triangle-free; Φ(S) is independent; Φ(S), Φ(S') are disjoint if S, S' are; and α(Y − ∪Φ(F)) ≤ α(X − ∪F) + t for every family F of traces. Call y ∈ Φ({x}) a copy of x. If L ⊆ Y is independent, then |L| ≤ t + (number of x such that Φ(S) ∩ L ≠ ∅ for every trace S containing x).

For 1, a copy y of x is *good* if y ∈ Φ({x,z}) for all z not adjacent to x; otherwise it has a witness z. In an independent set of bad copies with distinct labels, the graph "label – witness" is 3-colourable, and a colour class captures nothing, so the set has at most 3t elements. Hence bad and unlabelled vertices together have independence number ≤ 4t: at most R(3,4t+1) − 1 of them. Replacing x by (good copies of x) − 1 twins gives a triangle-free graph with independence number ≤ t, which bounds the surplus of good copies by R(3,t+1) − 1.

For 2, a rule can be restricted to part of X, so gain ≥ 4 leads to 12 configurations with |Y| ≤ 8, of which only the 4-cycle is possible; 7 + 84 patterns with one or two more vertices show that nothing else changes.

For 3, a rule applied to a graph on 8 vertices with α = 3 would give a triangle-free graph on 17, 22 or 27 vertices with α ≤ 5, 6, 7. We went through the complete catalogues (7, 191 and 477,142 graphs) and all embeddings.

**How to check.** `PROOF.md` has the proofs; item 1 needs no computer. `run_all.sh` repeats the computations. Item 2: DRAT proofs for the 12 configurations (11 refuted), and a separate search without SAT for everything. Item 3: two separately written programs with equal counts (16, 688, 1,371,152 candidates, all refuted). Controls: known rules are accepted, damaged ones rejected.

**What is not ours.** The rules, Beltran's Lemma 1, Yang's construction, the catalogues (B. McKay's page; 27 vertices: Brinkmann and Goedgebeur), the values of R(3,k) (DS1.18).

**Status.** Item 1 is proved by hand, item 2 by hand plus a finite check done twice, item 3 by computation: it relies on the completeness of the catalogues and on the CaDiCaL library, without stored proofs. u(2) is not determined (8 ≤ u(2) ≤ 40). Proof, code and text were written by Claude Opus 5.6 in Claude Code at the request of Daniel Seijo, and checked by a separate instance of Claude; no human mathematician has checked them.
