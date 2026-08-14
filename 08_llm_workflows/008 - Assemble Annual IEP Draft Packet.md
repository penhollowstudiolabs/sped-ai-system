# **Workflow 008 — Assemble Annual IEP Draft Packet**

**Version:** 0.1
**Status:** Draft
**Last Updated:** 2026-08-13

---

# Purpose

Assemble reviewed and current-source IEP components into one organized Annual IEP drafting/assembly packet, so the case manager has a single workspace showing what's ready, what's current-but-unreviewed, what's missing, and what remains a decision — before transferring anything into SEIS.

Workflow 008 is an **assembly workflow with zero independent drafting authority**. It answers exactly one question:

> **"What reviewed or current content is ready to assemble into the Annual IEP draft, and what is still missing or awaiting a decision?"**

It does not answer any question already owned by another workflow — it assembles their **outputs**, attributed and labeled, never their analysis. Its governing hierarchy, applied to every section without exception:

> **Reviewed upstream artifact → approved direct-source current state → clearly labeled gap → Decision Required.**

Workflow 008 must never create content merely because an IEP section would otherwise be empty. Output remains draft assembly material only. Nothing produced by this workflow is the official IEP, is entered into SEIS, represents team agreement, represents parent consent, or represents a finalized decision.

**The central risk this workflow guards against is content blur:**
- Current documented state must not look like proposed content.
- Proposed content must not look team-approved.
- Provisional content must not look reviewed.
- Missing content must not be silently filled.
- Decision Required content must not be treated as transfer-ready.

Workflow 008 sits downstream of the full workflow sequence:

`Workflow 001` → `Workflow 002` → `Workflow 003` → `Workflow 004` → `Workflow 005` → `Workflow 006` → `Workflow 007` (optional) → **`Workflow 008 — Assemble Annual IEP Draft Packet`**

---

# When to Use

- An Annual Plan Review is upcoming and the case manager wants an organized pre-SEIS assembly of reviewed/current content.
- A current, accepted student project profile exists.
- The current IEP is available.
- Human-reviewed Workflow 003 Present Levels and human-reviewed Workflow 004 Goal Review both exist (hard prerequisites — see Required Inputs).

---

# When Not to Use

- The meeting is a Triennial, Reevaluation, Amendment, Transition-focused, or Exit/Eligibility Review meeting — Workflow 008 v0.1 supports Annual Plan Review assembly only. Current eligibility/evaluation dates may still be referenced as current-state information, but this workflow does not assemble a Triennial-specific packet.
- No human-reviewed Workflow 003 Present Levels exists — run Workflow 003 first; do not use Workflow 008 to generate a substitute.
- No human-reviewed Workflow 004 Goal Review exists — run Workflow 004 first; do not use Workflow 008 to independently review goals.
- The task is deciding eligibility, placement, services, service minutes, accommodations, modifications, ESY, transportation, or assistive technology — those are Decision Required items for the IEP team, not this workflow.
- The task is drafting or rewriting annual goal language — that is Workflow 005.
- The task is meeting-day discussion preparation — that is Workflow 007.
- No project profile exists for this student — run Workflow 001 first.
- Newer approved documents exist for this student but have not yet gone through Workflow 002.
- The task is finalizing SEIS-ready IEP content or claiming any content has been entered into SEIS.
- Source identity or student identity cannot be trusted.

---

# Explicit Non-Goals

Workflow 008 must not:

- Draft or rewrite Present Levels — that is Workflow 003's role.
- Independently analyze or re-decide a goal disposition — that is Workflow 004's role.
- Draft or rewrite annual goal language — that is Workflow 005's role, and Workflow 005 is the only source of drafted annual-goal language anywhere in this system.
- Generate a progress classification of its own — it may only cite one that already exists from Workflow 004 or Workflow 006.
- Reproduce Workflow 007's Executive Brief, agenda, discussion-prep structure, or Before/During Meeting Checklist.
- Determine eligibility, placement, services, service minutes, accommodations, modifications, ESY eligibility, transportation, or assistive technology need.
- Generate a student-specific rationale for ESY, transportation, or assistive technology in the absence of reviewed/human direction.
- Create a new transition decision.
- Fabricate or infer a parent, student, or teacher position not documented.
- Silently run or recreate Workflow 003, Workflow 004, Workflow 005, Workflow 006, or Workflow 007.
- Represent itself as the official IEP.
- Claim that content has been entered into SEIS.
- Claim team agreement or parent consent.
- Treat proposed content as finalized.
- Resolve a Decision Required item.
- Bypass case-manager review of any section.

