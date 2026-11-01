# Restructure review (presentation), 2026-10-31

Hostile-but-fair SE/APR + agents reviewer; evidence fixed. Read main.pdf pp. 3–31, main.tex, sections/*.tex, RESTRUCTURE.md, generated tables. Refs are file:line (00 = 00-abstract.tex, A = A-appendix.tex).

**Scores (ICSE/FSE-style):** Soundness 2/4, Presentation 2/4, Contribution 2/4; Overall 4/10 main track, 6/10 workshop/tool track; Confidence 4/5.
**Strengths:** provenance and status tags are unusually honest; tab:loop, Fig. 3 and Fig. 4 show raw runs rather than bars; the novelty boundary is stated narrowly.
**Main weakness:** each result is stated 4–6 times. Main text is pp. 3–18 (~15.5 pp, ~10,400 words); 10–12 pp needs ~2,500 words cut, mostly duplicates.

## 1. Two-minute test

Yes, but slowly:
- **Central claim:** a violation seen at the proxy can be compiled into a reproduction test that fails for the named property and drives a gated, never-merged PR.
- **Evidence:** 5 seeded drifts on a self-authored mock, plus a 6-task bench.
- **Status:** pilot, with exploratory ablations.

Blockers:
- **00-abstract.tex:7, :10.** The abstract omits two post-hoc tags. The 83.3% receipts result uses R2, and the "15 new alert-only runs" are \armAlertplus{}. Both are post hoc. Add "(receipt wording chosen post hoc)" and "(post-hoc arm)".
- **00-abstract.tex:5.** "opens a pull request, which it never merges, only after … pass" is a garden-path sentence. Replace with: "\fiks{} opens a pull request only after that test, the contract suite, stored traces, typecheck, lint and CI on the exact commit pass; it never merges."
- **00-abstract.tex:6–10.** Five sentences carry about 15 numbers and three p-values, at mixed precision (0.500 / 0.50 / 0.63 / 1.000). Keep the headline counts and one p-value. Format all p-values to two decimals in the generators.
- **03-design.tex:4.** Fig. 1 first appears on p. 7. Move it to the intro.
- **01-intro.tex:17–21 and :35–44.** The intro gives the results twice ("What we find", then numeric RQ answers), and the abstract has already given them. "What we find" lists the post-hoc trigger-replay finding second, so it reads as a co-headline.

## 2. Figures and tables

| Item | Problem | Fix |
|---|---|---|
| Fig. 1 (03-design.tex:4–43) | "fiks-proxy" collides with the box top (4 lines in 11 mm). "violation" label sits under Agent. RQ5 tagged only on the receipt, though "Fixes merged" is RQ5 too. Late placement. | `minimum height=13mm` or move the RQ tag below the box; "violation" at `pos=0.6`; RQ5 tag at Human merge; move to intro. |
| Fig. 2 (05-results.tex:19–24) | 10-s readable via group totals. Unchecked M3/M4/M5 carry all 7 flags behind the 6.1%, unexplained; tab:vocab maps `notNull` to "–" yet M5 (null field) is flagged, so reviewers will ask why M5 is "unchecked". | One caption sentence: which contract flagged M3–M5 and why the catalog maps them to no kind. |
| Fig. 3 (05-results.tex:49–54) | Encoding right; headers are bare arm names, forcing a flip to tab:arms. | Second header line: "test shown + gated", "no hints", "alert only", "alert + trigger replay"; `0.8\linewidth`. |
| Fig. 4 (05-results.tex:70–75) | First caption sentence gives failure modes, not the RQ5 answer. | Lead: "Merged fixes restored every task; receipts (R2, post hoc) recovered T1 and T5 but not T3; R1 turned T1–T3 into declines." |
| tab:evidence (02-background.tex:44–61) | "Four findings … pairs each" but 7 rows; repeats the four paragraphs citation for citation; italic punchlines ("Red PRs waste review.") are AI tells; float splits §2.2. | Table is the home; drop italics; paragraphs keep only numbers the table lacks; fix count. |
| tab:vocab (03-design.tex:57–74) | "E-B operators" duplicates tab:detect "Coupled?" and forward-references §4.4/Table 11 from design. | Drop column; M10/enum note to Fig. 2 caption. |
| tab:arms (04-evaluation.tex:61–77) | "Trace" is constant; "Gate replays triggering call" mixes gating and visibility; "hidden" off-glossary. | Drop Trace; two columns **Test shown** (Y/Y/N/N), **Test gated** (Y/Y/N/Y), so ALERT vs ALERT+ visibly differ only in gating. |
| tab:loop (05-results.tex:35–40; generated/tab-loop.tex) | D5 property wraps mid-identifier; float lands inside §5.4. | Widen column or print "`created_at` freshness + equalsUpstream"; move float source up. |
| tab:matrix (08-related.tex:17–45) | ○ ("not done or not described") overlaps ? ("documentation silent"); no rule under \fiks{} row; "Sem", "Rcpt", "Repro test" cryptic/off-glossary. | ○ = documented absent, ? = not described; `\midrule` after \fiks{}; headers Semantic/Receipt/Test. |
| Appendix tables | tab:bench/tasks "Phase" + non-glossary rows; tab:receipts "Arm", "wording v1/v2"; tab:bench "0" = not measured; tab:detect "Recall" = flagged/applicable. | Fix label strings in pilot_numbers.py / detect_numbers.py; delete translation text at A:164, A:182. |

Only main-text duplicate: tab:evidence vs §2.2. Figs. 2–4 mirror appendix tables (fine).

## 3. Duplication (keep / delete)

1. RQ list: 01:34–45 and 04:7–13. Keep intro (one-line answers); §4.1 becomes the RQ×study table.
2. Results: abstract, 01:17–21, 01:35–44, §5 answers, 06:4, 10:4. Keep abstract, §5 answers, 3-sentence conclusion; delete "What we find" (or strip numbers from RQ answers) and 06:4.
3. E-A setup: 04:43–59 ≈ A:205–215. Keep §4.4 + tab:arms.
4. E-A tallies: 05:47 = A:217. Keep 05:47.
5. "How much the missing gate explains": 05:58 = A:221, again 06:6. Keep 05:58.
6. "Whether the shown test, the contract or the hints …": 05:58, 06:6, A:221. Keep 05:58.
7. "No remaining gate replays the triggering call (…v1 recordings…)": 04:51, 05:56, 06:6, A:219. Keep 04:51.
8. "Failed gate not reported back … not the patches": 04:53, 05:58, A:212. Keep 04:53.
9. Live check not independent: 04:59, 05:47, 07:4, A:215. Keep 07:4; pointers elsewhere.
10. D3/D4 per-run behaviour: 05:56 vs A:219. Two sentences in §5.4; detail in App. G.
11. E-C: 04:79–83, 05:60, A:229; "smoke test … not a security evaluation" 4× (incl. 07:14). One setup sentence (§4.4), result + disclaimer once (§5.4), detail (App. H).
12. Clustering / 6–0 split: 04:92–93, 05:68, 07:10, A:168, A:175. Keep §4.5 + §7. **07:10 cites `sec:stats` for the 16.7-pt run-to-run gap; it is in §5.5.**
13. R2 post hoc: 04:100 = 05:77, plus 07:8, A:182, 01:43. Keep 04:100.
14. R2 value-vs-warning confound: only 06:10, but it threatens RQ5. Move to §7 Internal; point from 05:79.
15. Prompt hints: 03:89–91 = A:43, echoed 07:7. Keep 03:89–91; A:43 keeps commit history only.
16. F gate 2 vs 3 runs: 03:83, tab:loop caption, A:28, 07:8. Keep caption + A:28.
17. Scope / "does not show": 01:47–50, 04:105–107, 06:4, 10:4. Keep 01:47–50 (≤3 sentences) and §7.
18. Circularity: 04:22, 05:17, 07:6. Keep 07:6.
19. AI-assistant merges: 05:32, 07:12. Keep 05:32.
20. Out-of-scope failure classes: 06:12 = A:233. Keep 06:12.
21. \armFull{} = FIKS: 04:45, A:205. Keep 04:45.

## 4. Terminology (glossary)

- 01-intro.tex:39 "named-property fail-first test". Use "reproduction test that passes the F gate", as at 04:10.
- 08-related.tex:30 "Repro test" → "Test".
- 04-evaluation.tex:74 "hidden" → "not shown" (fixed by the tab:arms redesign).
- generated/tab-detect.tex: "Coupled?" → "Checked kind". "Recall" (flagged/applicable) contradicts the glossary recall (flagged/silent).
- generated/tab-receipts.tex: "wording v1/v2" → R1/R2, and "Arm" → "Condition". In the paper "arm" is reserved for E-A.
- generated/tab-bench.tex and tab-tasks.tex: "Phase" → "Condition"; the row labels should be the four glossary condition names.
- "all-drift trace" is used at 05:56, 07:4 and A:219 but never defined. Name it where it is introduced (04:47).
- Status tags are phrased three different ways for each mixed RQ:
  - RQ1: 01:35 "(pilot; catalog and mutant checks exploratory)", 04:8 "(pilot, exploratory)", 05:11 "(pilot; clean sweep and benign mutants exploratory)".
  - RQ4: "(trigger-replay arm post hoc)", "(one arm post hoc)", "(\armAlertplus{} post hoc)".
  - Pick one string per RQ and use it everywhere.
- 04-evaluation.tex:82 "The oracles check" (E-C). Use "The checks", which keeps "oracle" for the independence discussion.
- §4.4 presents E-B before E-A. Either order the studies E-A, E-B, E-C or say once that the IDs follow EXP-PLAN.md.

## 5. Flow, length and prose

- **Order.** Current order works. §9 could fold into §10. Resolve 09:10 (L1 vs \armAlertplus{}); reviewers will ask.
- **Length (pages now → target):** §1 2.3→1.5, §2 1.5→1.0, §4 2.7→1.8, §5 4.0→3.2, §6 0.7→0.4; mostly the §3 cuts.
- **Dense paragraphs to split or trim:**
  - 03:88–97: about 250 words. Split into "agent and permissions" and "gates and PR".
  - 04:43–54: E-A, about 280 words. With tab:arms carrying the arms, three sentences suffice.
  - 05:17: RQ2, 15 macros in one paragraph. Move the per-operator sentences to the Fig. 2 caption or Appendix F.
  - 05:68: RQ5, three sensitivity analyses in one paragraph. Use one sentence each, or a 3-row mini-table.
  - 07:4 and 07:7–8: split by RQ.
  - 01:42: the RQ4 answer.
- **AI-style tells:**
  - "not X but Y" closers: 05:30 "an estimate, not a bill"; the four smoke-test disclaimers; "changes which patches … not the patches" (3×).
  - Aphoristic italics in tab:evidence.
  - The forced four-item list at 01:7.
  - "which shows direction only" (05:79).
  - Run the paper-deslop skill after the cuts.
- **Unexplained number.** 41 of 47 calls after the drift were flagged, but the paper never says what the 6 unflagged calls were. Add one clause at 05:7, for example "the other 6 touched no drifted field", if that is true.

## 6. Ten highest-value edits (ranked)

1. **One results statement in front matter.** Delete "What we find" (01:17–21) or strip numbers from RQ answers (01:35–44); replace §4.1 (04:4–13) with an RQ × study × status × n × § table.
2. **Abstract.** Post-hoc tags for R2 (00:7) and \armAlertplus{} (00:10); rewrite sentence 5 (00:5); ≤8 numbers; two-decimal p-values from generators.
3. **Fig. 1 into the intro**; fix proxy-box overflow, "violation" label, RQ5 tag at merge (03:4–43).
4. **De-duplicate E-A**: delete A:205–217, A:221; §5.4 keeps tallies + one paragraph; 06:6 → two sentences.
5. **tab:arms → Test shown / Test gated, drop Trace; Fig. 3 arm descriptors** (04:61–77, fig_ablation.py).
6. **One home per caveat** (§3 items 7–9, 11–13, 17–20); fix the 07:10 ref; move the R2 confound to §7.
7. **Merge §2.2 into tab:evidence**: fix "Four findings" vs 7 rows, drop italic punchlines, trim paragraphs (02:21–61).
8. **Glossary in generated tables and text**: Condition/R1/R2/Checked kind/recall/"–" in generators, then delete A:164, A:182 translations; 01:39, 08:30, 04:74, define "all-drift trace" (04:47), one status string per RQ.
9. **Caption/table fixes**: drop E-B column from tab:vocab and explain M3–M5 in Fig. 2; Fig. 4 caption leads with RQ5 answer; tab:loop D5 wrap and float; tab:matrix ○/?, rule, headers.
10. **Discussion = implications only, Conclusion = 3 sentences; split dense paragraphs** (03:88–97, 04:43–54, 05:17, 05:68, 07:4–8); then paper-deslop. Target ≤12 pp main text.
