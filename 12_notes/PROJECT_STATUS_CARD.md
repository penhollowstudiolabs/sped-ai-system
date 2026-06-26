# Project Status Card

This document provides a quick-reference snapshot of the current state of the project.

## Current Phase

Phase 1: local PDF -> de-identified Markdown pipeline. Version 1 is built and validated against the three most-used document types (MDA, IEP, progress report) for one test case (`STUDENT_0001`). Not yet used in real casework beyond this test.

## Active Priorities

- Make the pipeline runnable without typing Python commands by hand (the user is not a programmer and currently has to run a `.venv\Scripts\python.exe run.py ...` command manually).
- Documentation (this update) so the working process isn't only recorded in chat history.

## Blockers

None currently. Pipeline is functional via command line.

## Recent Updates

- Built `04_processing/pipeline/` (extract, clean, deidentify, markdown_writer) plus `run.py` CLI entry point.
- Established two-tier redaction: generic regex rules (`02_assets/deidentification_rules.yaml`) + per-student explicit terms (`06_cases/<KEY>/case_terms.yaml`).
- Established `STUDENT_000N` key system with a master registry (`06_cases/case_registry.yaml`, gitignored) so real names never appear in filenames, folder names, or Git history.
- Fixed two structural bugs found during testing: long table-row text being misclassified as headings (IEP), and short repeated field labels being stripped as boilerplate (progress report).
- Initial commit of pipeline code, generic rules, and templates to Git (PDFs, registry, and per-student terms excluded via `.gitignore`).
- Wrote `04_processing/README.md` with plain-language run instructions.
