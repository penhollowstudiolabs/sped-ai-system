# Workflow 006 Run Template — Draft Goal Progress Reports

**Workflow:** 006 — Draft Goal Progress Reports
**Use For:** Controlled real-case use of Workflow 006
**Status:** Draft
**Last Updated:** 2026-08-13

---

# Purpose

This is a reusable launch prompt/checklist for running Workflow 006 on one student, for one explicitly named reporting period, using only approved de-identified safe-output files. It exists so a case manager can launch a Workflow 006 run without rereading the full workflow file each time. It is not a new workflow — it is a practical run sheet for `08_llm_workflows\006 - Draft Goal Progress Reports.md`, which remains the controlling document for all behavior and safety rules.

Workflow 006 reports **current progress status** for active annual goals during a routine reporting cycle. It does not decide whether a goal should continue, be revised, replaced, or discontinued — that determination belongs to Workflow 004. This run template cannot be used to produce a disposition, and any drafted progress comment that reads like one should be treated as a defect, not a usable output.

---

# Before You Start

- [ ] Confirm the student has a current, accepted project profile.
- [ ] Confirm the current IEP containing the active annual goal set is available.
- [ ] Decide and write down **exactly which reporting period** this run covers (e.g., "Progress Report 2"). Do not assume PR1/PR2/PR3 — state it explicitly.
- [ ] Decide whether this run covers the **full active annual goal set** (default) or an **explicitly named subset/single goal**.
- [ ] Confirm available approved progress-monitoring evidence exists for the named reporting period.
- [ ] Confirm any newer approved document has already gone through Workflow 002.
- [ ] Confirm no original PDFs or identifying documents will be used.

---

# Required Files

```
05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md
05_safe_output\<STUDENT_FOLDER>\<CURRENT IEP CONTAINING THE ACTIVE ANNUAL GOAL SET>.md
05_safe_output\<STUDENT_FOLDER>\<AVAILABLE APPROVED PROGRESS EVIDENCE FOR THE NAMED REPORTING PERIOD>.md
08_llm_workflows\006 - Draft Goal Progress Reports.md
```

---

# Optional Files

Include only what is actually relevant, not everything that exists:

```
<HUMAN-REVIEWED WORKFLOW 003 PRESENT LEVELS — optional contextual support, not required>
<PRIOR PROGRESS REPORTS — for continuity/context only>
<OTHER DIRECTLY RELEVANT APPROVED PROGRESS-MONITORING EVIDENCE>
02_assets\district_knowledge\DISTRICT_GUIDANCE.md
```

`DISTRICT_GUIDANCE.md` contains progress-report **scheduling/cadence** guidance only (alignment with grade-level reporting periods, required report counts) — it is not a substantive drafting dependency for this workflow the way it is for Workflows 003–005, and Workflow 006 must not invent progress-report language rules that aren't actually present in it.

---

# Reporting Target

Fill this in explicitly before launching — do not let the run assume any of these:

| Field | Value |
|---|---|
| Student folder | |
| Numeric prefix | |
| Reporting period (e.g., "Progress Report 2") | |
| Goal scope | Full active annual goal set (default) — or list the specific goal area(s) if requesting a subset/single-goal exception |

---

# Launch Prompt

Paste the following into an LLM project or chat, filling in the placeholders, after uploading the files listed above:

