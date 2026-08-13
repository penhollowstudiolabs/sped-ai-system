# Project Status Card

This document provides a quick-reference snapshot of the current state of the project.

## Current Phase

Phase 2: district guidance foundation plus reusable LLM workflow development. Current work includes the accepted district guidance knowledge base and the reusable student-project workflow layer, including Workflow 001 and Workflow 002.

### Repository checkpoint (as of this note)

- Latest accepted workflow commit: `e0f9957` — "Revise Workflow 002 after acceptance simulation"
- Documentation calibration is being updated in this note set after that workflow commit.
- No remote configured.

### Phase 2 completed

- Workflow 000 (District and Site Guidance Synthesis) accepted as the district guidance foundation — see Acceptance below.
- Created `02_assets/district_knowledge/source/` and added five definitive source files (IUSD Best Practice Guidelines OCR capture, Accommodations/Modifications Internal Resource, IEP Bank, IEP Document Considerations, Progress On Goals Resource Guide).
- Generated `02_assets/district_knowledge/DISTRICT_GUIDANCE.md` through Workflow 000, Mode A (Initial Build).
- Reviewed the generated guidance against source, corrected two flagged risk items (ESY dates, affirm timeline), and committed the source packet and guidance together.
- Workflow 001's project-profile export convention remains established: `05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md`.
- Workflow 002 (Update Student Project) drafted, operationally simulated, revised based on simulation findings, and committed.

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

- Begin Workflow 003 (Draft Present Levels) planning. Workflow 003 has not started.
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

- Drafted, operationally simulated, and revised Workflow 002 (Update Student Project); committed in `e0f9957` (see Current Phase above).
- Documented the Workflow 001 project-profile export convention (`08_llm_workflows\001 - Initialize Student Project.md`, `00_foundation\PROJECT_VERSION_1.0.md`).
- Committed the first Phase 2 knowledge asset: `DISTRICT_GUIDANCE.md` plus its five source files, generated via Workflow 000 Mode A and reviewed before commit (see Current Phase above).
- Built `04_processing/pipeline/` (extract, clean, deidentify, markdown_writer) plus `run.py` CLI entry point.
- Established two-tier redaction: generic regex rules (`02_assets/deidentification_rules.yaml`) + per-student explicit terms (`06_cases/<KEY>/case_terms.yaml`).
- Established `STUDENT_000N` key system with a master registry (`06_cases/case_registry.yaml`, gitignored) so real names never appear in filenames, folder names, or Git history.
- Fixed two structural bugs found during testing: long table-row text being misclassified as headings (IEP), and short repeated field labels being stripped as boilerplate (progress report).
- Initial commit of pipeline code, generic rules, and templates to Git (PDFs, registry, and per-student terms excluded via `.gitignore`).
- Wrote `04_processing/README.md` with plain-language run instructions.
