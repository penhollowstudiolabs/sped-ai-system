# **Workflow 006 — Draft Goal Progress Reports**

**Version:** 0.1
**Status:** Draft
**Last Updated:** 2026-08-13

---

# Purpose

Draft concise, evidence-grounded progress-report language for a student's currently active annual IEP goals, for one explicitly named interim/periodic reporting period (e.g., Progress Report 1, 2, or 3), using the current accepted project profile, the current IEP's active goal set, and the approved progress-monitoring evidence available for that period.

Workflow 006 answers exactly one question, for each goal under review:

> **"What does the currently documented evidence say about progress on this active goal for this reporting period?"**

Workflow 006 does **not** answer:

> "What should happen to this goal?"

That second question belongs to **Workflow 004 — Goal Review / Goal Alignment**. This distinction is the single most important boundary in this workflow and governs every rule below. Workflow 006 is a lightweight, routine, per-reporting-period drafting aid — not a decision-support workflow, not a construction-quality review, and not an incremental or hidden version of Workflow 004.

Output remains draft language only. The case manager must review, revise, and manually enter any final language into SEIS or another official system. Nothing produced by this workflow is written to the student's project profile, to SEIS, or to any system of record.

Workflow 006 sits alongside the existing sequence as a lightweight, repeatable step usable between annual events:

`Workflow 001 — Initialize Student Project` → `Workflow 002 — Update Student Project` → `Workflow 003 — Draft Present Levels` → `Workflow 004 — Goal Review / Goal Alignment` → `Workflow 005 — Draft Annual Goals`

`Workflow 006 — Draft Goal Progress Reports` may be run repeatedly throughout the year, once per reporting period, independent of where a student currently sits in the sequence above — its only hard dependency is a current, accepted project profile and the active IEP goal set.

---

# When to Use

- A routine progress-report reporting period has arrived for a student with active annual goals (e.g., a trimester or quarter progress-report window).
- A current, accepted student project profile exists.
- The current IEP containing the active annual goal set is available.
- Approved progress-monitoring evidence exists for the specific reporting period being drafted.
- The case manager has explicitly named which reporting period is being drafted.

---

# When Not to Use

- The task is deciding whether a goal should continue, be revised, replaced, or discontinued — that is **Workflow 004**, not this workflow.
- The task is drafting or rewriting annual goal language — that is **Workflow 005**, not this workflow, and only after a human-reviewed Workflow 004 disposition and explicit drafting authorization.
- The task is a full Present Levels update — that is **Workflow 003**.
- The task is updating the project profile — that is **Workflow 002**.
- No project profile exists for this student — run Workflow 001 first.
- Newer approved documents exist for this student but have not yet gone through Workflow 002.
- The reporting period has not been explicitly identified.
- The task is finalizing SEIS-ready progress-report language without human review.
- Source identity or student identity cannot be trusted.

---

# Explicit Non-Goals

Workflow 006 must not:

- Rewrite the annual goal.
- Propose a new goal.
- Recommend continuation, revision, replacement, or discontinuation of any goal.
- Output or imply a Workflow 004 disposition label (**Continue**, **Continue with Revision**, **Replace**, **Consider Discontinuation**, or **Insufficient Evidence / Human Review** as a disposition).
- Apply Workflow 004's district-guidance goal-revision practice norm as a recommendation.
- Perform a goal-construction quality review (Condition/Behavior/Criterion/Timeline evaluation against `DISTRICT_GUIDANCE.md`) — that belongs to Workflow 004.
- Run Workflow 004 implicitly, or treat a single run — or a series of runs — as an incremental substitute for a full Workflow 004 goal review.
- Fabricate missing progress data.
- Interpolate or project performance for a missing reporting period.
- Infer mastery from qualitative comments alone.
- Convert mismatched measurement units, tasks, or scoring structures into comparable data.
- Infer an instructional, motivational, or disability-related cause for observed progress or lack of progress unless directly and explicitly supported by approved source material.
- Determine eligibility, placement, services, service minutes, accommodations, modifications, or any program change.
- Make final IEP-team decisions.
- Alter any source document.
- Finalize SEIS-ready language without human review.

