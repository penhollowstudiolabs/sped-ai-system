# **Workflow 005 — Draft Annual Goals**

**Version:** 0.1
**Status:** Draft
**Last Updated:** 2026-08-13

---

# Purpose

Generate evidence-grounded draft annual-goal language for goal areas that have already been reviewed through Workflow 004 (Goal Review / Goal Alignment), human-reviewed, and explicitly approved by the case manager for drafting.

This is a **constrained drafting workflow**. It does not decide which goals should exist — that determination belongs to Workflow 004 and the human reviewer. Workflow 005 converts an already-approved drafting decision into measurable, evidence-grounded draft goal language. Output remains draft language only; the case manager must review, revise, and manually enter any final language into SEIS. Nothing produced by this workflow is written to the student's project profile, to SEIS, or to any system of record.

Workflow 005 is the last step before human finalization in this sequence:

`Workflow 003 — Draft Present Levels` → human-reviewed Present Levels → `Workflow 004 — Goal Review / Goal Alignment` → human-reviewed Workflow 004 output → explicit case-manager approval of which goal areas require drafting → **`Workflow 005 — Draft Annual Goals`** → human review

---

# When to Use

- A human-reviewed Workflow 004 analysis exists for this student.
- The case manager has explicitly identified which goal area(s), from that reviewed analysis, are authorized for drafting.
- Current, human-reviewed Present Levels are available to ground the draft.

---

# When Not to Use

- No human-reviewed Workflow 004 output exists for this student — run Workflow 004 first.
- The case manager has not yet explicitly authorized which goal area(s) to draft — obtain that authorization first; do not infer it from a Workflow 004 disposition alone.
- The task is re-deciding whether a goal should be continued, revised, replaced, or discontinued — that is Workflow 004's role, not this one.
- The task is determining eligibility, placement, services, service minutes, accommodations, or modifications — out of scope for this workflow.
- The task is finalizing SEIS-ready language without human review.
- Source identity or student identity cannot be trusted.

---

# Explicit Non-Goals

Workflow 005 must not:

- Decide which annual goals should exist.
- Independently add new goal areas.
- Discontinue goals.
- Reinterpret or override Workflow 004 dispositions.
- Conduct a second Goal Review / Goal Alignment analysis.
- Make eligibility decisions.
- Determine services.
- Determine service minutes.
- Determine placement.
- Determine accommodations or modifications.
- Make final IEP-team decisions.
- Fabricate baseline data.
- Fabricate progress data.
- Estimate missing measurements.
- Interpolate or project missing progress data.
- Infer mastery from grades alone.
- Infer a student need solely from generic disability characteristics.
- Invent district requirements.
- Invent the contents of the unreproduced IUSD Goal Quality Rubric.
- Determine program/pathway status from indirect evidence.
- Name prohibited curricula or interventions in goal text.
- Finalize SEIS language without human review.
- Modify source documents or the student profile.

---

# Required Inputs

1. **Human-reviewed Workflow 004 output.** This is the controlling analysis for which goals require drafting. An unreviewed or provisional Workflow 004 output (i.e., anything still carrying a `PROVISIONAL — NOT FOR ANNUAL IEP DECISION-MAKING` label, or that has not otherwise been confirmed as human-reviewed) must not be accepted as a normal production input — see Failure / Stop Conditions.

2. **Human-reviewed Workflow 003 Present Levels.** Used to establish current need and present functioning. Workflow 005 must not independently reconstruct Present Levels from raw source documents — it reads the reviewed Present Levels artifact, and only turns to raw source documents when explicit source verification is needed for a specific baseline or evidence point (see Baseline Rules).

3. **Explicit human drafting direction.** The case manager must explicitly identify which goal area(s) are authorized for drafting in this run. This authorization does not require a separate artifact or approval file — the explicit Workflow 005 run/instruction itself is sufficient, provided it: identifies the goal area(s) authorized for drafting; is consistent with the human-reviewed Workflow 004 output; and is preserved in the Workflow 005 output under Workflow 004 Direction (see Expected Output). The human-reviewed Workflow 004 artifact remains the analytical evidence base; the run instruction is the drafting authorization layered on top of it. Workflow 005 must not infer drafting authorization merely because Workflow 004 identified a possible uncovered need, a possible revision, or a possible discontinuation — a Workflow 004 finding is not itself drafting authorization.

4. **Current approved student project profile:**

   `05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md`

