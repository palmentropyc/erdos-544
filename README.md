# Erdős Problem 544: limits of universal replacement rules for R(3,k+t) − R(3,k)

This limits a method; it proves no new bound for R(3,k), and Problem 544 stays open. Known bounds R(3,k+t) − R(3,k) ≥ g_t with fixed t replace a small
pattern of a critical graph by a larger graph. Some of these rules work in every triangle-free graph, others need restrictions. We determine how much a rule of the first kind can gain:
Θ(t²/log t) in general, exactly 4 for t = 1, and exactly 8, 13, 18 for t = 2, 3, 4 with the pattern "4-cycle plus pendant vertex" (9, 14, 19 was a question left open in a previous submission).

* `PROOF.md`: statements, sources, proofs, what is computational, limits. `NOTES.md`: searches for earlier work, failed attempts, doubts.
* `run_all.sh`: reproduces the computations (tools in its header; about two minutes; the case t = 4 of Theorem 4 is taken from the stored logs unless `FULL=1`). The case t = 4 took about 2 hours of CPU time on the author's computer; on the computer of a reviewer (erdosproblemaday.com, 27 December 2026) one third of it did not finish in about 100 minutes of CPU time, so allow several times more. It can be split into independent parts: `build/x1_a data/r34_8.g6 1 4 build/r38_27.g6 I M` treats the graphs of part I (from 0 to M-1) of M parts, and `JOBS=M FULL=1` runs M parts at the same time.
* `code/`: `rules.py`, `c4_rules.py` (rules and controls), `step1_*.py` (Theorem 2), `x1_a.cpp`, `x1_b.cpp`, `catalogue.py`, `totals.py` (Theorem 4). `certificates/`: CNF files and DRAT proofs (the run writes them again and checks the new ones). `logs/`: our outputs.
* `independent/`: programs written by a separate referee agent, another instance of Claude; the header of each file says what was changed afterwards.

**Data.** `data/` holds five files from Brendan McKay's page of Ramsey graphs, users.cecs.anu.edu.au/~bdm/data/ramsey.html, unchanged: `r34_8.g6`, `r35_12.g6`, `r36_16.g6.gz`, `r36_17.g6`, `r37_22.g6`. B. McKay releases his
data files under CC BY 4.0 (creativecommons.org/licenses/by/4.0). The list of the 477,142 graphs with 27 vertices, `r38_27.g6.gz`, was determined by Gunnar Brinkmann and Jan Goedgebeur (2012); the page states no separate licence for it, so it is not
included: `run_all.sh` downloads it and checks its SHA-256. The certificates in `code/c4_rules.py` and `independent/c4gain.py` are Txena's (github.com/iamtxena/erdos-544-partial).

**Use of AI.** Claude Opus 5.6, running in Claude Code, wrote the proof, the code and the text at the request of Daniel Seijo. A separate instance of Claude refereed it. No human mathematician has checked it.
