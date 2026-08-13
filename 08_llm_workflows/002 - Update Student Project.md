# **Workflow 002 — Update Student Project**

**Version:** 1.0
**Status:** Draft
**Last Updated:** 2026-08-12

---

# **Purpose**

Update an already-initialized student project with one or more newly approved, de-identified Markdown documents.

The objective is **not** to rebuild the student's project knowledge from scratch.

The objective is to incrementally update the project's existing working-memory artifact — the exported project profile — so it reflects the newest available information while preserving everything from it that remains accurate.

This workflow assumes Workflow 001 — Initialize Student Project has already been run for this student and its output has been exported to a local project-profile file.

---

# **When to Use**

Use Workflow 002 when:

* A new document has been approved and exported to the student's `05_safe_output` folder (e.g., a new Progress Report, a re-evaluation MDA, or an IEP amendment).
* An exported project-profile file already exists for this student, following the convention documented in Workflow 001.
* The case manager wants the project's working memory brought current without re-reading and re-summarizing every prior document from scratch.

---

# **When Not to Use**

Do not use Workflow 002 when:

* No exported project-profile file exists yet for this student. Run Workflow 001 first (see Failure/Stop Conditions).
* The project is being intentionally rebuilt from scratch. Use Workflow 001 for that instead.
* The task is drafting Present Levels language for an upcoming IEP. That is Workflow 003 — Draft Present Levels, not this workflow.
* No new document actually exists — Workflow 002 exists to incorporate new information, not to re-summarize what the profile already reflects.

---

# **Required Inputs**

1. **The student's existing exported project profile**, following the convention:

   `05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md`

   Example: `05_safe_output\STUDENT_0014\0014_PROJECT_PROFILE.md`

2. **One or more newly approved, de-identified Markdown documents** from that same student's `05_safe_output` folder that are not yet reflected in the existing profile (e.g., a new `..._PROGRESS.md`, `..._IEP.md`, or `..._MDA.md`).

Do not upload unrelated prior documents unless they are needed to resolve a specific conflict or ambiguity; the existing project profile is the baseline.

Do not proceed without both. Use only uploaded documents. Do not assume facts that are not supported by the documentation.

---

# **Local File Convention**

Workflow 002 reads and updates the same local artifact that Workflow 001 exports:

`05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md`

* `<STUDENT_FOLDER>` is the student's folder key (e.g., `STUDENT_0014`).
* `<NUMERIC_PREFIX>` is the same numeric prefix already used by that student's safe-output documents (e.g., `0014`).

This file is local and gitignored, consistent with all other student case artifacts. It is never committed to Git. This workflow does not change that.

---

# **Step-by-Step Procedure**

1. Locate the student's exported project-profile file (the working profile) using the convention above.
2. If the file does not exist, stop. Do not proceed with an update. See Failure/Stop Conditions.
3. Upload the existing working profile to the LLM as context.
4. Upload the new document(s) to be incorporated.
5. Run the LLM Prompt Structure (below) to generate the **Stage A — Proposed Update Package** (see Expected Output).
6. Review the Proposed Update Package against the Human Review Requirements (below), including the Human-Review Correction Checklist, and apply any corrections needed.
7. Once the case manager accepts the update, produce the **Stage B — Accepted Profile-Only Artifact** (see Expected Output). Do not generate this automatically alongside Stage A.
8. Back up the prior working profile using the Local Backup Convention (below) before any replacement.
9. Replace the working profile at `05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md` with the Stage B artifact.
10. Synchronize the student's LLM project with the accepted/current profile and the newly incorporated document (see Human Review Requirements).

---

# **LLM Prompt Structure**

Use the uploaded existing working profile and the newly uploaded document(s) to produce the Stage A Proposed Update Package — an **updated** version of the project profile plus the three accompanying deliverables described in Expected Output. Do not discard information from the existing profile. If the new document(s) directly contradict or supersede prior information, preserve the prior statement where needed for context, add the new evidence, and flag the change or conflict rather than silently deleting the prior content.

For each section of the existing profile:

* **Comprehensive Student Profile** — revise only the areas the new document(s) actually speak to. Leave unaddressed areas as previously written.
* **Chronological Timeline** — add an entry for each new document (date, purpose, major findings, meaningful changes). Do not rewrite prior entries unless the new document corrects them.
* **Analysis of Current Goals** — update progress, status, and evidence for any goal the new document(s) address. Add new goals if the new document(s) introduce them. Note any goal that was closed out or revised.
* **Current Supports** — update accommodations, modifications, supports, and services only where the new document(s) show a change.
* **Current Student Snapshot (Project Working Memory)** — update this section to reflect the current state after incorporating the new document(s). This is the section future workflows rely on most; keep it accurate and current.
* **Missing, Incomplete, Outdated, or Inconsistent Information** — remove items the new document(s) resolve. Add any new gaps or discrepancies the new document(s) introduce (including discrepancies between the new document and the prior profile).
* **Questions for the Case Manager** — remove questions the new document(s) answer. Add new questions raised by the new document(s).
* **Confidence Assessment** — re-rate any area affected by the new document(s), with brief rationale for any change.