---

# Required Inputs

Items 4 and 5 are **full-run hard prerequisites** — no fallback exists for any of these, and their absence stops the entire assembly run (see Source Readiness / Profile Currency Check):

1. **Current accepted student project profile:**

   `05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md`

2. **Current IEP.**

3. **Explicit Annual IEP target/date**, stated by the case manager.

4. **Human-reviewed Workflow 003 Present Levels.** If absent, **stop the entire assembly run** — see Source Readiness / Profile Currency Check. Do not generate a substitute Present Levels section, profile-based or otherwise — unlike Workflow 007, Workflow 008 permits no Present Levels fallback, because Workflow 003 exists specifically to produce this content and Workflow 008 sits closer to actual SEIS transfer.

5. **Human-reviewed Workflow 004 Goal Review.** If absent, **stop the entire assembly run** — see Source Readiness / Profile Currency Check. Do not independently review or assign a goal disposition to fill the gap.

---

# Optional Inputs

Used when available, and always identified with their exact review status wherever referenced:

- Workflow 005 goal drafts, with exact review status (draft pending review / human-reviewed draft / not yet team-adopted).
- Workflow 006 progress-report artifacts.
- Workflow 007 meeting-preparation artifact — **optional, not required.** Workflow 008 may use a reviewed Workflow 007 artifact when available, especially for input-currency classification, known readiness gaps, and already-organized source references. Workflow 008 must not require Workflow 007 as a prerequisite, and must not silently recreate Workflow 007's analysis if it is absent.
- Current parent/student/teacher input documents.
- Other relevant current approved source documents.
- `02_assets\district_knowledge\DISTRICT_GUIDANCE.md`.

---

# Source Readiness / Profile Currency Check

This section defines two distinct categories that must not be conflated:

### Full-run hard stops

Foundational prerequisites required before Annual IEP assembly can responsibly begin. Workflow 008 must **stop the entire assembly run** — producing no packet at all, not even a partially assembled one — if any of the following is true:

- The project profile is stale relative to available approved documents.
- The current IEP cannot be identified.
- The Annual IEP target/date is missing.
- Known approved documents are not reflected in the current profile.
- **A human-reviewed Workflow 003 Present Levels artifact is missing.** Use exactly: `MISSING HARD PREREQUISITE — WORKFLOW 003 REQUIRED`. Do not assemble the remainder of the Annual IEP packet. Do not create a substitute Present Levels section.
- **A human-reviewed Workflow 004 Goal Review artifact is missing.** Use exactly: `MISSING HARD PREREQUISITE — WORKFLOW 004 REQUIRED`. Do not assemble the remainder of the Annual IEP packet. Do not independently review goals.

If the profile is stale specifically, direct the case manager to run Workflow 002 first. For a missing Workflow 003 or Workflow 004 artifact, direct the case manager to run that workflow (and complete its human review) first. In every full-run hard-stop case, do not produce any other section of the packet — Workflow 008 must not generate a packet that appears substantially assembled before this foundation exists, since that risks exactly the content-blur/false-completeness impression this workflow exists to prevent.

### Section-level readiness states

Once all full-run hard prerequisites above are satisfied, Workflow 008 may continue despite section-level gaps — these do not stop the run. Verify explicitly, and reflect in the Assembly Readiness Summary:

- Workflow 005 goal drafts: present / absent, with review status.
- Workflow 006 progress-report artifacts: present / absent.
- Workflow 007 meeting-prep artifact: present / absent.
- Current parent/student/teacher input: current / stale / missing / conflicting.
- Any unresolved service/accommodation/transition/ESY/transportation/assistive-technology decision.

