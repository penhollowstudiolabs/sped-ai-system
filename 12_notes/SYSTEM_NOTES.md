# System Notes

This document captures general notes and observations related to the system's design and operation.

## General Notes

- Core purpose: the user is a case manager, not a programmer. The system must stay simple enough to operate without writing or editing code day-to-day. An interface (GUI, simple script, or similar) is an explicitly anticipated future step if the command-line workflow proves too cumbersome for regular use.
- PyMuPDF (`fitz`) was tried first for PDF extraction but failed with a DLL load error on this machine. Switched to `pdfplumber`, which worked without issue and provides the per-character font-size/fontname data needed for heading and bold detection.

## Decisions

- File naming convention for safe outputs: `05_safe_output/<KEY>/<DOC_TYPE>_<YYYY-MM-DD>.md`, where `<KEY>` is the student identification key (e.g. `STUDENT_0001`) and `<DOC_TYPE>` is the document type (e.g. `MDA`, `IEP`, `progress_report`) with the date taken from the document's own report/meeting date. This allows multiple documents per student without collisions or ambiguity.
- Two-tier redaction design: generic regex rules (`02_assets/deidentification_rules.yaml`) catch pattern-based PII (SSNs, phone numbers, emails, dates) and apply to every document automatically. Per-case explicit terms (`06_cases/<KEY>/case_terms.yaml`) catch names and other free-text identifiers that can't be reliably matched by regex. Names are an explicit allow-list, not a probabilistic guess, to favor correctness over automation.
- Student identification key: sequential numeric IDs (`STUDENT_0001`, `STUDENT_0002`, ...) rather than initials or DOB-based keys, to avoid collisions and avoid encoding any real information about the student in the key itself.
- The key is used as the in-document placeholder (e.g. `[STUDENT_0001]`) rather than a generic `[STUDENT_NAME]` tag, so multiple cases can be told apart at a glance inside an LLM conversation without exposing the real name.
- The key-to-real-name lookup lives in a single file, `06_cases/case_registry.yaml`, gitignored and never to be uploaded or shared.
- Heading detection uses three signals in combination: font-size ratio vs. body text, all-caps text, and bold text — each gated by a maximum word count (6 words), since real headings are short. This was tightened after testing showed long table rows and long bold sentences were being misclassified as headings.
- Repeated-line removal (for running headers/footers) only applies to lines longer than the heading word-count threshold. Short repeated lines (e.g. a field label reused on every page of a report) are real document structure, not boilerplate, and must not be stripped.

## Known Limitations

- Long narrative paragraphs are not split into multiple paragraphs internally — only headings break up the text. A single section can render as one very large block.
- Table-heavy content (goal grids, service-minutes tables) is flattened into plain paragraph text, not rendered as a Markdown table.
- De-identification correctness depends entirely on what's listed in each student's `case_terms.yaml`. It has no automatic name-detection (NER) — anything not explicitly listed will not be redacted.

## Questions
