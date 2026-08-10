# Project Status Card

This document provides a quick-reference snapshot of the current state of the project.

## Current Phase

Phase 2: district guidance knowledge base. Stopped after committing the first Phase 2 knowledge asset for human review before any downstream workflow consumes it.

### Git state (as of this note)

- HEAD: `d1c50de` — "Add first district guidance knowledge asset"
- Working tree: clean
- No remote configured

### Phase 2 completed

- Created `02_assets/district_knowledge/source/` and added five definitive source files (IUSD Best Practice Guidelines OCR capture, Accommodations/Modifications Internal Resource, IEP Bank, IEP Document Considerations, Progress On Goals Resource Guide).
- Generated `02_assets/district_knowledge/DISTRICT_GUIDANCE.md` through Workflow 000, Mode A (Initial Build).
- Reviewed the generated guidance against source, corrected two flagged risk items (ESY dates, affirm timeline), and committed the source packet and guidance together.

### Human-review flags carried forward (in `DISTRICT_GUIDANCE.md`, Section 8)

- Tentative ESY dates for 2026–2027 must be verified before operational use.
- The affirm timeline has unclear "within Z days" source text and must be verified before using a specific number of days.
- The "BSLC" acronym referenced in the source is undefined.
- Progress report calendar dates are referenced by the source via linked documents but not captured in the guidance.
- Accommodation/modification language should be re-checked whenever the source document updates.
- Graduation credit requirements (225-credit diploma, 130-credit Alternative Pathway) should be checked against current district policy annually.

### Acceptance

- `DISTRICT_GUIDANCE.md` accepted as the Phase 2 working foundation.
- Acceptance date: 2026-08-09.
- The six flags below remain as carried-forward verification items, not blockers to acceptance:
  - Tentative ESY dates must be verified before operational use.
  - The affirm timeline "within Z days" must be verified.
  - The "BSLC" acronym is undefined.
  - Progress report calendar dates are not captured.
  - Accommodation/modification language should be checked when the source updates.
  - Graduation credit requirements should be checked against current district policy.

### Recommended next action

- Only now that the foundation is accepted, plan the next workflow that consumes it (not started).

## Phase 1 (prior phase, still current)

Local PDF -> de-identified Markdown pipeline. Version 1 is built and validated against the three most-used document types (MDA, IEP, progress report) for one test case (`STUDENT_0001`). Not yet used in real casework beyond this test.

## Active Priorities

- Make the pipeline runnable without typing Python commands by hand (the user is not a programmer and currently has to run a `.venv\Scripts\python.exe run.py ...` command manually).
- Documentation (this update) so the working process isn't only recorded in chat history.

## Blockers

None currently. Pipeline is functional via command line.

## Recent Updates

- Committed the first Phase 2 knowledge asset: `DISTRICT_GUIDANCE.md` plus its five source files, generated via Workflow 000 Mode A and reviewed before commit (see Current Phase above).
- Built `04_processing/pipeline/` (extract, clean, deidentify, markdown_writer) plus `run.py` CLI entry point.
- Established two-tier redaction: generic regex rules (`02_assets/deidentification_rules.yaml`) + per-student explicit terms (`06_cases/<KEY>/case_terms.yaml`).
- Established `STUDENT_000N` key system with a master registry (`06_cases/case_registry.yaml`, gitignored) so real names never appear in filenames, folder names, or Git history.
- Fixed two structural bugs found during testing: long table-row text being misclassified as headings (IEP), and short repeated field labels being stripped as boilerplate (progress report).
- Initial commit of pipeline code, generic rules, and templates to Git (PDFs, registry, and per-student terms excluded via `.gitignore`).
- Wrote `04_processing/README.md` with plain-language run instructions.