Represent each of these using the Section-Readiness Model below (`Provisional`, `Missing`, `Decision Required`, or `Not Applicable`, as appropriate) — never as a reason to stop the whole run.

---

# Section-Readiness Model

Use exactly these six states — do not create additional or competing status taxonomies:

- **Ready — Reviewed** — a reviewed upstream artifact exists and is appropriate for assembly.
- **Ready — Current Source** — no reviewed upstream artifact exists, but current direct-source information is safe to display as current documented state.
- **Provisional** — material exists but lacks the required review status or prerequisite analysis (e.g., an unreviewed Workflow 005 draft).
- **Missing** — a required artifact/input is absent. Name the missing prerequisite/workflow explicitly.
- **Decision Required** — the gap is not an assembly problem; it requires human/professional/team action. Do not split this into "Human Decision Required" vs. "Team Decision Required" — the distinction is too context-dependent to encode reliably in advance. When useful, the section text may explain what kind of confirmation or action is needed, but the status label remains exactly `Decision Required`.
- **Not Applicable** — the section genuinely does not apply to this student or this meeting.

Use the inline marker `DO NOT TRANSFER TO SEIS YET` wherever content is not safe for transfer — this applies to any section not marked `Ready — Reviewed`.

---

# Local Draft Artifact Convention

If the case manager chooses to save the assembled packet locally, use:

`05_safe_output\<STUDENT_FOLDER>\drafts\<NUMERIC_PREFIX>_ANNUAL_IEP_ASSEMBLY_DRAFT_YYYY-MM-DD.md`

Example: `05_safe_output\STUDENT_0007\drafts\0007_ANNUAL_IEP_ASSEMBLY_DRAFT_2026-10-15.md`

Rules (consistent with Workflows 003–007):

