# **Workflow 004 — Goal Review and Goal Alignment**

**Version:** 0.1
**Status:** Draft
**Last Updated:** 2026-08-13

---

# Purpose

Evaluate a student's existing annual IEP goals against the current reviewed Present Levels, documented goal-progress evidence, the current approved student profile, relevant approved source material, and applicable district guidance.

This is an **analytical, decision-support workflow**, not a goal-writing workflow. It answers:

1. What does the documented evidence show about progress on the existing goal?
2. Does the underlying need addressed by the goal remain evident in the current Present Levels?
3. Does the existing goal remain reasonably aligned with the student's current need?
4. Are there problems with the existing goal's baseline, condition, target skill, measurement method, criterion, or relationship to the available evidence?
5. What disposition should the human reviewer or IEP team consider?

Output is advisory only. Nothing produced by this workflow is written to the student's project profile, to SEIS, or to any system of record. This workflow does not draft new goal language, rewrite an existing goal into replacement language, or make final IEP-team decisions.

This workflow sits between Present Levels drafting and future annual-goal drafting:

`Workflow 003 — Draft Present Levels` → **`Workflow 004 — Goal Review / Goal Alignment`** → Human Review Gate → future annual-goal drafting workflow (not yet built)

---

# When to Use

- Preparing for an upcoming IEP where a review of existing goals is needed before any new goal is considered.
- A current, accepted student project profile exists.
- Current Present Levels are available — ideally the human-reviewed output of Workflow 003.
- At least one existing annual goal, with available progress evidence, needs evaluation.

---

# When Not to Use

- The task is drafting or rewriting annual goal language — that belongs to a future annual-goal drafting workflow, not this one (see Relationship to Future Annual-Goal Drafting Workflow).
- No project profile exists for this student — run Workflow 001 first.
- Newer approved documents exist for this student but have not yet gone through Workflow 002.
- The task is determining eligibility, placement, services, service minutes, accommodations, or modifications — out of scope for this workflow.
- The task is finalizing an IEP-team decision without human review.
- Source identity or student identity cannot be trusted (e.g., unclear whether an uploaded document belongs to this student).

---

# Explicit Non-Goals

Workflow 004 must not:

- Draft new annual goals.
- Rewrite an existing goal into replacement language.
- Make eligibility determinations.
- Determine placement.
- Determine services or service minutes.
- Determine accommodations or modifications.
- Manufacture baseline data.
- Manufacture progress data.
- Infer mastery from undocumented information.
- Treat lack of documentation as proof that a need does not exist.
- Silently reconcile contradictory source information.
- Make final IEP-team decisions.
- Write directly into an IEP system.
- Alter any source document.

If the analysis indicates that a goal should probably change, this workflow describes *why* review or revision should be considered — it does not write the replacement goal.

---

# Required Inputs

1. **Current approved student project profile:**

   `05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md`

2. **Current, human-reviewed Present Levels.** For the normal production path, this must be the human-reviewed output of Workflow 003. An unreviewed Present Levels draft is **not** equivalent to the reviewed artifact and must never be substituted for it silently.

   Running this workflow against an unreviewed Present Levels draft is permitted only as an explicit, intentionally requested exception (e.g., preliminary or testing analysis) — see Source Readiness / Evidence Readiness Check for the required labeling and constraints.

3. **Existing annual goals — the full current set, by default.** The normal Workflow 004 run reviews all of a student's current annual goals together, since cross-goal alignment and uncovered-need analysis depend on seeing the whole set. Reviewing a single goal in isolation is permitted only when explicitly requested by the case manager; when that happens, the output must state that cross-goal alignment and uncovered-need analysis are incomplete for that run (see Cross-Goal Alignment Review).

   For each goal under review, include as much of the following as is documented:
   - Baseline
   - Condition/context
   - Target skill or behavior
   - Criterion
   - Measurement method
   - Target date or annual period

   Missing components must remain visibly missing — do not infer or fill them in.

4. **Available documented progress evidence**, e.g., approved safe-output versions of goal progress reports, progress-monitoring data, assessment results, work-sample summaries, documented teacher observations, previous progress summaries, or other student-specific evidence relevant to a goal. Uneven evidence across goals is expected and allowed; missing evidence must remain visible as missing evidence, not treated as absence of need.

---

# Optional Inputs

- Prior Present Levels.
- Prior annual IEP information.
- Older goal-progress evidence.
- Relevant evaluation findings.
- Approved teacher input.
- Approved parent input.
- Approved student input.
- Transition information, when directly relevant to a goal under review.
- Accommodations or instructional context needed to interpret performance.
- `02_assets\district_knowledge\DISTRICT_GUIDANCE.md`.

