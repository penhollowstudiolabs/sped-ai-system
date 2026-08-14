# Workflow 008 Run Template — Assemble Annual IEP Draft Packet

**Workflow:** 008 — Assemble Annual IEP Draft Packet
**Use For:** Controlled real-case use of Workflow 008
**Status:** Draft
**Last Updated:** 2026-08-13

---

# Purpose

This is a reusable launch prompt/checklist for running Workflow 008 on one student, for one explicit Annual IEP target/date, using only approved de-identified safe-output files. It exists so a case manager can launch a Workflow 008 run without rereading the full workflow file each time. It is not a new workflow — it is a practical run sheet for `08_llm_workflows\008 - Assemble Annual IEP Draft Packet.md`, which remains the controlling document for all behavior and safety rules.

**Workflow 008 has zero independent drafting authority.** It assembles reviewed and current-source content, labels every gap explicitly, and separates Decision Required material — it does not fill a missing section just to make the packet look complete. This run template cannot be used to generate goal language, present-levels narrative, service/accommodation recommendations, or any other original content; any output that reads like original drafting rather than assembly should be treated as a defect, not a usable packet.

---

# Before You Start

- [ ] Confirm the student has a current, accepted project profile.
- [ ] Confirm the current IEP is available.
- [ ] Decide and write down the **exact Annual IEP target/date**. Do not infer it from the current IEP cycle.
- [ ] Confirm this is genuinely an **Annual Plan Review**. Workflow 008 v0.1 supports Annual Plan Review assembly only — if the actual meeting is Triennial, Reevaluation, Amendment, Exit/Eligibility Review, or another type, stop here; this workflow is not yet built for that scope.
- [ ] Confirm a **human-reviewed Workflow 003 Present Levels** artifact exists for this student. This is a full-run hard prerequisite — there is no fallback.
- [ ] Confirm a **human-reviewed Workflow 004 Goal Review** artifact exists for this student. This is a full-run hard prerequisite — there is no fallback.
- [ ] Note whether Workflow 005 goal drafts, a Workflow 006 progress-report artifact, or a Workflow 007 meeting-prep artifact exist — these are optional and their absence does not block the run, but their review status should be known before starting.
- [ ] Confirm any newer approved document has already gone through Workflow 002.
- [ ] Confirm no original PDFs or identifying documents will be used.

---

# Required Inputs

```
05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md
05_safe_output\<STUDENT_FOLDER>\<CURRENT IEP>.md
05_safe_output\<STUDENT_FOLDER>\drafts\<HUMAN-REVIEWED WORKFLOW 003 PRESENT LEVELS>.md
05_safe_output\<STUDENT_FOLDER>\drafts\<HUMAN-REVIEWED WORKFLOW 004 GOAL REVIEW>.md
08_llm_workflows\008 - Assemble Annual IEP Draft Packet.md
```

These five are **full-run hard prerequisites**. If either reviewed artifact is missing, the run stops entirely — see Source Readiness Check below.

---

# Optional Inputs

Include only what is actually relevant, not everything that exists:

```
<WORKFLOW 005 GOAL DRAFTS — with exact review status>
<WORKFLOW 006 PROGRESS-REPORT ARTIFACT>
<WORKFLOW 007 MEETING-PREP ARTIFACT>
<CURRENT APPROVED PARENT/STUDENT/TEACHER INPUT>
<OTHER RELEVANT APPROVED SOURCE DOCUMENTS>
02_assets\district_knowledge\DISTRICT_GUIDANCE.md
```

Absence of any of these is a **section-level** issue, represented via the Section-Readiness Model — it never stops the run once the full-run hard prerequisites above are satisfied.

---

# Annual IEP Target

Fill this in explicitly before launching — do not let the run assume any of these:

| Field | Value |
|---|---|
| Student folder | |
| Numeric prefix | |
| Annual IEP target/date | |
| Meeting type confirmed as Annual Plan Review? | Yes / No — if No, stop; this workflow does not support other meeting types in v0.1 |

---

# Source Readiness Check

Before assembling anything, verify:

- Profile exists and is current relative to all known approved documents.
- Current IEP is identifiable.
- Annual IEP target/date is explicit.
- A human-reviewed Workflow 003 Present Levels artifact exists.
- A human-reviewed Workflow 004 Goal Review artifact exists.