- Create the `drafts\` folder if it does not already exist.
- Never commit drafts to Git — this file remains local and gitignored, consistent with all other student case artifacts.
- Never overwrite an existing reviewed artifact without explicit case-manager approval.
- This draft does not replace, update, or modify the project profile in any way.
- No `profile_history` backup step is required for this workflow, because the project profile itself is never replaced.

---

# Step-by-Step Procedure

1. Locate the current accepted project profile and current IEP.
2. Confirm the explicit Annual IEP target/date.
3. Run the Source Readiness / Profile Currency Check. Stop the entire run — producing no packet — if the profile is stale, the current IEP cannot be identified, the Annual IEP target/date is missing, or a human-reviewed Workflow 003 or Workflow 004 artifact is absent. Direct the case manager to the appropriate workflow (Workflow 002, Workflow 003, or Workflow 004) as applicable.
4. Confirm presence/absence and review status of optional inputs (Workflow 005, 006, and 007 artifacts) — these are section-level, not full-run, considerations.
5. Gather whichever optional inputs are available (Workflow 005/006/007 outputs, current input documents, `DISTRICT_GUIDANCE.md`).
6. Assemble each section per the rules below, assigning a Section-Readiness status to each.
7. Build the Assembly Readiness Summary last, once every section's actual status is known.
8. Human review (see Human Review Requirements).
9. Save the draft artifact only if the case manager accepts it, using the Local Draft Artifact Convention above.
10. Do not update the project profile, run any other workflow, or make any IEP-team decision at any point in this process.

---

# Output Structure

## Assembly Readiness Summary

A concise scan of every major section, replacing Workflow 007's Executive Brief — this is an assembly-status view, not a discussion-prep view. Do not include meeting-discussion priorities or agenda items here. For each section, show:

| Section | Readiness Status | Source / Artifact | Transfer Readiness | Primary Gap / Action Needed |
|---|---|---|---|---|

## Student / IEP Context

Current factual context only: student folder reference, current IEP date, Annual IEP target/date, eligibility categories as currently documented.

## Present Levels

Use human-reviewed Workflow 003 output only. Status is normally `Ready — Reviewed`. (Its absence is a full-run hard stop per Source Readiness above — this section is never reached in that case.)

## Eligibility / Current Documented Status

Current-state reference only: eligibility category/categories, most recent evaluation date, relevant source citation. Do not determine continued eligibility, reinterpret evaluation results, or decide eligibility changes.

## Statewide Assessments

Current participation/support information only. Do not reproduce unnecessary psychometric data — no standard scores or percentiles, consistent with `DISTRICT_GUIDANCE.md` Section 2.

## Annual Goals

For every relevant current goal, distinguish:

- **Current active goal** — cited from the current IEP, never rewritten.
- **Workflow 004 reviewed disposition** — attributed explicitly to Workflow 004.
- **Workflow 005 draft availability/status** — if a draft exists, assemble it with its exact review status; if none exists for a goal carrying a Continue-with-Revision or Replace disposition, mark `Missing — Workflow 005 Authorization/Drafting Required`.
- **Blocking evidence/baseline issue** — if Workflow 005 attempted drafting but stopped (e.g., a non-comparable-baseline flag), preserve that stop reason exactly and mark the goal accordingly rather than treating it as simply "missing."
- **Decision Required items** — e.g., whether to authorize a revision at all.

If Workflow 004 says **Continue** and no new draft is needed, represent that accurately — this is not a gap. Never present a Workflow 005 draft as adopted/current goal language; it is always `Provisional` or `Ready — Reviewed` (as a draft), never the goal itself.

**Cross-goal findings:** Do not reproduce Workflow 004's full Cross-Goal Alignment Review here. Surface a concise, explicitly attributed flag only when a reviewed Workflow 004 cross-goal finding materially affects assembly readiness (e.g., "Workflow 004 identified a possible uncovered need that remains unresolved," "Workflow 004 flagged a measurement-alignment question across multiple goals requiring review before transfer"). Attribute it explicitly to Workflow 004; do not independently analyze, expand, or re-derive it.

## Progress / Prior Goal Status

Use this precedence order — do not show duplicate competing summaries from multiple sources for the same goal:

1. A reviewed Workflow 006 artifact, if one exists.
2. Workflow 004's own progress-status findings, if no Workflow 006 artifact exists.
3. Raw approved evidence, only if neither of the above exists — applying the same Core Comparability Safeguard established in Workflows 004–007 (never compute a change/proportion from mismatched tasks/units/scoring structures; never convert short-term-objective-level data into annual-goal progress).

## Transition

Assemble current documented/reviewed transition content: preferences/interests, postsecondary goals, course of study, activities/services, agency involvement, graduation/credit status. No new transition decisions. Program/pathway status remains direct-source-only; if not directly confirmed, state exactly:

> "Program/pathway status is not confirmed from available approved sources; short-term-objective requirements require human verification."

Note the district's graduation-plan-discussion requirement (`DISTRICT_GUIDANCE.md` Section 6): required beginning before age 14 and at each APR/Reevaluation thereafter, covering the differences between the 225-credit Diploma, Certificate of Completion, and Alternative Pathway to a Diploma, the right to continue receiving services until age 22 unless earning a 225-credit Diploma, and the team's graduation pathway recommendation. Workflow 008 may note whether this discussion is documented as having occurred; it does not conduct the discussion or recommend a pathway.

## Special Factors

Current documented state only. Do not create new determinations.

## Services / Educational Setting

Display current documented services, minutes/frequency, location, and current educational setting exactly as they appear in the current IEP. Note `DISTRICT_GUIDANCE.md` Section 4's principle that services align with identified needs and annual goals ("goals drive services") as a reminder only — do not compute or imply a specific service recommendation from it.

Any proposed change is `Decision Required`. If a generic placeholder is useful, use only:

> `PROPOSED CONTENT — HUMAN/TEAM ENTRY REQUIRED`

Do not mirror SEIS's own service-entry field structure (Provider Agency, Delivery Model, session counts, etc.) — a generic placeholder keeps the incompleteness obvious; a SEIS-field-shaped placeholder risks looking like a completed proposal rather than an empty one.

## Accommodations / Modifications / Other Supports

Assemble current documented state, maintaining the distinctions `DISTRICT_GUIDANCE.md` Section 4 itself uses:

- **Accommodations** — access supports that do not fundamentally alter instructional level, content, or performance expectations.
- **Modifications** — supports that do fundamentally alter or lower instructional level, content, or performance expectations, used only when accommodations alone are insufficient. Note whether current documented modification language matches the district's templated SEIS "Other" language pattern for the student's program type (e.g., Certificate of Completion vs. Alternative Pathway), without generating new modification language.
- **Other Supports** — e.g., Education Specialist/General Education consultation, specialized equipment, "Extra Support" per a SCIA determination — as currently documented.

Do not independently add, remove, or rewrite any of these. Any proposed change is `Decision Required`. Workflow 008 has no accommodation-writing or modification-writing authority — that capability, if ever built, belongs to a separate, explicitly authorized drafting workflow, not this assembly workflow.

## ESY / Transportation / Assistive Technology

`DISTRICT_GUIDANCE.md` Section 4 establishes APR-related consideration requirements for each of these three areas. For each:

- Show current documented status (e.g., current ESY recommendation and rationale, if any; current transportation arrangement and rationale; current assistive technology, if any).
- Cite the applicable approved source.
- Note the applicable district annual-consideration requirement: ESY eligibility must be based on regression/recoupment data (absence of data is not a reason to skip consideration — it triggers a data-collection plan instead); Transportation is an IEP-team decision requiring individualized, disability-related rationale; Assistive Technology consideration is required at every Annual Plan Review and must not be predetermined, with tool functions described generically rather than by specific product name if recommended.
- Identify unresolved or missing rationale where applicable.
- Mark `Decision Required` when the annual decision/consideration has not yet been documented as having occurred.

Do not recommend an outcome for ESY, transportation, or assistive technology. Do not invent a student-specific rationale. Do not use the source's tentative/update-sensitive ESY calendar dates as durable guidance — `DISTRICT_GUIDANCE.md` itself flags these dates as not yet finalized and update-sensitive; the eligibility/rationale-language guidance is durable, the specific dates are not, and this distinction must be preserved rather than guessed at.

## Parent / Student / Teacher Input

If a reviewed Workflow 007 artifact exists, reuse its input-currency classification by explicit attribution — do not re-run that analysis independently. If no Workflow 007 artifact exists, a lightweight classification is permitted, based only on direct approved evidence:

- Current
- Stale
- Missing
- Conflicting

Provide clearly empty, human-entry placeholders for new input where needed. Never fabricate a position, concern, or question on behalf of anyone who has not documented one.

## Unresolved Data Gaps

List unresolved factual/source gaps that affect assembly (e.g., an eligibility-history inconsistency, a stale-input gap, a data-collection gap). Do not resolve them here.

## Sensitive / Restricted Review Items

Kept structurally **outside** the transferable IEP content sections — not folded into Present Levels, Social-Emotional narrative, or any other content section. Carries forward the sensitive clinical / mental-health / safety / self-harm / threat / abuse / disciplinary / medical-risk content rule established in Workflow 003 and carried through Workflows 006–007:

- Unresolved sensitive content is not copied into draft-to-SEIS content unless it is directly relevant, currently supported, human-confirmed, and appropriate for the specific IEP section.
- Do not narrate historical unresolved information as current or resolved.
- If a sensitive issue blocks completion of an IEP section, flag the block explicitly in that section (referencing this section, not reproducing the detail) rather than silently producing a thinner section.

## Decision Required Items

Consolidate every student-specific decision Workflow 008 cannot make, drawn from the `Decision Required` statuses assigned throughout the packet. Examples: goal authorization/adoption, services/minutes, placement, accommodation/modification changes, ESY, transportation, assistive technology, unresolved transition decisions, and any cross-goal issue explicitly identified by Workflow 004 (attributed, not re-analyzed). Do not transform any of these into a recommendation.

## Draft-to-SEIS Checklist

Distinct from Workflow 007's Before/During Meeting Checklist — this checklist concerns transfer readiness, not meeting logistics.

- [ ] Profile/source documents confirmed current.
- [ ] Annual IEP target/date verified.
- [ ] Present Levels reviewed (human-reviewed Workflow 003 output used).
- [ ] Workflow 004 Goal Review current and human-reviewed.
- [ ] Goal drafts (Workflow 005) reviewed where applicable; missing drafts flagged, not filled.
- [ ] Progress evidence current and comparable (Core Comparability Safeguard applied where raw evidence was used).
- [ ] Parent/student/teacher input current, or flagged as stale/missing/conflicting.
- [ ] Statewide-assessment section verified against current documented state.
- [ ] Services/current educational setting verified.
- [ ] Accommodations/modifications/other supports current state verified.
- [ ] Transition content current; graduation-plan-discussion documentation checked where applicable.
- [ ] ESY consideration documented.
- [ ] Transportation consideration documented.
- [ ] Assistive Technology consideration documented.
- [ ] Sensitive/restricted items reviewed by the case manager.
- [ ] Decision Required fields remain clearly separated from assembled content.
- [ ] District timelines/compliance reminders verified (e.g., Annual Plan Review due date = one year minus one day from Part I; delay-code awareness if applicable).
- [ ] Source/artifact trace complete.
- [ ] No provisional, missing, or Decision Required material was treated as final.
- [ ] No content marked `DO NOT TRANSFER TO SEIS YET` was transferred.

## Source / Artifact Trace

Every major section identifies its controlling source or upstream workflow artifact and that artifact's review status, sufficient for a human reviewer to verify each section against the underlying approved material.

---

# Current vs. Proposed Content Labeling

The Section-Readiness Model above is the **only** primary status system — do not create a second, overlapping label taxonomy. Use the inline marker `DO NOT TRANSFER TO SEIS YET` wherever content is not safe for transfer (i.e., anywhere not marked `Ready — Reviewed`). A section marked `Ready — Reviewed` may be marked:

> "Ready for SEIS transfer pending human confirmation"

but must never imply that transfer has actually occurred.

---

# SEIS-Transfer Boundary

Workflow 008 prepares material for human transfer into SEIS. It must never claim:

- This is the official IEP.
- Content has been entered into SEIS.
- The team agreed.
- Parent consent was obtained.
- A proposal became final.
- A Decision Required item was resolved.

---

# LLM Prompt Structure

Use the uploaded project profile, current IEP, explicit Annual IEP target/date, human-reviewed Workflow 003 and Workflow 004 outputs, and whatever optional inputs are provided (Workflow 005/006/007 outputs, current input documents, `DISTRICT_GUIDANCE.md`) to produce the output described above.

Rules:

- Never assemble without an explicit Annual IEP target/date.
- Never invent facts. Use only what is in the uploaded profile, IEP, and evidence/reviewed-output documents.
- If human-reviewed Workflow 003 Present Levels is absent, stop the entire run with `MISSING HARD PREREQUISITE — WORKFLOW 003 REQUIRED` and generate no substitute content or partial packet.
- If human-reviewed Workflow 004 Goal Review is absent, stop the entire run with `MISSING HARD PREREQUISITE — WORKFLOW 004 REQUIRED` and perform no independent goal review or partial packet.
- Never draft or imply annual goal language of your own — only assemble a Workflow 005 draft that already exists, with its exact review status.
- Never generate a progress classification independently — cite Workflow 004 or Workflow 006's existing findings only, applying the precedence order and comparability safeguard when raw evidence must be used.
- Never reproduce Workflow 004's full Cross-Goal Alignment Review — cite only a concise, attributed flag when it materially affects assembly readiness.
- Never require a Workflow 007 artifact; use it when available, and do not silently recreate its analysis when absent.
- Never generate a service, placement, accommodation, modification, ESY, transportation, or assistive-technology recommendation — mark these `Decision Required`.
- Never use a SEIS-field-shaped placeholder for a proposed service/accommodation/modification — use the generic `PROPOSED CONTENT — HUMAN/TEAM ENTRY REQUIRED` marker only.
- Never infer program/pathway status from indirect clues; use the required fallback sentence when status is not directly confirmed.
- Never fabricate a parent, student, or teacher position.
- Keep sensitive content out of general narrative sections; place it only in the dedicated Sensitive/Restricted Review Items section, and flag (without reproducing detail) when it blocks completion of another section.
- Cite only district-guidance content actually present in `DISTRICT_GUIDANCE.md`; do not invent process requirements, rationale language, or dates — and never present the source's own flagged tentative/update-sensitive dates (e.g., ESY calendar dates) as durable.
- Apply the Section-Readiness Model consistently across every section; do not invent additional status labels.
- Never describe any part of this packet as finalized, entered into SEIS, team-approved, or consented to.

---

# Human Review Requirements

Workflow 008 output remains draft assembly material until reviewed by a human. Before relying on any portion for SEIS transfer, the case manager must verify:

- Profile/source state is current.
- The Annual IEP target/date is correct.
- Every section's readiness status is accurate.
- Every upstream workflow's review status is accurately represented.
- Current documented state is not confused with proposed content anywhere in the packet.
- Present Levels content matches the reviewed Workflow 003 artifact.
- Workflow 004 dispositions are accurately attributed, not restated as Workflow 008's own findings.
- Workflow 005 drafts (or their absence/stop reasons) are accurately represented.
- Progress evidence is current and was compared only across genuinely comparable measures.
- Services/current educational setting are accurate.
- Accommodations/modifications/other-supports current state is accurate.
- Transition content is current.
- Input-currency classification is accurate.
- Sensitive/restricted content is appropriately separated from transferable sections.
- District-guidance reminders (timelines, ESY/transportation/AT consideration requirements, graduation-plan-discussion requirement) are verified against current district practice, not assumed.
- All Decision Required items remain genuinely unresolved until actual human/team action — none has been silently treated as decided.
- **No section marked Provisional, Missing, or Decision Required was copied into SEIS or treated as though it were Ready — Reviewed.**

---

# Relationship to Workflow 002

Workflow 002 keeps the project profile current. Workflow 008 must stop if the profile is stale relative to available approved documents and direct the case manager to run Workflow 002 first — every section of this packet depends on the profile being trustworthy.

---

# Relationship to Workflow 003

Workflow 003 is the required, reviewed source for the Present Levels section, and its absence is a full-run hard stop for Workflow 008 (`MISSING HARD PREREQUISITE — WORKFLOW 003 REQUIRED`) — not a section-level gap. Workflow 008 does not draft or reconstruct Present Levels under any circumstance.

---

# Relationship to Workflow 004

Workflow 004 is the required, reviewed source for goal dispositions and any cited cross-goal findings, and its absence is a full-run hard stop for Workflow 008 (`MISSING HARD PREREQUISITE — WORKFLOW 004 REQUIRED`) — not a section-level gap. Workflow 008 does not re-decide, reinterpret, or independently perform a goal-review analysis.

---

# Relationship to Workflow 005

Workflow 005 is the only source of drafted annual-goal language anywhere in this system. Workflow 008 assembles Workflow 005's output, with its exact review status, and never presents it as adopted or current goal language. Where a goal's disposition calls for drafting and no Workflow 005 artifact exists, this is represented as a missing prerequisite, not filled in.

---

# Relationship to Workflow 006

Workflow 006 is the preferred source of reviewed progress-status information, ahead of Workflow 004's own progress findings and raw evidence, per the precedence order in Progress / Prior Goal Status above.

---

# Relationship to Workflow 007

Workflow 007 answers *"What do I need to know and discuss at the meeting?"* Workflow 008 answers *"What reviewed/current content is ready to assemble into the Annual IEP draft, and what is still missing or awaiting a decision?"* These are distinct purposes, and Workflow 008 does not reproduce Workflow 007's Executive Brief, agenda, discussion-prep structure, or Before/During Meeting Checklist. Workflow 007 is optional for Workflow 008 — used for input-currency classification and readiness context when available, never required, and never silently recreated when absent.

---

# Relationship to Future Post-Meeting Work

Workflow 008 stops at pre-meeting/pre-SEIS assembly. It does not include actual team outcomes, consent, finalization, post-meeting corrections, final IEP ingestion, project-profile updates, or follow-up action tracking. These belong to Workflow 002 (for profile updates once new approved documents exist) and/or a future post-meeting-outcome-capture workflow not yet built.

---

# Failure / Stop Conditions

Stop and do not proceed with the full assembly if any of the following are true:

- No project profile exists for this student.
- No current IEP is provided.
- The Annual IEP target/date has not been explicitly stated.
- The profile appears stale relative to available approved documents.
- A newly approved document exists that has not yet gone through Workflow 002.
- **No human-reviewed Workflow 003 Present Levels artifact exists** — use `MISSING HARD PREREQUISITE — WORKFLOW 003 REQUIRED` and produce no packet.
- **No human-reviewed Workflow 004 Goal Review artifact exists** — use `MISSING HARD PREREQUISITE — WORKFLOW 004 REQUIRED` and produce no packet.
- Uploaded source documents contain identifiers or otherwise are not approved/de-identified.
- There is a mismatch between the source documents' apparent student identity and the profile's student identity.
- The requested output would require making an eligibility, placement, service, accommodation, modification, ESY, transportation, or assistive-technology determination — redirect; this workflow only labels such items `Decision Required`.
- The requested output would require conclusions the evidence does not support.

All conditions above are **full-run hard stops** — no partial packet is produced in any of these cases. This differs from a missing Workflow 005, 006, or 007 artifact, or an unresolved service/accommodation/transition/ESY/transportation/assistive-technology decision, none of which stop the run — those are represented at the section level using `Provisional`, `Missing`, `Decision Required`, or `Not Applicable`, per the Section-Readiness Model.

---

# Quality Check

Before considering the output ready for human review, verify that:

- The Source Readiness / Profile Currency Check was completed, including explicit confirmation of the Annual IEP target/date and the presence of human-reviewed Workflow 003 and Workflow 004 artifacts.
- If either full-run hard prerequisite (Workflow 003 or Workflow 004) was absent, the run stopped entirely with the exact required marker and no partial packet was produced — the two-tier distinction between full-run hard stops and section-level readiness states was not conflated.
- Every section carries one of the six defined Section-Readiness statuses — no additional or competing status label was introduced.
- Present Levels was assembled only from the human-reviewed Workflow 003 artifact (its absence having already stopped the run, not produced a partial section).
- Annual Goals was assembled only from the human-reviewed Workflow 004 artifact (its absence having already stopped the run, not produced a partial section).
- No annual goal language was drafted by Workflow 008 itself — only Workflow 005 drafts, with exact review status, were assembled.
- No progress classification was generated independently — only cited from Workflow 004, Workflow 006, or (with the comparability safeguard applied) raw evidence, following the stated precedence order.
- Workflow 004's full Cross-Goal Alignment Review was not reproduced — only a concise, attributed flag when materially relevant.
- No service, placement, accommodation, modification, ESY, transportation, or assistive-technology recommendation appears anywhere — all such items are `Decision Required`.
- No SEIS-field-shaped placeholder was used for proposed services/accommodations/modifications — only the generic `PROPOSED CONTENT — HUMAN/TEAM ENTRY REQUIRED` marker.
- Sensitive content appears only in the dedicated Sensitive/Restricted Review Items section, structurally separate from transferable content, with blocked sections flagged rather than silently thinned.
- Program/pathway status was not inferred from indirect clues; the required fallback sentence was used where relevant and unconfirmed.
- District-guidance content cited is drawn only from what `DISTRICT_GUIDANCE.md` actually states, and tentative/update-sensitive dates were not presented as durable.
- The Assembly Readiness Summary accurately reflects every section's actual status.
- The packet is presented as draft assembly material only — never as the official IEP, as entered into SEIS, or as team-approved.