```
Run Workflow 006 — Draft Goal Progress Reports (08_llm_workflows\006 - Draft Goal Progress Reports.md) exactly as written.

Student folder: <STUDENT_FOLDER>
Numeric prefix: <NUMERIC_PREFIX>
Reporting period for this run: <REPORTING_PERIOD> — do not assume this; use exactly what I stated.
Goal scope: <FULL ACTIVE GOAL SET, OR LIST OF SPECIFIC GOAL AREA(S)>

Use only the uploaded approved de-identified files. Do not use or assume access to any original PDF or identifying document.

Before drafting, perform the Source Readiness / Profile Currency Check. If the profile appears stale relative to available approved documents, stop and tell me to run Workflow 002 first — do not draft.

Before drafting a substantive progress comment for any goal, perform the Reporting-Period Validity Check. If the named reporting period has not yet occurred, does not exist for a goal's reporting structure, cannot be verified from the uploaded source documents, or conflicts with the documented reporting cadence, do not proceed as an ordinary missing-data case — flag the reporting-period target itself as unverified/invalid, state the actual reporting structure found in the source documents, and ask me to confirm the intended period before drafting that goal. Never invent a PR1/PR2/PR3 slot or a reporting date to fill the gap.

Use the Workflow 004 Progress-Status Taxonomy only (Achieved/Appears Achieved, Substantial Progress, Partial Progress, Limited or No Demonstrated Progress, Regression/Material Change, Insufficient Evidence). Progress Status is not a Workflow 004 disposition — never output or imply Continue, Continue with Revision, Replace, or Consider Discontinuation, and never recommend any of those actions.

Before calculating or classifying progress for any goal, verify that the baseline, current evidence, and criterion are genuinely comparable — same task, response requirement, scoring rule, unit, measurement method, and definition of success. If the reporting-period evidence differs from the annual goal's own stated baseline/criterion in any of those ways (including data collected against a short-term objective rather than the annual goal itself), do not compute a change or proportion, do not treat the measures as equivalent, and do not assign a Progress Status as though comparable evidence exists. Preserve the available evidence separately and flag the mismatch clearly.

Where data is genuinely comparable, only simple, transparent calculations are permitted (e.g., percentage-point change, fraction change, proportion of required gain achieved). Never interpolate missing data, extrapolate a trend, average mismatched measures, convert a qualitative comment into a number, treat a blank field as zero movement, or classify progress solely by arithmetic.

Distinguish Case A from Case B when evidence is missing or insufficient:
- Case A — the reporting period has occurred (or should reasonably have data by now), but the available evidence is blank, absent, non-comparable, or otherwise insufficient. Insufficient Evidence may be an appropriate Progress Status here.
- Case B — the reporting period has not yet occurred for this goal, or meaningful evidence is not yet reasonably expected (e.g., the goal was just adopted). Do not force Insufficient Evidence here and do not imply I failed to collect data that was never expected to exist yet — omit Progress Status or mark it "Not Yet Applicable — Reporting Period Not Yet Reached" (this is a status-field marker, not a new taxonomy category).

When a substantive progress comment cannot responsibly be drafted for a goal (Case A, Case B, an unverified reporting-period target, or a non-comparable-evidence case), use the reduced output structure (Goal Area, Current Annual Goal, Baseline, Reporting Period, Available Evidence, Evidence Gap / Reporting Stop Reason, Evidence / Source Trace, Human-Review Flags) instead of the standard structure, and mark the Draft Progress Report Comment field "PROGRESS COMMENT NOT DRAFTED — INSUFFICIENT OR NON-COMPARABLE EVIDENCE FOR THIS REPORTING PERIOD" (or equivalent) rather than forcing a narrative. Do not produce Goal Components or any other Workflow 005-style construction fields anywhere in this run.

If only short-term-objective-level evidence exists for a goal, report it explicitly as STO-level evidence, apply the same comparability safeguard to it, and do not convert it into or treat it as the annual goal's own measurement structure.

Surface sensitive clinical, mental-health, safety, self-harm, threat, abuse, or medical-risk content only if it is directly relevant to the active goal under review, supported by current approved evidence for this reporting period, and necessary to accurately report progress. Do not convert unresolved historical sensitive information into a current-status claim. Otherwise, keep it out of the progress comment and raise any relevant uncertainty as a Human-Review Flag instead.

Never infer program/pathway status (e.g., CAA vs. non-CAA) from credit counts, diploma language, course patterns, age, modified curriculum, Pass/Fail grading, or other indirect evidence. If not directly confirmed in an approved source, and short-term-objective interpretation depends on it, state exactly: "Program/pathway status is not confirmed from available approved sources; short-term-objective requirements require human verification."

Do not rewrite the annual goal, propose a new goal, recommend continuation/revision/replacement/discontinuation, recommend services/placement/accommodations/modifications/eligibility/program changes, infer an instructional/motivational/disability-related cause not directly supported, evaluate goal construction against district guidance, or apply Workflow 004's goal-revision practice norm as a recommendation. A measurement mismatch may be noted because it affects evidence usability, but must never become a construction critique or disposition-style recommendation.

Do not run or simulate a Workflow 004 goal review, and do not treat this run — or an accumulation of runs — as satisfying Workflow 004's role.

Produce the full Workflow 006 output package for each goal in scope, using the exact structure defined in Workflow 006.

Do not create or modify any file. Do not save a draft artifact unless I explicitly instruct you to after I've completed human review.
```