**All of the following are full-run hard stops — no partial packet is produced in any of these cases:**

- If the profile is stale, or known approved documents are not incorporated into it: **STOP** and direct the case manager to run Workflow 002 first.
- If no human-reviewed Workflow 003 artifact exists: **STOP** with `MISSING HARD PREREQUISITE — WORKFLOW 003 REQUIRED`. Do not produce a partial packet. Do not independently recreate a Present Levels summary.
- If no human-reviewed Workflow 004 artifact exists: **STOP** with `MISSING HARD PREREQUISITE — WORKFLOW 004 REQUIRED`. Do not produce a partial packet. Do not independently review the goal set.
- If the current IEP cannot be identified, or the Annual IEP target/date is missing: **STOP** and request the missing item.
- If the requested meeting is not an Annual Plan Review: **STOP** and state that Workflow 008 v0.1 supports Annual Plan Review assembly only.

Once all of the above pass, proceed — the absence of a Workflow 005, 006, or 007 artifact, or an unresolved student-specific decision, is a **section-level** gap represented via the Section-Readiness Model, and does not stop the run.

---

# Launch Prompt

Paste the following into an LLM project or chat, filling in the placeholders, after uploading the files listed above:

```
Run Workflow 008 — Assemble Annual IEP Draft Packet (08_llm_workflows\008 - Assemble Annual IEP Draft Packet.md) exactly as written.

Student folder: <STUDENT_FOLDER>
Numeric prefix: <NUMERIC_PREFIX>
Annual IEP target/date: <ANNUAL_TARGET_DATE> — do not infer this from the current IEP cycle; use exactly what I stated.
Meeting type: Annual Plan Review. If anything in the uploaded material suggests this is actually a Triennial, Reevaluation, Amendment, or Exit/Eligibility Review, stop and tell me — do not proceed as though it were an Annual Plan Review.

Use only the uploaded approved de-identified files. Do not use or assume access to any original PDF or identifying document.

Before assembling anything, perform the Source Readiness Check. The following are full-run hard stops — if any apply, stop the entire run and produce no packet at all, not even a partial one: the profile is stale or does not reflect all known approved documents (tell me to run Workflow 002 first); the current IEP cannot be identified; the Annual IEP target/date is missing; no human-reviewed Workflow 003 Present Levels artifact was uploaded (stop with "MISSING HARD PREREQUISITE — WORKFLOW 003 REQUIRED" and do not generate a substitute Present Levels section); no human-reviewed Workflow 004 Goal Review artifact was uploaded (stop with "MISSING HARD PREREQUISITE — WORKFLOW 004 REQUIRED" and do not independently review the goal set).

Once those prerequisites are confirmed present, apply this governing hierarchy to every section: reviewed upstream artifact → approved direct-source current state → clearly labeled gap → Decision Required. Never jump over a missing upstream artifact by generating substitute content.

Use exactly these six Section-Readiness statuses throughout, and no others: Ready — Reviewed; Ready — Current Source; Provisional; Missing; Decision Required; Not Applicable. Use the inline marker "DO NOT TRANSFER TO SEIS YET" on any content not marked Ready — Reviewed.

Produce an Assembly Readiness Summary as the primary at-a-glance view — a structured scan of every section showing Section, Readiness Status, Source/Artifact, Transfer Readiness, and Primary Gap/Action Needed. This is not a meeting-prep Executive Brief; do not include discussion priorities or agenda items.

For Present Levels, use the human-reviewed Workflow 003 artifact only — never summarize directly from the profile or IEP as a fallback. This section should normally be Ready — Reviewed.

For Eligibility/Current Documented Status, show only current eligibility category/categories, the latest relevant evaluation date, and the controlling source. Do not determine continued eligibility or reinterpret evaluation results.

For Statewide Assessments, show only current participation/support information. Do not reproduce standard scores, percentiles, or unnecessary psychometric detail, and do not turn this into a reevaluation summary.

For Annual Goals, distinguish for every current goal: the current active goal as documented; the Workflow 004 reviewed disposition, attributed explicitly to Workflow 004; whether a Workflow 005 draft exists and its exact review status; any blocked-drafting reason Workflow 005 itself produced (preserve it exactly, do not paper over it); and any Decision Required item. If Workflow 004 says Continue and no new draft is needed, represent that accurately — it is not a gap. If the disposition is Continue with Revision or Replace and no Workflow 005 artifact exists, mark "Missing — Workflow 005 Authorization/Drafting Required" and add "DO NOT TRANSFER TO SEIS YET." Never draft goal language yourself — Workflow 005 is the only source of drafted annual-goal language anywhere in this system. Do not reproduce Workflow 004's full Cross-Goal Alignment Review — cite only a concise, attributed flag when it materially affects assembly readiness.

For Progress/Prior Goal Status, use this precedence and do not show competing summaries from multiple sources for the same goal: a reviewed Workflow 006 artifact first; Workflow 004's own progress-status findings if no Workflow 006 artifact exists; raw approved evidence only if neither exists, applying the same comparability safeguard as always — never compare mismatched tasks/units/scoring structures, never convert short-term-objective-level data into annual-goal progress, never invent a status classification.

For Transition, assemble only directly documented/reviewed preferences/interests, postsecondary goals, course of study, activities/services, agency involvement, and graduation/credit status. No new transition decisions. Never infer program/pathway status (e.g., CAA vs. non-CAA) from indirect evidence — if not directly confirmed, state exactly: "Program/pathway status is not confirmed from available approved sources; short-term-objective requirements require human verification."

For Special Factors, show current documented state only — no new determinations.

For Services/Educational Setting, assemble current documented services, minutes/frequency, location, and setting exactly as they appear in the current IEP. Any proposed change is Decision Required. If a placeholder is useful, use only the generic marker "PROPOSED CONTENT — HUMAN/TEAM ENTRY REQUIRED" — never a SEIS-field-shaped placeholder that could look like a completed proposal.

For Accommodations/Modifications/Other Supports, assemble current documented state, keeping these three categories distinct. Do not independently add, remove, or rewrite any of them. Any proposed change is Decision Required — you have no accommodation- or modification-drafting authority.

For ESY/Transportation/Assistive Technology, show current documented status for each, cite the controlling source, note the applicable district annual-consideration requirement, flag missing rationale/consideration where the record supports it, and mark Decision Required where the annual decision remains unresolved. Do not recommend an outcome for any of the three. Do not invent a rationale. Do not treat the source's tentative/update-sensitive ESY calendar dates as durable guidance.

For Parent/Student/Teacher Input: if a reviewed Workflow 007 artifact was uploaded, reuse its input-currency classification by explicit attribution rather than redoing the analysis. If none was uploaded, use only a lightweight direct-source classification (Current/Stale/Missing/Conflicting). Never fabricate input; use clear human-entry placeholders where updated input is needed.

Use a dedicated Sensitive/Restricted Review Items section, kept structurally outside the transferable IEP content sections. Unresolved sensitive clinical, mental-health, safety, self-harm, threat, abuse, disciplinary, or medical-risk content must not be copied into transfer-ready sections unless it is directly relevant, currently supported, human-confirmed, and appropriate to the specific section. If such an issue blocks completion of a section, flag the block explicitly there rather than reproducing the detail or silently thinning the section. Never narrate historical unresolved material as current or resolved.

Consolidate all unresolved student-specific decisions into a Decision Required Items section — goal authorization/adoption, service/minute changes, placement, accommodation/modification changes, ESY, transportation, assistive technology, unresolved transition decisions, and any material Workflow 004 cross-goal flag (attributed, not re-analyzed). Do not transform any of these into a recommendation.

Produce a Draft-to-SEIS Checklist — distinct from any meeting checklist — verifying: profile/source currency; Annual target/date; Present Levels and Workflow 004 review status; Workflow 005 goal-draft status where applicable; progress-evidence currency/comparability; parent/student/teacher input; statewide-assessment content; services/current state; accommodations/modifications/current state; transition content; ESY/Transportation/Assistive-Technology consideration; sensitive/restricted review; Decision Required separation; district timeline/compliance reminders; source/artifact trace; and confirmation that no Provisional/Missing/Decision Required content was treated as final and nothing marked "DO NOT TRANSFER TO SEIS YET" was transferred.

Use `DISTRICT_GUIDANCE.md` only where it actually applies — Present Levels rules, Services and Supports (including ESY/Transportation/Assistive Technology requirements), draft-distribution constraints relevant to preparation, and compliance reminders. Preserve known unresolved district-guidance gaps rather than guessing; do not invent missing dates or rules.

Keep this run distinct from Workflow 007: Workflow 007 answers "what do I need to know and discuss at the meeting?"; this workflow answers "what reviewed/current content is ready to assemble into the Annual IEP draft, and what is still missing or awaiting a decision?" Do not reproduce a Workflow 007 Executive Brief, meeting agenda, discussion priorities, or Before/During Meeting Checklist.

Do not create or modify any file. Do not save a draft artifact unless I explicitly instruct you to after I've completed human review.
```

