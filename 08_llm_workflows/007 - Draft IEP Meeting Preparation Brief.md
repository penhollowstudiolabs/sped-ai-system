# **Workflow 007 — Draft IEP Meeting Preparation Brief**

**Version:** 0.1
**Status:** Draft
**Last Updated:** 2026-08-13

---

# Purpose

Assemble a concise, source-traceable meeting-preparation brief for an upcoming IEP meeting, using the current accepted project profile, the current IEP, and whatever reviewed upstream workflow outputs already exist (Workflow 003 Present Levels, Workflow 004 Goal Review, Workflow 005 goal drafts, Workflow 006 progress reports).

Workflow 007 is a **synthesis and organization workflow**, not an analysis workflow. It does not generate new findings, dispositions, or decisions — it cross-references, labels, and organizes findings that already exist from other reviewed workflow outputs, and it surfaces gaps where no reviewed output exists.

> **Workflow 007 prepares the case manager for team discussion. Workflow 007 does not decide the outcome of team discussion.**

This is the central boundary governing every rule in this document. Output remains draft preparation material only. Nothing produced by this workflow is a team decision, a final IEP, or SEIS-ready language. The case manager must review this brief before the meeting and treat every item flagged for team discussion as genuinely open, not pre-resolved.

Workflow 007 sits downstream of the full workflow sequence, drawing on whatever has already been reviewed:

`Workflow 001` → `Workflow 002` → `Workflow 003` → `Workflow 004` → `Workflow 005` → `Workflow 006` → **`Workflow 007 — Draft IEP Meeting Preparation Brief`**

Unlike Workflows 003–006, Workflow 007 does not require every upstream workflow to have been run — it requires only a current, accepted project profile and the current IEP, and it clearly labels which sections rely on reviewed upstream output versus raw source material versus a flagged gap.

---

# When to Use

- An IEP meeting (Annual Plan Review, Triennial, Amendment, Transition-focused, or Exit/Eligibility Review) is upcoming and has an explicit meeting type and date/target date.
- A current, accepted student project profile exists.
- The current IEP is available.

---

# When Not to Use

- The meeting type has not been explicitly named — do not infer it from dates alone.
- The task is deciding eligibility, placement, services, service minutes, accommodations, modifications, or goal disposition — that is the IEP team's role, not this workflow's.
- The task is drafting or rewriting annual goal language — that is Workflow 005.
- The task is a full goal review/disposition analysis — that is Workflow 004.
- The task is a full Present Levels draft — that is Workflow 003.
- The task is a routine per-period progress report — that is Workflow 006.
- No project profile exists for this student — run Workflow 001 first.
- Newer approved documents exist for this student but have not yet gone through Workflow 002.
- The task is finalizing SEIS-ready IEP language.
- Source identity or student identity cannot be trusted.

---

# Explicit Non-Goals

Workflow 007 must not:

- Make or imply a final team decision.
- Determine eligibility.
- Determine placement.
- Prescribe services or service minutes.
- Finalize accommodations or modifications.
- Independently decide which goals should exist, continue, be revised, replaced, or discontinued.
- Replace Workflow 004's goal-review/disposition role or Workflow 005's drafting role.
- Draft a complete IEP.
- Generate final SEIS-ready language.
- Silently resolve source conflicts.
- Infer parent, student, or team positions that are not documented.
- Fabricate meeting outcomes.
- Treat unresolved discussion items as settled decisions.
- Silently run Workflow 003, Workflow 004, Workflow 005, or Workflow 006 on the case manager's behalf.
- Generate a new goal disposition, goal draft, or progress classification of its own — it may only cite one that already exists from a reviewed upstream workflow.
- Construct an eligibility-decision framework or invent exit/eligibility criteria.
- Infer that current documented data satisfies or fails a legal eligibility standard.
- Recommend a change to current services, placement, or accommodations merely because a gap or question was identified.

---

# Meeting Types Supported

The meeting type must be **explicitly stated by the case manager** before this workflow proceeds. Do not infer it from IEP dates, reevaluation timelines, or any other indirect signal.