---

# Output Required

For each goal in scope with usable, comparable evidence:

1. Goal Area
2. Current Annual Goal
3. Baseline
4. Reporting Period
5. Current Evidence
6. Progress Status
7. Draft Progress Report Comment
8. Evidence / Source Trace
9. Missing or Non-Comparable Evidence
10. Human-Review Flags

For each goal where a substantive report cannot responsibly be produced (Case A, Case B, an unverified reporting-period target, or non-comparable evidence), use the reduced structure instead:

1. Goal Area
2. Current Annual Goal
3. Baseline
4. Reporting Period
5. Available Evidence
6. Evidence Gap / Reporting Stop Reason
7. Evidence / Source Trace
8. Human-Review Flags

The required content of each element is defined in `08_llm_workflows\006 - Draft Goal Progress Reports.md` and is not repeated here.

---

# Human Review Before Use

- [ ] Verify the reporting period used matches what I actually requested.
- [ ] Verify the active goal set (or requested subset) is correct and complete.
- [ ] Verify the evidence used is current for the stated reporting period.
- [ ] Verify any baseline/current/criterion comparison used genuinely comparable measures — not data flagged as non-comparable.
- [ ] Verify any percentage or gain calculation is arithmetically correct and based only on same-construct data.
- [ ] Verify missing or blank data was preserved as missing, not treated as zero movement or filled in.
- [ ] Verify the Progress Status assigned (or Case A/Case B handling) is professionally reasonable given the actual evidence.
- [ ] Verify no disposition-style recommendation (Continue, Continue with Revision, Replace, Consider Discontinuation) appears anywhere.
- [ ] Verify no unsupported instructional, motivational, or disability-related cause was introduced.
- [ ] Verify sensitive content, if present at all, was handled per the sensitive-content safeguard and not narrated as current or resolved without confirmation.
- [ ] Verify program/pathway status was not inferred from indirect clues.
- [ ] Manually revise final wording before entering anything into SEIS.

---

# Save Draft Artifact Only After Review

If accepted as a draft artifact after human review, save to:

```
05_safe_output\<STUDENT_FOLDER>\drafts\<NUMERIC_PREFIX>_GOAL_PROGRESS_DRAFT_<REPORTING_PERIOD>_YYYY-MM-DD.md
```

Examples:

```
05_safe_output\STUDENT_0007\drafts\0007_GOAL_PROGRESS_DRAFT_PR1_2026-08-13.md
05_safe_output\STUDENT_0007\drafts\0007_GOAL_PROGRESS_DRAFT_PR2_2026-11-06.md
```

Rules:

- Create only after case-manager approval.
- Never overwrite an existing reviewed draft without approval. Because filenames are period-specific, drafts for different reporting periods naturally coexist without collision.
- Never commit to Git.
- Never replace the project profile.

---

# Stop Conditions

- No current project profile exists.
- No current IEP with an active goal set is provided.
- The reporting period has not been explicitly named.
- The named reporting period is unverified/invalid (has not yet occurred, does not exist for this goal's reporting structure, cannot be verified from source documents, or conflicts with the documented reporting cadence) and has not been explicitly confirmed.
- The profile appears stale relative to available approved documents.
- A newer approved source document has not gone through Workflow 002.
- The requested output would require a disposition decision, goal rewrite, or construction-quality judgment — that belongs to Workflow 004 or Workflow 005, not this run.
- The requested output would require conclusions the evidence does not support.
- Sensitive clinical/safety content requires a current-status judgment not supported by available records.
