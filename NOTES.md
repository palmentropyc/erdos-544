# Notes

## Searches for earlier work (27 December 2026)
Submissions on the problem page: 6kuwwg (Martini), gzhkvd (Txena), ggk4sq (Beltran), read with their repositories; the page was reloaded at the end, no new ones. Working report
on the site: its barrier (§3) is for one interface, gain ≤ 3; now cited in PROOF.md.

DataCite / OpenAlex queries and what they returned:
* "Erdős Problem 544", "Problem 544", `"544" AND (Erdős OR Erdos) AND Ramsey`: nothing about this problem.
* `"R(3,k+1)"`; `Ramsey AND "R(3,k+1)" AND "R(3,k)"`: explicit lower bounds for k ≥ 33 (Suresh Kannan), not related to rules.
* `Ramsey AND "R(3,k)" AND (gap OR gaps OR difference OR consecutive)`; "consecutive Ramsey numbers"; "differences of Ramsey numbers"; `Ramsey AND universal AND replacement`: Wijaya, 10.5281/zenodo.25559396,
  "Consecutive differences of Ramsey numbers: a square-root improvement and universal replacement ceilings". Closest record. Manuscript read (repository deetilya/ramsey-consecutive-differences).
  Its rules replace one marked clique (Theorem 1.2: at most 3r vertices) or a bounded number of cliques (Theorem 1.4) in colourings without red K_{r+1} and blue K_{q+1}. For s = 3 (r = 2) Theorem 1.2 is about triangle-free graphs:
  pattern K₂, t = 1, at most 6 new vertices, gain ≤ 4. No statement for other patterns in triangle-free graphs, for general t, or for the 4-cycle. Not the same result; cited.
* `titles.title:(Ramsey AND triangle AND (composition OR gap OR increment OR step))`, `Ramsey AND "Wagner graph"`: Yang 25311490 / 25314089 (the bound 4). Cited.
* `Ramsey AND triangle-free AND (replacement OR gadget OR barrier OR block)`, `triangle-free AND "independence number" AND (gadget OR substitution OR "local replacement")`, `Ramsey AND "4-cycle" AND "independence number" AND gain`,
  `Ramsey AND (ceiling OR barrier OR limitation) AND ("R(3,k)" OR "R(3,t)" OR "triangle-free")`, "local replacement" AND Ramsey, "replacement rule" AND graph AND Ramsey, "vertex replacement": nothing relevant. For the last four
  OpenAlex answered "too many requests"; only DataCite was searched.
* Authors: Yu (his collection 24762568 was searched for problem 544 and for R(3, : no hit), Schubr, Beltran, Martini: nothing relevant.
* 25393861 (Chrisbacher, two constructive increments) and 25467817 (Hamilton): abstracts read, other results.
* research.luminaryoddities.org, lists of graph theory, extremal and enumerative combinatorics: no Ramsey gap or replacement result.
* GitHub repositories: "erdos 544", "erdos-544", "consecutive ramsey numbers", "ramsey replacement gadget triangle-free": the two repositories above and an empty template (vibemathing).
* Final pass before finishing: four more DataCite queries in words (local replacement, consecutive differences, replace induced subgraph, barrier): nothing relevant; OpenAlex refused again
  (too many requests). Two web searches for the exact statements (limits of replacement rules, gain at most 4, Wagner graph and 4-cycle, barrier for problem 544): no such result.
* Zhu, Xu, Radziszowski, arXiv:1507.01133: constructions and conjectures, no limit theorem of this kind.
* Radziszowski, Small Ramsey Numbers, DS1.18.

## What was tried first and failed
* Better universal rules. X₁ with Y inside circulant graphs: gain 25 for t = 5, 31 for t = 6, 36 for t = 7: none. Other patterns for t = 2 and gain 9 (C₄, K_{2,3}, X₁): impossible by a SAT search with free Y (one program, no stored proof; not claimed in PROOF.md
  except X₁).
* The exact value of u(2). All configurations with gain up to 7 were classified (one program); of 14 random configurations of gain 9, 9 were refuted and 5 ran out of time (40 s). This is evidence for u(2) = 8, not a proof.
  Restricting to pair-traces does not make the search faster.

## Doubts
* The most delicate step of Theorem 1 is (i): the witness is chosen for the one copy in I, and the class E contains no witness of its own members. The inequalities of the proof were also evaluated on 675 explicit rules (674 of step 2, and Beltran's of step 5): none is violated.
* The constant in Theorem 1 is certainly not optimal (15 against the true value 4 for t = 1).
* Theorem 4 rests on McKay's lists being complete and on the SAT solver; only the counts were compared between the two programs.
* "The fixed-t bounds come from replacement rules" is what we saw in the sources listed, not a survey of everything.
* The second finite check of Theorem 2 with a SAT solver has no stored proofs; the search without SAT covers one pattern per symmetry class for two further vertices.

## Corrections after an internal referee report (27 December 2026; the referee is another instance of Claude)
* Theorem 4 was false as first written: "Y triangle-free" was missing (X₁ plus a disjoint complete graph satisfies the other conditions). Added there, in the remark after Lemma 0 and in the Restriction Lemma. The programs always had the condition.
* The account of known bounds was wrong: the bounds for general t of Xu–Xie–Radziszowski and Yang were missing, not all known bounds come from rules valid in every host, and 18 (t = 4) and 8 (t = 2) are Yang's. Corrected with the sources open.
* The lower bound in Theorem 1 was R(3,t+1) − 1; now R(3,t+1) + t, from Yang's construction. Proof written out for all t for the pattern "4-cycle and t − 1 isolated vertices"; computer check for t ≤ 4 by the referee.
* "Unique up to unchanged vertices" in Theorem 2 was stated but not proved. Argument by the referee, checked and written out; the finite part done by the referee with SAT and by us without.
* Proposition 3 is not listed as a result any more; it is the known corona construction.
* Theorem 4 now gives the exact maxima 8, 13, 18, using rules in Txena's certificates.
* The large catalogue is downloaded instead of included; no check depends on assert; the two proof files of the satisfiable configuration were deleted (they proved nothing).
* The referee searched again (DataCite, Crossref, Zenodo, GitHub, web; OpenAlex refused, arXiv API returned nothing) and found no earlier version of the upper bound of Theorem 1, of u(1) = 4 for arbitrary patterns, or of Theorem 4.
