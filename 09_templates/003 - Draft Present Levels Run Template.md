# Workflow 003 Run Template — Draft Present Levels

**Workflow:** 003 — Draft Present Levels
**Use For:** Controlled real-case use of Workflow 003
**Status:** Draft
**Last Updated:** 2026-08-13

---

# Purpose

This is a reusable launch prompt/checklist for running Workflow 003 on one student, using only approved de-identified safe-output files. It exists so a case manager can launch a Workflow 003 run without rereading the full workflow file each time. It is not a new workflow — it is a practical run sheet for `08_llm_workflows\003 - Draft Present Levels.md`.

---

# Before You Start

- [ ] Confirm the student has a current, accepted project profile.
- [ ] Confirm `DISTRICT_GUIDANCE.md` is available.
- [ ] Confirm all source documents are de-identified Markdown files in `05_safe_output`.
- [ ] Confirm any newer approved document has already gone through Workflow 002.
- [ ] Confirm the drafting target (e.g., Annual IEP Present Levels).
- [ ] Confirm no original PDFs or identifying documents will be used.

---

# Required Files to Provide

```
05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md
05_safe_output\<STUDENT_FOLDER>\<RELEVANT_DEIDENTIFIED_SOURCE_DOCS>.md
02_assets\district_knowledge\DISTRICT_GUIDANCE.md
08_llm_workflows\003 - Draft Present Levels.md
```

---

# Launch Prompt

Paste the following into an LLM project or chat, filling in the placeholders, after uploading the files listed above:

```
Run Workflow 003 — Draft Present Levels (08_llm_workflows\003 - Draft Present Levels.md) exactly as written.

Student folder: <STUDENT_FOLDER>
Numeric prefix: <NUMERIC_PREFIX>
Drafting target: <DRAFTING_TARGET>
Source documents provided: <LIST_OF_SOURCE_DOCS>
Domain focus: <DOMAIN_FOCUS_OR_FULL_PLAAFP>

Use only the uploaded approved de-identified files. Do not use or assume access to any original PDF or identifying document.

Before drafting, perform the Source Readiness / Profile Currency Check. If the profile appears stale relative to the provided source documents, stop and tell me to run Workflow 002 first — do not draft.

Label the output as source-verified or profile-based, per Workflow 003's rules.

Produce the full seven-part Workflow 003 output package.

Do not update the project profile. Do not write annual goals. Do not recommend services or placement. Do not finalize SEIS-ready language.

Surface any sensitive clinical, mental-health, safety, self-harm, threat, abuse, or medical-risk content that is unresolved or not addressed in newer records as a high-visibility human-review flag — do not narrate it as current status and do not drop it silently.

Preserve uncertainty throughout; do not convert missing or ambiguous data into a stated conclusion.

Do not create or modify any file. Do not save a draft artifact unless I explicitly instruct you to after I've completed human review.
```

---

# Output Required From the LLM

1. Source Readiness Check
2. Draft Present Levels Text
3. Evidence Map
4. Excluded / Filtered Content Notes
5. Goal-Area Capture List
6. Gaps, Uncertainties, Sensitive/Clinical Review Items, and Human-Review Flags
7. Case-Manager Revision Checklist

---

# Human Review Before Use

- [ ] Verify the draft against the actual source documents, not just the profile.
- [ ] Verify district-guidance compliance.
- [ ] Verify accuracy of parent, student, and teacher input represented in the draft.
- [ ] Verify sensitive-content flags were surfaced and are not hidden.
- [ ] Verify no annual goals were drafted.
- [ ] Verify no services or placement were recommended.
- [ ] Manually revise before entering anything into SEIS.

---

# Save Draft Artifact Only After Review

If accepted as a draft artifact after human review, save to:

```
05_safe_output\<STUDENT_FOLDER>\drafts\<NUMERIC_PREFIX>_PRESENT_LEVELS_DRAFT_YYYY-MM-DD.md
```

Rules:

- Create only after case-manager approval.
- Never overwrite an existing draft without approval.
- Never commit to Git.
- Never replace the project profile.

---

# Stop Conditions

- No current project profile exists.
- `DISTRICT_GUIDANCE.md` is not available.
- Source documents are not de-identified.
- Source/profile student identity mismatch.
- The profile appears stale.
- A newer approved source document has not gone through Workflow 002.
- The requested output would require unsupported conclusions.
- Sensitive clinical/safety content requires a current-status judgment not supported by available records.
