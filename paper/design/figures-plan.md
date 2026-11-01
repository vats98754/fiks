# Figures and tables plan (restructured paper)

Design only. This plan introduces no new numbers. Every value comes from `paper/generated/*`, `pilot.json` or the committed logs named below. Method: the dataviz skill (choose the form first, one axis, thin marks, legend plus selective direct labels, recessive grid, validated palette). Medium: one-column `article` with 6.5 in text width, vector PDF that works in greyscale, no font below 7 pt.

## 1. Audit

| Item | Question | 10 s? | Problems | Verdict |
|---|---|---|---|---|
| Loop figure (TikZ) | What are the steps? | Yes | The snake layout hides the two time scales (receipt per call, fix per violation). The human merge looks like any other step. No step is tied to the experiment that tests it | **Revise**, keep TikZ |
| tab:evidence | Which finding motivates which design choice? | ~15 s | Three wordy columns, and the §2 prose repeats them | **Revise** to two columns (finding [cite] → response), ≤15 words per cell, and cut the repeated prose |
| tab:vocab | What can a contract check? | Yes | Does not link kinds to E-B operators | **Keep** and add a column "E-B operators coupled" |
| tab:seed | Does the suite reject plausible wrong fixes? | Yes | 12 rows that all say "rejects" | **Appendix**. The text keeps the count and the two wrong fixes that pass |
| tab:drifts | What changed, and what is the symptom? | Yes | Same row key as tab-loop | **Merge** with tab-loop |
| tab-loop | Valid repro and green PR per drift, and how fast? | ~15 s | Three constant columns (Att. = 1, Merged, Confirmed). `\resizebox` shrinks the font below 7 pt | **Merge** into a generated `tab-drifts.tex`. The constants become a caption sentence (`\nOneAttempt`, `\nPrsMerged`, `\nConfirmed`) |
| tab-bench | pass^k by phase | No | 12 columns. pass^k is flat in k for 3 of 4 phases. The CIs are per trial, although the text calls the task the unit | **Replace** with Fig. 2. Full table goes to the appendix |
| tab-tasks | Which tasks fail where? | Yes | Shows c/5 but not *how* the trials fail, which the text discusses at length | **Replace** with Fig. 2 |
| tab-receipts | Did receipt wording v1 hurt? | ~10 s | A separate table for two extra rows of the same experiment | **Replace** with Fig. 2 (history rows) |
| tab-detect | What does each operator yield? | No | 18×6. The key coupled/uncoupled split sits in the last column. The n = 1 rows show "100 %" | **Convert** to Fig. 3. Table goes to the appendix |
| tab-ablation | Do the arms differ, and do gates agree with the live check? | No | 24×9 with `\resizebox`. Two columns are all zero. The key finding needs two columns compared across 20 rows | **Convert** to Fig. 4. A slim table goes to the appendix |
| tab:matrix | Does any prior system cover every step? | Yes | Y/P/N letters are slow to scan. Nine columns with no grouping | **Revise**: glyphs ●/◐/○/?, and columns grouped as *Detect* (Sem, Rcpt, Trace), *Reproduce* (Repro, Fail-first) and *Repair & ship* (Fix, Gates, PR, Confirm) |

## 2. Final set

| # | Item | Section | Replaces in main text |
|---|---|---|---|
| Fig. 1 | Loop overview (TikZ, revised) | Design | — |
| Fig. 2 | Bench outcomes, task × phase | Pilot: agent outcomes | tab-bench, tab-tasks, tab-receipts |
| Fig. 3 | E-B detection by operator | Exp: E-B | tab-detect |
| Fig. 4 | E-A gates vs live check | Exp: E-A | tab-ablation |
| Tab. 1–4 | Evidence (revised), vocabulary (+ column), drifts + loop (merged, generated), related-work matrix (glyphs) | Motivation, Design, Pilot, Related | tab:drifts + tab-loop |
| Appendix | Table views of Figs. 2–4 (tab-bench, tab-tasks, tab-receipts, tab-detect, slim tab-ablation), seed-integrity, bench tasks | — | — |

