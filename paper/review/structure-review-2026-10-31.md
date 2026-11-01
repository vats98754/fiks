# Structure and clarity review, 2026-10-31

This review covers the snapshot `main.tex` (524 lines; line numbers below refer to it), `main.pdf` (21 pp., review mode) and `generated/*.tex`. It looks at organisation and legibility only and does not repeat `panel-2026-10-30.md`. Nothing here changes a claim, number or citation.

## 1. Claim and evidence after abstract and intro

A reader can say what fiks *is* after L40–77, but not what the paper *found*.

- **The strongest finding is buried.** That finding: gates without trigger replay passed patches the live check rejects, and a replay gate rejected all 3 such patches. It appears only at the end of a roughly 70-word abstract sentence (L48) and in the conclusion (L412). The intro states no result.
- **The contributions are activities, not findings.** L69–73 lists them as "a pilot evaluation … three exploratory follow-ups", and item 3 spends its words on the container setup.
- **The abstract is too long and leans on undefined terms.** It is about 315 source words and about 1,920 rendered characters, which is at arXiv's limit. L48 uses referents the reader has not met yet: "fiks's inputs", "an alert and trace", "whose gates passed 4 patches failing it" (where "it" is the live check), and "with that prompt".
- **Sentences that carry three or more caveats:**
  - **L47.** It stacks three: the receipt effect is not established, the earlier wording did worse, and that was not significant either.
  - **L77.** The validated and not-validated lists run inside one 190-word paragraph. The false-alarm item has its own nested bounds and qualifiers, so the reader cannot see where list items end.
  - **L197.** A provenance caveat sits in parentheses inside the prompt description, and the paragraph closes on a hint caveat.
  - **L258.** It chains the estimator, Wilson intervals, ignored clustering, and "too narrow".
  - **L269–271.** It chains the F-gate run counts, "the setting used then", "estimate, not a bill", and the line-by-line review disclaimer.
  - **L331, last sentence.** "Not an independent oracle", "would likely pass", and "(not tested)".
- **Direction.** Add a "What we find" paragraph to the intro with 3–4 results, each tagged pilot, exploratory or n.s., and one pointer to §8. Recast the contributions as findings. Keep one hedge per result in the abstract.

## 2. Section architecture

**Where design, results, interpretation and limitations are mixed:**

- **§4 Design holds results.** Table 3 (seed integrity: "rejects eight wrong fixes") and the five attacks (L207) are evidence, not design. L193 and L197 also carry run history.
- **§5 is organised by chronology, not by question.**
  - Detection is split between §5.2 and E-B; repair is split between §5.3 and E-A.
  - §5.6 runs to about 1,350 words in four `\paragraph` blocks (L322: 309 words, L331: 390, L333: 456, L344: 201). Each block runs setup → result → anecdote → interpretation → limitation without a break.
  - The E-labels appear in the order B, A, C.
- **§5.4 mixes result, interpretation and limitation.** L285 gives results. L286–288 interpret them in a "First/Second/Third" list whose lead-in was deleted, so "First," now dangles. L290 states limitations.
- **Limitations are repeated across sections:**

  | Limitation | Where it appears |
  |---|---|
  | Circularity | L239, L322, L395 |
  | Clustering of CIs | L258, L290, L294, L396 |
  | False-alarm bounds | L77, L265, L396 |
  | Maintainer acceptance | L77, L273, L402, L412 |
  | Prompt hints | L197, L398 |
  | Injection runs are only a smoke test | L344, L399 |
  | Uncommitted code | L197, L401, L429 |
  | Live check is not independent | L331, L397 |

- **Other problems:**
  - §3 defines *silent failure* after §1 and §2 have used the term.
  - §7 crams the comparators, H1–H4, power and the exploratory arms into one paragraph (L389).
  - The AI-use statement (§9) interrupts the path from limitations to the conclusion.
  - Phases A/B/B-direct/C appear only in App. A (L429) and are never defined.
  - The tasks appendix (L510) has no caption and no label.

**Proposed order:**

1. **Intro.** Add the findings paragraph and the §3 definition. Keep two sentences of scope; the rest of L77 goes to §8.
2. **Motivating evidence.** Let Table 1 carry it, with shorter prose.
3. **Design.** Keep §4.1–4.3 and move provenance to App. A.
4. **Evaluation by research question.** Each RQ gets a status tag and a Setup → Result → Takeaway structure, with at most one inline caveat:
   - **RQ1 Detection and false alarms** (§5.2 + E-B). *Status:* pilot + exploratory.
   - **RQ2 Loop feasibility** (§5.3, Table 5). *Status:* pilot.
   - **RQ3 Do gates reject wrong and adversarial fixes?** (§4.4, Table 3). *Status:* development evidence.
   - **RQ4 Repair inputs and trigger replay** (E-A). *Status:* exploratory.
   - **RQ5 Receipts and agent outcomes** (§5.4–5.5). *Status:* pilot, n.s.
   - E-C becomes one sentence in §8 Security, with details in an appendix.