Rules:

* Use only the uploaded existing profile and the newly uploaded document(s).
* Never invent facts.
* Clearly distinguish facts from reasonable inferences.
* If the new document(s) disagree with the existing profile, explain the discrepancy rather than silently resolving it.
* Preserve uncertainty whenever evidence is incomplete.
* Unaffected sections and unresolved items must be carried forward without silent deletion, compression, paraphrase, cleanup, or shortening. If an item is unaffected by the new document(s), preserve it exactly as it appeared in the existing profile, unless the case manager explicitly approves a change.
* State explicitly, at the top of the output, which document(s) were newly incorporated in this update.

---

# **Expected Output**

Workflow 002 produces output in two distinct stages. Do not conflate them, and do not let Stage A scaffolding leak into Stage B.

### Stage A — Proposed Update Package

Generated first, for human review. Contains four clearly separated deliverables:

1. **Complete proposed updated project profile** — the full project-profile document in the same structure as the original (all sections from Workflow 001 preserved), with new information from the newly uploaded document(s) incorporated and a brief note at the top identifying which document(s) triggered this update and the date of the update.
2. **Concise change summary** — a short, separate summary identifying what was added, what was revised, and what was deliberately left unchanged.
3. **Conflicts/uncertainties list** — any point where the new document(s) disagree with the existing profile, or where the correct update is not clear from the documents alone.
4. **Human-review flags** — a distinct list of items that specifically require case-manager judgment before the update is accepted (e.g., a discrepancy that cannot be resolved from the documents, a goal status change, an eligibility change).

Unaffected sections and unresolved items must be carried forward without silent deletion, compression, paraphrase, cleanup, or shortening. If an item is unaffected by the new document(s), preserve it exactly as it appeared in the existing profile, unless the case manager explicitly approves a change.

The Proposed Update Package is not automatically saved or applied, and it never directly replaces the working profile (see Human Review Requirements).

### Stage B — Accepted Profile-Only Artifact

Created only after the case manager has completed human review and made all review decisions, including any corrections identified through the Human-Review Correction Checklist. It is not generated automatically alongside Stage A.

The Accepted Profile-Only Artifact:

* Contains only the live Student Project File content — the same structure and sections as a Workflow 001 profile.
* Excludes proposal labels, correction-pass metadata, quality-check notes, the Stage A deliverables (change summary, conflicts/uncertainties list, human-review flags), review commentary, and human-review reminders. None of that scaffolding belongs in the working profile.
* Reflects any corrections the case manager applied during review.
* Is the only artifact that may replace the working profile, and only after the prior version has been backed up (see Local Backup Convention).

---

# **Quality Check**

Before considering the Stage A Proposed Update Package ready for human review, verify that:

* Every newly uploaded document was incorporated.
* No section was recreated from scratch when it could have been carried forward.
* No contradictions between the new document(s) and the prior profile were silently resolved.
* The Chronological Timeline includes an entry for each new document.
* The Current Student Snapshot (Project Working Memory) reflects the current, post-update state.
* Missing-information and case-manager-question lists were updated (items resolved removed, new items added).
* Confidence ratings were revisited for any affected area.

---

# **Human Review Requirements**

This workflow includes a mandatory human-review checkpoint before any file is changed. Human review operates on the Stage A Proposed Update Package; nothing is written to the working profile until this section is complete.

* The case manager must read the full Stage A Proposed Update Package before making any decision.
* The case manager must confirm the update accurately reflects the new document(s) and did not drop or distort information from the prior profile.
* The case manager must run through the Human-Review Correction Checklist (below) and correct any issue found before proceeding.

## Human-Review Correction Checklist

Based on findings from a controlled operational test of this workflow, the reviewer should specifically check for:

* Arithmetic or service-minute unit errors.
* Unsupported trend language — e.g., describing progress as "accelerating" when the data only show upward movement, not an increasing rate.
* Claims that a data point is dated, or tied to a specific date, when the source date was redacted.
* A mismatch between the number of questions/gaps listed in the profile itself and the number listed in the change summary.
* False claims that a section was reproduced verbatim when text was in fact added, removed, or reworded.
* Silent deletion or shortening of any unresolved item (open question, gap, or conflict) that should have been carried forward.
* Missing or incomplete conflict/uncertainty flags — any discrepancy between the new document(s) and the prior profile that wasn't surfaced.

