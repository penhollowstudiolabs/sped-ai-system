# Project Status Card

This document provides a quick-reference snapshot of the current state of the project.

## Current Phase

Phase 2: district guidance foundation plus reusable LLM workflow development. Current work includes the accepted district guidance knowledge base and the reusable student-project workflow layer, including Workflow 001, Workflow 002, Workflow 003, and Workflow 004.

### Repository checkpoint (as of this note)

- Latest accepted workflow commit: `f238b97` — "Revise Workflow 004 after dry run"
- Project notes calibrated after that workflow commit.
- No remote configured.

### Phase 2 completed

- Workflow 000 (District and Site Guidance Synthesis) accepted as the district guidance foundation — see Acceptance below.
- Created `02_assets/district_knowledge/source/` and added five definitive source files (IUSD Best Practice Guidelines OCR capture, Accommodations/Modifications Internal Resource, IEP Bank, IEP Document Considerations, Progress On Goals Resource Guide).
- Generated `02_assets/district_knowledge/DISTRICT_GUIDANCE.md` through Workflow 000, Mode A (Initial Build).
- Reviewed the generated guidance against source, corrected two flagged risk items (ESY dates, affirm timeline), and committed the source packet and guidance together.
- Workflow 001's project-profile export convention remains established: `05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md`.
- Workflow 002 (Update Student Project) drafted, operationally simulated, revised based on simulation findings, and committed.
- Workflow 003 (Draft Present Levels) drafted (`08_llm_workflows\003 - Draft Present Levels.md`), currently v0.2, Status: Draft. Dry-run tested using read-only approved de-identified safe-output files, with no files edited, created, staged, or committed during the test. The dry run surfaced a need for an explicit rule on sensitive clinical/mental-health/safety/self-harm/threat/abuse/medical-risk content documented in older sources but unresolved in newer records; that rule was added and committed in `03ad93a`. Workflow 003 remains a draft workflow, not final production automation.
- Workflow 003 run template added: `09_templates\003 - Draft Present Levels Run Template.md`, committed in `ca219f2`. Workflow 003 is now usable through a reusable prompt card for controlled real-case use, subject to normal human review at each use.
- Workflow 004 (Goal Review / Goal Alignment) drafted (`08_llm_workflows\004 - Goal Review and Goal Alignment.md`), an analytical, decision-support workflow that sits between Present Levels and any future annual-goal drafting — it does not draft or rewrite goals. A reusable run template was added (`09_templates\004 - Goal Review and Goal Alignment Run Template.md`). Both were dry-run tested end-to-end on a controlled case using the normal production path (a human-reviewed Workflow 003 Present Levels artifact). The dry run confirmed the workflow reviews the full current goal set together, distinguishes documented progress from insufficient current evidence without fabricating missing data, applies district-guidance goal-construction checks without inventing the unreproduced IUSD Goal Quality Rubric, and did not overreach into goal drafting or final IEP decisions. The dry run surfaced two narrow issues — ambiguity between the Substantial Progress and Partial Progress categories, and a risk of inferring program/pathway status from indirect evidence — both corrected in `f238b97`. Workflow 004 remains a draft workflow, not final production automation.

### Human-review flags carried forward (in `DISTRICT_GUIDANCE.md`, Section 8)

- Tentative ESY dates for 2026–2027 must be verified before operational use.
- The affirm timeline has unclear "within Z days" source text and must be verified before using a specific number of days.
- The "BSLC" acronym referenced in the source is undefined.
- Progress report calendar dates are referenced by the source via linked documents but not captured in the guidance.
- Accommodation/modification language should be re-checked whenever the source document updates.
- Graduation credit requirements (225-credit diploma, 130-credit Alternative Pathway) should be checked against current district policy annually.

### Acceptance

- Workflow 000 / `DISTRICT_GUIDANCE.md` remains accepted as the Phase 2 working foundation. Acceptance date: 2026-08-09.
- The six flags above remain as carried-forward verification items, not blockers to acceptance.
- Workflow 002's mechanism passed a controlled operational simulation (Stage A / Stage B artifact boundary, backup convention, and LLM-project-sync steps were exercised end-to-end).
- Workflow 002's authoritative instructions (`08_llm_workflows\002 - Update Student Project.md`) were revised after the simulation findings — see `SYSTEM_NOTES.md` for the durable Stage A/Stage B and carry-forward decisions.
- Commit reference: `e0f9957 Revise Workflow 002 after acceptance simulation`.
- Workflow 002 is ready for future production use, subject to normal human review at each use.

### Recommended next action

- Begin Workflow 005 planning (expected: Draft Annual Goals). Define purpose, scope, inputs, outputs, evidence rules, and safety boundaries, and ensure it consumes only human-reviewed Workflow 004 output.
- Preserve the Workflow 002 simulation artifacts until they are no longer needed as acceptance evidence.

## Phase 1 (prior phase, still current)

Local PDF -> de-identified Markdown pipeline. Version 1 is built, validated against the three most-used document types (MDA, IEP, progress report), and in active use for approved student documents across the caseload. Student artifacts (source PDFs, de-identified Markdown, case terms) remain local and gitignored.

## Active Priorities

- Continue validating `Process_Document.bat` / `wizard.py` during real document intake.
- Watch for alias or validator gaps as new approved documents are processed.
- Keep project documentation current as reusable LLM workflows are accepted.

## Blockers

None currently. Pipeline and reusable workflow development are operational, with normal human-review gates still required.

## Recent Updates

- Drafted Workflow 004 (Goal Review / Goal Alignment), added its run template, dry-run tested it on a controlled case, and revised it based on the dry-run findings; committed through `f238b97` (see Current Phase above).
- Added the Workflow 003 run template (`09_templates\003 - Draft Present Levels Run Template.md`), committed in `ca219f2` (see Current Phase above).
- Drafted Workflow 003 (Draft Present Levels), dry-run tested, and revised to v0.2 after the dry-run finding; committed in `03ad93a` (see Current Phase above).
- Drafted, operationally simulated, and revised Workflow 002 (Update Student Project); committed in `e0f9957` (see Current Phase above).
- Documented the Workflow 001 project-profile export convention (`08_llm_workflows\001 - Initialize Student Project.md`, `00_foundation\PROJECT_VERSION_1.0.md`).
- Committed the first Phase 2 knowledge asset: `DISTRICT_GUIDANCE.md` plus its five source files, generated via Workflow 000 Mode A and reviewed before commit (see Current Phase above).
- Built `04_processing/pipeline/` (extract, clean, deidentify, markdown_writer) plus `run.py` CLI entry point.
- Established two-tier redaction: generic regex rules (`02_assets/deidentification_rules.yaml`) + per-student explicit terms (`06_cases/<KEY>/case_terms.yaml`).
- Established `STUDENT_000N` key system with a master registry (`06_cases/case_registry.yaml`, gitignored) so real names never appear in filenames, folder names, or Git history.
- Fixed two structural bugs found during testing: long table-row text being misclassified as headings (IEP), and short repeated field labels being stripped as boilerplate (progress report).
- Initial commit of pipeline code, generic rules, and templates to Git (PDFs, registry, and per-student terms excluded via `.gitignore`).
- Wrote `04_processing/README.md` with plain-language run instructions.