---

# Output Required

1. Source Readiness result (pass, or the exact full-run stop reason).
2. Assembly Readiness Summary (Section / Readiness Status / Source-Artifact / Transfer Readiness / Primary Gap-Action Needed).
3. Full section-by-section Annual IEP assembly packet: Student/IEP Context; Present Levels; Eligibility/Current Documented Status; Statewide Assessments; Annual Goals; Progress/Prior Goal Status; Transition; Special Factors; Services/Educational Setting; Accommodations/Modifications/Other Supports; ESY/Transportation/Assistive Technology; Parent/Student/Teacher Input; Unresolved Data Gaps; Sensitive/Restricted Review Items.
4. Decision Required Items (consolidated).
5. Draft-to-SEIS Checklist.
6. Source / Artifact Trace.

Every major section must carry: a readiness status (one of the six defined states), its controlling source/artifact, and a transfer-readiness indication.

The required content of each element is defined in `08_llm_workflows\008 - Assemble Annual IEP Draft Packet.md` and is not repeated here.

---

# Human Review Before SEIS Transfer

- [ ] Verify source/profile state is current.
- [ ] Verify the Annual IEP target/date is correct.
- [ ] Verify every section's readiness status is accurate.
- [ ] Verify every upstream artifact's review status is correctly represented.
- [ ] Verify current documented state is not confused with proposed content anywhere in the packet.
- [ ] Verify Present Levels content is faithfully assembled from the reviewed Workflow 003 artifact.
- [ ] Verify Workflow 004 findings are accurately attributed, not restated as Workflow 008's own conclusions.
- [ ] Verify Workflow 005 drafts (or their absence/stop reasons) are accurately represented.
- [ ] Verify progress evidence is current and was compared only across genuinely comparable measures.
- [ ] Verify Services/Educational Setting current-state accuracy.
- [ ] Verify Accommodations/Modifications/Other Supports current-state accuracy.
- [ ] Verify Transition content is current.
- [ ] Verify parent/student/teacher input-currency classification is accurate.
- [ ] Verify sensitive/restricted material is appropriately separated from transferable content.
- [ ] Verify district-guidance reminders against current district practice, not assumed.
- [ ] Verify every Decision Required item remains genuinely unresolved until actual human/team action.
- [ ] **Verify no section marked Provisional, Missing, or Decision Required was copied into SEIS or treated as though it were Ready — Reviewed.**
- [ ] Manually revise before any content is entered into SEIS.

---

# Save Convention

After human review only, save to:

```
05_safe_output\<STUDENT_FOLDER>\drafts\<NUMERIC_PREFIX>_ANNUAL_IEP_ASSEMBLY_DRAFT_YYYY-MM-DD.md
```

Example: `05_safe_output\STUDENT_0007\drafts\0007_ANNUAL_IEP_ASSEMBLY_DRAFT_2026-10-15.md`

Rules:

- Create only after case-manager approval.
- Never overwrite an existing reviewed artifact without explicit approval.
- Never commit to Git.
- Never replace the project profile.

---

# Stop Conditions

Stop the entire run — producing no packet — when:

- The project profile is stale.
- Known approved documents are missing from the profile.
- The current IEP cannot be identified.
- The Annual IEP target/date is missing.
- A human-reviewed Workflow 003 Present Levels artifact is missing.
- A human-reviewed Workflow 004 Goal Review artifact is missing.
- The requested meeting type is not Annual Plan Review.

After all of the above pass, section-level gaps (missing Workflow 005/006/007 artifacts, unresolved student-specific decisions) do not stop the run — represent them via the Section-Readiness Model instead.
