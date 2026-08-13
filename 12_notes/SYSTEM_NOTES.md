# System Notes

This document captures general notes and observations related to the system's design and operation.

## General Notes

- Core purpose: the user is a case manager, not a programmer. The system must stay simple enough to operate without writing or editing code day-to-day. An interface (GUI, simple script, or similar) is an explicitly anticipated future step if the command-line workflow proves too cumbersome for regular use.
- PyMuPDF (`fitz`) was tried first for PDF extraction but failed with a DLL load error on this machine. Switched to `pdfplumber`, which worked without issue and provides the per-character font-size/fontname data needed for heading and bold detection.

## Decisions

- File naming convention for safe outputs (updated 2026-06-29): `05_safe_output/<KEY>/<student number>_<YYYY-MM-DD>_<DOCTYPE>.md`, e.g. `0001_2025-05-22_MDA.md`, `0002_2026-03-01_PROGRESS.md`. Date is taken from the document's own report/meeting date. Supersedes the original `<DOC_TYPE>_<YYYY-MM-DD>.md` convention - leads with the student number so files for the same student sort/group together regardless of document type.
- De-identification scope (added 2026-06-29): only the student and parent(s)/guardian(s) are redacted by default. School staff/professional names (evaluators, teachers, related-service providers) are kept visible unless that person is also listed as a parent/guardian. Reasoning: staff names are useful context for drafting and meeting prep and are not the confidentiality risk this system exists to mitigate; only the student's identity and immediate family are.
- Student/parent alias coverage (added 2026-06-29): each name in `case_terms.yaml` should include, where applicable: full name, first name alone, last name alone (if distinctive), "Last, First" format (common in OCR'd headers/tables), and for parents, title + last name (Ms./Mr./Mrs. Lastname). The wizard auto-generates these variants for new students; existing students should be checked for gaps when a leak is found (e.g. STUDENT_0002 was initially missing the standalone last name, "Last, First" header format, and an alternate surname variant - "Al Shuab" - found by the user).
- Term matching now tolerates variable whitespace between words in a multi-word alias (`pipeline/deidentify.py`'s `_term_pattern`), since OCR'd headers sometimes have irregular spacing (e.g. double spaces) that a literal-space match would miss.
- Two-tier redaction design: generic regex rules (`02_assets/deidentification_rules.yaml`) catch pattern-based PII (SSNs, phone numbers, emails, dates) and apply to every document automatically. Per-case explicit terms (`06_cases/<KEY>/case_terms.yaml`) catch names and other free-text identifiers that can't be reliably matched by regex. Names are an explicit allow-list, not a probabilistic guess, to favor correctness over automation.
- Student identification key: sequential numeric IDs (`STUDENT_0001`, `STUDENT_0002`, ...) rather than initials or DOB-based keys, to avoid collisions and avoid encoding any real information about the student in the key itself.
- The key is used as the in-document placeholder (e.g. `[STUDENT_0001]`) rather than a generic `[STUDENT_NAME]` tag, so multiple cases can be told apart at a glance inside an LLM conversation without exposing the real name.
- The key-to-real-name lookup lives in a single file, `06_cases/case_registry.yaml`, gitignored and never to be uploaded or shared.
- Heading detection uses three signals in combination: font-size ratio vs. body text, all-caps text, and bold text — each gated by a maximum word count (6 words), since real headings are short. This was tightened after testing showed long table rows and long bold sentences were being misclassified as headings.
- Repeated-line removal (for running headers/footers) only applies to lines longer than the heading word-count threshold. Short repeated lines (e.g. a field label reused on every page of a report) are real document structure, not boilerplate, and must not be stripped.

- Post-processing validation (added 2026-06-29): after generating each output, `pipeline/validate.py` scans the result for any remaining student/parent alias and prints a warning with the term and line number if found. It does not auto-remove anything and does not flag staff/professional names (by design - those are meant to stay visible). This is a safety net, not a substitute for manually skimming the output.
- Workflow 002 accepted-output convention (added 2026-08-13): profile updates use a two-stage process. Stage A is the Proposed Update Package for human review, including the complete proposed profile, change summary, conflicts/uncertainties, and human-review flags. Stage B is the Accepted Profile-Only Artifact. Only Stage B may replace the working project profile, and only after the prior profile is backed up. Proposal labels, correction-pass metadata, deliverables, quality checks, review commentary, and human-review reminders do not belong in the live working profile.
- Carry-forward principle for profile updates (added 2026-08-13): unaffected profile content and unresolved items must not be silently deleted, compressed, paraphrased, cleaned up, or shortened during Workflow 002. If new evidence contradicts or supersedes prior information, preserve enough prior context to understand the change and flag the conflict or update.
- Workflow 003 sensitive-content handling rule (added 2026-08-13): sensitive clinical, mental-health, safety, self-harm, threat, abuse, or medical-risk content documented in older sources but unresolved or not addressed in newer records must not be dropped silently, must not be narrated as current status without confirmation, and must be surfaced as a high-visibility human-review flag requiring case-manager confirmation.
- Workflow 003 scope boundary: Workflow 003 is read-only relative to the student project profile. It may create a separate local draft artifact only when accepted by the case manager. It does not update the project profile, write goals, recommend services/placement, or finalize SEIS language.
- Workflow 003 run template added 2026-08-13: `09_templates\003 - Draft Present Levels Run Template.md` provides the practical launch prompt/checklist for controlled real-case use of Workflow 003 without rereading the full workflow file each time. It preserves the same safety boundaries: de-identified safe-output files only, source-readiness check, no profile update, no goal writing, no service/placement recommendation, and no SEIS-final language.

## Known Limitations

- Long narrative paragraphs are not split into multiple paragraphs internally — only headings break up the text. A single section can render as one very large block.
- Table-heavy content (goal grids, service-minutes tables) is flattened into plain paragraph text, not rendered as a Markdown table.
- De-identification correctness depends entirely on what's listed in each student's `case_terms.yaml`. It has no automatic name-detection (NER) — anything not explicitly listed will not be redacted.

## Questions
