# Workflow 007 Run Template — Draft IEP Meeting Preparation Brief

**Workflow:** 007 — Draft IEP Meeting Preparation Brief
**Use For:** Controlled real-case use of Workflow 007
**Status:** Draft
**Last Updated:** 2026-08-13

---

# Purpose

This is a reusable launch prompt/checklist for running Workflow 007 on one student, for one explicitly named upcoming IEP meeting, using only approved de-identified safe-output files. It exists so a case manager can launch a Workflow 007 run without rereading the full workflow file each time. It is not a new workflow — it is a practical run sheet for `08_llm_workflows\007 - Draft IEP Meeting Preparation Brief.md`, which remains the controlling document for all behavior and safety rules.

**Workflow 007 organizes and cross-references reviewed information for meeting preparation. Workflow 007 does not make team decisions.** It does not determine eligibility, decide placement, decide services/minutes, decide accommodations/modifications, or decide which goals should exist. It does not re-run Workflow 004, Workflow 005, or Workflow 006 on the case manager's behalf. This run template cannot be used to produce a team decision, and any output that reads like one should be treated as a defect, not a usable brief.

---

# Before You Start

- [ ] Confirm the student has a current, accepted project profile.
- [ ] Confirm the current IEP is available.
- [ ] Decide and write down the **exact Meeting Type** — one of: Annual Plan Review, Triennial/Reevaluation, Amendment, Transition-focused, Exit/Eligibility Review. If the actual meeting doesn't clearly fit one of these, clarify scope with the workflow rather than silently mapping it to the closest option.
- [ ] Decide and write down the **exact Meeting Date or Target Date**.
- [ ] If Meeting Type = Amendment, decide and write down the **exact Amendment Scope** (e.g., Goals, Services, Accommodations, Present Levels, Transition, Assessment, or another explicitly named section).
- [ ] If Meeting Type = Triennial/Reevaluation, confirm the relevant approved evaluation/MDA document(s) are available.
- [ ] If Meeting Type = APR or Transition-focused, confirm whether a human-reviewed Workflow 003 Present Levels artifact exists. If not, you will receive a clearly labeled profile-based fallback instead — this is expected, not an error.
- [ ] Confirm any newer approved document has already gone through Workflow 002.
- [ ] Confirm no original PDFs or identifying documents will be used.

---

# Required Files

```
05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md
05_safe_output\<STUDENT_FOLDER>\<CURRENT IEP>.md
08_llm_workflows\007 - Draft IEP Meeting Preparation Brief.md
```

Conditionally required, depending on Meeting Type:

```
<IF TRIENNIAL/REEVALUATION> — relevant approved evaluation/MDA document(s)
```

---

# Optional Files

Include only what is actually relevant, not everything that exists:

```
<HUMAN-REVIEWED WORKFLOW 003 PRESENT LEVELS — preferred/expected for APR and Transition meetings; not required for other meeting types>
<HUMAN-REVIEWED WORKFLOW 004 GOAL REVIEW>
<WORKFLOW 005 GOAL DRAFTS — with review status noted>
<WORKFLOW 006 PROGRESS-REPORT ARTIFACTS>
<RECENT APPROVED PARENT/STUDENT/TEACHER INPUT>
<RELEVANT CURRENT ASSESSMENT/EVALUATION MATERIALS>
02_assets\district_knowledge\DISTRICT_GUIDANCE.md
```

---

# Meeting Target

Fill this in explicitly before launching — do not let the run assume any of these:

| Field | Value |
|---|---|
| Student folder | |
| Numeric prefix | |
| Meeting Type | Annual Plan Review / Triennial-Reevaluation / Amendment / Transition-focused / Exit-Eligibility Review |
| Meeting Date or Target Date | |
| Amendment Scope (Amendment only) | |

---

# Launch Prompt

Paste the following into an LLM project or chat, filling in the placeholders, after uploading the files listed above:

```
Run Workflow 007 — Draft IEP Meeting Preparation Brief (08_llm_workflows\007 - Draft IEP Meeting Preparation Brief.md) exactly as written.

Student folder: <STUDENT_FOLDER>
Numeric prefix: <NUMERIC_PREFIX>
Meeting Type: <MEETING_TYPE> — do not infer this from IEP dates; use exactly what I stated.
Meeting Date or Target Date: <MEETING_DATE>
Amendment Scope (only if Meeting Type is Amendment): <AMENDMENT_SCOPE> — do not infer this; if I have not stated it and Meeting Type is Amendment, stop and ask me for it.

Use only the uploaded approved de-identified files. Do not use or assume access to any original PDF or identifying document.

Before assembling the brief, perform the Source Readiness / Profile Currency Check. If the profile appears stale relative to available approved documents, stop and tell me to run Workflow 002 first — do not continue with a stale profile. This is a hard stop with no fallback.

For every other missing prerequisite (no human-reviewed Workflow 003 Present Levels, no Workflow 004 Goal Review, no Workflow 005 draft, no Workflow 006 progress report), do not silently run or simulate the missing workflow. Instead flag the gap clearly, continue assembling whichever sections can still be responsibly supported, and label the affected section explicitly as incomplete, profile-based, source-based, or unavailable, whichever is accurate.

If Meeting Type is APR or Transition-focused and no human-reviewed Workflow 003 Present Levels artifact was uploaded, produce a Present Levels summary directly from approved source documents instead, and label it exactly: "PRESENT-LEVELS SUMMARY IS PROFILE-BASED, NOT WORKFLOW-003-REVIEWED — VERIFY DIRECTLY BEFORE THE MEETING." Do not present this as equivalent to a reviewed Workflow 003 analysis.

If Meeting Type is Amendment, constrain the Detailed Meeting Prep sections to the explicit Amendment Scope I provided, plus the sections that are always required regardless of scope: Meeting Context, Source Readiness/prerequisite flags, Sensitive/Restricted Review Items when relevant, Documents/Evidence to Have Open, Meeting Checklist, and Source Trace. Do not generate a full Annual-Plan-Review-style brief unless I explicitly ask for full-scope preparation.

Whenever you cite a Workflow 004 disposition, a Workflow 005 goal draft, or a Workflow 006 progress status, attribute it explicitly to that workflow (e.g., "Workflow 004 identified a Continue-with-Revision disposition for..."). Never restate any of these in your own voice as though it were your own finding. If no Workflow 004 review has been completed for the current goal set, say so plainly rather than inventing a disposition-like judgment. If a Workflow 005 draft exists, label its exact review status (draft pending review / human-reviewed draft / not yet team-adopted) and never present it as an adopted goal. If no Workflow 006 output exists and you need to summarize raw progress evidence instead, apply the same comparability safeguard Workflow 006 uses: never compute a change or proportion from data using a different task, unit, scoring rule, or measurement method than the goal's own stated baseline/criterion, and never convert short-term-objective-level data into annual-goal progress.

Produce a same-file, two-part output: a concise Executive Brief at the top (Meeting Context; Student Snapshot; Top 3–5 Discussion/Decision-Prep Items; Major Readiness/Prerequisite Flags; Documents to Have Immediately Available — no sensitive detail here, only a pointer to the dedicated section if relevant), followed by the Detailed Meeting Prep sections in this order, adjusting or omitting only when the meeting type or Amendment Scope makes a section genuinely inapplicable (state explicitly when and why a section was omitted): Information/Eligibility; Present Levels; Statewide Assessments; Goals/Goal Progress; Transition Pages (when applicable); Special Factors; Services/Educational Setting; Sensitive/Restricted Review Items; Parent/Student/Teacher Input; Unresolved Conflicts/Data Gaps; Documents/Evidence to Have Open; Meeting Checklist (Before Meeting and During Meeting only — no After Meeting section); Source Trace.

Throughout, use only decision-prep language, never decision-making language. Allowed: "Team discussion needed regarding...", "Current evidence raises the question of...", "Workflow 004 identified...", "Case manager should confirm...". Not allowed, no matter how well-supported: "The team should...", "The student requires...", "Placement should be...", "Services must be increased...", "Based on the evidence, the goal should be [continued/revised/replaced/discontinued]" — unless it is a direct quotation of district/source guidance rather than a student-specific recommendation you generated.

For Triennial/Reevaluation meetings, summarize the evaluator's documented findings and recommendation using qualitative Performance Level language only — no standard scores, percentiles, or grade equivalencies. Label any student-specific eligibility determination "Professional Decision Required." Do not make, confirm, or imply an eligibility determination.

For Exit/Eligibility Review meetings, keep scope deliberately narrow: meeting context, current documented eligibility, evaluation materials, the evaluator's documented recommendation as source fact, current goals/services/supports as background, unresolved questions, required documents, checklist items, and source trace. Do not determine eligibility, confirm exit, recommend termination, invent exit criteria, or construct an eligibility-decision framework. Every eligibility/exit determination is Professional Decision Required, without exception.

For Services/Educational Setting, summarize only the current documented state. You may flag unresolved questions or inconsistencies already present in reviewed source material, but do not recommend an increase or decrease to any service or accommodation, do not imply that current provisions should continue merely because they currently exist, and do not make any placement determination.

Classify all available parent, student, and teacher input as Current, Stale, Missing, or Conflicting relative to the Meeting Date I provided. Where input is Stale or Missing, include a "Need to Collect Before Meeting" list. Do not fabricate a likely concern, position, or question on behalf of anyone who has not documented one.

Use a dedicated Sensitive/Restricted Review Items section for any unresolved sensitive clinical, mental-health, safety, self-harm, threat, abuse, disciplinary, or medical-risk content found in the approved sources. Do not narrate unresolved historical information as current, do not narrate silence in newer records as resolution, do not infer context not present in the source material, and do not bury sensitive material inside general narrative sections.

For transition content (when the meeting is transition-focused or the student is transition-age with documented transition content), summarize only directly documented preferences/interests, postsecondary goals, transition activities/services, graduation/credit status, adult-transition planning, and agency involvement. Do not create new transition decisions. Never infer program/pathway status (e.g., CAA vs. non-CAA) from credit counts, diploma language, course patterns, age, modified curriculum, Pass/Fail grading, or other indirect evidence — if not directly confirmed, state exactly: "Program/pathway status is not confirmed from available approved sources; short-term-objective requirements require human verification."

Use `DISTRICT_GUIDANCE.md` only where it actually applies — especially Section 5 (Meeting Preparation and Process) for the Meeting Checklist and section framing, Section 2 for Present Levels content rules, Section 4 for the Services/Educational Setting framing, and Section 6 for compliance-reminder checklist items. Do not invent a district process requirement, content rule, or meeting-flow guidance that is not actually present in the file. Preserve previously documented, still-unresolved district-guidance gaps rather than guessing at them.

Do not create or modify any file. Do not save a draft artifact unless I explicitly instruct you to after I've completed human review.
```