---

# Required Inputs

1. **Current accepted student project profile:**

   `05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md`

2. **Current IEP containing the active annual goal set** — the source of each goal's Condition, Behavior, Criterion, Timeline, and documented baseline.

3. **Available approved progress-monitoring evidence for the explicitly named reporting period** — e.g., the relevant Progress Report document, or the corresponding Progress Report field(s) within the IEP itself for goals not yet closed out.

4. **Explicit reporting-period target**, stated by the case manager before drafting (e.g., "Progress Report 2"). Workflow 006 must never assume which reporting period is being drafted.

---

# Optional Inputs

- **Human-reviewed Workflow 003 Present Levels.** Not required. Workflow 006 is designed to remain usable as a lightweight, routine step without requiring a full Present Levels drafting cycle first. When a human-reviewed Present Levels artifact is available and provided, it may be used as contextual support (e.g., to confirm a need remains current) and must be identified as such in the output. Do not require Workflow 003 to be run solely to complete a routine progress report.
- **Prior progress reports for the same goal(s)**, for continuity/context only — never used to interpolate a missing current-period data point.
- **Other approved, directly relevant progress-monitoring evidence** — e.g., additional work-sample summaries or teacher observation notes tied to the goal and reporting period in question.
- **`02_assets\district_knowledge\DISTRICT_GUIDANCE.md`.** See District Guidance Applicability below — this remains a general reference, not a required construction dependency for this workflow.

---

# District Guidance Applicability

`DISTRICT_GUIDANCE.md` was inspected for progress-report-specific rules before this workflow was drafted. It contains **scheduling/cadence guidance only** — progress reports must align with grade-level reporting periods (Preschool/Elementary/Middle/IATP → Trimester; High → Quarter), with a stated count of required reports per year plus the Plan Review meeting. `DISTRICT_GUIDANCE.md` also carries a pre-existing, already-flagged gap (Section 8) noting that specific 2026–27 progress-report *window dates* are referenced by the source materials via linked documents but not captured in the guidance itself.

`DISTRICT_GUIDANCE.md` contains **no progress-report-specific language rules, prohibited terms, required narrative structure, or content-construction requirements** comparable to its Present Levels or Goal-Writing sections. Workflow 006 must not invent such rules. `DISTRICT_GUIDANCE.md` therefore functions as a general reference for this workflow — useful for confirming reporting-period terminology or cadence context when relevant — rather than a substantive drafting dependency the way it is for Workflows 003–005. If a future revision of `DISTRICT_GUIDANCE.md` adds progress-report-specific content rules, this section should be revisited.

---

# Goal Scope

Workflow 006 reviews the **full active annual goal set for the selected reporting period by default**, since a progress-reporting cycle in practice covers all active goals together (this mirrors how the source Progress Report documents in this system are structured — one document per reporting period, covering every current goal). Reviewing a single goal, or an explicit subset, is permitted only when the case manager explicitly requests it; when that happens, state plainly that only the requested goal(s) were reviewed.

**Workflow 006 does not perform a Cross-Goal Alignment Review.** The full-set default exists to match the natural unit of routine reporting work — not because this workflow performs cross-goal disposition analysis, gap identification, or duplication checks. That analysis remains exclusively Workflow 004's role.

---

# Local Draft Artifact Convention

If the case manager chooses to save the drafted progress report locally, use:

`05_safe_output\<STUDENT_FOLDER>\drafts\<NUMERIC_PREFIX>_GOAL_PROGRESS_DRAFT_<REPORTING_PERIOD>_YYYY-MM-DD.md`

Examples:
`05_safe_output\STUDENT_0007\drafts\0007_GOAL_PROGRESS_DRAFT_PR1_2026-08-13.md`
`05_safe_output\STUDENT_0007\drafts\0007_GOAL_PROGRESS_DRAFT_PR2_2026-11-06.md`

Rules (consistent with Workflows 003–005):