5. **Related work.**
6. **Threats.** Restructure as a table (threat → affected RQ → remedy) that absorbs L290.
7. **Conclusion**, including a 4-sentence planned study.
8. **AI-use statement**, unnumbered.
9. **Appendices:** provenance, phase map and aborted launches (L335); prompts; sample test; tasks (captioned); E-A per-run notes and the D4 control; protocol (H1–H4, power).

**Merges:** Tables 6 and 7; the provenance statements at L260 and L320; the out-of-scope sentence in L92 with §8 "Legitimate evolution".

## 3. Terminology drift and one glossary

| Concept | Variants | Problem |
|---|---|---|
| System vs E-A arm | `\fiks` and `\textsc{fiks}` arm look the same; "FIKS" (Table 10); "fiks's inputs" (L48) | In L331, "the \textsc{fiks} arm" and "\fiks{} re-records" cannot be told apart. |
| E-A arms | small caps in text, upper case in Table 10; "ALERT+" | The "+" does not say what was added. |
| Protocol comparators | L1, COMP (L389) | Their relation to ALERT+ is never stated. |
| Bench conditions | "phases" (L258), "drift phase" (L263), "Arm (drifted vendor)" (Table 8), A/B/B-direct/C (L429) | "Arm" has three meanings. |
| Receipt wording | v1/v2 (L307–309, L401, L429); "v2 receipts" (L290) | Collides with vendor v1/v2. |
| Reproduction test | reproduction test (19×), repro test (8×), repro (16×), fail-first test, failing test, trace-derived repro, hidden test | Six names for one artefact. |
| Gates | F gate, P gate (only at L200), local gates, own gates, extra gate, hidden gate, replay gate | Table 10's "Gates pass" means the P gate without CI, and nothing says so. |
| Trigger | triggering call, trigger, triggering trace, fixed one-call scenario (L268), scripted call (L401) | |
| Post-hoc oracle | live check, held-out oracle (L397), independent oracle (L331) | |
| Verdict | verified/violated/unverifiable; "flagged"; "violated receipt" (L263) | "Flagged" is never defined. |
| Mutation coverage | "coupled" (Table 9), "whose coupled contract kind the shop contracts contain" (L322), "no matching check" (L48, L395) | Coupled is not the same as checked: M14 is coupled but falls in the other group. |
| Recall | flagged/applicable (Table 9) and flagged/silent (L48, L322, L395) | Two denominators under one word. |
| "seed" | seed contracts/suite/integrity, "one seed", "the seed order", tag `seed-v1` | Four meanings. |
| Study status | pilot, exploratory, extensions, follow-ups, sweep, ablation, smoke test | |
| Drifts and tasks | "renamed-price drift" (L164), "timestamp drift" (L287), "lost-write task T3" | Tasks and drifts are numbered differently (T1 is D2, T2 is D1). |
| Recordings | recording, fixture, golden fixture, stored trace, all-drift trace | L333 uses "all-drift trace" before L331 explains it. |

**Glossary.** Put this in a box at the start of the evaluation.

- **fiks** means the system only.
- **Arms (E-A):** FULL, NOHINT, ALERT, ALERT+REPLAY, in one typeface.
- **Conditions (bench):** v1 baseline, v2 unmonitored, v2 receipts, v2 fixed. Map them once to A, B-direct, B and C.
- **Comparators (protocol):** L1, COMP, with one sentence relating L1 to ALERT+REPLAY.
- **Receipt** is the message; **verdict** is verified, violated or unverifiable. Use **receipt wording R1/R2**, and keep v1/v2 for vendor versions only.
- **Reproduction test** ("repro test" in table headers only). Name the gates **F gate**, **P gate**, **CI gate** and **trigger-replay gate**.
- **Trigger call** and **live check**; delete "held-out".
- **Covered operator** and **silent recall** (violated / silent mutants).
- **Recording**, **v1 golden fixture** and **all-drift trace**, each defined once.
- Always write drifts as ID plus name, for example "D3 (lost write)". Add a Task column to Table 4.

## 4. Tables and figures

- **Fig. 1.** The "all green" label overlaps the Gates box (p. 5). The figure omits the P gate, the Gates box omits typecheck, and the caption gives no takeaway.
- **Table 1.** It duplicates §2 nearly line for line, so the reader reads the evidence twice. The "Implication" column is the weakest.
- **Table 2.** The caption says "the first five kinds", but those five rows hold six kinds.
- **Table 3.**
  - The "Expected" column reads as an expected outcome, not an observed one.
  - Unfixed, wrong, real and procedural cases are mixed, in drift order D3, D4, D1, D5. The reader has to count to reach the "eight wrong fixes" of L71.
  - Add a Kind column.