## Local Backup Convention

Before the working profile is replaced, the prior version must be backed up at:

`05_safe_output\<STUDENT_FOLDER>\profile_history\<NUMERIC_PREFIX>_PROJECT_PROFILE_YYYY-MM-DD_HHMM_PRE_UPDATE.md`

Example: `05_safe_output\STUDENT_0014\profile_history\0014_PROJECT_PROFILE_2026-08-11_2130_PRE_UPDATE.md`

The `YYYY-MM-DD_HHMM` in the filename is the date and time, to the minute, of this update — the moment the prior version is being superseded — not the date of the profile's original creation.

Rules for this backup step:

* Create `profile_history\` if it does not already exist.
* Copy the current (pre-update) working profile into `profile_history\` before overwriting it.
* Verify the backup copy exists before replacing the working profile.
* If the intended backup filename already exists, stop. Never overwrite profile history. Proceed only with a clearly unique suffix if the case manager explicitly approves it.
* `profile_history\` is student-local and remains inside the gitignored `05_safe_output` boundary — it is not committed to Git, consistent with all other student case artifacts.

## Replacing the Working Profile

* The Stage A Proposed Update Package must never replace the working profile directly.
* Only the Stage B Accepted Profile-Only Artifact may replace:

  `05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md`

  — and only after the prior version has been backed up per the Local Backup Convention above.
* Do not save or apply any update automatically. Workflow 002 produces a proposal (Stage A); the case manager decides whether and how to accept it before Stage B is created and applied.

## Synchronizing the Student LLM Project

After the Stage B Accepted Profile-Only Artifact replaces the working profile locally, synchronize the student's LLM project with the accepted/current profile and the newly incorporated document. The exported local profile and the LLM project context are both part of the case-specific runtime state — saving the local file alone does not complete this workflow.

* Add or replace the accepted profile in the student's LLM project.
* Confirm the newly incorporated document is also represented in the LLM project context (uploaded, not just referenced).
* If the LLM platform does not allow replacing prior files/context directly, add the accepted profile with a clear current-version label, and document that the superseded profile in that project should no longer be used.
* Do not treat the update as complete if the operational LLM project still points to stale context — a locally saved file that hasn't been reflected in the LLM project leaves the project working from outdated information.

If the case manager identifies an error or omission at any point during review, correct it before Stage B is created, or re-run the workflow with clarified inputs.

---

# **Relationship to Workflow 001**

Workflow 001 creates the project profile for the first time and establishes it as the project's working-memory artifact. Workflow 002 depends on that artifact already existing.

Do not use Workflow 002 as a substitute for Workflow 001. If no exported profile exists yet, this is a Workflow 001 gap, not a Workflow 002 case (see Failure/Stop Conditions).

Do not repeat Workflow 001 for a student who already has an exported profile, except when the project is intentionally being rebuilt from scratch.

---

# **Relationship to Workflow 003**

Workflow 003 — Draft Present Levels uses the project's knowledge base (including the exported profile this workflow maintains) to generate present-levels language for an upcoming IEP.

Workflow 002 does not draft Present Levels content. Its output is the updated profile only. Once the profile is current, Workflow 003 is the appropriate next workflow if present-levels drafting is needed.

---

# **Failure/Stop Conditions**

Ordinary discrepancies between the new document(s) and the existing profile are not, by themselves, a reason to stop. When new evidence conflicts with the existing profile, preserve the prior statement, add the new conflicting evidence alongside it, and flag the conflict in the conflicts/uncertainties list and human-review flags (see Expected Output). Do not silently resolve conflicts by picking one version and discarding the other.

Stop and do not proceed only if any of the following are true:

* **No exported project-profile file exists** for this student at the expected path. Stop and instruct the user to run Workflow 001 — Initialize Student Project first and export its output before using Workflow 002.
* **No new document is available to incorporate.** Stop; there is nothing for this workflow to do.
* **The uploaded "existing profile" does not match the expected structure** (e.g., missing the Current Student Snapshot section), such that the baseline/profile identity cannot be trusted. Stop and flag this as a possible Workflow 001 output or export issue rather than proceeding with an uncertain baseline.
* **Source integrity or document relevance is uncertain** — for example, it is unclear whether an uploaded document actually belongs to this student, or whether it is genuinely new versus already reflected in the profile — to a degree that no safe proposed update can be produced without guessing. Stop and ask the case manager to confirm before proceeding.
* **The intended profile-history backup filename already exists.** Stop rather than overwrite profile history; proceed only with a clearly unique suffix if the case manager explicitly approves it.