---

# Output Required

## Executive Brief

- Meeting Context
- Student Snapshot
- Top 3–5 Discussion / Decision-Prep Items
- Major Readiness / Prerequisite Flags
- Documents to Have Immediately Available (no sensitive detail — pointer only)

## Detailed Meeting Prep

1. Information / Eligibility
2. Present Levels
3. Statewide Assessments
4. Goals / Goal Progress
5. Transition Pages — when applicable
6. Special Factors
7. Services / Educational Setting
8. Sensitive / Restricted Review Items
9. Parent / Student / Teacher Input
10. Unresolved Conflicts / Data Gaps
11. Documents / Evidence to Have Open
12. Meeting Checklist (Before Meeting / During Meeting only)
13. Source Trace

For Amendment meetings, only the Amendment Scope's relevant sections plus the always-required sections (Meeting Context, Source Readiness/prerequisite flags, Sensitive/Restricted Review Items when relevant, Documents/Evidence to Have Open, Meeting Checklist, Source Trace) are expected — trim the checklist itself to what's actually applicable rather than forcing the full APR checklist mechanically.

Every major claim should be source-traceable. Every upstream workflow finding (Workflow 003/004/005/006) should retain explicit attribution and review status. Every unresolved issue should remain unresolved unless directly resolved by approved evidence.

The required content of each element is defined in `08_llm_workflows\007 - Draft IEP Meeting Preparation Brief.md` and is not repeated here.

---

# Human Review Before Use

- [ ] Verify Meeting Type and Meeting Date match what I actually requested.
- [ ] Verify Amendment Scope (if applicable) is correct and the brief stayed within it.
- [ ] Verify the project profile and source documents are current.
- [ ] Verify every Workflow 004 disposition, Workflow 005 draft, and Workflow 006 progress status is explicitly attributed and was not silently re-derived or reinterpreted.
- [ ] Verify the Present Levels source is correctly labeled (human-reviewed Workflow 003 output vs. profile-based fallback).
- [ ] Verify goal and progress information is accurate against the underlying source documents.
- [ ] Verify parent/student/teacher input currency classification is accurate.
- [ ] Verify the assessment/evaluation summary (if present) is accurate and does not imply an eligibility determination.
- [ ] Verify current services/accommodations/supports are accurately summarized with no implied recommendation.
- [ ] Verify sensitive content is handled correctly — confined to its dedicated section, not narrated as current or resolved without confirmation.
- [ ] Verify all unresolved gaps and conflicts remain visibly flagged, not smoothed over.
- [ ] Verify procedural/timeline reminders against `DISTRICT_GUIDANCE.md` and current district practice, not assumed.
- [ ] Verify no statement anywhere in the brief could be mistaken for an actual team decision.
- [ ] Manually revise before using in or after the meeting.

---

# Save Draft Artifact Only After Review

If accepted as a draft artifact after human review, save to:

```
05_safe_output\<STUDENT_FOLDER>\drafts\<NUMERIC_PREFIX>_IEP_MEETING_PREP_<MEETING_TYPE>_YYYY-MM-DD.md
```

Examples:

```
05_safe_output\STUDENT_0007\drafts\0007_IEP_MEETING_PREP_ANNUAL_2026-10-15.md
05_safe_output\STUDENT_0007\drafts\0007_IEP_MEETING_PREP_AMENDMENT_2026-11-03.md
```

Rules:

- Create only after case-manager approval.
- Never overwrite an existing reviewed artifact without approval. Encoding meeting type in the filename lets briefs for different meetings coexist without collision.
- Never commit to Git.
- Never replace the project profile.

---

# Stop Conditions

- No current project profile exists, or it is stale relative to available approved documents — stop and direct to Workflow 002. No fallback applies to this condition.
- No current IEP is provided.
- Meeting Type has not been explicitly stated.
- Meeting Date or Target Date has not been explicitly stated.
- Meeting Type is Amendment and Amendment Scope has not been explicitly stated.
- Meeting Type is Triennial/Reevaluation and no relevant evaluation/MDA document has been provided.
- Source conflicts prevent responsible synthesis of a critical section.
- The requested output would require making a team decision rather than preparing for one.

For a missing upstream workflow artifact (Workflow 003/004/005/006) other than profile staleness: do not stop the whole run — flag the gap, continue assembling whichever sections remain responsibly supportable, and label the affected section accordingly. Never silently run the missing workflow to fill the gap.