- **Annual Plan Review (APR)** — the primary case; full detailed-section brief.
- **Triennial / Reevaluation** — APR requirements plus the Assessment/Evaluation Handling rules below; evaluation/MDA documents are required inputs.
- **Amendment** — requires an explicit **Amendment Scope** (see Required Inputs); assembles only the material relevant to that scope, plus the always-required sections (see Output Structure).
- **Transition-focused meeting** — APR requirements plus the mandatory Transition section.
- **Exit / Eligibility Review** — a deliberately narrow v0.1 variant (see Exit / Eligibility Review Handling below); this meeting type is not yet validated against a real case and should be treated as provisional even relative to the rest of this Draft-status workflow.

---

# Required Inputs

**All meeting types:**

1. **Current accepted student project profile:**

   `05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md`

2. **Current IEP** — the most recent IEP document, for continuity context and to identify currently documented goals, services, accommodations, and eligibility.

3. **Explicit Meeting Type**, stated by the case manager (Annual Plan Review / Triennial / Reevaluation / Amendment / Transition-focused / Exit-Eligibility Review). Never inferred.

4. **Explicit Meeting Date or Target Date**, stated by the case manager — needed to judge whether available parent/student/teacher input and progress evidence are current (see Input-Currency Rules).

**If Meeting Type = Amendment:**

5. **Explicit Amendment Scope**, stated by the case manager — one or more of: Goals, Services, Accommodations, Present Levels, Transition, Assessment, or another explicitly named section. Never inferred. If Amendment Scope is not provided, stop and request it before proceeding (see Failure / Stop Conditions).

**If Meeting Type = Triennial or Reevaluation:**

- The relevant approved evaluation/MDA document(s) are required.

**If Meeting Type = APR or Transition-focused:**

- Human-reviewed Workflow 003 Present Levels are expected/preferred. If absent, see Present Levels Handling for the permitted labeled fallback — this workflow does not silently reconstruct a Workflow 003 analysis in its place.

---

# Optional Inputs

Used when available, and identified explicitly as such wherever referenced:

- Human-reviewed Workflow 004 Goal Review output.
- Workflow 005 goal drafts, with their review status stated.
- Workflow 006 progress-report artifacts.
- Recent, directly relevant parent/student/teacher input not yet reflected elsewhere.
- Relevant current evaluation materials (for meeting types other than Triennial/Reevaluation, where they are already required).
- `02_assets\district_knowledge\DISTRICT_GUIDANCE.md` — see District Guidance Applicability.

---

# Local Draft Artifact Convention

If the case manager chooses to save the meeting-prep brief locally, use:

`05_safe_output\<STUDENT_FOLDER>\drafts\<NUMERIC_PREFIX>_IEP_MEETING_PREP_<MEETING_TYPE>_YYYY-MM-DD.md`

Examples:
`05_safe_output\STUDENT_0007\drafts\0007_IEP_MEETING_PREP_ANNUAL_2026-10-15.md`
`05_safe_output\STUDENT_0007\drafts\0007_IEP_MEETING_PREP_AMENDMENT_2026-11-03.md`

Rules (consistent with Workflows 003–006):

