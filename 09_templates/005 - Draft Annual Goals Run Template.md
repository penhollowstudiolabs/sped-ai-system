# Workflow 005 Run Template — Draft Annual Goals

**Workflow:** 005 — Draft Annual Goals
**Use For:** Controlled real-case use of Workflow 005
**Status:** Draft
**Last Updated:** 2026-08-13

---

# Purpose

This is a reusable launch prompt/checklist for running Workflow 005 on one or more explicitly authorized goal areas for a single student, using only approved de-identified safe-output files. It exists so a case manager can launch a Workflow 005 run without rewriting the workflow instructions each time. It is not a new workflow — it is a practical run sheet for `08_llm_workflows\005 - Draft Annual Goals.md`, which remains the controlling document for all behavior and safety rules.

Workflow 005 only drafts what has already been decided elsewhere. It does not decide which goals should exist — Workflow 004 provides the structured analysis, and the human reviewer determines which goal areas, if any, are authorized for drafting. This run template cannot be used to skip that upstream decision.

---

# Before You Start

- [ ] Confirm a **human-reviewed** Workflow 004 output exists for this student (not carrying a `PROVISIONAL — NOT FOR ANNUAL IEP DECISION-MAKING` label, and not otherwise flagged as unreviewed).
- [ ] Confirm **human-reviewed** Workflow 003 Present Levels exist for this student.
- [ ] Decide and write down **exactly which goal area(s)** you are authorizing for drafting in this run. This authorization is supplied directly in the Launch Prompt below — no separate approval file is required — but it must be explicit and must match what the reviewed Workflow 004 output actually covers.
- [ ] Confirm the current approved student project profile is available.
- [ ] Confirm relevant current goal language and progress evidence are available for each authorized goal area.
- [ ] Confirm no original PDFs or identifying documents will be used.
- [ ] Confirm `DISTRICT_GUIDANCE.md` is available for the goal-construction checks.

**Disposition check** (fill in per authorized goal area before running):

| Goal area | Workflow 004 disposition | What you are authorizing |
|---|---|---|
| *(e.g., Study Skills — Prioritization of Tasks)* | *(e.g., Continue with Revision)* | *(e.g., draft a revised goal per the reviewed rationale)* |

Remember the disposition rules from Workflow 004:
- **Continue** — no draft by default; only draft if you explicitly request updated wording.
- **Continue with Revision** — draft a revision, not a broadened goal.
- **Replace** — draft a replacement tied to reviewed Present Levels and current baseline.
- **Consider Discontinuation** — no replacement goal unless you separately authorize one.
- **Insufficient Evidence / Human Review** — do not authorize drafting; resolve the evidence gap first.
- **Possible uncovered need** — requires your explicit confirmation that the team wants a new goal in that area; the Workflow 004 finding alone is not authorization.

---

# Required Files to Provide

```
05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md
<HUMAN-REVIEWED WORKFLOW 004 OUTPUT — required, must not be provisional/unreviewed>
<HUMAN-REVIEWED PRESENT LEVELS — Workflow 003 output>
<CURRENT GOAL LANGUAGE AND PROGRESS EVIDENCE — for each authorized goal area>
02_assets\district_knowledge\DISTRICT_GUIDANCE.md
08_llm_workflows\005 - Draft Annual Goals.md
```

Optional — include only what is actually relevant, not everything that exists:

```
<PRIOR GOAL LANGUAGE / OLDER PROGRESS EVIDENCE / EVALUATION FINDINGS / APPROVED TEACHER, PARENT, OR STUDENT INPUT / TRANSITION INFORMATION / ACCOMMODATIONS OR INSTRUCTIONAL CONTEXT / APPROVED SUPPLEMENTAL MATERIALS>
```

---

# Launch Prompt

Paste the following into an LLM project or chat, filling in the placeholders, after uploading the files listed above:

