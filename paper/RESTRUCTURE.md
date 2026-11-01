# Restructure plan (2026-10-31)

Inputs: `research/structure-study.md` (14 comparable papers), `design/figures-plan.md` (figure/table audit and specs), `review/structure-review-2026-10-31.md` (hostile structure review). Source text: the frozen snapshot `SNAP` = `/private/tmp/claude-501/-Users-anvayvats-fiks/50b38473-3172-456d-9348-76f00e069d2b/scratchpad/snap/main.tex` (line numbers below refer to it). `main.tex` is now a skeleton that `\input`s `sections/*.tex`.

## Invariants (every writer, every file)

1. **No claim, number or citation is added, removed or changed in meaning.** Numbers come only from macros in `generated/*.tex`. Every `\cite` key and every result macro in SNAP must still appear in the paper (main or appendix). Moving and tightening is the job; the integrator diffs cite keys and macros against SNAP.
2. Every `\review{...}` marker in SNAP survives in the destination of its text. Add a new `\review{}` where you made a judgment call the author must check.
3. Prose: plain, concise, one hedge per claim, caveat stated once (in its home section; elsewhere point to it). No filler, no "not X but Y" flourishes, no bold-label lists in running text. Follow the `paper-deslop` skill's rules.
4. Captions: first sentence states the takeaway; then encoding, n, unit, interval method.
5. Use the glossary below exactly. Use the label scheme below exactly (other files reference these labels before they exist).

## Glossary

| Term | Use | Not |
|---|---|---|
| \fiks | the system | — |
| \armFull, \armNohint, \armAlert, \armAlertplus | the four E-A arms (macros in main.tex). State once in §4: "\armFull{} is the arm the exploratory plan calls FIKS." | \textsc{fiks} as an arm name |
| reproduction test | the trace-derived test | repro, repro test, failing test (as a name) |
| F gate / P gate | reproduction test must fail on the unfixed code for the named property / must pass after repair | — |
| gates | F, P, contract suite, stored traces, typecheck, lint, integrity, CI (CI only in the pilot loop) | — |
| trigger replay | the reproduction test run as a gate without being shown to the agent (\armAlertplus) | hidden repro |
| live check | E-A post-hoc check: triggering call on vendor v2 with that drift only + v1 calls | oracle |
| receipt; receipt wording R1 / R2 | verdict attached to a result; the first (R1) and second (R2) wording | receipt v1/v2 |
| vendor v1 / v2 | mock vendor versions | — |
| bench conditions | **Before drift**, **Drift, no \fiks**, **Drift + receipts**, **Fixes merged** (phase IDs A, B-direct, B, C only in Appendix A) | phase A/B/C in main text |
| pilot / exploratory / post hoc | study status tags: pilot = original run; exploratory = EXP-PLAN.md committed before runs; post hoc = decided after seeing results (R2 wording, \armAlertplus{} via addendum) | — |
| recall (E-B) | flagged / silent mutants (silent = applicable minus tool errors) | flagged / applicable |
| coupled operator (E-B) | the mutation operator maps by construction onto a contract kind the shop contracts contain (catalog `coupledProperty`); "not coupled" operators can still be flagged by other checks (M3–M5 via notNull etc.) | "checked", "no check of this kind", "faults the contracts were not written for" |

## Outline, files, owners, and SNAP sources