**Rejected candidates.**
- *pass^k vs k with CIs.* In `pilot.json runs.*.passk`, phases A and C are 100 at every k and B is 83.3 at every k. Only Bd moves (60.0 → 50.0). Flat lines carry no information beyond pass^5, so pass^1 and pass^5 go as text beside the Fig. 2 rows.
- *Per drift × arm Wilson dot plot (E-A).* Cells have n = 3. Wilson 95 % for 3/3 runs from about 44 to 100 %, and for 0/3 from 0 to about 56 %. The whiskers would dominate the plot and say only that n is tiny. Arm-level intervals stay in the text.
- *Separate gates-vs-live 2×2 matrix.* Fig. 4's glyph classes already are that matrix, laid out per run, and the column footer prints its counts.
- *Loop timeline.* Seconds from `violation` in `loop/events.jsonl`: repro + F gate takes 2.7–5.0 s, repair + local gates ends at 41.9–55.3 s, and the PR opens at 82.5–96.6 s. Five near-identical bars do not earn a figure. Caveat: for D1–D3 and D5, `branch_pushed` and `gate_ci` are 2–3 ms apart because the push was logged after the CI wait, so push and CI cannot be split. If needed, emit stage-median macros for one sentence.

## 3. Specifications

### Fig. 1: overview (TikZ in `main.tex`)
(a) *What happens per call, and what happens per violation?* Caption: the receipt reaches the running agent on the same call. The fix reaches later agents only after a human merges.
(c) Two lanes. The top lane, "per call", runs Agent → proxy (contract check) → MCP server → upstream, with a dashed receipt back to the agent. The bottom lane, "per violation (\minsMin–\minsMax{} min in the pilot)", runs trace → repro + **F gate** → repair agent → **P gate + CI** → PR → *human merge* → confirm. A dashed "sandbox / untrusted" boundary encloses the repair agent and its gates. The merge box gets a double border because it is the only manual step. Small grey tags give the section that tests each step: contract check "E-B", receipt "bench", and repro, repair and gates "pilot loop, E-A". The figure is greyscale only.
(d) Full width, ≤1.9 in tall, `\footnotesize`/`\scriptsize`, no `\resizebox`.

### Fig. 2: bench outcomes (`fig-bench.pdf`)
(a) *Which tasks fail in which phase, and how?* Caption: without fiks, failures come from T5 (dates reported as 1970), T3 (declines because the order never persisted) and two unsubmitted T1 answers. Receipts recover T1 and T5. T3 recovers only after the fixes merge. Wording v1 turned T1–T3 into declines. Counts come from macros (`\wrongBd`, `\declinedB`, `\declinedBold`, `\noAnswerBd`, `\pFive*`).
(b) Source: `bench/results/<run>/trials.jsonl` (`taskId`, `outcome`, `pass`, `answer`) for `pilot_numbers.RUNS`. Rows are A, Bd, B, C, then Bdold and Bold; Aold is not shown. The paper's no-answer rule must be used. The raw `outcome` field says `wrong` for 2 T1 trials in Bd and 2 T4 trials in Bold, but the paper counts these as no answer. pass^1 and pass^5 come from `pilot.json runs.<key>.passk[0]` and `[4]`.
(c) Unit chart. Rows are phases: four main rows, a gap, then two rows labelled "history, 2026-10-18". Columns are T1–T6, with a drift subtitle such as "T1 · D2 rename". Each cell holds 5 glyphs, one per trial: correct = filled blue circle, wrong = orange ✕, declined = hollow grey circle, no answer = muted dash. Each row ends with text "pass¹ x · pass⁵ y". No axes, no grid, legend on top, and at most two annotations (T5 "reported 1970"; T3 "order never persisted").
(d) 6.5 × ~2.2 in, main text.

