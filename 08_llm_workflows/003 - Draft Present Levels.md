# **Workflow 003 — Draft Present Levels**

**Version:** 0.2
**Status:** Draft
**Last Updated:** 2026-08-13

---

# Purpose

Draft Present Levels of Academic Achievement and Functional Performance (PLAAFP) language for an upcoming IEP, using the student's maintained project profile, the district guidance foundation (`DISTRICT_GUIDANCE.md`), and relevant de-identified source documents.

This is a **drafting aid only**. It does not produce final IEP language. The case manager must review, revise, and manually enter any language into SEIS. Nothing produced by this workflow is written directly to the student's project profile, to SEIS, or to any system of record.

---

# When to Use

- Preparing for an upcoming IEP where Present Levels language is needed.
- A current, accepted student project profile exists.
- `DISTRICT_GUIDANCE.md` is available.
- Relevant de-identified source documents are available, or the case manager explicitly accepts a profile-based draft that will require source-document verification.

---

# When Not to Use

- No project profile exists for this student — run Workflow 001 first.
- Newer approved documents exist for this student but have not yet gone through Workflow 002.
- The task is updating the project profile — use Workflow 002.
- The task is writing annual goals — out of scope for this workflow (see Relationship to Future Goal-Drafting Workflow).
- The task is finalizing SEIS-ready language without human review.
- Source identity or student identity cannot be trusted (e.g., unclear whether an uploaded document belongs to this student).

---

# Required Inputs

1. **Current accepted student project profile:**

   `05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md`

2. **District guidance foundation:**

   `02_assets\district_knowledge\DISTRICT_GUIDANCE.md`

3. **Drafting target / IEP context** — e.g., annual IEP, triennial IEP, amendment, progress review, transition-focused update, or similar. State this explicitly before drafting; do not assume it.

4. **Case-manager instruction about which domains or sections are needed**, if the full PLAAFP domain set is not being drafted in this pass.

---

# Strongly Expected Inputs

The following are strongly expected, though not always available:

- Relevant current de-identified source documents already reflected in the profile.
- Most recent IEP.
- Most recent MDA or evaluation report, if relevant to this drafting target.
- Recent progress report(s).
- Teacher input, parent input, student input, grades, service grid, or transition notes, if available.

These do not bypass Workflow 002. If any of these documents are newly approved and not yet reflected in the project profile, Workflow 002 must be run first before this workflow proceeds (see Source Readiness / Profile Currency Check).

---

# Optional Inputs

- Prior Present Levels text (for continuity/comparison — not for reuse; DISTRICT_GUIDANCE prohibits repeating prior-year language unchanged).
- Case-manager notes.
- Domain priorities for this drafting pass.
- Draft goal areas, if used only to check alignment with present levels — not to write goal language.

---

# Local Draft Artifact Convention

If the case manager chooses to save the draft locally, use:

`05_safe_output\<STUDENT_FOLDER>\drafts\<NUMERIC_PREFIX>_PRESENT_LEVELS_DRAFT_YYYY-MM-DD.md`

Example: `05_safe_output\STUDENT_0014\drafts\0014_PRESENT_LEVELS_DRAFT_2026-08-13.md`

Rules:

- Create the `drafts\` folder if it does not already exist.
- Never commit drafts to Git — this file remains local and gitignored, consistent with all other student case artifacts.
- Never overwrite an existing draft without case-manager approval.
- This draft does not replace, update, or modify the project profile in any way.
- No `profile_history` backup step is required for this workflow, because the project profile itself is never replaced.

---

# Step-by-Step Procedure

1. Locate the current accepted project profile for this student.
2. Locate `DISTRICT_GUIDANCE.md`.
3. Identify the drafting target (annual IEP, triennial, amendment, etc.).
4. Upload/attach relevant source documents, if available.
5. Run the Source Readiness / Profile Currency Check (below).
6. If the profile is stale relative to available documents, stop and direct the case manager to run Workflow 002 first.
7. Map available evidence to the district PLAAFP domains (see District PLAAFP Domain Mapping).
8. Draft the Present Levels output package (see Expected Output).
9. Review the excluded/filtered content notes for anything that should be reconsidered.
10. Human review (see Human Review Requirements).
11. Save the draft artifact only if the case manager accepts it as a draft artifact, using the Local Draft Artifact Convention above.
12. Do not update the project profile or SEIS automatically at any point in this process.

---

# Source Readiness / Profile Currency Check

Before drafting, explicitly verify:

- The project profile exists at the expected path.
- The profile has the expected structure (matches the Workflow 001 output format).
- The profile identifies its source documents / last-updated state sufficiently to judge currency.
- Any relevant source documents provided for this drafting pass match, or are already reflected in, the profile.
- No newer approved document in `05_safe_output` for this student appears to sit outside what the profile reflects.
- `DISTRICT_GUIDANCE.md` is available.
- The drafting target is clear.

If relevant source documents are not provided but the profile itself is current, drafting may proceed **only** with this label attached to the output:

> **Profile-based draft; source-document verification still required.**

If the profile appears stale relative to available documents, stop. Do not draft. Direct the case manager to run Workflow 002 first.

---

# District PLAAFP Domain Mapping

| District PLAAFP Domain | Likely Profile Sections / Source Evidence | Drafting Notes |
|---|---|---|
| Strengths, preferences, interests | Profile: strengths | Elicit/confirm parent input per DISTRICT_GUIDANCE before finalizing; profile summary is a starting point, not a substitute for current parent input. |
| Parent input and concerns | Profile: missing/incomplete information; questions for case manager | Often the least complete section in the profile — flag explicitly if not present rather than inferring parent views. |
| Assessment data | Profile: academic functioning; source MDA/evaluation documents | Use only current-year results per DISTRICT_GUIDANCE; never include standard scores or percentiles if district guidance prohibits them — use Performance Level language only. |
| Pre-academic / academic / functional skills | Profile: academic functioning; executive functioning; learning characteristics | Organize as strengths/challenges or a skill statement per DISTRICT_GUIDANCE, not a running record. |
| Communication development | Profile: communication | Only include if student has speech/language services or a documented need; otherwise use a brief skill statement if evidence supports one. |
| Gross / fine motor development | Profile: disability-related needs; learning characteristics; source motor/OT/PT documentation if available | Include only if documented as an area of need or explicitly addressed in source documents. |
| Social-emotional / behavioral | Profile: social/emotional functioning; behavioral characteristics | Do not infer stability or resolution of past concerns without current documentation confirming it. |
| Adaptive / daily living skills | Profile: adaptive skills | Use narrative description per DISTRICT_GUIDANCE, not a checklist. |
| Vocational / transition | Profile: transition needs | Required for transition-age students; confirm currency against the most recent ITP/transition assessment. |
| Health | Profile: disability-related needs where health-relevant; source Health Care Plan / nurse documentation if available | Coordinate with school nurse documentation per DISTRICT_GUIDANCE; do not draft medical conclusions. |
| Hearing / vision | Source Aeries data / most recent screening, if available; profile only if explicitly documented | Not reliably captured in the Workflow 001 profile — treat as a probable gap unless explicitly present in source documents. |
| Effect of disability on involvement and progress in general education | Profile: disability-related needs; academic functioning; communication; executive functioning; social/emotional functioning; supports/services | Synthesize across domains rather than treating as a separate data source; must be evidence-supported, not a generic statement. |

Additional profile sections useful as cross-cutting evidence, not tied to a single domain: supports/services, missing/incomplete information, questions for case manager, and confidence assessment. Use the confidence assessment section to calibrate how confidently each domain can be drafted.

---

# LLM Prompt Structure

Use the uploaded project profile, `DISTRICT_GUIDANCE.md`, and any uploaded de-identified source documents to draft the Present Levels output package described in Expected Output.

Rules:

- Never invent facts. Use only what is in the uploaded profile and source documents.
- Preserve uncertainty. Do not convert missing or ambiguous data into a stated conclusion.
- Sensitive clinical, mental-health, safety, self-harm, threat, abuse, or medical-risk content must not be dropped silently. If such content appears in an older source document but is not addressed in newer records, do not narrate it as current status and do not imply it has resolved. Surface it as a high-visibility human-review flag requiring case-manager confirmation.
- Do not overstate trend, mastery, regression, service need, or eligibility implications beyond what the evidence directly supports.
- Distinguish source-supported statements from draft phrasing — make clear which sentences restate documented evidence and which are drafted narrative connecting that evidence.
- Avoid any language DISTRICT_GUIDANCE.md identifies as prohibited or locally discouraged.
- Do not include standard scores or percentiles if district guidance prohibits them; use Performance Level language instead.
- Do not use "accuracy" alone as a performance descriptor if district guidance prohibits it.
- Do not duplicate goal or baseline language as Present Levels text.
- Do not repeat stale prior-year present-levels text without updating it to reflect current information.
- Do not write annual goals.
- Do not recommend services or placement. If service implications arise from the evidence, flag them for case-manager review rather than making recommendations.
- Do not finalize language for SEIS without case-manager review — every output is a draft.

---

# Expected Output

1. **Source Readiness Check** — the result of the Source Readiness / Profile Currency Check, including the profile-based-draft label if applicable.
2. **Draft Present Levels Text** — organized by district PLAAFP domain. Draft only domains with sufficient supporting evidence. Domains lacking sufficient evidence must be marked as **insufficient evidence** rather than filled with generic language.
3. **Evidence Map** — for each present-levels statement, a reference to the specific profile section or source document it is drawn from. No invented citations.
4. **Excluded / Filtered Content Notes** — a short list of information deliberately left out because it is prohibited, stale, duplicative, too raw (e.g., a standard score), or unsupported.
5. **Goal-Area Capture List** — the broad areas of unique need corresponding to the challenges documented. This is a list of broad need/goal areas only, not annual goal language.
6. **Gaps, Uncertainties, Sensitive/Clinical Review Items, and Human-Review Flags** — anything carried forward from the profile's missing-information section, any unresolved sensitive clinical/safety/medical-risk content, plus anything new identified during drafting that requires case-manager judgment.
7. **Case-Manager Revision Checklist** — a short checklist for the case manager to work through before using the draft (see Human Review Requirements).

---

# Human Review Requirements

- The case manager must read and revise the draft before any use.
- Verify the draft against the actual source documents, not just the profile.
- Verify district-guidance compliance (prohibited language, required structure, domain organization).
- Verify accuracy of any parent, student, or teacher input represented in the draft.
- Verify no prohibited language leaked through (scores/percentiles, stand-alone "accuracy," stale prior-year text, goal/baseline-duplicate phrasing).
- Verify gaps are not hidden — every domain marked "insufficient evidence" should remain visibly flagged, not quietly dropped.
- Verify the Goal-Area Capture List has not drifted into actual goal writing.
- Verify the draft is entered into SEIS or any other system manually, only after this review is complete.
- Verify any sensitive clinical, mental-health, safety, self-harm, threat, abuse, or medical-risk content directly with appropriate current records or team members before including, excluding, or characterizing it in Present Levels language.

---

# Relationship to Workflow 000

Workflow 000 creates `DISTRICT_GUIDANCE.md`, which is a required input for this workflow. Workflow 003 relies on it for present-levels content rules, prohibited language, and domain structure.

---

# Relationship to Workflow 001

Workflow 001 creates the project profile this workflow reads. Workflow 003 does not run in place of Workflow 001 and does not initialize a project.

---

# Relationship to Workflow 002

Workflow 002 keeps the project profile current. Workflow 003 must stop if the profile is stale relative to available documents and direct the case manager to run Workflow 002 first, rather than drafting from outdated information.

---

# Relationship to Future Goal-Drafting Workflow

Workflow 003 may identify goal areas (the broad areas of unique need) but does not draft annual goal language. Goal drafting is intentionally left to a separate, future workflow.

---

# Failure / Stop Conditions

Stop and do not proceed if any of the following are true:

- No project profile exists for this student.
- `DISTRICT_GUIDANCE.md` is not available.
- The drafting target is unclear.
- There is a mismatch between the source documents' apparent student identity and the profile's student identity.
- The profile appears stale relative to available approved documents.
- A newly approved document exists that has not yet gone through Workflow 002.
- Uploaded source documents contain identifiers or otherwise are not approved/de-identified.
- The requested output would require conclusions the evidence does not support.
- The user asks for final, SEIS-ready IEP language without an intervening human-review step.
- Sensitive clinical/safety/medical-risk content would require immediate interpretation, risk determination, or current-status judgment that is not supported by available records. In that case, stop drafting that domain and flag for case-manager review.

---

# Quality Check

Before considering the output ready for human review, verify that:

- The Source Readiness / Profile Currency Check was completed.
- Profile currency was checked against available documents.
- `DISTRICT_GUIDANCE.md` was used to shape structure and language.
- The District PLAAFP Domain Mapping was applied.
- Domains with insufficient evidence are explicitly flagged, not filled in.
- No update to the project profile was performed.
- No annual goals were drafted.
- No unsupported trend, mastery, or service-need claims are present.
- The source-verification status (profile-based vs. source-verified) is clearly labeled.
- Human-review flags are included and visible, not buried.