District guidance functions as a professional/reference layer for evaluating goal quality and construction. It must never be treated as evidence of this individual student's performance.

---

# Local Draft Artifact Convention

If the case manager chooses to save the analysis locally, use:

`05_safe_output\<STUDENT_FOLDER>\drafts\<NUMERIC_PREFIX>_GOAL_REVIEW_DRAFT_YYYY-MM-DD.md`

Example: `05_safe_output\STUDENT_0014\drafts\0014_GOAL_REVIEW_DRAFT_2026-08-13.md`

Rules:

- Create the `drafts\` folder if it does not already exist.
- Never commit drafts to Git — this file remains local and gitignored, consistent with all other student case artifacts.
- Never overwrite an existing draft without case-manager approval.
- This draft does not replace, update, or modify the project profile in any way.
- No `profile_history` backup step is required for this workflow, because the project profile itself is never replaced.

---

# Step-by-Step Procedure

1. Locate the current accepted project profile for this student.
2. Locate the current Present Levels to be used, and confirm whether they are the human-reviewed Workflow 003 output. If not, confirm with the case manager that this is an intentional exception before proceeding (see Source Readiness / Evidence Readiness Check).
3. Gather the existing annual goal set — all current goals by default, or a single goal only if explicitly requested — and whatever measurable components are documented for each.
4. Gather available documented progress evidence for each goal.
5. Run the Source Readiness / Evidence Readiness Check (below).
6. If the profile is stale relative to available documents, stop and direct the case manager to run Workflow 002 first.
7. If the Present Levels being used are not the human-reviewed Workflow 003 output, apply the **PROVISIONAL — NOT FOR ANNUAL IEP DECISION-MAKING** label required in Source Readiness / Evidence Readiness Check rather than silently treating them as final. If only a single goal was provided, apply the single-goal incompleteness note.
8. Analyze each goal individually (see Goal-by-Goal Review, under Expected Output).
9. Produce the Cross-Goal Alignment Review.
10. Produce the Human Review Summary.
11. Human review (see Human Review Requirements).
12. Save the draft artifact only if the case manager accepts it, using the Local Draft Artifact Convention above.
13. Do not update the project profile, write goal language, or make an IEP-team decision at any point in this process.

---

# Source Readiness / Evidence Readiness Check

Before analysis, explicitly verify:

- The project profile exists at the expected path and has the expected structure.
- The Present Levels being used are identified by source and dated, with explicit confirmation of whether they are the human-reviewed Workflow 003 output.
- Whether this run is reviewing the full current goal set (default) or a single goal by explicit request.
- The existing goal(s) under review are identified, along with which measurable components (baseline, condition, target skill, criterion, measurement method, target date) are documented versus missing for each.
- Available progress evidence is identified per goal; note explicitly where evidence is thin, absent, or contradictory.
- `DISTRICT_GUIDANCE.md` availability is noted if it will be used as a reference layer.
- No newer approved document in `05_safe_output` for this student appears to sit outside what the profile reflects.

**Present Levels review status.** For the normal production path, the Present Levels used must be the human-reviewed Workflow 003 output. If they are not, this workflow may proceed **only** as an explicit, intentionally requested exception (e.g., preliminary or testing analysis) — confirm with the case manager that this is intentional before proceeding, and attach this label prominently at the top of the entire output:

> **PROVISIONAL — NOT FOR ANNUAL IEP DECISION-MAKING**
> This analysis was run against Present Levels that have not completed Workflow 003 human review. It must not be used to inform IEP-team decisions, and it must not become the reviewed input to a future annual-goal drafting workflow without the normal human-review sequence (Workflow 003 human review → Workflow 004 → Workflow 004 human review) being completed first.

**Goal-set scope.** If only a single goal is provided rather than the full current goal set, attach this note to the output:

> **Single-goal review — cross-goal alignment and uncovered-need analysis are incomplete for this run.**

If the profile appears stale relative to available documents, stop. Do not analyze. Direct the case manager to run Workflow 002 first.

---

# Progress-Status Taxonomy

Use this controlled taxonomy for each goal, while preserving important original source terminology where relevant. Avoid false precision — if the evidence cannot confidently support one of the more specific categories, use **Insufficient Evidence**.

- **Achieved / Appears Achieved**
- **Substantial Progress**
- **Partial Progress**
- **Limited or No Demonstrated Progress**
- **Regression / Material Change in Performance**
- **Insufficient Evidence**

**Interpretive heuristic (Substantial vs. Partial Progress).** These anchors exist to improve consistency across runs — they are not a formula, and classification remains a professional, evidence-based judgment:

- **Substantial Progress** may generally be considered when the student has achieved more than roughly half of the needed gain toward criterion and the available evidence shows a reasonably consistent positive trend.
- **Partial Progress** may generally be considered when some measurable gain is documented but the student has achieved less than roughly half of the needed gain, the trend is inconsistent, or the evidence does not otherwise support a stronger classification.

Do not classify solely from arithmetic. Evidence quality, number of data points, consistency, context, and goal structure still matter, and a percentage-of-needed-gain calculation is not required for every goal. If current status cannot be responsibly determined from the available evidence, use **Insufficient Evidence** rather than forcing a classification — and never interpolate or project a missing data point to arrive at one.

---

# Goal-Disposition Taxonomy

These are advisory, decision-support labels — not final IEP-team decisions:

- **Continue**
- **Continue with Revision**
- **Replace**
- **Consider Discontinuation**
- **Insufficient Evidence / Human Review**

Use appropriately cautious language when presenting a disposition, e.g., "evidence supports consideration of...", "current evidence suggests...", "requires human review..." — never present a disposition as an authoritative determination.

---

# LLM Prompt Structure

Use the uploaded project profile, current Present Levels, existing goal language, available progress evidence, and (if provided) `DISTRICT_GUIDANCE.md` to produce the output package described in Expected Output.

For every substantive student-specific conclusion, distinguish among:

1. **Source fact** — directly documented in approved material.
2. **Evidence-based interpretation** — a reasonable conclusion derived from identified evidence.
3. **Insufficient or contradictory evidence** — the available sources do not support a reliable conclusion.
4. **Professional decision required** — the issue exceeds the authority of this workflow.

Rules:

- Never invent facts. Use only what is in the uploaded profile, Present Levels, goal language, and evidence documents.
- Never invent missing baseline or progress data.
- Never convert an anecdote into quantitative data.
- Never infer goal mastery solely from a course grade.
- Never infer that a need has disappeared solely because it is not mentioned in one source.
- Never silently resolve contradictory evidence — surface the contradiction instead.
- Current Present Levels may establish current need but do not automatically establish goal attainment; do not conflate the two.
- District guidance may inform evaluation of goal quality and construction but cannot override individualized student evidence.
- When evidence is weak, the strength of the stated conclusion must weaken accordingly — use **Insufficient Evidence** rather than a confident-sounding guess.
- Preserve enough source identification that the human reviewer can return to the underlying approved Markdown and verify the analysis efficiently.
- Do not draft or rewrite goal language at any point, even when a goal's disposition points toward revision or replacement.
- Do not recommend services, placement, accommodations, or modifications.
- Do not make eligibility determinations.
- If the Present Levels provided are not the human-reviewed Workflow 003 output, apply the **PROVISIONAL — NOT FOR ANNUAL IEP DECISION-MAKING** label exactly as specified in Source Readiness / Evidence Readiness Check, at the top of the output. Do not omit, soften, or bury this label.
- If only one goal is provided, apply the single-goal incompleteness note and do not attempt full cross-goal synthesis as though the complete current goal set were available.
- When evaluating goal construction against `DISTRICT_GUIDANCE.md`, cite the specific rule being applied. Do not apply a district-guidance rule that is not explicitly present in the file, and do not expand district requirements beyond what is written there.
- Never infer a student's program/pathway status (e.g., CAA vs. non-CAA) from indirect clues such as credit counts, diploma language, course patterns, age, or grade. Use only a direct, explicit statement in an approved source. When pathway status is not directly confirmed, state exactly: "Program/pathway status is not confirmed from available approved sources; short-term-objective requirements require human verification." This applies wherever this workflow addresses missing program-status information, not only in the district-guidance construction check.

---

# Expected Output

### Review Context

- Materials reviewed (profile, Present Levels, goals, evidence documents).
- Current Present Levels used, and their review status (human-reviewed vs. provisional).
- Goals under review.
- Major evidence limitations.
- Any source conflicts affecting interpretation.

### Goal-by-Goal Review

Repeat the following structure for each existing goal:

- **Current Goal** — preserve or precisely identify the existing goal language as documented. Do not rewrite it.
- **Original Baseline / Need** — summarize the documented baseline or need the goal was designed to address. Do not invent missing baseline information; state explicitly if it is not documented.
- **Current Evidence** — summarize only the documented evidence relevant to this goal.
- **Progress Status** — assign a category from the Progress-Status Taxonomy when supported; preserve important original source terminology alongside it.
- **Present-Level Alignment** — analyze whether the current Present Levels still demonstrate the underlying skill or functional need the goal addresses.
- **Goal-Construction / Measurement Alignment** — evaluate the existing goal's construction against two distinct lenses, and keep them clearly separated in the output:

  **(a) Applicable district guidance** (`DISTRICT_GUIDANCE.md`, Section 3 — Goal-Writing Standards), where supported:
  - Does the goal include the four required components — condition, an observable/measurable behavior, a criterion, and a timeline (one year, aligned to the IEP date)?
  - Does the goal connect directly to a challenge documented in present levels, as district guidance requires?
  - Does the goal name a specific intervention or curriculum in the goal text? District guidance prohibits this in both the Goals and Services sections — broad description of the need is required instead, with parenthetical examples permitted.
  - If the goal references supplemental materials (e.g., a word list or rubric), are they included in the goal text or paginated within the IEP, as district guidance requires?
  - If short-term objectives are documented, are they present when the student's program requires them (e.g., CAA pathway)? Program/pathway status must be based only on direct approved source documentation (e.g., an explicit eligibility or program statement) — never inferred from credit counts, diploma language, course patterns, age, grade, or other indirect clues. If pathway status is not directly confirmed in available sources, state exactly: "Program/pathway status is not confirmed from available approved sources; short-term-objective requirements require human verification." Do not make a pathway determination.
  - District guidance also references an IUSD Goal Quality Rubric that is not reproduced in `DISTRICT_GUIDANCE.md`. This workflow cannot evaluate a goal against that rubric directly and must not invent its contents — note this as a known evaluation gap when relevant.

  **(b) Student-specific evidence issues**, identified only when supported by this student's own documented record: baseline no longer reflects current functioning; measurement method does not match the target skill; criterion appears disconnected from current evidence; the goal combines multiple skills in a way that makes progress difficult to interpret; available progress evidence does not measure what the goal says should be measured; goal language is ambiguous; or current student need has shifted materially.

  District-guidance alignment issues (a) describe construction against district expectations and are not evidence of this student's performance. Student-evidence issues (b) come only from this student's own documented record. Do not blend the two into a single unlabeled statement, and do not rewrite the goal.
- **Evidence-Supported Disposition for Human Review** — one category from the Goal-Disposition Taxonomy, with concise reasoning grounded in this student's evidence. Where relevant, note — without treating it as determinative — that district guidance describes goal revision as expected practice when a student is not making progress aligned with grade reporting periods, and that a goal should not simply be continued without embedding additional supports or scaffolding if expected progress was not made. This is a district practice norm, not a student-specific finding, and does not replace the evidence-based disposition.
- **Evidence / Source Trace** — identify the approved source material supporting the analysis.
- **Uncertainty / Human Review Needed** — explicitly identify unresolved questions, missing evidence, contradictory evidence, or decisions that require professional judgment.

### Cross-Goal Alignment Review

After the individual goal analyses, synthesize across all goals, identifying only what is supported by the evidence:

- Current needs with corresponding existing goals.
- Current needs that appear to lack a corresponding goal.
- Goals whose underlying need is no longer evident in current information.
- Possible duplication or overlap among goals.
- Areas where evidence is too limited for responsible review.

This section identifies gaps and alignment issues — it does not generate replacement goals.

### Human Review Summary

A concise closing section identifying:

- Goals that appear reasonably aligned.
- Goals requiring substantive review.
- Potential goal gaps.
- Evidence deficiencies that should be resolved.
- Issues that should be considered before any future annual-goal drafting workflow is run.

No new goal language may appear anywhere in this section.

---

# Human Review Requirements

Workflow 004 output remains advisory until reviewed by a human. The human reviewer must be able to confirm, reject, or modify:

- The interpretation of progress for each goal.
- Whether the underlying need remains current.
- The proposed goal disposition.
- Identified goal gaps.
- The interpretation of contradictory or incomplete evidence.

- The case manager must read the full analysis before using it for any purpose.
- Verify each Progress Status and Disposition against the actual source documents, not just this analysis.
- Verify that no goal language was drafted or rewritten anywhere in the output.
- Verify that no service, placement, accommodation, modification, or eligibility recommendation appears anywhere in the output.
- Verify that contradictory evidence was surfaced, not silently resolved.
- Verify that gaps and missing evidence remain visibly flagged, not smoothed over.
- If the **PROVISIONAL — NOT FOR ANNUAL IEP DECISION-MAKING** label is present, verify it is not mistaken for, or promoted to, a fully reviewed analysis without completing the normal Workflow 003 human-review → Workflow 004 → Workflow 004 human-review sequence.
- Verify whether this run reviewed the full current goal set or a single goal by exception, and that the corresponding note is present if single-goal.
- Verify that Goal-Construction / Measurement Alignment cites only district-guidance rules actually present in `DISTRICT_GUIDANCE.md`, and clearly separates them from student-evidence-based issues.

**Durable architectural rule:** a future annual-goal drafting workflow should consume Workflow 004 output only after this Goal Review / Goal Alignment analysis has been human reviewed. Workflow 004 output must never feed directly into goal drafting without an intervening human-review step. Output labeled **PROVISIONAL — NOT FOR ANNUAL IEP DECISION-MAKING** must never become the reviewed input to a future annual-goal drafting workflow until the normal sequence (Workflow 003 human review → Workflow 004 → Workflow 004 human review) has been completed.

---

# Relationship to Workflow 000

Workflow 000 creates `DISTRICT_GUIDANCE.md`. Workflow 004 uses Section 3 (Goal-Writing Standards) as a reference layer for evaluating goal construction — required goal components, the present-levels connection requirement, the prohibition on naming specific interventions/curricula, supplemental-material pagination requirements, and district goal-revision practice norms. `DISTRICT_GUIDANCE.md` never functions as evidence of this individual student's performance, and this workflow only applies rules explicitly present in that file — it does not infer or expand district requirements beyond what is written there.

---

# Relationship to Workflow 001

Workflow 001 creates the project profile this workflow reads. Workflow 004 does not run in place of Workflow 001 and does not initialize a project.

---

# Relationship to Workflow 002

Workflow 002 keeps the project profile current. Workflow 004 must stop if the profile is stale relative to available documents and direct the case manager to run Workflow 002 first, rather than analyzing against outdated information.

---

# Relationship to Workflow 003

Workflow 004 consumes the result of Workflow 003 rather than independently reconstructing Present Levels. It prefers the human-reviewed output of Workflow 003; if only a provisional (not yet human-reviewed) draft is available, Workflow 004 must label its own output as provisional accordingly (see Source Readiness / Evidence Readiness Check).

---

# Relationship to Future Annual-Goal Drafting Workflow

Workflow 004 is a decision-support step that precedes a future annual-goal drafting workflow (not yet implemented). Workflow 004 identifies goal gaps and evidence-supported dispositions but does not draft or rewrite any goal language. A future annual-goal drafting workflow should treat Workflow 004's output as an input only after it has completed human review — never as an automatic pipeline from analysis to drafted goal language.

---

# Failure / Stop Conditions

Stop and do not proceed if any of the following are true:

- No project profile exists for this student.
- No existing goal(s) are provided to review.
- The profile appears stale relative to available approved documents.
- A newly approved document exists that has not yet gone through Workflow 002.
- Uploaded source documents contain identifiers or otherwise are not approved/de-identified.
- There is a mismatch between the source documents' apparent student identity and the profile's student identity.
- The requested output would require conclusions the evidence does not support.
- The user asks this workflow to draft, rewrite, or finalize goal language.
- The user asks this workflow to determine eligibility, placement, services, service minutes, accommodations, or modifications.
- Evidence for a goal is so limited or contradictory that any disposition beyond **Insufficient Evidence / Human Review** would require guessing.
- Present Levels that are not the human-reviewed Workflow 003 output are being used, and the case manager has not explicitly confirmed this is an intentional exception. Stop and ask for confirmation rather than silently proceeding under the provisional label.

---

# Quality Check

Before considering the output ready for human review, verify that:

- The Source Readiness / Evidence Readiness Check was completed.
- If Present Levels are not the human-reviewed Workflow 003 output, the **PROVISIONAL — NOT FOR ANNUAL IEP DECISION-MAKING** label is present, accurate, and prominent at the top of the output — not buried.
- If this run reviewed a single goal rather than the full current set, the single-goal incompleteness note is present.
- Every goal under review has a complete Goal-by-Goal Review section.
- No goal language was drafted, rewritten, or implied as replacement text anywhere in the output.
- No service, placement, accommodation, modification, or eligibility recommendation appears anywhere in the output.
- Progress Status and Disposition labels are used only where evidence supports them; **Insufficient Evidence** is used elsewhere.
- Contradictory evidence is surfaced explicitly, not silently resolved.
- Goal-Construction / Measurement Alignment clearly separates district-guidance-based construction issues from student-evidence-based issues, and cites only rules actually present in `DISTRICT_GUIDANCE.md`.
- The Cross-Goal Alignment Review and Human Review Summary contain no new goal language.
- Source traceability is sufficient for a human reviewer to verify each conclusion against the underlying approved Markdown.