### Fig. 3: E-B detection (`fig-detect.pdf`)
(a) *Do contracts catch silent faults they were not written for?* Caption: the contracts flagged \expDetectRecallCheckedSilent{} (\expDetectFlaggedChecked/\expDetectMutantsCheckedSilent) of silent mutants whose operator maps onto a contract kind the shop contracts contain, against \expDetectRecallOutsideSilent{} (\expDetectFlaggedOutside/\expDetectMutantsOutsideSilent) for the other operators. No benign mutant was flagged (\expDetectBenignFlagged/\expDetectBenignApplicable).
(b) Source: `bench/results/exp/detect/detect-20261030/mutate.jsonl` via `detect_numbers.build()`, using `stats[op]` fields `applicable`, `flagged`, `toolError`, `coupled` and `coupledInContracts`. Checked: `flagged` and `toolError` never overlap (0 rows), so the three segments partition `applicable`. Labels come from the row `note` field. M9 has no applicable rows.
(c) Horizontal stacked bars, one per operator M1–M14. The x axis is the number of recorded v1 calls the operator applies to (0–32, hairline grid every 8). Segments run *silent, flagged* (blue), then *silent, missed* (orange with white 45° hatch), then *tool error, loud* (light grey). There are two groups. The first is "Coupled kind in shop contracts": M1, M2, M6, M8, M9, M13, M14. The second is "No coupled check": M3–M5, M7, M10–M12. M10's `enum` kind is not in the contracts, which matches the script's `checked` rule. Within each group, sort by silent count descending so that n = 1 rows do not lead. The label at the end of each bar reads "flagged/silent". M9's label reads "not applicable", and M14's reads "0 silent (no write calls)". Benign operators appear only in the caption and the appendix.
(d) ~4.6 × 2.9 in, main text. A prototype rendered cleanly at 7 pt.

### Fig. 4: E-A gates vs live check (`fig-ablation.pdf`), the key exploratory finding
(a) *When the gates pass, does the patch fix the live call?* Caption: each glyph is one run. Under the ALERT prompt, \expGatesPassLiveFailAlert{} patches passed every gate but failed the live check. The hidden reproduction gate (ALERT+) rejected all \expGatesFailLiveFailAlertplus{} failing patches. In FIKS and NOHINT, the gates and the live check agreed on every run.
(b) Source: `bench/results/exp/ablation/*/record.json` (`arm`, `drift`, `gatesPassed`, `infraError`) and `eval.json` (`liveCheck`, `heldOutRepro.ok`, `headErrors`, `infraError`), read via `ablation_numbers.compute()` → `cells[(drift, arm)]['runs']` so the figure inherits the paper's counting rules. Verified counts (gates pass/live pass, gates pass/live fail, gates fail/live fail): FIKS 25/0/0, NOHINT 14/0/1, ALERT 11/4/0, ALERT+ 12/0/3. Gates fail with live pass occurs 0 times.
(c) Unit grid. Columns are FIKS, NOHINT, ALERT and ALERT+, with a hairline rule before ALERT+ and the note "addendum". Rows are D1–D5. One glyph per run: blue ● = gates pass, live pass. Orange ✕ with a white ring = gates pass, live fail (a green PR that would not fix the call). Hollow grey ○ = gates fail, so no PR. Each column has a footer "live k/n · green-but-wrong m". Two annotations: ALERT D3 "fixed get_order timestamps, not the write", and ALERT D4 ✕ "repro passes; also ÷100 prices". No axes.
(d) ~4.6 × 2.3 in, main text, before the paragraph on the gates. A prototype rendered and read in seconds.

### Tab. 3: drifts and loop
Emitted by `pilot_numbers.py` as `tab-drifts.tex` (a script change; nothing is hand-typed into the table). Columns: Drift, Upstream change, Silent symptom, Violated property, F runs, Min. to PR, Cost, PR. The description strings live in a dict in the script. Use `tabularx` at `\scriptsize`, with no `\resizebox`.

## 4. Palette and print