- Create the `drafts\` folder if it does not already exist.
- Never commit drafts to Git — this file remains local and gitignored, consistent with all other student case artifacts.
- Never overwrite an existing reviewed artifact without explicit case-manager approval. Encoding the meeting type in the filename lets briefs for different meetings coexist without collision; only a re-run for the *same* meeting type and date risks an overwrite.
- This draft does not replace, update, or modify the project profile in any way.
- No `profile_history` backup step is required for this workflow, because the project profile itself is never replaced.

---

# Step-by-Step Procedure

1. Locate the current accepted project profile for this student.
2. Locate the current IEP.
3. Confirm the explicit Meeting Type. Do not proceed without it.
4. Confirm the explicit Meeting Date/Target Date.
5. If Meeting Type = Amendment, confirm the explicit Amendment Scope. Do not proceed without it.
6. Gather whichever optional inputs are available (Workflow 003/004/005/006 outputs, recent input documents, evaluation materials, `DISTRICT_GUIDANCE.md`).
7. Run the Source Readiness / Profile Currency Check (below).
8. If the profile is stale relative to available documents, stop and direct the case manager to run Workflow 002 first.
9. For each detail section relevant to the meeting type/scope, assemble content from the best available reviewed source, applying the labeling rules in Missing Prerequisite Handling.
10. Classify parent/student/teacher input per Input-Currency Rules.
11. Identify and place any sensitive/restricted content per the Sensitive-Content Rule.
12. Assemble the Executive Brief last, once the detail sections make clear what the top discussion items and readiness flags actually are.
13. Human review (see Human Review Requirements).
14. Save the draft artifact only if the case manager accepts it, using the Local Draft Artifact Convention above.
15. Do not update the project profile, run any other workflow, or make any IEP-team decision at any point in this process.

---

# Source Readiness / Profile Currency Check

Before assembling the brief, explicitly verify:

- The project profile exists at the expected path and has the expected structure.
- The profile is current relative to all known approved source documents in `05_safe_output` for this student — no newer approved document sits outside what the profile reflects.
- The current IEP is identified and dated.
- The Meeting Type has been explicitly stated.
- The Meeting Date/Target Date has been explicitly stated.
- If Meeting Type = Amendment, the Amendment Scope has been explicitly stated.
- Which optional inputs (Workflow 003/004/005/006 outputs) are actually available, and their review status (human-reviewed vs. unreviewed/draft vs. absent) — state this explicitly rather than assuming.

If the profile appears stale relative to available documents, **stop**. Do not assemble the brief. Direct the case manager to run Workflow 002 first. This is a hard stop with no exception — unlike missing upstream workflow outputs (see below), a stale profile means the foundational student information itself cannot be trusted.

---

# Missing Prerequisite Handling

Workflow 007 does not use a formal Reduced Output shape the way Workflows 005 and 006 do, because it is a synthesis workflow rather than a drafting or classification workflow — most of its sections remain independently assemblable even when one upstream input is missing. Instead, when a reviewed upstream artifact is missing:

- Flag the missing prerequisite clearly, in both the relevant detail section and the Executive Brief's Readiness/Prerequisite Flags.
- Continue assembling whichever sections can still be responsibly supported from what *is* available.
- Label the affected section explicitly as one of: **incomplete**, **profile-based**, **source-based (not upstream-reviewed)**, or **unavailable** — whichever accurately describes what was actually used.
- Never silently recreate the missing upstream workflow's analysis in its place (e.g., never perform a Workflow 004-style disposition judgment just because no Workflow 004 output exists).

**Exception — hard stop, not a labeled fallback:** if the project profile itself is stale relative to known approved source documents, stop entirely per Source Readiness above. This is the one prerequisite gap that blocks the whole workflow, because every other section depends on the profile being trustworthy.

**Present Levels-specific permitted fallback (APR/Transition only):** if no human-reviewed Workflow 003 output exists, Workflow 007 may produce a reduced-confidence Present Levels summary built directly from approved source documents (profile, IEP, recent evaluations), labeled exactly:

> `PRESENT-LEVELS SUMMARY IS PROFILE-BASED, NOT WORKFLOW-003-REVIEWED — VERIFY DIRECTLY BEFORE THE MEETING.`

This label must not be omitted, softened, or buried. This fallback exists because, unlike Workflow 004/005/006 (which can reasonably require their exact prerequisite before proceeding), Workflow 007 must still produce something useful ahead of a meeting that is happening on a fixed calendar date regardless of whether Workflow 003 was run.

---

# Output Structure

## Executive Brief (top of the artifact)

Kept concise — this is what the case manager reads on meeting day. Includes:

- **Meeting Context** — meeting type, date/target date, amendment scope if applicable, prior meeting reference if relevant.
- **Student Snapshot** — eligibility, placement, and current priorities as documented in the profile.
- **Top 3–5 Discussion / Decision-Prep Items** — the most significant items requiring team discussion, each phrased per the Decision-Prep Language Rules below and attributed to its source (a Workflow 004 disposition, a data gap, an unresolved conflict, etc.).
- **Major Readiness / Prerequisite Flags** — e.g., "No Workflow 004 Goal Review has been completed since [date]" or "Present Levels summary is profile-based, not Workflow-003-reviewed."
- **Documents to Have Immediately Available** — a short pointer list, detailed further in the Documents/Evidence to Have Open section below.

Sensitive content must **never** appear in the Executive Brief beyond a pointer. If a Sensitive/Restricted Review Item requires attention, the Executive Brief states only that such an item exists and requires case-manager review, and directs to the dedicated section — it does not reproduce the sensitive detail itself.

## Detailed Meeting Prep

Ordered to mirror `DISTRICT_GUIDANCE.md` Section 5's own "During the Meeting" highlight structure (see District Guidance Applicability), so the brief can double as a meeting outline:

1. **Information / Eligibility** — dates, meeting type, current eligibility as documented.
2. **Present Levels** — summarized from human-reviewed Workflow 003 output when available; otherwise the labeled profile-based fallback (see Missing Prerequisite Handling). Omitted or marked not directly relevant for Amendment scopes that don't touch Present Levels, and treated as contextual/optional for Exit/Eligibility Review.
3. **Statewide Assessments** — recommended supports as currently documented; not a score dump.
4. **Goals / Goal Progress** — see Goal Handling below.
5. **Transition Pages** — included when the meeting is transition-focused or the student is transition-age and transition content exists in source documents; see Transition Handling.
6. **Special Factors** — as currently documented.
7. **Services / Educational Setting** — current documented state only; see Services/Accommodations Handling.
8. **Sensitive / Restricted Review Items** — always its own section; see Sensitive-Content Rule.
9. **Parent / Student / Teacher Input** — classified per Input-Currency Rules.
10. **Unresolved Conflicts / Data Gaps** — anything not already captured elsewhere.
11. **Documents / Evidence to Have Open** — the specific approved source files and reviewed artifacts the case manager should have accessible during the meeting.
12. **Meeting Checklist** — Before Meeting / During Meeting only (see Meeting Checklist below).
13. **Source Trace** — the approved source material supporting each section above.

**For Amendment meetings:** constrain the detailed sections to the explicit Amendment Scope plus the sections that are always required regardless of scope: Meeting Context, Source Readiness/prerequisite flags, Sensitive/Restricted Review Items (when relevant), Documents/Evidence to Have Open, Meeting Checklist, and Source Trace. Do not generate a full APR-style brief for an Amendment unless the case manager explicitly requests full-scope preparation.

**Adjust or omit sections only when the meeting type or scope makes them genuinely inapplicable** — state explicitly when a section has been omitted and why, rather than silently dropping it.

---

# Decision-Prep Language Rules

This is the mechanism enforcing the central boundary ("prepares for discussion, does not decide the outcome"). Use only decision-prep language; never decision-making language.

**Allowed patterns:**
- "Team discussion needed regarding..."
- "Current evidence raises the question of..."
- "Workflow 004 identified [disposition] for..."
- "Case manager should confirm..."
- "Workflow 005 has produced a draft (pending team review) for..."

**Not allowed**, regardless of how well-supported the underlying evidence is:
- "The team should..."
- "The student requires..."
- "Placement should be..."
- "Services must be increased..."
- "Based on the evidence, the goal should be [continued/revised/replaced/discontinued]."

...unless the statement is a direct quotation of current district/source guidance (e.g., citing `DISTRICT_GUIDANCE.md`'s own stated procedural requirement) rather than a student-specific recommendation generated by this workflow.

When quoting a Workflow 004 disposition, a Workflow 005 draft, or a Workflow 006 progress status, always attribute it explicitly to that workflow rather than restating it in Workflow 007's own voice — this is the highest-risk spot for boundary violation, since it involves directly pulling content from other workflows' outputs into this one.

---

# Goal Handling

Workflow 007 assembles and cross-references goal information; it never re-runs goal review or drafting.

- **If a human-reviewed Workflow 004 disposition exists** for a goal, quote it with explicit attribution: "Workflow 004 identified a [disposition] disposition for [goal area], based on [brief rationale reference]." Never restate it as Workflow 007's own conclusion.
- **If no Workflow 004 review has been completed**, state that plainly: "No Workflow 004 Goal Review has been completed for this goal set — team discussion of goal continuation/revision will rely on unreviewed evidence only." Do not invent a disposition-like judgment to fill the gap.
- **If a Workflow 005 draft exists**, label it explicitly with its review status (e.g., "Draft — pending case-manager review" or "Human-reviewed draft — not yet team-adopted"). Never present drafted goal language as though it were the current, adopted goal.
- **If Workflow 006 progress-report output exists**, use it as the preferred goal-progress summary source, attributed to Workflow 006.
- **If no Workflow 006 output exists**, Workflow 007 may summarize raw progress evidence directly for meeting-prep purposes, but must apply the same Core Comparability Safeguard established in Workflows 004–006: never compute a change or proportion from data that uses a different task, unit, scoring rule, or measurement method than the goal's own stated baseline/criterion, and never convert short-term-objective-level data into annual-goal progress.

---

# Present Levels Handling

- **APR / Transition:** prefer human-reviewed Workflow 003 output. If missing, use only the exact permitted fallback label from Missing Prerequisite Handling — never silently produce a substitute that reads as though it were a reviewed Workflow 003 analysis.
- **Amendment:** Present Levels are included only if the Amendment Scope names Present Levels; otherwise omitted with a note that it was out of scope for this run.
- **Exit / Eligibility Review:** Present Levels are contextual/optional, included only if directly relevant to the eligibility-review discussion.

---

# Assessment / Evaluation Handling

Follows the same content rules already established for Workflow 003: qualitative Performance Level language only, no standard scores or percentiles, no grade equivalencies for nationally normed tests, per `DISTRICT_GUIDANCE.md` Section 2. Do not dump raw psychometric detail, and do not overinterpret assessment findings beyond what the evaluator's own documented summary states.

**For Triennial / Reevaluation specifically:** Workflow 007 may summarize the evaluator's documented recommendation and key findings as source fact, but must label any student-specific eligibility determination as:

> **Professional Decision Required**

Workflow 007 must not make, confirm, or imply an eligibility determination, and must not construct or apply an eligibility framework of its own. For a routine APR with no new assessment since the last IEP, this section should typically remain unpopulated or brief, since there is usually nothing new to summarize.

---

# Services / Accommodations / Supports Handling

Summarize the current documented state only — service types, minutes, providers, settings, accommodations, and modifications exactly as documented in the current IEP. This section exists so the case manager does not need to hunt through the full IEP document.

May surface: unresolved questions, internal inconsistencies (e.g., an accommodation whose stated rationale no longer matches observed behavior, if already flagged in reviewed source material), and items the case manager should confirm.

Must not: recommend an increase or decrease to any service or accommodation, infer that current provisions should continue merely because they currently exist, imply that current existence equals appropriateness, or make any placement determination.

---

# Input-Currency Rules (Parent / Student / Teacher Input)

Classify all available parent, student, and teacher input relative to the stated Meeting Date/Target Date as one of:

- **Current** — documented at or near the present reporting cycle.
- **Stale** — documented, but predates what would reasonably be expected as current for this meeting.
- **Missing** — no documented input of this type exists.
- **Conflicting** — two or more sources disagree; surfaced explicitly, never silently resolved.

Where input is **Missing** or **Stale**, include an explicit subsection:

> **Need to Collect Before Meeting**

listing what should be gathered. Do not fabricate a likely concern, position, or question on behalf of a parent, student, or teacher who has not documented one — this is a hard rule, not a judgment call.

---

# Sensitive / Restricted Review Items

Use a dedicated section, always present when relevant sensitive content exists anywhere in the approved source material for this student. Carries forward the sensitive clinical / mental-health / safety / self-harm / threat / abuse / disciplinary / medical-risk content rule established in Workflow 003 and carried through Workflow 006:

- Do not narrate unresolved historical sensitive information as current.
- Do not narrate silence in newer records as resolution.
- Do not bury a sensitive item inside a general narrative section (Present Levels, Social-Emotional, etc.) — it belongs here instead.
- Do not infer context, cause, or resolution not directly present in the source material.

The Executive Brief may state that a restricted review item exists and requires case-manager attention before the meeting, but must direct the reader to this section rather than reproduce the sensitive detail in the Executive Brief itself.

---

# Transition Handling

When the meeting is transition-focused, or the student is transition-age and transition content exists in the source documents, summarize only what is directly documented:

- Stated student preferences and interests.
- Postsecondary goals (education/training, employment, independent living, tracked separately as documented).
- Transition activities and services.
- Graduation/credit status, exactly as documented (e.g., Certificate of Completion vs. Diploma track, credits completed/pending) — never inferred beyond the explicit statement.
- Adult-transition planning discussed (e.g., a named program such as an adult transition program), as documented.
- Named agency involvement, as documented.

Do not create new transition decisions or goals.

**Program/pathway status** (e.g., CAA vs. non-CAA) must come only from direct, explicit approved-source documentation. It must never be inferred from Certificate-of-Completion language, credit counts, course pattern, grade, age, modified curriculum, Pass/Fail grading, or other indirect evidence. If not directly confirmed, state exactly:

> "Program/pathway status is not confirmed from available approved sources; short-term-objective requirements require human verification."

---

# Exit / Eligibility Review Handling

This meeting type is supported in v0.1 as a deliberately narrow variant, not yet validated against a real case, and should be treated with extra caution even relative to the rest of this Draft-status workflow.

Workflow 007 **may** assemble, for an Exit/Eligibility Review meeting:

- Meeting context and stated purpose.
- Current documented eligibility (as it currently stands, per the IEP/MDA).
- Evaluation/assessment materials relevant to the review.
- The evaluator's documented recommendation, as source fact.
- Current goals, services, and supports as contextual background.
- Unresolved questions surfaced from the available material.
- Required documents for the meeting.
- Procedural/checklist items.
- Source trace.

Workflow 007 **must not**:

- Determine eligibility.
- Confirm or recommend exit.
- Recommend termination of services.
- Construct an eligibility-decision framework of any kind.
- Invent exit criteria not directly stated in approved source material.
- Infer that current documented data satisfies or fails a legal eligibility standard.

Any student-specific eligibility or exit determination is **Professional Decision Required**, in every case, without exception.

---

# District Guidance Applicability

`DISTRICT_GUIDANCE.md` was inspected for meeting-preparation-relevant content before this workflow was drafted, and — unlike Workflow 006 — contains substantial, directly applicable material:

- **Section 5 (Meeting Preparation and Process)** is the primary source. It documents: pre-meeting distribution requirements (which draft IEP sections are sent home before the meeting, and which are not); the district's own "During the Meeting" highlight order and guidance (summarize rather than read line-by-line; specific emphasis notes per section); IEP Meeting Process Commitments (agenda, norms, outcomes, parking lot, action plan; introducing team members; eliciting parent input); parent no-show handling; and Meeting Notes requirements. Workflow 007's Detailed Meeting Prep section order and Meeting Checklist content are directly derived from this section — see Meeting Checklist below for exactly which items are used.
- **Section 2 (Present Levels Guidance)** governs the Present Levels summary section's content rules, identically to Workflow 003.
- **Section 3 (Goal-Writing Standards)** is relevant only when Workflow 007 references a Workflow 005 draft goal — Workflow 007 does not itself evaluate goal construction (that remains Workflow 004's role), but may note that a construction check was or was not performed as part of the reviewed Workflow 004/005 output being cited.
- **Section 4 (Services and Supports)** informs the Services/Educational Setting section's framing — notably the documented instruction to display current services before introducing proposed changes and to review accommodation/modification alignment with Present Levels and Goals first.
- **Section 6 (Compliance Reminders)** informs relevant Meeting Checklist items (e.g., delay-code/timeline awareness) when applicable.
- Previously documented, still-unresolved gaps in `DISTRICT_GUIDANCE.md` Section 8 (e.g., tentative ESY dates, the unclear affirm-timeline reference, the undefined "BSLC" acronym, uncaptured progress-report window dates) must be preserved as carried-forward flags where relevant to a specific meeting's preparation — never resolved or guessed at by this workflow.

Do not invent district process requirements, content rules, or meeting-flow guidance beyond what `DISTRICT_GUIDANCE.md` actually states.

---

# Meeting Checklist

Scope limited to **Before Meeting** and **During Meeting** only. After-meeting outcome capture (documenting decisions, updating the project, triggering Workflow 002) is intentionally out of scope for this workflow and reserved for potential future work — Workflow 007 does not attempt it, since it depends on the actual meeting record, which does not exist yet when this workflow runs.

### Before Meeting

- [ ] Project profile and source documents confirmed current (Workflow 002 run if needed).
- [ ] Meeting type, date, and (if Amendment) scope confirmed.
- [ ] Present Levels reviewed — human-reviewed Workflow 003 output if available, or profile-based fallback explicitly acknowledged.
- [ ] Goal Review status confirmed — human-reviewed Workflow 004 output if available, or its absence explicitly acknowledged.
- [ ] Any Workflow 005 goal drafts reviewed and their status (draft/reviewed/team-adopted) confirmed.
- [ ] Recent progress data (Workflow 006 output or raw evidence) reviewed for currency.
- [ ] Parent, student, and teacher input reviewed for currency; "Need to Collect Before Meeting" items addressed where possible.
- [ ] Transition information reviewed for currency, if applicable.
- [ ] Sensitive/Restricted Review Items reviewed by the case manager.
- [ ] Procedural/timeline items verified against `DISTRICT_GUIDANCE.md` (e.g., pre-meeting distribution of watermarked draft documents — Information/Eligibility, Present Levels, Statewide Assessment, Goals, Transition Pages if applicable, Special Factors; services/ed-setting pages are *not* sent home in advance, per district guidance).
- [ ] Excusal forms prepared in advance for any team member unable to attend the full meeting, per district guidance.

### During Meeting

The following are drawn directly from `DISTRICT_GUIDANCE.md` Section 5's IEP Meeting Process Commitments and Meeting Notes requirements — reproduced here as concise checklist items, not invented:

- [ ] Use an agenda, norms, outcomes, parking lot, and action plan (per district guidance).
- [ ] Introduce all team members by name and role at the start.
- [ ] Actively elicit, respond to, and capture parent input.
- [ ] Summarize main points per section rather than reading line-by-line, when a draft was sent home in advance; highlight per-section emphasis per district guidance (e.g., displaying current services before proposed changes).
- [ ] Confirm decisions reached are genuinely team decisions, not predetermined.
- [ ] Designate a note-taker (not the facilitator) before the meeting; document attendees/roles/purpose, start/end times, Procedural Safeguards and LEA Annual Medi-Cal Notification offered, participation (including any lack of participation), recommendations/questions/consent/disagreements, district responses to parent concerns, and action items/next steps, per district guidance.
- [ ] Note any unresolved follow-up items for after the meeting.

---

# LLM Prompt Structure

Use the uploaded project profile, current IEP, explicit Meeting Type/Date (and Amendment Scope if applicable), and whatever optional inputs are provided (human-reviewed Workflow 003/004/006 outputs, Workflow 005 drafts, recent input documents, evaluation materials, `DISTRICT_GUIDANCE.md`) to produce the output described above.

Rules:

- Never assemble a brief without an explicit Meeting Type; never assemble an Amendment-scoped brief without an explicit Amendment Scope.
- Never infer meeting type from dates or amendment scope from context.
- Never invent facts. Use only what is in the uploaded profile, IEP, and evidence/reviewed-output documents.
- Never silently run or simulate Workflow 003, Workflow 004, Workflow 005, or Workflow 006. When their output is unavailable, flag the gap per Missing Prerequisite Handling rather than filling it.
- Never generate a new goal disposition, goal draft, or progress classification — only cite ones that already exist from a reviewed upstream workflow, with explicit attribution.
- Apply the Decision-Prep Language Rules throughout — never phrase a discussion item as a settled team decision.
- Never fabricate a parent, student, or teacher position, concern, or likely question.
- Never convert mismatched progress-evidence measures into comparable data — apply the Core Comparability Safeguard when summarizing raw progress evidence.
- Never infer program/pathway status from indirect clues; use the required fallback sentence when status is not directly confirmed.
- Never make, confirm, or imply an eligibility, placement, service, or accommodation determination — label such items Professional Decision Required.
- Keep sensitive content out of the Executive Brief and general narrative sections; place it only in the dedicated Sensitive/Restricted Review Items section.
- Cite only district-guidance content actually present in `DISTRICT_GUIDANCE.md`; do not invent process requirements.
- Do not describe any part of this brief as finalized, team-adopted, or official — every output is draft preparation material requiring human review.

---

# Human Review Requirements

Workflow 007 output remains draft preparation material until reviewed by a human. Before relying on this brief, the case manager must verify:

- Meeting type, date, and (if applicable) amendment scope are correct.
- The project profile and source documents are current.
- Every Workflow 004 disposition, Workflow 005 draft, and Workflow 006 progress status quoted in this brief is explicitly attributed to its source workflow and was not silently re-derived or reinterpreted by Workflow 007 itself.
- Current vs. stale/missing/conflicting parent/student/teacher input is accurately classified.
- Goal and progress information is accurate against the underlying source documents.
- The assessment/evaluation summary (if present) is accurate and does not overstate findings or imply an eligibility determination.
- Current services/accommodations/supports are accurately summarized, with no implied recommendation.
- Sensitive content is handled per the Sensitive-Content Rule — not narrated as current or resolved without confirmation, and confined to its dedicated section.
- All unresolved gaps and conflicts remain visibly flagged, not smoothed over.
- All procedural/timeline items are confirmed against `DISTRICT_GUIDANCE.md` and current district practice, not assumed.
- No statement anywhere in this brief could be mistaken for an actual team decision.

---

# Relationship to Workflow 002

Workflow 002 keeps the project profile current. Workflow 007 must stop if the profile is stale relative to available approved documents and direct the case manager to run Workflow 002 first — this is a hard prerequisite, not a labeled fallback, because every section of this brief depends on the profile being trustworthy.

---

# Relationship to Workflow 003

Human-reviewed Workflow 003 Present Levels are the preferred source for this brief's Present Levels section for APR/Transition meetings. Workflow 007 does not recreate a Workflow 003 analysis — when unavailable, it uses only the explicitly labeled profile-based fallback (see Missing Prerequisite Handling), never a substitute presented as equivalent.

---

# Relationship to Workflow 004

Workflow 004 is the source of any reviewed goal disposition cited in this brief. Workflow 007 does not re-decide, reinterpret, or independently perform a goal-review analysis — it only cites Workflow 004's own reviewed conclusions, explicitly attributed, or states plainly that no such review has been completed.

---

# Relationship to Workflow 005

Workflow 005 is the source of any authorized goal draft cited in this brief. Workflow 007 always labels such content as a draft, with its actual review status, and never presents it as an adopted or team-decided goal.

---

# Relationship to Workflow 006

Workflow 006 is the preferred source of reviewed progress-status information for this brief's Goals/Goal Progress section. Workflow 007 may summarize raw progress evidence directly only when no Workflow 006 output exists, and must preserve the same comparability safeguards Workflow 006 itself applies.

---

# Relationship to Future Workflows

Workflow 007 never triggers another workflow automatically — it identifies missing prerequisites and lets the case manager decide which upstream workflow to run next. After-meeting outcome capture (documenting decisions made, updating the project profile, determining whether Workflow 002 is now needed) is intentionally out of scope for this workflow and is reserved for potential future work.

---

# Failure / Stop Conditions

Stop and do not proceed if any of the following are true:

- No project profile exists for this student.
- No current IEP is provided.
- The Meeting Type has not been explicitly stated.
- The Meeting Date/Target Date has not been explicitly stated.
- Meeting Type = Amendment and the Amendment Scope has not been explicitly stated.
- Meeting Type = Triennial/Reevaluation and no relevant evaluation/MDA document has been provided.
- The profile appears stale relative to available approved documents.
- A newly approved document exists that has not yet gone through Workflow 002.
- Uploaded source documents contain identifiers or otherwise are not approved/de-identified.
- There is a mismatch between the source documents' apparent student identity and the profile's student identity.
- The requested output would require an eligibility, placement, service, or accommodation determination — redirect to the appropriate IEP-team process; this workflow only labels such items Professional Decision Required.
- The requested output would require conclusions the evidence does not support.
- Sensitive clinical/safety/medical-risk content would require immediate interpretation, risk determination, or current-status judgment not supported by available records — flag for case-manager review rather than resolving it.

---

# Quality Check

Before considering the output ready for human review, verify that:

- The Source Readiness / Profile Currency Check was completed, including explicit confirmation of meeting type, date, and (if applicable) amendment scope.
- Every section reflects the labeling required by Missing Prerequisite Handling (incomplete / profile-based / source-based / unavailable) wherever a prerequisite was missing.
- No section silently recreated a missing Workflow 003, 004, 005, or 006 analysis.
- No goal disposition, goal draft, or progress classification was generated by Workflow 007 itself — all such content is attributed to its source workflow.
- The Decision-Prep Language Rules were followed throughout — no discussion item reads as a settled team decision.
- No parent/student/teacher position was fabricated; input currency was classified accurately.
- Sensitive content appears only in the dedicated Sensitive/Restricted Review Items section, not in the Executive Brief or general narrative.
- No eligibility, placement, service, or accommodation determination appears anywhere; all such items are labeled Professional Decision Required.
- Program/pathway status was not inferred from indirect clues; the required fallback sentence was used where relevant and unconfirmed.
- District-guidance content cited (especially the Meeting Checklist items) is drawn only from what `DISTRICT_GUIDANCE.md` actually states.
- The Executive Brief is genuinely concise and does not duplicate the full detail sections.
- Source traceability is sufficient for a human reviewer to verify each section against the underlying approved material.
- The brief is presented as draft preparation material only — never as finalized or official.