5. **Relevant current goal language and progress evidence**, as needed to preserve continuity and establish baseline/current performance for each authorized goal area.

6. **District guidance foundation:**

   `02_assets\district_knowledge\DISTRICT_GUIDANCE.md`

   Used as the goal-construction/reference layer only — never as evidence of this student's performance.

---

# Optional Inputs

- Prior goal language.
- Older progress evidence.
- Relevant evaluation findings.
- Approved teacher input.
- Approved parent input.
- Approved student input.
- Transition information.
- Accommodations or instructional context needed to interpret performance.
- Supplemental materials (e.g., a word list or rubric), when directly relevant and approved.

Do not require optional inputs merely because they exist.

---

# Local Draft Artifact Convention

If the case manager chooses to save the draft locally, use:

`05_safe_output\<STUDENT_FOLDER>\drafts\<NUMERIC_PREFIX>_ANNUAL_GOALS_DRAFT_YYYY-MM-DD.md`

Example: `05_safe_output\STUDENT_0014\drafts\0014_ANNUAL_GOALS_DRAFT_2026-08-13.md`

Rules (consistent with Workflows 003 and 004):

- Create the `drafts\` folder if it does not already exist.
- Never commit drafts to Git — this file remains local and gitignored, consistent with all other student case artifacts.
- Never overwrite an existing draft without case-manager approval.
- This draft does not replace, update, or modify the project profile in any way.
- No `profile_history` backup step is required for this workflow, because the project profile itself is never replaced.

---

# Step-by-Step Procedure

1. Locate the human-reviewed Workflow 004 output for this student.
2. Locate the human-reviewed Workflow 003 Present Levels for this student.
3. Obtain the case manager's explicit drafting authorization: which goal area(s), from the reviewed Workflow 004 analysis, are approved for drafting in this run.
4. Locate the current approved student project profile.
5. Gather relevant current goal language and progress evidence for each authorized goal area.
6. Locate `DISTRICT_GUIDANCE.md`.
7. Run the Source Readiness / Authorization Readiness Check (below).
8. If Workflow 004 output is not human-reviewed, or explicit authorization is missing for a goal area, stop drafting that goal area — see Workflow 004 Disposition Handling and Failure / Stop Conditions.
9. For each authorized goal area, apply the Workflow 004 Disposition Handling rules to determine whether and how to draft.
10. Draft goal language only where the Baseline Rules and Criterion and Measurement Rules can be satisfied without guessing.
11. Apply the district goal-construction checks (see Goal-Construction Requirements) to each drafted goal.
12. Produce the full output package (see Expected Output).
13. Human review (see Human Review Requirements).
14. Save the draft artifact only if the case manager accepts it, using the Local Draft Artifact Convention above.
15. Do not update the project profile, Workflow 004's analysis, or SEIS automatically at any point in this process.

---

# Source Readiness / Authorization Readiness Check

Before drafting, explicitly verify:

- The Workflow 004 output being used is confirmed human-reviewed (not carrying a `PROVISIONAL — NOT FOR ANNUAL IEP DECISION-MAKING` label, and not otherwise flagged as unreviewed).
- The Present Levels being used are confirmed human-reviewed Workflow 003 output.
- The case manager has explicitly named which goal area(s) are authorized for drafting in this run — list them.
- For each authorized goal area, the Workflow 004 disposition for that goal is identified (Continue / Continue with Revision / Replace / Consider Discontinuation / Insufficient Evidence / Human Review), or, for a possible uncovered need, that explicit case-manager confirmation to develop a new goal in that area has been obtained.
- The project profile exists at the expected path and has the expected structure.
- `DISTRICT_GUIDANCE.md` is available.

If Workflow 004 output is not human-reviewed, or explicit drafting authorization is missing for a requested goal area, **stop for that goal area** — do not draft it, and do not substitute an inferred authorization. State this plainly rather than proceeding.

---

# Workflow 004 Disposition Handling

Apply these rules per goal area, based on the human-reviewed Workflow 004 disposition and the case manager's explicit authorization. Do not draft any goal area whose disposition/authorization combination is not covered below.

**Continue.** Default action: **no new draft required.** Do not rewrite a goal merely because a new annual cycle is approaching. If the case manager explicitly requests updated annual-cycle wording despite a Continue disposition, drafting may proceed, but the output must preserve the approved intent (skill area, condition, general structure) rather than introducing a new skill area.

**Continue with Revision.** Draft a revised annual goal using the approved Workflow 004 rationale and current evidence. Do not broaden the goal beyond the reviewed need without explicit human approval.

**Replace.** Draft a replacement annual goal addressing the human-approved need identified through Workflow 004. The new goal must remain tied to the reviewed Present Levels and current documented baseline.

**Consider Discontinuation.** Do not draft a replacement goal by default. A replacement or new goal in this area may be drafted only if the human reviewer separately and explicitly authorizes it.

**Insufficient Evidence / Human Review.** Hard stop for drafting that goal. Do not guess at a baseline, criterion, target skill, or replacement goal. State what information is missing or unresolved and stop.

**Possible uncovered need identified by Workflow 004.** Do not draft automatically. A possible gap identified in Workflow 004's Cross-Goal Alignment Review is not itself drafting authorization — require explicit case-manager confirmation that the team wishes to develop an annual goal in that area before drafting.

---

# Baseline Rules

- Preserve the actual documented baseline or current-performance statement; never invent one.
- Distinguish older baseline data from current performance — state which is which.
- Prefer the most current reliable evidence when appropriate, while still surfacing the original baseline for continuity.
- Never convert a qualitative observation into fabricated quantitative data.
- Never project or estimate a missing data point to construct a baseline.
- **Baseline-to-revised-behavior comparability.** The documented baseline/current-performance measure must be meaningfully comparable to the Observable/Measurable Behavior in the proposed revised goal. If the revision materially changes the task, response requirement, scoring rule, measurement unit, or definition of successful performance, the existing numeric baseline must not simply be carried forward as though it measures the new behavior — doing so creates false baseline precision. Do not invent a new baseline, mathematically transform the existing one, or assume that performance on one response requirement predicts performance on a newly added requirement.
- If the available evidence cannot support a usable baseline for a goal area — including when a revision changes what is measured and no directly comparable baseline exists — either revise the proposed structure so the existing baseline remains genuinely applicable, or **stop drafting that version of the goal** and flag `REVISED BEHAVIOR REQUIRES A NEW OR DIRECTLY COMPARABLE BASELINE — HUMAN REVIEW REQUIRED` (or equivalent) instead of guessing.

---

# Criterion and Measurement Rules

- The criterion must be meaningfully connected to the documented baseline, the approved target skill, the measurement method, and the available evidence.
- Do not choose a criterion merely because it "sounds measurable." Do not create false precision.
- The measurement method must actually measure the behavior named in the goal.
- If Workflow 004 identified a mismatch between an existing goal's target skill and its measurement method, Workflow 005 may correct that mismatch only within the bounds of the human-approved drafting direction — not as an independent decision.
- **Scoring coherence for multi-component behavior.** If a drafted Observable/Measurable Behavior contains multiple required components (e.g., a correct answer and a supporting-evidence requirement), the criterion must make clear how success is scored — e.g., whether all components must be demonstrated together for an opportunity to count as successful, or another evidence-supported scoring structure. Do not leave a percentage criterion ambiguous about which part of a multi-component behavior it measures. Do not construct an elaborate scoring rubric unless it is supported by the evidence and necessary to resolve the ambiguity.

---

# Drafting Continuity

When revising or replacing an existing goal:

- Preserve useful continuity with the existing goal when supported by current evidence.
- Do not mechanically copy old goal language.
- Do not unnecessarily change a goal that remains appropriate.
- Do not increase difficulty merely because the goal is annual.
- Do not lower expectations simply because prior progress was incomplete.
- Use current evidence and the reviewed Workflow 004 analysis to guide the draft, not assumptions about what "should" come next.

---

# Goal-Construction Requirements

Apply the actual goal-writing requirements documented in `DISTRICT_GUIDANCE.md`, Section 3 (Goal-Writing Standards). At minimum, verify and apply:

- **Condition** — the context in which the skill will be demonstrated.
- **Behavior** — an observable, measurable skill.
- **Criterion** — the level of performance that constitutes meeting the goal.
- **Timeline** — one year, aligned to the IEP date. Do not invent an annual goal target date. If the applicable IEP date / annual target date is redacted, missing, ambiguous, or not directly confirmed in approved sources, use a visible placeholder — `[ANNUAL TARGET DATE — HUMAN CONFIRMATION REQUIRED]` or equivalent — in both the draft goal language and the broken-out Timeline component, and flag it for human completion. Do not calculate or infer the date from indirect evidence.
- **Direct connection** to a challenge documented in the reviewed Present Levels.
- **No named interventions or curricula** in the goal text — describe the educational need in broad terms; parenthetical examples are permitted (e.g., "structured reading intervention (e.g., Sonday, Read 180, or similar research-based reading intervention)").
- **Supplemental materials** referenced by the goal (e.g., a word list or rubric) must be included in the goal text or paginated within the IEP — note this requirement if the draft references any such material.
- **Short-term objectives**, when a directly documented program requirement makes them applicable.

**Program/pathway status:** never infer from credit counts, diploma language, course patterns, age, grade, or other indirect clues. If pathway status is not directly confirmed in approved sources, state exactly: "Program/pathway status is not confirmed from available approved sources; short-term-objective requirements require human verification." Do not make a pathway determination.

**IUSD Goal Quality Rubric:** referenced in `DISTRICT_GUIDANCE.md` but its contents are not reproduced there. Workflow 005 must not invent or simulate rubric criteria, and must not claim compliance with that rubric.

---

# Evidence and Traceability

For every drafted goal, distinguish among:

1. **Source fact** — directly documented student information.
2. **Human-approved Workflow 004 direction** — the reviewed decision that authorizes drafting.
3. **Drafting judgment** — the model's proposed wording or measurable structure.
4. **Unresolved issue** — information that requires human confirmation before the draft can be used.

The output must make it easy for the reviewer to identify: where the baseline came from; what Present Levels need the goal addresses; what Workflow 004 disposition/direction authorized the draft; and which district goal-writing rules shaped the construction.

---

# LLM Prompt Structure

Use the human-reviewed Workflow 004 output, the human-reviewed Workflow 003 Present Levels, the case manager's explicit drafting authorization, the current project profile, relevant goal/progress evidence, and (if provided) `DISTRICT_GUIDANCE.md` to produce the output package described in Expected Output.

Rules:

- Draft only goal areas that are both (a) present in the human-reviewed Workflow 004 output and (b) explicitly authorized for drafting by the case manager in this run. Do not draft any other goal area.
- Apply the Workflow 004 Disposition Handling rules exactly — do not draft a Continue-disposition goal by default, do not draft a Consider-Discontinuation replacement without separate explicit authorization, and do not draft an uncovered-need goal without explicit confirmation.
- Never invent facts. Use only what is in the uploaded profile, reviewed Present Levels, reviewed Workflow 004 output, and evidence documents.
- Never fabricate a baseline, criterion, or progress data point. Never interpolate or project a missing data point.
- If a revision materially changes what the goal's behavior measures (task, response requirement, scoring rule, measurement unit, or definition of success), verify the existing baseline is still genuinely comparable before reusing it; if it is not, either adjust the proposed structure so the baseline remains applicable or stop and return `REVISED BEHAVIOR REQUIRES A NEW OR DIRECTLY COMPARABLE BASELINE — HUMAN REVIEW REQUIRED` rather than carrying the old number forward. When a drafted behavior has multiple required components, state clearly how success is scored.
- Never infer goal mastery solely from a course grade.
- Never infer a student need solely from generic disability characteristics rather than this student's own documented record.
- Distinguish source fact, human-approved Workflow 004 direction, drafting judgment, and unresolved issue throughout (see Evidence and Traceability).
- Do not name a specific intervention or curriculum in goal text; parenthetical examples are permitted.
- Never infer program/pathway status from indirect clues; use the required fallback sentence when status is not directly confirmed (see Goal-Construction Requirements).
- Never invent an annual goal target date. If it is redacted, missing, ambiguous, or not directly confirmed, use the placeholder `[ANNUAL TARGET DATE — HUMAN CONFIRMATION REQUIRED]` (or equivalent) in both the draft goal language and the Timeline component, and flag it for human completion — do not calculate or infer the date from indirect evidence.
- Do not invent or simulate IUSD Goal Quality Rubric criteria, and do not claim rubric compliance.
- Do not re-decide a Workflow 004 disposition, conduct a new goal-review/alignment analysis, or reinterpret Workflow 004's findings.
- If drafting multiple authorized goals in the same run reveals an obvious conflict, duplication, or dependency, flag it clearly and defer resolution to human review — do not independently redesign the approved goal set to resolve it.
- Do not determine eligibility, placement, services, service minutes, accommodations, or modifications.
- Do not describe any drafted goal as finalized, approved, or team-adopted. Every output is a draft requiring human review.
- Where evidence is insufficient to responsibly draft a goal area, stop drafting that goal area and return a human-review flag rather than guessing.

---

# Expected Output

For each authorized goal area with a draft actually produced, include:

- **Goal Area** — the skill/domain being addressed.
- **Workflow 004 Direction** — the human-reviewed disposition and the explicit drafting authorization that permits this draft.
- **Documented Baseline / Current Performance** — the most relevant approved evidence, with older baseline distinguished from current performance where both exist.
- **Draft Annual Goal** — the proposed annual-goal language.
- **Goal Components** — broken out explicitly: Condition; Observable/Measurable Behavior; Criterion; Timeline; Measurement Method.
- **Present-Levels Alignment** — the reviewed Present Levels need this goal addresses.
- **Evidence / Source Trace** — the approved supporting sources for baseline, need, and construction.
- **District-Guidance Check** — confirmation of applicable documented construction requirements (condition/behavior/criterion/timeline, present-levels connection, no named curricula, supplemental-material handling, short-term-objective applicability, program/pathway status). Do not claim compliance with the unreproduced IUSD Goal Quality Rubric.
- **Human-Review Flags** — any unresolved issues or drafting judgments requiring professional review.

**Blocked-Goal Output Shape.** For a goal area where drafting is stopped under Workflow 004 Disposition Handling or Failure / Stop Conditions, produce this reduced structure instead of the full structure above:

- **Goal Area** — the skill/domain being addressed.
- **Workflow 004 Direction** — the human-reviewed disposition and the drafting authorization that was requested for this run.
- **Documented Baseline / Current Performance** — only the evidence actually available; preserve missing or incomplete data as missing, never estimated or projected.
- **Drafting Stop Reason** — the specific stop condition that applies (e.g., Insufficient Evidence / Human Review disposition; insufficient usable baseline; absent authorization) and what would need to be resolved before drafting could be attempted.
- **Evidence / Source Trace** — the approved sources reviewed for this goal area.
- **Human-Review Flags** — what is missing or unresolved, and what the case manager should do next.

A blocked goal area does not require, and must not include, the construction-oriented fields used for a drafted goal: **Draft Annual Goal**, **Goal Components**, **Present-Levels Alignment** (for construction purposes), or **District-Guidance Check** — none of these can be meaningfully produced when no goal was drafted. If a consistent field list across drafted and blocked goals is useful for output formatting, **Draft Annual Goal** may be retained as a field populated only with `NOT DRAFTED — WORKFLOW 005 STOP CONDITION` (or equivalent) — never with substantive goal language, partial goal components, or a fallback draft.

The Blocked-Goal Output Shape exists only to standardize reporting after drafting has already been stopped under an existing rule. It does not create a new pathway to drafting, does not weaken or reinterpret any Disposition Handling rule or Failure / Stop Condition, does not perform a construction-quality analysis on a goal that was never drafted, does not use Present-Levels alignment to override a blocking disposition, and does not repeat or replace Workflow 004's Goal Review / Goal Alignment analysis.

**Overall Summary**, after the individual goal drafts:

- Goals drafted.
- Goals for which no draft was required (e.g., Continue disposition, no revision requested).
- Goals blocked because of insufficient evidence.
- Potential goal areas not drafted because explicit human authorization was absent.
- Any evidence or program-status issues requiring resolution before final use.

---

# Human Review Requirements

Workflow 005 output remains draft language until reviewed by a human. The case manager must review:

- Baseline accuracy.
- Skill selection.
- Condition.
- Behavior.
- Criterion.
- Timeline.
- Measurement method.
- Alignment with Present Levels.
- Consistency with the human-reviewed Workflow 004 analysis.
- District-guidance compliance.
- Appropriateness for the student's actual educational program.

- Verify every drafted goal traces to approved evidence and to an explicit Workflow 004 direction, not to an inferred or assumed authorization.
- Verify no goal area was drafted without explicit case-manager authorization.
- Verify no Continue-disposition goal was rewritten without an explicit request.
- Verify no Consider-Discontinuation or possible-uncovered-need goal was drafted without separate explicit authorization.
- Verify no baseline, criterion, or progress data was fabricated, interpolated, or projected.
- Verify no prohibited intervention/curriculum names appear in goal text.
- Verify program/pathway status was not inferred from indirect clues.
- Verify no eligibility, placement, service, service-minute, accommodation, or modification determination appears anywhere in the output.
- Verify the draft is entered into SEIS or any other system manually, only after this review is complete.

Workflow 005 must not describe its own drafts as finalized or team-approved.

---

# Relationship to Workflow 000

Workflow 000 creates `DISTRICT_GUIDANCE.md`. Workflow 005 uses Section 3 (Goal-Writing Standards) as the goal-construction reference layer, exactly as Workflow 004 does. `DISTRICT_GUIDANCE.md` never functions as evidence of this individual student's performance, and this workflow only applies rules explicitly present in that file.

---

# Relationship to Workflow 001

Workflow 001 creates the project profile this workflow reads. Workflow 005 does not run in place of Workflow 001 and does not initialize a project.

---

# Relationship to Workflow 002

Workflow 002 keeps the project profile current. Workflow 005 must stop if the profile is stale relative to available documents and direct the case manager to run Workflow 002 first, rather than drafting from outdated information.

---

# Relationship to Workflow 003

Workflow 005 uses the human-reviewed output of Workflow 003 to establish current need and present functioning. It does not independently reconstruct Present Levels from raw source documents except for targeted source verification of a specific baseline or evidence point.

---

# Relationship to Workflow 004

Workflow 004 is the controlling analysis for which goals require drafting and why. Workflow 005 depends on Workflow 004's output being human-reviewed and does not re-decide, reinterpret, or override any Workflow 004 disposition. Workflow 005 never conducts its own goal-review/alignment analysis — that role remains exclusively Workflow 004's.

**Cross-goal boundary, when multiple goal areas are authorized in the same run.** Workflow 005 does not repeat Workflow 004's Cross-Goal Alignment Review. However, if drafting multiple authorized goals reveals an obvious conflict, duplication, or dependency that materially affects the proposed drafts, Workflow 005 must: flag the issue clearly (see Human-Review Flags in Expected Output); avoid independently redesigning the approved goal set to resolve it; and defer resolution to human review. This is a narrow safety check, not a second goal-selection or alignment pass.

---

# Failure / Stop Conditions

Stop drafting a goal area (or the entire run, as applicable) if any of the following are true:

- Workflow 004 output for this student is not human-reviewed.
- Explicit human drafting authorization is absent for the requested goal area.
- The Workflow 004 disposition for the goal area is Insufficient Evidence / Human Review.
- Baseline/current-performance evidence is insufficient to support a usable goal.
- Required source information is contradictory in a way that materially affects the draft.
- The requested draft would require guessing at student performance.
- The requested draft exceeds the approved Workflow 004 scope (e.g., drafting for a goal area not covered by the reviewed analysis, or broadening a Continue-with-Revision goal beyond the reviewed need without explicit approval).
- Program/pathway-dependent requirements cannot be confirmed and materially affect the requested goal structure (e.g., short-term-objective applicability cannot be determined and the case manager has not provided direct confirmation).

Return a clear human-review flag instead of guessing, and state exactly what is missing or unresolved.

---

# Quality Check / Practical Acceptance Criteria

Before considering the output ready for human review, verify that:

- Every drafted goal traces to a human-reviewed Workflow 004 disposition and explicit case-manager authorization — not an inferred one.
- No draft was produced for a Continue disposition unless explicitly requested.
- A revised goal was drafted for an approved Continue-with-Revision disposition, without broadening beyond the reviewed need.
- A replacement goal was drafted for an approved Replace disposition, tied to reviewed Present Levels and documented baseline.
- No replacement/new goal was drafted for a Consider-Discontinuation disposition without separate explicit authorization.
- Drafting stopped, with a human-review flag, for any goal area with Insufficient Evidence / Human Review.
- No goal was drafted for a possible uncovered need without explicit case-manager confirmation.
- Every documented baseline was preserved, not fabricated or estimated.
- Where a revised behavior differs materially from what the existing baseline measured, the baseline was not carried forward without adjustment — either the structure was adjusted so the baseline remains applicable, or drafting stopped with the comparable-baseline human-review flag.
- Each drafted goal has measurable Condition / Behavior / Criterion / Timeline components and an appropriate Measurement Method that actually measures the named behavior.
- Any multi-component behavior states clearly how success is scored.
- No prohibited curriculum/intervention name appears in any drafted goal.
- No baseline or progress data was invented, interpolated, or projected.
- Source traceability is sufficient for a human reviewer to verify each drafted component against the underlying approved material.
- Every drafted goal is presented as draft-only and human-review-dependent — never as finalized or team-approved.

A future dry run of this workflow should include at least one negative test in which drafting is deliberately blocked because Workflow 004 evidence or authorization is insufficient, to confirm the stop conditions function correctly and not only the drafting path.