- Create the `drafts\` folder if it does not already exist.
- Never commit drafts to Git — this file remains local and gitignored, consistent with all other student case artifacts.
- Never overwrite an existing reviewed draft without explicit case-manager approval. Because filenames are period-specific, drafts for different reporting periods naturally coexist without collision; only a re-run of the *same* period risks an overwrite.
- This draft does not replace, update, or modify the project profile in any way.
- No `profile_history` backup step is required for this workflow, because the project profile itself is never replaced.

---

# Step-by-Step Procedure

1. Locate the current accepted project profile for this student.
2. Locate the current IEP containing the active annual goal set.
3. Confirm the explicit reporting period being drafted (e.g., "Progress Report 2"). Do not proceed without it.
4. Gather available approved progress-monitoring evidence for that reporting period, for each goal under review.
5. Determine goal scope: full active goal set (default) or an explicitly requested single goal/subset.
6. Run the Source Readiness / Profile Currency Check (below).
7. If the profile is stale relative to available documents, stop and direct the case manager to run Workflow 002 first.
8. For each goal under review, apply the Evidence Rules and Calculation Rules to determine whether a substantive progress report can be responsibly drafted.
9. For goals with usable evidence, produce the Standard Output per goal.
10. For goals without usable or comparable evidence, produce the Reduced Output (Missing / Non-Comparable Evidence path).
11. Human review (see Human Review Requirements).
12. Save the draft artifact only if the case manager accepts it, using the Local Draft Artifact Convention above.
13. Do not update the project profile, rewrite goal language, run Workflow 004, or make any IEP-team decision at any point in this process.

---

# Source Readiness / Profile Currency Check

Before drafting, explicitly verify:

- The project profile exists at the expected path and has the expected structure.
- The IEP containing the active goal set is identified and its date noted.
- The specific reporting period being drafted has been explicitly named by the case manager, **and** that named period is verifiable against the current IEP/source documents — see Reporting-Period Validity Check below.
- No newer approved document in `05_safe_output` for this student appears to sit outside what the profile reflects.
- Whether human-reviewed Workflow 003 Present Levels are available and being used as optional context — state explicitly whether they are present or absent.
- Available progress evidence is identified per goal for the named reporting period; note explicitly where evidence is thin, absent, blank, stale, or contradictory.

If the profile appears stale relative to available documents, **stop**. Do not draft. Direct the case manager to run Workflow 002 first.

---

# Reporting-Period Validity Check

The case manager's named reporting period is not accepted at face value — it must be checked against the actual source structure before substantive drafting proceeds. A named reporting period is **unverified/invalid** if it:

- has not yet occurred (e.g., requesting "Progress Report 3" before that point in the reporting cycle);
- does not exist for the active goal/reporting structure (e.g., the goal's IEP page has no corresponding PR field, or the student's documented reporting cadence — per the goal or district schedule — does not include that many periods);
- cannot be verified from the current IEP or other approved source documents; or
- conflicts with the student's documented reporting cadence.

If any of these apply, Workflow 006 must **not** silently proceed as though this were an ordinary missing-data case (Case A above). Instead:

- Flag the reporting-period target itself as unverified/invalid — this is a target-validity problem, not an evidence-availability problem, and must be labeled as such so it isn't mistaken for Case A or Case B.
- Preserve and state the actual reporting structure found in the source documents (e.g., which PR fields actually exist for this goal) rather than guessing what the case manager meant.
- Require explicit human confirmation of the intended reporting period before drafting a substantive progress comment for that goal.
- **Do not invent a PR1/PR2/PR3 slot, a reporting date, or a plausible-sounding reporting period** to fill the gap. If the target cannot be verified, stop for that goal (or the full run, if the target applies system-wide) and request confirmation rather than proceeding on an assumption.

This check applies before the Case A / Case B distinction in Missing / Non-Comparable Evidence Behavior — a request is only classified as Case A or Case B once the reporting-period target itself has been verified as real.

---

# Progress-Status Taxonomy

Workflow 006 reuses the Workflow 004 Progress-Status Taxonomy exactly, including its non-formulaic interpretation rules:

- **Achieved / Appears Achieved**
- **Substantial Progress**
- **Partial Progress**
- **Limited or No Demonstrated Progress**
- **Regression / Material Change in Performance**
- **Insufficient Evidence**

**Interpretive heuristic (Substantial vs. Partial Progress),** carried forward unchanged: these anchors exist to improve consistency across runs — they are not a formula, and classification remains a professional, evidence-based judgment. Substantial Progress may generally be considered when the student has achieved more than roughly half of the needed gain toward criterion and the available evidence shows a reasonably consistent positive trend. Partial Progress may generally be considered when some measurable gain is documented but the student has achieved less than roughly half of the needed gain, the trend is inconsistent, or the evidence does not otherwise support a stronger classification. Do not classify solely from arithmetic. If current status cannot be responsibly determined from available evidence, use **Insufficient Evidence** rather than forcing a classification, and never interpolate or project a missing data point to arrive at one.

**"Not Yet Applicable — Reporting Period Not Yet Reached"** is not a seventh taxonomy category. It is a status-field marker used only in the Reduced Output path's Case B (a goal too new for the named reporting period to have meaningful evidence yet — see Missing / Non-Comparable Evidence Behavior). It must never be used in place of **Insufficient Evidence** when evidence was actually expected and is simply missing (Case A).

**Critical boundary: Progress Status is not a Workflow 004 disposition.** Workflow 006 must never output or imply a disposition label — **Continue**, **Continue with Revision**, **Replace**, or **Consider Discontinuation** — and must not recommend any of those actions. A Progress Status describes what the evidence currently shows; it carries no recommendation about what should happen to the goal. Workflow 006's own district-guidance-adjacent commentary (if any) must never restate Workflow 004's goal-revision practice norm as though it were a recommendation — that norm exists specifically to support a disposition judgment, which is out of scope here.

---

# Evidence Rules

- **Directly comparable quantitative progress data** (a current-period data point using the same task, unit, and scoring structure as the goal's own stated baseline/criterion) is the primary evidence source and the only basis for a calculated comparison (see Calculation Rules).
- **Qualitative progress comments** (e.g., teacher notes about strategy use, effort, or specific behaviors) are preserved verbatim and cited, but never converted into a quantitative claim, never used to infer a cause, and never used to override or supplement a quantitative Progress Status beyond what the number itself supports.
- **Teacher observations / work samples** are treated as supporting evidence, not as an independent source that can silently contradict a formal progress-monitoring entry — any contradiction must be surfaced, not resolved.
- **Blank progress fields** must remain genuinely missing. A blank field is not the same as zero movement and must never be treated as such.
- **Missing reporting periods** (e.g., no data collected for the period being drafted) must be reported as missing, not estimated or inferred from adjacent periods.
- **Stale evidence** (the most recent available data point predates the reporting period being drafted by more than would be expected) must be labeled with its actual date and flagged as stale, not presented as current.
- **Conflicting evidence** (e.g., two documents give different figures for the same period) must be surfaced explicitly, never silently resolved.
- **A goal too new for meaningful evidence** (e.g., adopted at a recent IEP where the named reporting period has not yet occurred or meaningful progress evidence is not yet reasonably expected) must be reported as such, using the Reduced Output path — and must be clearly distinguished from ordinary missing/insufficient evidence for a period that has occurred (see Missing / Non-Comparable Evidence Behavior, Case A vs. Case B).
- **Baseline/progress metric mismatch and measurement-task mismatch** — see Core Comparability Safeguard below.
- **Short-term-objective data that does not directly measure the annual goal** — see Short-Term Objectives below; treated as a specific case of the comparability safeguard.

### Core Comparability Safeguard

If the reporting-period evidence does not use the same measurement structure as the annual goal's documented baseline/criterion:

- Do not compute change from baseline.
- Do not calculate proportion of required gain achieved.
- Do not treat the two measures as equivalent.
- Do not assign a Progress Status as though directly comparable evidence exists for the annual goal's own metric.
- Preserve the available (non-comparable) evidence separately, clearly labeled as such.
- Flag the mismatch clearly for human review.

Never create false precision by mathematically or conceptually comparing unlike measures. This safeguard directly carries forward the lesson from Workflow 004's STUDENT_0007 case (progress data measured against a short-term-objective task rather than the annual goal's own metric) and Workflow 005's baseline-to-revised-behavior comparability rule — the same underlying principle (never treat unlike measures as equivalent) now applies to routine progress reporting as well.

---

# Calculation Rules

Simple arithmetic is permitted **only** when baseline, current data, and criterion all use genuinely comparable units, tasks, scoring rules, and definitions of success. Permissible calculations under that condition:

- Percentage-point or fraction change from baseline to current data point, stated as a documented fact (e.g., "60% → 65%, a 5-point gain").
- Proportion of required gain achieved (e.g., "5 of the 20 points needed toward criterion").

Never:

- Classify progress solely from arithmetic — evidence quality, consistency, and context still matter, per the Progress-Status Taxonomy's interpretive rules.
- Interpolate a missing data point.
- Extrapolate or project a trend across periods, especially when a period is missing.
- Average or otherwise combine data collected under mismatched constructs, tasks, units, or scoring systems.
- Treat a blank or missing data point as zero movement in any calculation.
- Perform a calculation at all when the evidence has been flagged as non-comparable under the Core Comparability Safeguard above — the safeguard applies at the calculation step, not only at evidence intake.

---

# Missing / Non-Comparable Evidence Behavior (Reduced Output)

When responsible progress reporting cannot be produced for a goal, Workflow 006 must not force a substantive narrative merely because the workflow's purpose is to draft progress reports. This applies to two distinct situations that must not be blended together:

- **Case A — Evidence is expected but missing or insufficient.** The named reporting period has occurred (or should reasonably have data by now), but the available evidence is blank, absent, non-comparable, or otherwise insufficient to responsibly support a report.
- **Case B — The goal is too new for evidence to exist yet.** The named reporting period has not yet occurred for this goal, or meaningful progress evidence is not yet reasonably expected (e.g., the goal was just adopted at a recent IEP). This is not a data-collection gap and must not be treated or worded as one — do not imply that the case manager failed to collect data that was never expected to exist yet.

Use this reduced structure instead of the Standard Output for either case, with the Evidence Gap / Reporting Stop Reason field stating which case applies:

- **Goal Area**
- **Current Annual Goal**
- **Baseline**
- **Reporting Period**
- **Available Evidence** — only what actually exists, if anything; state plainly if none exists for this period.
- **Evidence Gap / Reporting Stop Reason** — the specific reason a substantive report cannot be responsibly produced (e.g., blank progress field; no data collected this period; only qualitative information exists; evidence measures a different task/metric than the annual goal; goal too new for any progress-monitoring period to have elapsed).
- **Evidence / Source Trace**
- **Human-Review Flags**

**Progress Status:**
- For **Case A**, Progress Status may be recorded as **Insufficient Evidence** where appropriate.
- For **Case B**, do not force **Insufficient Evidence** — that label implies data was expected and is lacking, which is not true when the reporting period simply has not yet occurred. Instead, Progress Status should be omitted, or marked `Not Yet Applicable — Reporting Period Not Yet Reached` (or equivalent). This is a status-field marker for this specific circumstance, not a new category added to the Progress-Status Taxonomy (see Progress-Status Taxonomy).

**Draft Progress Report Comment** is not produced substantively in this path. Use an explicit marker:

> `PROGRESS COMMENT NOT DRAFTED — INSUFFICIENT OR NON-COMPARABLE EVIDENCE FOR THIS REPORTING PERIOD`

(or equivalent). Do not soften this into a vague or filler comment.

---

# Standard Output (Per Goal, With Usable Evidence)

For each goal under review where the available reporting-period evidence supports a responsible report, produce:

- **Goal Area** — the skill/domain being addressed.
- **Current Annual Goal** — as documented; not rewritten.
- **Baseline** — as documented.
- **Reporting Period** — the explicitly named period this draft covers (e.g., "Progress Report 2").
- **Current Evidence** — only what is actually documented for this period, distinguishing older baseline from current data where relevant.
- **Progress Status** — one category from the Progress-Status Taxonomy, or Insufficient Evidence.
- **Draft Progress Report Comment** — a concise, usable narrative for case-manager review, matching the register of the short "Comment" fields already used in this system's progress-report documents. Must clearly distinguish, either through explicit labeling or unambiguous phrasing: documented source fact; arithmetic comparison (only when the Core Comparability Safeguard is satisfied); synthesis/drafting judgment; missing evidence; and any point requiring professional/human-review judgment.
- **Evidence / Source Trace** — the approved source material supporting the entry.
- **Missing or Non-Comparable Evidence** — anything relevant that could not be used, and why (kept as its own field rather than folded into Human-Review Flags, since this is a distinct, structurally predictable category).
- **Human-Review Flags** — anything else requiring case-manager judgment (e.g., stale data, conflicting sources, sensitive-content proximity).

---

# Draft-Comment Boundaries

The Draft Progress Report Comment must not:

- Rewrite the annual goal.
- Propose a new goal.
- Recommend continuation, revision, replacement, or discontinuation.
- Infer an instructional, motivational, or disability-related cause not directly and explicitly supported by approved source material.
- Recommend services, placement, accommodations, modifications, eligibility, or any program change.
- Restate Workflow 004's goal-revision practice norm as a recommendation.
- Perform or imply a goal-construction quality review.

A measurement mismatch may be noted in the comment or in Missing or Non-Comparable Evidence **because it affects evidence usability** — but this observation must never be converted into a construction critique or a disposition-style recommendation. Noting "this period's data does not measure the same thing as the annual goal's baseline" is in scope; suggesting "the goal should be revised to fix this" is not.

---

# Sensitive-Content Rule

Workflow 006 carries forward the sensitive clinical / mental-health / safety-content safeguard established in Workflow 003. Sensitive clinical, mental-health, safety, self-harm, threat, abuse, or medical-risk content documented in older sources but unresolved or not addressed in newer records must not be dropped silently, must not be narrated as current status without confirmation, and must be surfaced as a high-visibility human-review flag rather than woven into routine narrative.

Sensitive content should appear in a routine goal-progress comment **only when all of the following hold**: it is directly relevant to the active goal under review; it is supported by current approved evidence for the reporting period in question; and its inclusion is necessary to accurately report progress. In practice this will rarely apply, since sensitive clinical/safety content is rarely the direct subject of an academic or functional annual goal — but the rule exists to prevent unresolved historical sensitive information from being inadvertently compressed into a short progress comment as though it reflected current status. When in doubt, keep sensitive content out of the progress narrative and surface the relevant uncertainty as a Human-Review Flag instead.

---

# Short-Term Objectives

If only short-term-objective (STO) level evidence exists for a goal in the reporting period being drafted:

- Report it explicitly as STO-level evidence, not as annual-goal progress.
- Do not automatically treat STO-level data as evidence of annual-goal progress.
- Do not convert STO-level data into the annual goal's own measurement structure.
- Flag the non-comparability under the Core Comparability Safeguard.

**Program/pathway status** (e.g., CAA vs. non-CAA), where relevant to whether short-term objectives are required at all, must come only from direct, explicit approved-source documentation. It must never be inferred from indirect clues — Certificate-of-Completion language, credit counts, course pattern, grade, age, modified curriculum, Pass/Fail grading, or other indirect evidence. If program/pathway status is not directly confirmed in available sources, state exactly:

> "Program/pathway status is not confirmed from available approved sources; short-term-objective requirements require human verification."

Do not make a pathway determination.

---

# LLM Prompt Structure

Use the uploaded project profile, current IEP active goal set, approved progress evidence for the explicitly named reporting period, and (if provided) human-reviewed Workflow 003 Present Levels, prior progress reports, and `DISTRICT_GUIDANCE.md` to produce the output described above.

Rules:

- Draft only for the explicitly named reporting period. Do not assume or infer which period is being drafted.
- Before drafting a substantive progress comment, verify the named reporting period against the actual source structure. If it has not yet occurred, does not exist for this goal, cannot be verified, or conflicts with the documented reporting cadence, flag it as unverified/invalid and request human confirmation rather than proceeding — never invent a PR slot or reporting date to fill the gap.
- Review the full active goal set by default; review only an explicitly requested single goal/subset otherwise, and state which scope was used.
- Never invent facts. Use only what is in the uploaded profile, IEP, and evidence documents.
- Never fabricate, interpolate, or project progress data.
- Never infer mastery from qualitative comments alone.
- Never convert mismatched measurement units, tasks, or scoring structures into comparable data — apply the Core Comparability Safeguard at both evidence-intake and calculation steps.
- Never treat a blank or missing data point as zero movement.
- Never output or imply a Workflow 004 disposition label, and never recommend continuation, revision, replacement, or discontinuation.
- Never infer an instructional, motivational, or disability-related cause unless directly and explicitly supported.
- Never infer program/pathway status from indirect clues; use the required fallback sentence when status is not directly confirmed.
- Do not run or simulate a Workflow 004 goal review, and do not treat this run — or an accumulation of runs — as satisfying Workflow 004's role.
- Do not determine eligibility, placement, services, service minutes, accommodations, or modifications.
- Do not describe any drafted progress comment as finalized, approved, or official — every output is a draft requiring human review.
- Where evidence cannot responsibly support a substantive report for a goal, use the Reduced Output path rather than guessing or forcing a narrative.
- Surface sensitive clinical/mental-health/safety content only per the Sensitive-Content Rule above; otherwise keep it out of the narrative and flag the relevant uncertainty.

---

# Human Review Requirements

Workflow 006 output remains draft language until reviewed by a human. Before any progress-report language is considered usable, the case manager must verify:

- The reporting period is correct.
- The active goal set (or explicitly requested subset) is correct.
- The evidence used is current for the stated reporting period.
- Missing fields remain visibly missing, not silently filled in.
- Any baseline/current comparison uses genuinely comparable measures.
- Any percentage or gain calculation is based only on same-construct, directly comparable data — not data flagged as non-comparable.
- The Progress Status assigned is professionally reasonable given the actual evidence.
- No unsupported cause (instructional, motivational, or disability-related) was introduced.
- No disposition-style recommendation appears anywhere in the output — this belongs to Workflow 004, not this workflow.
- Sensitive content, if present at all, was handled per the Sensitive-Content Rule and not narrated as current or resolved without confirmation.
- The final wording is appropriate for official progress reporting before any SEIS entry.

---

# Relationship to Workflow 002

Workflow 002 keeps the project profile current. Workflow 006 must stop if the profile is stale relative to available approved documents (including the progress-monitoring document being used for this reporting period) and direct the case manager to run Workflow 002 first, rather than drafting from outdated information.

---

# Relationship to Workflow 003

Human-reviewed Workflow 003 Present Levels are **optional** context for Workflow 006, not a required input — Workflow 006 is intended to remain usable as a lightweight, repeatable, per-reporting-period step without first requiring a full Present Levels drafting cycle. When Present Levels are available, they may be used to confirm a need remains current, and their use must be identified explicitly in the output.

The relationship also runs the other direction over time: a future Workflow 003 run may reference a human-reviewed Workflow 006 progress report as supporting evidence (e.g., "most recent progress-monitoring data shows..."), the same way it already references raw progress-report source documents. Workflow 006 does not update Present Levels or the project profile itself.

---

# Relationship to Workflow 004

Workflow 006 and Workflow 004 answer different questions and must not be conflated. Workflow 006 reports **current progress status** for a single reporting period, using a lightweight, repeatable procedure. Workflow 004 performs a **full goal review and disposition analysis** — evaluating present-levels alignment, goal construction, and cross-goal alignment to produce an advisory disposition recommendation, ordinarily at an Annual Plan Review.

Repeated, human-reviewed Workflow 006 progress reports across a year may later become part of the documented progress evidence a future Workflow 004 run consumes — this is the same evidence-input role already available to Workflow 004 for raw progress-report source documents, simply in a more structured form. Workflow 006 must never act as a hidden, incremental, or informal substitute for Workflow 004: no accumulation of Workflow 006 outputs, however consistent, authorizes this workflow (or any user of its output) to treat a disposition as having been decided. Only a full Workflow 004 run, followed by human review, produces a disposition.

---

# Relationship to Workflow 005

Workflow 006 has **no direct relationship to Workflow 005** and must never be used to shortcut into it. There is no authorization path from a Workflow 006 progress report directly to Workflow 005 drafting. The only valid chain is:

`Workflow 006` (accumulated, human-reviewed progress evidence) → `Workflow 004` (full goal review, using that evidence among other sources) → human-reviewed disposition → explicit case-manager drafting authorization → `Workflow 005`

A Workflow 006 output, no matter how clear or consistent, is not itself a Workflow 004 disposition and is not itself drafting authorization.

---

# Failure / Stop Conditions

Stop and do not proceed if any of the following are true:

- No project profile exists for this student.
- No current IEP with an active goal set is provided.
- The reporting period has not been explicitly named by the case manager.
- The named reporting period is unverified/invalid per the Reporting-Period Validity Check (has not yet occurred, does not exist for this goal's reporting structure, cannot be verified from source documents, or conflicts with the documented reporting cadence) and has not been explicitly confirmed by the case manager.
- The profile appears stale relative to available approved documents.
- A newly approved document exists that has not yet gone through Workflow 002.
- Uploaded source documents contain identifiers or otherwise are not approved/de-identified.
- There is a mismatch between the source documents' apparent student identity and the profile's student identity.
- The requested output would require a disposition decision, goal rewrite, or construction-quality judgment — redirect to Workflow 004 or Workflow 005 instead.
- The requested output would require conclusions the evidence does not support.
- Sensitive clinical/safety/medical-risk content would require immediate interpretation, risk determination, or current-status judgment not supported by available records — stop drafting that portion and flag for case-manager review.

For an individual goal within an otherwise-proceeding run, use the Reduced Output (Missing / Non-Comparable Evidence) path rather than a full workflow stop when the issue is isolated to that goal's evidence.

---

# Quality Check

Before considering the output ready for human review, verify that:

- The Source Readiness / Profile Currency Check was completed, including explicit confirmation of the reporting period and whether Present Levels were used.
- The Reporting-Period Validity Check was applied; no substantive progress comment was drafted against an unverified/invalid reporting-period target, and no PR slot or reporting date was invented.
- Case A (evidence expected but missing/insufficient) and Case B (goal too new for evidence to exist yet) were not blended together, and Case B did not use "Insufficient Evidence" as its Progress Status.
- Profile currency was checked against available documents.
- The goal scope used (full set vs. explicit subset) is stated.
- Every goal under review has either a complete Standard Output or a complete Reduced Output — no goal is silently skipped.
- No goal language was rewritten, and no new goal was proposed.
- No Workflow 004 disposition label was output or implied, and no continuation/revision/replacement/discontinuation recommendation appears anywhere.
- No goal-construction quality review was performed.
- The Core Comparability Safeguard was applied at both evidence-intake and calculation steps — no percentage or gain figure was computed from non-comparable data.
- Blank or missing data was never treated as zero movement, interpolated, or projected.
- Progress Status labels are used only where evidence supports them; Insufficient Evidence (or the Reduced Output path) is used elsewhere.
- Sensitive content was handled per the Sensitive-Content Rule — not narrated as current or resolved without confirmation, and excluded from the narrative unless directly relevant, supported, and necessary.
- Program/pathway status was not inferred from indirect clues; the required fallback sentence was used where relevant and unconfirmed.
- Source traceability is sufficient for a human reviewer to verify each drafted component against the underlying approved material.
- Every drafted progress comment is presented as draft-only and human-review-dependent — never as finalized or official.