```
Run Workflow 005 — Draft Annual Goals (08_llm_workflows\005 - Draft Annual Goals.md) exactly as written.

Student folder: <STUDENT_FOLDER>
Numeric prefix: <NUMERIC_PREFIX>
Workflow 004 output source: <WORKFLOW_004_SOURCE> — confirm this is the human-reviewed output, not a provisional/unreviewed analysis.
Present Levels source: <PRESENT_LEVELS_SOURCE> — confirm this is the human-reviewed Workflow 003 output.

Goal area(s) I am explicitly authorizing for drafting in this run:
<GOAL_AREA_1> — Workflow 004 disposition: <DISPOSITION_1> — authorization: <WHAT_IS_AUTHORIZED_1>
<GOAL_AREA_2 IF APPLICABLE> — Workflow 004 disposition: <DISPOSITION_2> — authorization: <WHAT_IS_AUTHORIZED_2>

Do not draft any goal area not listed above, even if Workflow 004 identified it as a possible revision, uncovered need, or discontinuation candidate.

Use only the uploaded approved de-identified files. Do not use or assume access to any original PDF or identifying document.

Before drafting, perform the Source Readiness / Authorization Readiness Check. If Workflow 004 output is not confirmed human-reviewed, or if authorization for a listed goal area is not clearly consistent with the reviewed Workflow 004 output, stop for that goal area rather than drafting it.

Apply the Workflow 004 Disposition Handling rules exactly for each authorized goal area: no draft for a Continue disposition unless I explicitly requested updated wording; a revision (not a broadened goal) for Continue with Revision; a replacement tied to reviewed Present Levels and current baseline for Replace; no replacement goal for Consider Discontinuation unless I separately authorized one; a hard stop with a human-review flag for Insufficient Evidence / Human Review; and no draft for a possible uncovered need unless I explicitly confirmed the team wants a goal there.

Never fabricate a baseline, criterion, or progress data point. Never interpolate or project a missing data point. If available evidence cannot support a usable baseline for a goal area, stop drafting that goal and return a human-review flag instead of guessing.

If a revision changes what the goal's behavior measures, confirm the existing baseline is still genuinely comparable before reusing it — do not carry an old number forward onto a newly constructed behavior. If it is not comparable, either adjust the structure so the baseline still applies or stop and flag "REVISED BEHAVIOR REQUIRES A NEW OR DIRECTLY COMPARABLE BASELINE — HUMAN REVIEW REQUIRED." If a drafted behavior has multiple required components, state clearly how success is scored.

Never invent an annual goal target date. If the applicable IEP date is redacted, missing, ambiguous, or not directly confirmed, use the placeholder "[ANNUAL TARGET DATE — HUMAN CONFIRMATION REQUIRED]" in both the draft goal language and the Timeline component, and flag it for my confirmation.

Never infer program/pathway status (e.g., CAA vs. non-CAA) from credit counts, diploma language, course patterns, age, or grade. If not directly confirmed in an approved source, state exactly: "Program/pathway status is not confirmed from available approved sources; short-term-objective requirements require human verification."

Do not name a specific intervention or curriculum in any drafted goal text; parenthetical examples are permitted. Do not invent or simulate IUSD Goal Quality Rubric criteria, and do not claim compliance with that rubric.

Do not re-decide any Workflow 004 disposition, conduct a new goal-review/alignment analysis, or reinterpret Workflow 004's findings. If drafting multiple authorized goals in this run reveals an obvious conflict, duplication, or dependency between them, flag it clearly and defer resolution to me rather than redesigning the approved goal set yourself.

Do not determine eligibility, placement, services, service minutes, accommodations, or modifications. Do not describe any drafted goal as finalized, approved, or team-adopted — every output is a draft requiring my review.

Produce the full Workflow 005 output package for each authorized goal area actually drafted, plus the Overall Summary, using the exact structure defined in Workflow 005.

Do not create or modify any file. Do not save a draft artifact unless I explicitly instruct you to after I've completed human review.
```

---

# Output Required From the LLM

For each authorized goal area with a draft actually produced:

1. Goal Area
2. Workflow 004 Direction
3. Documented Baseline / Current Performance
4. Draft Annual Goal
5. Goal Components (Condition; Observable/Measurable Behavior; Criterion; Timeline; Measurement Method)
6. Present-Levels Alignment
7. Evidence / Source Trace
8. District-Guidance Check
9. Human-Review Flags

For each authorized goal area where drafting is stopped, use the reduced Blocked-Goal Output Shape defined in `08_llm_workflows\005 - Draft Annual Goals.md` (Expected Output) instead of the full structure above.

Followed by one **Overall Summary** covering: goals drafted; goals for which no draft was required; goals blocked for insufficient evidence; potential goal areas not drafted because authorization was absent; and any evidence or program-status issues needing resolution.

The required content of each element is defined in `08_llm_workflows\005 - Draft Annual Goals.md` and is not repeated here.

---

# Human Review Before Use

- [ ] Verify every drafted goal traces to approved evidence and an explicit Workflow 004 direction — not an inferred authorization.
- [ ] Verify no goal area was drafted without your explicit authorization.
- [ ] Verify no Continue-disposition goal was rewritten without an explicit request.
- [ ] Verify no Consider-Discontinuation or possible-uncovered-need goal was drafted without separate explicit authorization.
- [ ] Verify no baseline, criterion, or progress data was fabricated, interpolated, or projected.
- [ ] Verify the annual target date is either correct or clearly flagged with the placeholder — never silently guessed.
- [ ] Verify no prohibited intervention/curriculum name appears in any drafted goal.
- [ ] Verify program/pathway status was not inferred from indirect clues.
- [ ] Verify no eligibility, placement, service, service-minute, accommodation, or modification determination appears anywhere in the output.
- [ ] If multiple goals were drafted, verify any flagged cross-goal conflict/duplication/dependency was left for your resolution, not silently redesigned.
- [ ] Verify each drafted goal's Condition, Observable/Measurable Behavior, Criterion, Timeline, and Measurement Method are appropriate, internally coherent, supported by documented baseline/current performance, and consistent with applicable district guidance.
- [ ] Manually revise before entering anything into SEIS.

---

# Save Draft Artifact Only After Review

If accepted as a draft artifact after human review, save to:

```
05_safe_output\<STUDENT_FOLDER>\drafts\<NUMERIC_PREFIX>_ANNUAL_GOALS_DRAFT_YYYY-MM-DD.md
```

Rules:

- Create only after case-manager approval.
- Never overwrite an existing draft without approval.
- Never commit to Git.
- Never replace the project profile.

---

# Stop Conditions

- No human-reviewed Workflow 004 output exists for this student.
- No human-reviewed Workflow 003 Present Levels exist for this student.
- Explicit drafting authorization is absent for a requested goal area.
- The Workflow 004 disposition for a requested goal area is Insufficient Evidence / Human Review.
- Baseline/current-performance evidence is insufficient to support a usable goal.
- Required source information is contradictory in a way that materially affects the draft.
- The requested draft would require guessing at student performance.
- The requested draft exceeds the approved Workflow 004 scope for that goal area.
- Program/pathway-dependent requirements cannot be confirmed and materially affect the requested goal structure.