| File | Owner | Content | SNAP source |
|---|---|---|---|
| `sections/00-abstract.tex` | W-A | ~8 sentences (structure-study §3); ≤1920 chars after substitution (`python3 paper/scripts/arxiv_package.py --abstract-only`). No `\review`, no comments mid-sentence. | 40–50 |
| `01-intro.tex` `\section{Introduction}\label{sec:intro}` | W-A | problem → gap (fold l.94 in) → approach → **what we find** (one short paragraph) → contributions as findings → RQ1–5 each with a one-line answer + status tag → roadmap sentence. "Scope and status" cut to ≤3 sentences (the rest goes to §4.6 / §7). | 55–77, 94 |
| `02-background.tex` `\section{Background and motivation}\label{sec:background}`; `\subsection{Problem definition}\label{sec:problem}`; `\subsection{Motivating evidence}\label{sec:why}` | W-A | problem definition unchanged; evidence cut ~half, organised by its four claims; tab:evidence compact two-column (finding → design response) `\label{tab:evidence}`; practitioner-thread paragraph → 2 sentences here, full text to Appendix (W-E). | 79–128 |
| `03-design.tex` `\section{Design of \fiks}\label{sec:design}` subsections: contracts+receipts `sec:contracts`, trace/reproduction/F gate `sec:repro`, repair and gates `sec:repair`, hardening `sec:hardening` | W-B | Fig. 1 revised TikZ `\label{fig:loop}` per figures-plan §Fig.1 (two lanes, sandbox boundary, human merge, P gate shown, fix "all green" overlap). Keep tab:vocab `\label{tab:vocab}`. Prompt-history sentence (l.197) → Appendix B (W-E). tab:seed → Appendix (W-E); keep one sentence + `Table~\ref{tab:seed}`. | 130–233 |
| `04-evaluation.tex` `\section{Evaluation design}\label{sec:evaldesign}`: 4.1 RQs `sec:rqs`; 4.2 substrate and drifts `sec:substrate`; 4.3 agent bench `sec:bench`; 4.4 exploratory studies E-A/E-B/E-C (setup only) `sec:expdesign` with a 4-row arms table `\label{tab:arms}` (what the agent sees × gates); 4.5 metrics and statistics `sec:stats`; 4.6 study status and provenance `sec:status` | W-B | setup sentences only; no results. Drifts are described in the merged drift+loop table (Table~\ref{tab:loop}, in §5) — reference it. | 235–260, setup parts of 318–331, 344; 77 (status) |
| `05-results.tex` `\section{Results}\label{sec:results}`; one subsection per RQ: `sec:rq1`..`sec:rq5`, each with a claim heading and closing `\noindent\textbf{Answer to RQ$n$} (status).` sentence | W-C | RQ1 detection+false alarms (pilot l.262–265 + E-B clean traffic/benign); RQ2 contract coverage (E-B mutants; Fig.~\ref{fig:detect}); RQ3 loop feasibility (Table~\ref{tab:loop}, merged drifts+loop, `\input{generated/tab-loop.tex}`); RQ4 repair inputs and trigger replay (Fig.~\ref{fig:ablation}; per-run anecdotes, D4 deviation, aborted launches → Appendix G by W-E, keep a pointer), with E-C injection as a closing labelled paragraph "(smoke test, not a security evaluation)"; RQ5 agent outcomes (Fig.~\ref{fig:bench}, incl. R1/R2 wording negative result as a paragraph). Full tables are in the appendix (`tab:bench`, `tab:tasks`, `tab:receipts`, `tab:detect`, `tab:ablation`). | 262–345 |
| `06-discussion.tex` `\section{Discussion}\label{sec:discussion}` | W-D | what the loop shows and does not; trigger replay as the gate that mattered; legitimate vendor evolution (l.400); receipt value-vs-warning confound (end l.290); failure classes \fiks{} does not address (end l.92). Short. | 290, 400, 411–412, 92 |
| `07-threats.tex` `\section{Threats to validity}\label{sec:limits}` | W-D | regroup l.395–402 by Construct / Internal / Conclusion / External, plus Safety of the repair agent; each threat once, naming the RQ it affects. Absorb duplicated caveats from l.77, 290. | 392–404 |
| `08-related.tex` `\section{Related work and novelty boundary}\label{sec:related}` | W-D | keep; drop citations already made in §2 only if the key still appears elsewhere; tab:matrix with ●/◐/○ glyphs (or Y/P/N if glyphs fail in Latin Modern; `$\bullet$`, `$\circ$` are safe) `\label{tab:matrix}`. | 346–385 |
| `09-protocol.tex` `\section{Planned confirmatory study}\label{sec:protocol}` | W-D | ≤ half page; map H1–H4 onto RQ1/RQ4. Keep its `\review`. | 387–390 |
| `10-conclusion.tex` `\section{Conclusion}\label{sec:conclusion}` then `\section*{AI use and ethics statement}` and `\section*{Data availability}` (repo URL https://github.com/vats98754/fiks, logs paths) | W-D | | 406–413 |
| `A-appendix.tex` | W-E | `\section{Reproducing the numbers and run provenance}\label{app:repro}` (l.418–431, plus provenance detail moved from l.193/197/269/320); `\section{Prompts and settings}\label{app:prompts}` (l.433–481 + prompt history from l.197); `\section{A generated test and fix (D2)}\label{app:d2}` (l.483–508); `\section{Bench tasks}\label{app:tasks}` (l.510–end; give the table a caption and a Drift column); `\section{Seed-integrity cases}\label{app:seed}` (tab:seed with a Kind column); `\section{Full result tables}\label{app:tables}` (tab:bench, tab:tasks, tab:receipts as 2×2 date×monitor if the generated table allows, tab:detect, tab:ablation, each `\input{generated/...}` with takeaway captions); `\section{E-A run details}\label{app:ea}` (l.331–335 detail: per-run behaviour, ALERT+ agreement detail, D4 re-recording deviation and control, stopped launches); `\section{Injection smoke test details}\label{app:inject}` (l.344 detail); `\section{Practitioner thread}\label{app:thread}` (l.92 full). | 92, 193, 197, 211–233, 269, 320–344 detail, 416–end |

## Figures and generated tables (W-F, scripts only; see design/figures-plan.md)

| Label | File | Producer | Placement |
|---|---|---|---|
| fig:loop | TikZ in 03-design.tex | W-B | §3 |
| fig:bench | `figures/fig-bench.pdf` | `scripts/figs/fig_bench.py` | §5 RQ5 |
| fig:detect | `figures/fig-detect.pdf` | `scripts/figs/fig_detect.py` | §5 RQ2 |
| fig:ablation | `figures/fig-ablation.pdf` | `scripts/figs/fig_ablation.py` | §5 RQ4 |
| tab:loop | `generated/tab-loop.tex` (drifts merged in) | `pilot_numbers.py` | §5 RQ3 |
| tab:ablation | `generated/tab-ablation.tex` (slim; arm label FULL) | `exp/ablation_numbers.py` | App. F |

Writers include figures as `\includegraphics[width=\linewidth]{figures/fig-xxx.pdf}` (single column paper, full text width ≈ 6.5in; a figure may use `width=0.8\linewidth`).

## Integration (orchestrator)

Build with latexmk; diff cite keys and result macros against SNAP; all `--check` scripts; abstract length; claims-auditor; fresh hostile review; paper-deslop pass; fix; commit.

## Round 2 (after claims audit FAIL and hostile review)

Audit and review lists: `review/restructure-review-2026-10-31.md` and the claims-audit items relayed in the editor briefs. "coupled" replaces "checked" (the audit showed "checked" misstates the grouping).
