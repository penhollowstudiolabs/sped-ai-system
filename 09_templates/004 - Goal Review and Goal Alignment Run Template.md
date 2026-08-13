# Workflow 004 Run Template — Goal Review and Goal Alignment

**Workflow:** 004 — Goal Review and Goal Alignment
**Use For:** Controlled real-case use of Workflow 004
**Status:** Draft
**Last Updated:** 2026-08-13

---

# Purpose

This is a reusable launch prompt/checklist for running Workflow 004 on one student's full current goal set, using only approved de-identified safe-output files. It exists so a case manager can launch a Workflow 004 run without rewriting the workflow instructions each time. It is not a new workflow — it is a practical run sheet for `08_llm_workflows\004 - Goal Review and Goal Alignment.md`, which remains the controlling document for all behavior and safety rules.

The normal run reviews the student's **full current goal set together**. A single-goal review is an explicit exception, not the default path.

---

# Before You Start

- [ ] Confirm the student has a current, accepted project profile.
- [ ] Confirm the Present Levels you are providing are the **human-reviewed Workflow 003 output** (normal path). Using an unreviewed draft is permitted only as an explicit exception — see Production-Path Confirmation below.
- [ ] Confirm you are supplying **all current annual goals** (default), not a single goal, unless a single-goal review is intentionally requested.
- [ ] Confirm available approved goal-progress evidence for each goal.
- [ ] Confirm any newer approved document has already gone through Workflow 002.
- [ ] Confirm no original PDFs or identifying documents will be used.
- [ ] Confirm `DISTRICT_GUIDANCE.md` is available if you want district-guidance-based goal-construction analysis included.

**Production-Path Confirmation** (required only if Present Levels are not human-reviewed): I understand this run will be labeled `PROVISIONAL — NOT FOR ANNUAL IEP DECISION-MAKING`, and that this output cannot become the reviewed input to a future annual-goal drafting workflow without completing the normal human-review sequence. — [ ] Confirmed, proceed anyway.

---

# Required Files to Provide

```
05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md
<HUMAN-REVIEWED PRESENT LEVELS — Workflow 003 output (or an explicitly-labeled unreviewed draft, exception only)>
<CURRENT ANNUAL GOAL TEXT — all current goals by default, or a single goal only if explicitly requested>
05_safe_output\<STUDENT_FOLDER>\<RELEVANT_APPROVED_PROGRESS_EVIDENCE_DOCS>.md
08_llm_workflows\004 - Goal Review and Goal Alignment.md
```

Optional — include only what is actually relevant, not everything that exists:

```
02_assets\district_knowledge\DISTRICT_GUIDANCE.md
<PRIOR PRESENT LEVELS / PRIOR IEP MATERIAL / OLDER PROGRESS EVIDENCE / EVALUATION FINDINGS / APPROVED TEACHER, PARENT, OR STUDENT INPUT / TRANSITION INFORMATION / ACCOMMODATIONS OR INSTRUCTIONAL CONTEXT>
```

---

# Launch Prompt

Paste the following into an LLM project or chat, filling in the placeholders, after uploading the files listed above:

```
Run Workflow 004 — Goal Review and Goal Alignment (08_llm_workflows\004 - Goal Review and Goal Alignment.md) exactly as written.

Student folder: <STUDENT_FOLDER>
Numeric prefix: <NUMERIC_PREFIX>
Present Levels source: <PRESENT_LEVELS_SOURCE> — state explicitly whether this is the human-reviewed Workflow 003 output or an unreviewed draft.
Goals under review: <ALL_CURRENT_GOALS_OR_SINGLE_GOAL> — by default, all current annual goals; state explicitly if this is a single-goal review by exception.
Progress evidence provided: <LIST_OF_PROGRESS_EVIDENCE_DOCS>
Optional materials provided (if any): <LIST_OPTIONAL_INPUTS>

Use only the uploaded approved de-identified files. Do not use or assume access to any original PDF or identifying document.

Before analysis, perform the Source Readiness / Evidence Readiness Check.

If the Present Levels provided are not the human-reviewed Workflow 003 output, confirm with me that this is an intentional exception before proceeding. If confirmed, place this label prominently at the top of the entire output — do not soften or bury it:

PROVISIONAL — NOT FOR ANNUAL IEP DECISION-MAKING

This provisional output must not become the reviewed input to a future annual-goal drafting workflow without completing the normal human-review sequence (Workflow 003 human review → Workflow 004 → Workflow 004 human review).

If I have provided only a single goal rather than the full current goal set, state this note in the output:

Cross-goal alignment and uncovered-need analysis may be incomplete because only one goal was reviewed.

If the profile appears stale relative to available documents, stop and tell me to run Workflow 002 first — do not analyze.

Produce the full Workflow 004 output package: Review Context, Goal-by-Goal Review (for each goal), Cross-Goal Alignment Review, and Human Review Summary, using the exact structure and sub-elements defined in Workflow 004.

Use the Progress-Status Taxonomy and Goal-Disposition Taxonomy exactly as defined in Workflow 004. Use Insufficient Evidence rather than a confident-sounding guess whenever evidence is weak.

Every substantive student-specific conclusion must be traceable to an approved source. Missing evidence remains visible as missing evidence — do not treat absence of mention as proof a need has disappeared. Do not silently reconcile contradictory sources — surface the contradiction instead. Distinguish source facts from your own interpretations. Do not infer goal mastery solely from a course grade. Do not fabricate baselines, progress data, or quantitative findings.

If DISTRICT_GUIDANCE.md is provided, use its Section 3 (Goal-Writing Standards) as a professional/reference layer for Goal-Construction / Measurement Alignment analysis only — never as evidence of this student's performance. Cite only rules explicitly present in that file; do not invent or expand district requirements. Note that the district's Goal Quality Rubric is referenced in DISTRICT_GUIDANCE.md but its contents are not reproduced there, so you cannot evaluate goals against that rubric directly.

Do not draft, rewrite, or imply replacement goal language anywhere in the output. Do not recommend services, placement, accommodations, or modifications. Do not make eligibility determinations. Do not update the project profile or write to any system of record.

Do not create or modify any file. Do not save a draft artifact unless I explicitly instruct you to after I've completed human review.
```

---

# Output Required From the LLM

1. Review Context
2. Goal-by-Goal Review (repeated for each goal under review)
3. Cross-Goal Alignment Review
4. Human Review Summary

The required content of each section — including the per-goal sub-elements (Current Goal, Original Baseline / Need, Current Evidence, Progress Status, Present-Level Alignment, Goal-Construction / Measurement Alignment, Evidence-Supported Disposition for Human Review, Evidence / Source Trace, Uncertainty / Human Review Needed) — is defined in `08_llm_workflows\004 - Goal Review and Goal Alignment.md` and is not repeated here.

---

# Human Review Before Use

- [ ] Verify each Progress Status and Disposition against the actual source documents, not just this analysis.
- [ ] Verify no goal language was drafted or rewritten anywhere in the output.
- [ ] Verify no service, placement, accommodation, modification, or eligibility recommendation appears anywhere in the output.
- [ ] Verify contradictory evidence was surfaced, not silently resolved.
- [ ] Verify gaps and missing evidence remain visibly flagged, not smoothed over.
- [ ] If the `PROVISIONAL — NOT FOR ANNUAL IEP DECISION-MAKING` label is present, verify it is not treated as a finished, reviewed analysis.
- [ ] If this was a single-goal review, verify the incompleteness note is present.
- [ ] Verify Goal-Construction / Measurement Alignment cites only rules actually present in `DISTRICT_GUIDANCE.md`, and clearly separates district-guidance issues from student-evidence issues.
- [ ] Decide whether Workflow 004 itself needs revision before production acceptance.

---

# Save Draft Artifact Only After Review

If accepted as a draft artifact after human review, save to:

```
05_safe_output\<STUDENT_FOLDER>\drafts\<NUMERIC_PREFIX>_GOAL_REVIEW_DRAFT_YYYY-MM-DD.md
```

Rules:

- Create only after case-manager approval.
- Never overwrite an existing draft without approval.
- Never commit to Git.
- Never replace the project profile.

---

# Stop Conditions

- No current project profile exists.
- No existing goal(s) are provided to review.
- The profile appears stale relative to available approved documents.
- A newer approved source document has not gone through Workflow 002.
- Source documents are not de-identified, or student identity cannot be trusted.
- The requested output would require unsupported conclusions.
- Present Levels are not the human-reviewed Workflow 003 output, and the case manager has not explicitly confirmed this is an intentional exception.