- **Table 5.** "F gate (runs) 2/2" reads as a pass fraction. The D5 cell forces `\resizebox` and shrinks the font.
- **Table 6.**
  - There are 12 columns, and the k sub-columns have no headers.
  - "Corr.", "Decl." and "Viol. calls" are not expanded.
  - **Misread risk:** "Viol. calls = 0" for the unmonitored phase means that no proxy was present, not that there were no violations. Use "—".
- **Table 7.** Merge it into Table 6. Its caption is the only place the T↔D mapping appears.
- **Table 8.** Two dates and two wordings are interleaved, so the reader must pair rows by eye. Use a 2×2 layout (date × monitor). One row duplicates Table 6.
- **Table 9.**
  - **M1–M14 and B1–B4 are never named anywhere.** Without names, the operator families L322 lists cannot be matched to rows.
  - The table's recall uses applicable mutants, but the text's recall uses silent mutants (M3: 9.4% in the table versus 3 of 7 silent).
  - "Coupled?" mixes "no" with contract-kind names.
  - The M9 row is empty.
- **Table 10.** This is the key table and the hardest to read.
  - Its 24 rows are interleaved by drift, so arms cannot be compared without scanning.
  - "Head err." and "Infra err." are zero in every row.
  - "Repro test" equals "Gates pass" for ALERT+ by construction.
  - The main finding (gates pass, live check fails) needs a row-by-row comparison of two columns.
  - The caption is about 90 words of definitions and no takeaway.
- **Table 11.** "Fix", "PR" and "Confirm" are not glossed, the "N" versus "?" distinction is hard to parse, and the column order differs from the loop in Fig. 1.
- **Tasks table (L511).** It has no caption.

## 5. The ten worst paragraphs

1. **L48 (end of abstract).** Split into two jargon-free sentences: one for detection, one for trigger replay.
2. **L77 (Scope and status).** Turn into a two-column validated/not-validated list, or move it to §8.
3. **L333 (E-A results, 456 words).** Report overall rates, then gate–live agreement, then D3 behaviour. Move the anecdotes and the D4 control to an appendix.
4. **L331 (E-A design, 390 words).** Define the arms in a 4-row table. Give "live check" its own sentence before the arms.
5. **L322 (E-B, 309 words).** Separate setup from results. Name the operators in Table 9 rather than in prose. End on one takeaway.
6. **L197 (repair prompt).** State what the prompt contains, and move the commit provenance to App. A.
7. **L286–288 ("First…Third").** Restore a lead-in, or recast as a three-row sensitivity table.
8. **L389 (§7).** Keep the comparators and their purpose; move the hypotheses, margins and power to an appendix.
9. **L269 ("1 on three runs; 4, run on 2026-10-18, on two runs").** State the run counts once, in the Table 5 caption.
10. **L335 (aborted launches).** Move to an appendix, with a pointer in the Table 10 caption.

Runner-up: **L307** stacks two exceptions and a double negation ("apart from … whose receipt is unchanged in v2, it neither … nor … other than").

## 6. Top 8 changes, ranked

1. **Reorganise §5 and §4.4 into RQ1–RQ5**, each with a status tag and a Setup → Result → Takeaway structure (§2 above). This dissolves "Exploratory extensions" and moves the gate evidence out of Design.
2. **State the findings up front.** Add a "What we find" paragraph to the intro, turn the contributions into findings, and give the abstract one claim and one hedge per sentence with no undefined referents, under 1,920 characters.
3. **State each caveat once.** Allow one caveat inline per result, plus a pointer. Turn §8 into a threat → RQ → remedy table.
4. **Adopt the glossary (§3 above).** Above all: separate the system from the FULL arm, rename the receipt wordings R1/R2, name the bench conditions, and use one term for the reproduction test.
5. **Rebuild Tables 9 and 10.** Table 9: name the operators and use the text's recall denominator. Table 10: pivot to arms × drifts and add "gates pass, live fail".
6. **Split the E-A and E-B prose.** Put the arms in a table, and move the anecdotes, the D4 control and the aborted launches to an appendix.
7. **Clean up the bench and seed tables.** Merge Tables 6 and 7, use "—" for unproxied calls, lay out Table 8 as date × monitor, add a Kind column to Table 3, and add a Task column to Table 4.
8. **Move process detail out of the main line.** Provenance (L193, L197, L269) and the protocol's H1–H4 go to appendices, and the AI-use statement goes after the conclusion. Also fix the Fig. 1 label collision.
