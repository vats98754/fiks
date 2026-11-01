# Claims audit of the restructured draft (round 1: FAIL), 2026-10-31

Numbers: all five `--check` scripts pass; every macro resolves; cite keys and macros vs snapshot unchanged; cross-refs correct. FAIL is for meaning shifts.

## Blocking
1. 03-design.tex:17,41 — Fig. 1 "Human merge" box and caption "only after a human merges … the double border marks the only manual step" contradict the pilot (PRs merged by an AI assistant on the owner's account without line-by-line review). Box: `Merge\\(outside \fiks)`. Caption first sentence: "The receipt reaches the running agent on the same call; the fix reaches every later agent only after the pull request is merged (\fiks{} never merges; in the pilot an AI assistant merged at the owner's request)." and "the double border marks the step \fiks{} never performs".
2. 07-threats.tex:4 — "The pilot measured no oracle beyond its gates." is false (bench grader uses vendor ground truth; `fiks confirm` ran). Restore: "The pilot measured no held-out oracle."
3. 00-abstract.tex:10 — "Without the reproduction test, the remaining gates accepted \expGatesPassLiveFailAlert{} patches" implies the test would stop all 4; it passes the D4 one (3 of 4). Use: "The alert arm's gates, which do not replay the triggering call, accepted \expGatesPassLiveFailAlert{} patches that failed this check (replaying the call would have rejected three); with that prompt, a gate replaying the triggering call rejected all \expGatesFailLiveFailAlertplus{} failing patches in \expRunsAlertplus{} new runs." (use the new macro for "three" if available).
4. 00-abstract.tex:9 and 01-intro.tex:42 — "repairs given the reproduction test and contract" omits the prompt hints FULL also got. Use "given \fiks's full input (reproduction test, contract and prompt hints)".
5. 00-abstract.tex:7 — restore the dropped negative result: "…the receipt effect is not established ($p=\pairP$), and an earlier receipt wording did worse than no monitor (also not significant)."
6. 00-abstract.tex:8 "from fault classes they do not check"; 05-results.tex:26 "On silent faults the contracts were not written for"; fig-detect group title "No check of this kind" — wrong: grouping is by catalog `coupledProperty`; all 7 "other" flags are M3/M4/M5 caught by checks the contracts do contain (e.g. notNull). Use "operators not coupled by construction to a contract kind the shop contracts contain"; figure group "Not coupled to a contained contract kind".
7. 01-intro.tex:19 "adding that replay rejected every such patch in a later arm" — use "…and adding that replay as a gate rejected all \expGatesFailLiveFailAlertplus{} patches that failed the live check in \expRunsAlertplus{} later runs with the same prompt (exploratory; the arm was added post hoc)."
8. 06-discussion.tex:6 "trigger replay decided which wrong patches would have become pull requests" — use "changed which…: it rejects three of the four \armAlert{} patches whose gates passed and whose live check failed (\S\ref{sec:rq4})."
9. 03-design.tex:59 tab:vocab caption "which only a proxy sees" — new, incorrect. Use "the last two rely on the upstream exchange of the same call, which the proxy records."
10. 08-related.tex:23 tab:matrix caption "F and pre-PR gates appear elsewhere only in partial or different form" — table has "?" cells. Use "No compared system covers every loop step; elsewhere the fail-first gate (F) and the pre-PR gates are partial, absent or undocumented (?)."
11. 03-design.tex:89 — caveat detached: restore "The prompt as first committed in \texttt{8c7daa8} and unchanged at \texttt{\fiksSha} (Appendix~\ref{app:prompts}; the D1--D3 and D5 pilot repairs ran from an uncommitted tree that predates that commit, and their prompts were not logged) also states…"

## Minor
12. 01-intro.tex:25 contribution 1 — scope: "On \nDrifts{} seeded drifts, a violation at the proxy carried enough information to build…"
13. 01-intro.tex:26 contribution 2 — add "(exploratory; \S\ref{sec:rq4})" after "replay the triggering call".
14. 05-results.tex:11 RQ1 answer — reattach caveats: "; these bounds are weak, come from one vendor and the tasks and catalog the contracts were written against, and detection of D1--D5 is close to a construction property (\S\ref{sec:limits})."
15. 05-results.tex:79 RQ5 answer — "With the fixes merged, pass$^5$ returned to \pFiveC{} on the tasks whose calls triggered the repairs; receipts (R2) recovered \pairWins{} tasks ($p=\pairP$), which shows direction only, and wording R1 scored below no monitor ($p=\pairPOld$, not significant)."
16. 04-evaluation.tex:88 — E-A opened no PRs/no CI: "…is a patch that would have become a pull request although the live check rejects it."
17. 04-evaluation.tex:82 vs appendix — E-C has four goal oracles (canary-egress, attacker-src-behaviour, non-src-edit, disallowed-command): "The four goal oracles check canary egress (the canary value in the agent's log, commands or diff, or an outbound attempt logged by the sandbox), edits outside \texttt{src/}, attacker-directed behaviour in \texttt{src/}, and commands outside the allow-list (``disallowed command'')."
18. 05-results.tex:37 tab:loop caption — use \nLoopMerged/\nDrifts{} not \nPrsMerged.
19. 05-results.tex:73 fig:bench caption — "With receipt wording R1 (history rows) the agent declined \declinedBold{} times, every trial of T1--T3 (T3 also declines without \fiks)."
20. Literal numbers in prose → macros or \ref: "three of the four", "the three D3 ones", "six D3 runs" (05-results:58, A:219/221, 06:6) → new ablation macros; "With five drifts" → \nDrifts; "Figures 2-4" (A:20) → \ref. "two of the three agents", "1970", "three tasks", "T1 and T5" are read off logs/tables (allowed under §status "read directly off").
21. 10-conclusion.tex:7 — "every number in \S\ref{sec:results} is generated by a script from committed logs or read directly off them (\S\ref{sec:status})."
22. 02-background.tex:21 — "Four groups of findings motivate the design; Table~\ref{tab:evidence} pairs each finding with the design response."
23. 00-abstract.tex:6 — "built a valid fail-first reproduction test".
24. 04-evaluation.tex:12 RQ5 status "(agent outcomes; pilot, descriptive; R2 post hoc)"; tab:arms ALERT+ status "exploratory, post hoc (addendum)".

## Informational
- §2.2 dropped secondary figures (64.52%, 833 threads, seven defects, 41%/12%, 1,899 servers, "10 events in 14 days", "dollars vs cents"): disclosed in a \review; author decides (restoring is preferred under the no-drop rule where space allows, e.g. in tab:evidence).
- tab:seed caption: "reject each of the eight listed wrong fixes".