The three data figures share one colour scheme: **blue = correct or caught**, **orange = silently wrong or missed**, **grey = withheld or loud** (declined, no PR, tool error). Blue `#2a78d6` and orange `#eb6834` are the reference palette's slots 1–2. The greys are its ink tokens: `#52514e`, `#898781`, `#c3c2b7`, and `#e1e0d9` for the grid.

Validator results:
- `validate_palette.js "#2a78d6,#eb6834" --mode light --surface "#ffffff"`: **ALL CHECKS PASS**. Worst CVD ΔE is 24.7 (protan), normal-vision ΔE is 33.6, and contrast is ≥3:1.
- Adding `#898781` with `--pairs all`: CVD 9.8 and normal-vision 17.6 pass. The chroma check fails for the grey only, which is expected because the grey is a neutral, not a categorical slot.

Greyscale: the CIE L* values are close (blue 50.4, orange 59.7, grey 56.3), so identity never rests on colour. Figs. 2 and 4 rely on shape (●, ✕, ○, –). Fig. 3 relies on fixed segment order, the hatch on "missed" and a light grey (L* 78.2) for "loud".

Marks: 5 pt markers with a 0.6 pt white ring. Bars fill 0.62 of the row pitch with 0.5 pt white gaps between segments. A hairline grid appears only on Fig. 3. All text uses ink colours.

## 5. Plotting scripts (`paper/scripts/figs/` → `paper/figures/`)

| Script | Reads (imports, no reimplementation) | Writes |
|---|---|---|
| `style.py` | — | Shared rcParams. Latin Modern Roman is registered from `kpsewhich lmroman10-regular.otf`. Base size 8 pt (7 pt minimum), `pdf.fonttype 42`, the colours above, and `metadata={'CreationDate': None}`. Helper `write_or_check()` |
| `fig_bench.py` | `pilot_numbers.RUNS`, `load_run`, `run_stats` | `fig-bench.pdf` + `.data.json` |
| `fig_detect.py` | `exp/detect_numbers.build()` | `fig-detect.pdf` + `.data.json` |
| `fig_ablation.py` | `exp/ablation_numbers.compute()` | `fig-ablation.pdf` + `.data.json` |
| `all.py` | runs all three and passes `--check` through | — |

Prerequisite: the no-answer rule is written inline in `pilot_numbers.run_stats`. Factor it into `outcome_of(trial)` and call it from both `run_stats` and `fig_bench.py`.

**Sidecar** `<name>.data.json` contains `figure`, `generator`, `run`, `inputs` (a path and sha256 for every log read) and `values` (exactly what is drawn or printed):
- Fig. 2: the five outcome classes per phase × task, plus the pass strings.
- Fig. 3: per operator, `applicable`, `flagged`, `toolError`, group and label.
- Fig. 4: per cell, the ordered glyph classes, plus the footer counts.

**`--check`** recomputes `values` and the input hashes in memory. It exits 1 with a diff if either differs from the committed sidecar or if the PDF is missing. PDF bytes are not compared because font embedding varies by machine. Each script also fails if its totals disagree with the macros already generated:
- Fig. 2: `\pFive*`.
- Fig. 3: `\expDetectFlaggedChecked`, `\expDetectMutantsCheckedSilent`, `\expDetectFlaggedOutside`, `\expDetectMutantsOutsideSilent`.
- Fig. 4: `\expGatesPassLiveFail*`, `\expGatesFailLiveFail*`, `\expLive*`.

Add `python3 paper/scripts/figs/all.py --check` to the appendix command list and to `arxiv_package.py`.

**Before accepting a figure, render it and look at it.** View the PDF at 100 % and in greyscale. Include figures at their native width and never scale them, so text stays ≥7 pt. Check for label collisions. Prototypes of Figs. 3 and 4, built from the real data at these sizes, rendered cleanly; they exist only in the scratchpad. One lesson from them: Latin Modern has no `↔`, so write "s/ms".
