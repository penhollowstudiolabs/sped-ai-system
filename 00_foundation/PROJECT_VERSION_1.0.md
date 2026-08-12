# SPED Workflow System — Version 1.0

**Date:** 2026-07-07  
**Status:** Production — Milestone Release

---

## 1. Project Purpose

This system exists to reduce the cognitive load carried by a special education case manager responsible for a large, complex caseload.

Special education case management involves tracking each student's present levels of performance, IEP goals, services, accommodations, progress, and legal timelines across a rolling caseload of students. The primary documents — Multidisciplinary Assessment reports (MDAs), Individualized Education Programs (IEPs), and progress reports — are dense, multi-page PDFs containing a mixture of evaluation findings, narrative writing, tables, structured fields, and legal language. Reviewing and synthesizing these documents before every meeting, report deadline, or drafting session requires sustained focused attention that is difficult to sustain at scale.

The purpose of this system is to make it practical to use large language models as case-management tools: not to replace professional judgment, but to reduce the time spent reconstructing prior knowledge, allow faster document synthesis, and free attention for the decision-making and relationship work that requires a human.

The core design constraint is confidentiality. Student records under IDEA and FERPA are protected. No original PDF and no real student identifier should ever be transmitted to an external service. The system therefore processes documents locally, strips all student and parent/guardian identifiers, and produces a clean Markdown file that can be uploaded without exposing protected information.

A second core constraint is simplicity. The case manager using this system is not a programmer. Every production step must be operable without writing or editing code.

---

## 2. Major Accomplishments

### Infrastructure

- **Local PDF processing pipeline** — converts confidential PDFs to clean, de-identified Markdown entirely on a local machine, with no data leaving the device during processing.
- **Two-tier de-identification** — generic pattern-based redaction (SSNs, phone numbers, email addresses, street addresses, dates of birth, student and district IDs) combined with per-case explicit alias matching for student and parent names.
- **No-boundary and OCR-variant alias matching** — automatic generation of name variants that survive OCR compression, including concatenated-name forms and no-space OCR artifacts; first names of five or more characters use substring matching to catch mid-token occurrences.
- **Image-only PDF support** — automatic detection of scanned/image-only PDFs and full-page OCR fallback via Tesseract, enabling the pipeline to process documents regardless of whether they contain an embedded text layer.
- **Post-processing validation** — automated scan of every output file for remaining student and parent aliases and pattern-based identifiers, producing line-level warnings for human review before upload.
- **Interactive wizard** — double-click `.bat` file that handles student lookup or creation, PDF intake, alias setup, document processing, and validation reporting without requiring any command-line knowledge.
- **Student key system** — sequential anonymous keys (`STUDENT_000N`) used throughout the system as folder names, in-document placeholders, and output filenames, so real names never appear in file paths, Git history, or LLM context.
- **Case registry** — a single local file maps each key to the real student's identity. It is gitignored and never transmitted.
- **Git-tracked codebase** — all pipeline code, generic rules, workflow definitions, and documentation are version-controlled. All PII-containing files (PDFs, per-case terms, the case registry, output Markdown) are excluded from version control by policy.

### Workflows

- **Workflow 001 — Initialize Student Project** — a structured LLM workflow for building a comprehensive student understanding from de-identified documents. Defines required inputs, eight specific analysis tasks, a quality checklist, and a handoff to future workflows. Status: Production.

### Production Validation

- The full pipeline has been exercised against real documents across 19 student cases (STUDENT_0001 through STUDENT_0019), covering MDA, IEP, and progress report document types.
- Production use revealed and drove resolution of 13 documented pipeline issues, iteratively improving redaction coverage, validation reliability, and usability.
- Workflow 001 has been completed for every student in the active caseload.

---

## 3. Current Architecture

### Project Folder Structure

```
C:\SPED_AI_SYSTEM\
  00_foundation\        — vision documents and project reference
  01_workflow\          — (reserved for future workflow documentation)
  02_assets\            — shared pipeline assets (generic rules, templates)
  03_intake\            — original PDFs, per-student subfolders; gitignored
  04_processing\        — all pipeline code and the wizard entry point
  05_safe_output\       — de-identified Markdown outputs; gitignored
  06_cases\             — case registry and per-student case_terms.yaml files; gitignored
  07_archive\           — retired documents
  08_llm_workflows\     — reusable LLM workflow definitions
  09_templates\         — document templates
  10_automation\        — automation helpers
  11_scripts\           — utility scripts
  12_notes\             — operational notes, status, next steps
  13_logs\              — pipeline improvement log
```

### Document-Processing Pipeline Modules

```
04_processing\
  Process_Document.bat  — double-click entry point for all production use
  wizard.py             — interactive wizard: student lookup/creation, intake, alias generation
  run.py                — command-line entry point for advanced use
  requirements.txt      — Python dependencies
  pipeline\
    extract.py          — PDF text extraction with OCR fallback
    clean.py            — repeated-line and boilerplate removal
    deidentify.py       — two-tier redaction (aliases + patterns)
    markdown_writer.py  — converts structured lines to Markdown with heading detection
    validate.py         — post-processing alias and pattern validation
```

### Case Organization

Each student case occupies a parallel folder structure across three directories:

- `03_intake\STUDENT_000N\` — original confidential PDFs (local only)
- `05_safe_output\STUDENT_000N\` — processed Markdown files (local only)
- `06_cases\STUDENT_000N\case_terms.yaml` — per-student name alias list (local only)

The key-to-name mapping lives in `06_cases\case_registry.yaml` (local only, never transmitted).

### LLM Workflow Architecture

LLM workflows are defined as structured Markdown documents in `08_llm_workflows\`. Each workflow specifies required inputs, a repeatable sequence of tasks, expected output, and a quality checklist. The case manager runs a workflow by uploading the relevant de-identified Markdown file(s) to a Claude Project for that student and following the workflow instructions. No raw PDFs or real identifiers enter the LLM context.

---

## 4. Production Pipeline

The complete production workflow for converting a confidential PDF to an approved Markdown file ready for LLM use:

### Step 1 — Locate the PDF

The case manager saves the source PDF (MDA, IEP, progress report) to a local folder. This is the only time the original file is handled directly.

### Step 2 — Launch the Wizard

Double-clicking `Process_Document.bat` opens the interactive wizard. The wizard:

- reads the case registry to present a numbered list of existing students
- accepts selection of an existing student or creation of a new one
- for new students: prompts for full name, parent/guardian name(s), school, and date of birth, then generates a `case_terms.yaml` with alias variants automatically
- prompts for the full path to the PDF and accepts drag-and-drop
- prompts for document type (MDA, IEP, PROGRESS, or OTHER) and document date
- accepts dates in MM/DD/YYYY, MM-DD-YYYY, or YYYY-MM-DD format

### Step 3 — Intake

The wizard moves the PDF into `03_intake\STUDENT_000N\` under the correct student folder. The file stays there permanently and is never transmitted.

### Step 4 — Alias Review

The wizard pauses and asks the case manager to review the student's `case_terms.yaml` before processing. For new students, the auto-generated aliases cover the primary name variants; the pause allows adding nicknames, alternate spellings, or additional relatives if known from prior experience with the document.

### Step 5 — Text Extraction (`extract.py`)

The pipeline opens the PDF with `pdfplumber`. Before extracting text, it counts total embedded characters across all pages. If the count is below 20 characters per page, the document is classified as image-only and routed through full-page OCR:

- each page is rendered at 300 DPI using `pypdfium2`
- rendered images are passed to Tesseract (via `pytesseract`)
- extracted text is returned as `Line` objects with `font_size=0.0` and `is_bold=False`

For text-bearing PDFs, `pdfplumber` extracts words grouped by vertical position into lines, with per-line font size (mean character size) and bold status (majority bold font name).

### Step 6 — Cleaning (`clean.py`)

Repeated lines that appear across multiple pages (running headers and footers) are identified and removed. Only lines longer than the heading word-count threshold are candidates for removal; short repeated field labels are preserved as real document structure.

### Step 7 — De-identification (`deidentify.py`)

Redaction runs in two passes:

**Pass 1 — Alias matching.** Each term in the student's `case_terms.yaml` is compiled into a regex pattern and applied in order, longest match first. Terms with `no_boundary: true` use plain case-insensitive substring matching (`re.escape`). Terms without the flag use `\b`-anchored word-boundary matching with `\s+` between words to tolerate irregular OCR spacing.

**Pass 2 — Pattern matching.** Generic rules from `02_assets\deidentification_rules.yaml` are applied. These patterns cover phone numbers (with or without separators), email addresses, street addresses, PO box addresses, city/state/ZIP fragments, dates of birth, student IDs, district IDs, SSIDs, and bare digit sequences matching ID formats.

### Step 8 — Markdown Conversion (`markdown_writer.py`)

Redacted lines are converted to Markdown. Heading detection uses three signals in combination: font-size ratio above body text, all-caps text, and bold text, all gated by a maximum word count. For OCR-extracted documents where font size is unavailable (0.0), heading detection falls back to the all-caps signal only.

### Step 9 — Validation (`validate.py`)

The completed Markdown file is scanned for:

- remaining student and parent/guardian name aliases — using the same `no_boundary` logic as redaction, plus one-side boundary matching for single-word terms of five or more characters to catch partial-token occurrences
- remaining pattern-based identifiers (phone numbers, email addresses, addresses, IDs, DOBs)

Warnings are printed with the line number and the matched term. The validator does not modify the document.

### Step 10 — Human Review

The case manager reads the validation summary. If warnings appear, they inspect the flagged lines and manually edit the Markdown file for any genuine leaks before proceeding. For validator false positives (test-score tables, clinical terminology), no edit is needed.

The case manager briefly skims the output — particularly contact sections, signature pages, and any narrative section discussing the parent or student by name — as a final check before upload.

### Step 11 — Upload to LLM Project

Only the `.md` file from `05_safe_output\STUDENT_000N\` is uploaded to the Claude Project for that student. The original PDF is never transmitted.

---

## 5. Current De-identification Philosophy

### What is automatically removed

- Student full name, first name alone, last name alone, "Last, First" format, and all no-space OCR concatenation variants
- Student first names of five or more characters also match as substrings without word boundaries, to catch mid-token OCR occurrences
- Parent and guardian names with the same variant coverage (full name, first, last, title + last, OCR concatenations)
- Phone numbers in any common format
- Email addresses
- Street addresses, PO box addresses, city/state/ZIP fragments
- Dates of birth
- Student ID numbers, district ID numbers, SSIDs
- Bare digit sequences matching ID-style patterns

### What intentionally remains visible

School staff and educational professionals — teachers, case managers, school psychologists, speech-language pathologists, occupational therapists, nurses, administrators, and evaluators — are not redacted by default. Their names are useful context for IEP drafting and meeting preparation, and they are not the confidentiality risk this system exists to mitigate. The system protects student and immediate family identity; it does not anonymize the educational team.

The exception: if a staff member is also listed as a parent or guardian for the student being processed, they are redacted as a parent, not treated as staff.

### Why validator-assisted review was chosen over full automation

Name-based de-identification cannot be made fully automatic without either a high false-positive rate (replacing common words that resemble short names) or a high false-negative rate (missing OCR corruptions and concatenation patterns not predicted at alias-generation time). Neither outcome is acceptable for a document that will be uploaded to an external service.

The chosen design accepts that the pipeline will catch the vast majority of occurrences automatically and that a small number of edge cases — primarily OCR character corruptions and mid-token name fragments in header/footer regions — require human review. The validator is calibrated to flag these cases reliably so the human review is targeted rather than exhaustive.

### Why perfect automation is not the goal

The case manager is the last line of defense before a document leaves the local machine. Building a system that requires no human judgment before upload would require a level of confidence in the automation that is not warranted given the variety and quality of source documents encountered in production. The goal is a system that makes human review fast, focused, and reliable — not one that eliminates it.

---

## 6. Major Improvements Made During Production

### OCR handling

The pipeline was initially built for text-bearing PDFs only. Production revealed two OCR-related failure modes. First, pdfplumber compresses adjacent words in page headers into single tokens without spaces (e.g., `LielPutra`), which word-boundary regex patterns cannot match. Second, some documents in the active caseload are entirely scanned — no embedded text layer — and the pipeline silently produced empty output.

Both were fixed. OCR-concatenated name variants are now generated automatically and matched without word boundaries. Image-only PDFs are detected before extraction and routed through Tesseract full-page OCR.

### Alias generation

Early alias generation was manual and incomplete. Through production use, the auto-generation was expanded to cover: full name, first name alone, last name alone, "Last, First" format, title + last name, multiple parent/guardian names, OCR space-removed concatenations, and no-boundary first-name matching for names of five or more characters. Each improvement was driven by a specific production case where a gap was found.

### Validation

The original pipeline had no automated validation. A validation stage was added that scans for remaining aliases and pattern-based identifiers. The validation logic was subsequently tightened to use one-side boundary matching for single-word terms, matching the stricter conditions under which OCR-concatenated names appear. Validation is now consistent with the redaction logic in what it is able to detect.

### Workflow usability

The original workflow required manual command-line invocation with full file paths. The interactive wizard was built to replace this. Subsequent improvements addressed date-format flexibility (accepting MM/DD/YYYY and MM-DD-YYYY in addition to YYYY-MM-DD), clearer messaging for edge-case alias configurations, and output filename conventions that make cross-student file management practical.

### Input handling

The pipeline was hardened against two categories of problematic source documents: table-heavy content that was mis-classifying long table rows as headings, and progress reports with repeated short field labels that were being stripped as boilerplate. Both were fixed through production testing and have not recurred.

### Privacy protection

The de-identification scope was explicitly defined after early testing showed staff names being over-redacted. Pattern coverage for contact information was expanded after a production case revealed address and phone number leakage. The student key system was adopted from the beginning to prevent real names from appearing in any transmitted file path or Git history.

---

## 7. Workflow Status

| # | Workflow | Status |
|---|---|---|
| 001 | Initialize Student Project | Production |
| 002 | Update Student Project | Planned |
| 003 | Draft Present Levels | Planned |
| 004 | Analyze Goal Progress | Planned |
| 005 | Meeting Preparation | Planned |

Only Workflow 001 is currently implemented. All remaining workflows exist as planned items and will be built on the production foundation established in Version 1.0.

---

## 8. Current Operational Process

### Adding a new student to the system

1. Double-click `Process_Document.bat`.
2. At the student prompt, choose `NEW`.
3. Enter the student's legal name, parent/guardian name(s), school, and date of birth. The wizard generates a `case_terms.yaml` with all standard alias variants and assigns the next sequential student key.
4. Review the generated `case_terms.yaml` and add any known alternate names, nicknames, or additional relatives before confirming.
5. The student now exists in the case registry and can be selected in future wizard runs.

### Processing a new document for an existing student

1. Save the source PDF locally.
2. Double-click `Process_Document.bat`.
3. Select the student from the numbered list.
4. Enter or drag-and-drop the PDF path.
5. Select the document type and enter the document date.
6. Review the alias list if prompted (for any new names that may appear in this document that were not in prior documents).
7. The wizard processes the file and prints the validation summary.
8. Inspect any warnings. Edit the Markdown for genuine leaks; dismiss false positives.
9. Skim the output briefly before uploading.
10. Upload only the `.md` file to the student's Claude Project.

### Initializing a student's LLM project

1. Open a new Claude Project for the student. Name it using the student key only (e.g., `STUDENT_0007`). Do not include the real student name in the project name.
2. Upload all available de-identified Markdown files for that student.
3. Run Workflow 001 — Initialize Student Project using the uploaded documents as context.
4. The LLM builds a comprehensive student profile, chronological timeline, goal analysis, supports summary, project working memory, missing-information inventory, questions for the case manager, and confidence ratings.
5. Export/save the generated profile locally to `05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md` (e.g., `05_safe_output\STUDENT_0014\0014_PROJECT_PROFILE.md`), where `<NUMERIC_PREFIX>` matches the numeric prefix already used by that student's safe-output documents. This file remains local and gitignored, like all other student case artifacts.
6. The resulting project knowledge base — both the LLM project and the exported profile file — is the foundation for all future case-management interactions with that student.

---

## 9. Known Limitations

The following limitations are accepted by design or intentionally deferred. They do not block production use.

**Long paragraphs are not split internally.** The pipeline detects headings and breaks text at heading boundaries. Within a section, long narrative content is rendered as a single block. Paragraph-level structure detection is not implemented.

**Tables are flattened to plain text.** Goal grids, service-minutes tables, and other structured tabular content from source PDFs are converted to paragraph text rather than Markdown tables. The information is present but not visually structured.

**Alias coverage is only as complete as what is listed.** The pipeline cannot detect names that are not in `case_terms.yaml`. Automatic name-detection (NER) is not used — the explicit allow-list approach was chosen to favor correctness over coverage. Names that appear in source documents but were not anticipated at alias-generation time will not be redacted automatically.

**OCR character corruption cannot be auto-corrected.** When OCR misreads characters in a name (e.g., doubled letters, substituted characters), the resulting string will not match any alias pattern. The validator will flag most of these if they appear as partial tokens, but manual correction before upload is required.

**Header and footer regions are not separately handled.** Some name leakage occurs because pdfplumber extracts page headers and footers as body text. When these regions contain OCR-concatenated names or corrupted variants, the pipeline catches most occurrences but cannot guarantee complete coverage without bounding-box-based header/footer detection.

**OCR heading structure relies on all-caps only.** For scanned/image-only PDFs, font-size and bold metadata are unavailable. Heading detection falls back to the all-caps text signal. Section headings in mixed-case type will render as body text.

**Teacher-authored documents are processed manually.** Teacher reports and informal notes are not currently routed through this pipeline. The case manager redacts these manually.

---

## 10. Design Principles

**Privacy before convenience.** No original PDF and no real student identifier is transmitted outside the local machine under any circumstance. This principle supersedes all convenience or automation considerations.

**Keep Markdown portable.** Output files are plain Markdown with no proprietary extensions, no metadata headers, and no system-specific formatting. They can be pasted into any LLM interface without modification.

**Improve from real production use.** No pipeline improvement was added speculatively. Every change was driven by a specific production case where a gap was found. This kept the system lean and prevented premature complexity.

**Human review where automation becomes unreliable.** The pipeline is calibrated to catch the high-confidence, high-frequency cases automatically and to flag the low-confidence edge cases for human judgment. The validator is the handoff point. Automation stops where its reliability cannot be trusted.

**Avoid overengineering.** Fuzzy name matching, automatic NER, neural OCR post-correction, and probabilistic redaction have all been considered and deferred. The chosen approach — explicit alias lists, conservative regex, and human review — is simpler, more predictable, and more auditable than any probabilistic alternative.

**Modular workflows.** Each LLM workflow is a self-contained document with defined inputs, steps, outputs, and quality criteria. Workflows can be improved, replaced, or added without disrupting others. They do not depend on each other's internal state.

**The user is not a programmer.** Every production step must be operable by double-clicking a file and answering plain-language prompts. Command-line access exists as an advanced fallback, not the expected path.

**Explicit keys, not real names.** Sequential anonymous keys (`STUDENT_000N`) are used everywhere: folder names, in-document placeholders, output filenames, Git history, and LLM project names. Real names appear only in two places: the gitignored `case_registry.yaml` and the gitignored `case_terms.yaml` files, both of which remain on the local machine permanently.

---

## 11. Production Status

Version 1.0 is production-ready.

**Evidence:**

- 19 students (STUDENT_0001 through STUDENT_0019) have active case folders in the system.
- Workflow 001 — Initialize Student Project has been completed for every student in the active caseload.
- The pipeline has been exercised across all three primary document types: MDA, IEP, and progress report.
- Both text-bearing and image-only (scanned) PDFs have been successfully processed.
- 13 production issues were identified, investigated, and resolved through iterative improvement, including one confirmed confidentiality gap (Issue 010) that was caught by production validation and fully corrected.
- The pipeline has reached a stable state: no open bugs, no deferred correctness issues, and no production blockers.
- All code changes are committed and version-controlled. All PII-containing files remain local and gitignored.

---

## 12. Version 1.0 Milestone

Version 1.0 marks the completion of the foundational infrastructure phase of this project.

The original objective was to make it possible to use a large language model as a case-management tool without transmitting confidential student information. That objective is now achieved. A case manager with a full active caseload can convert any student's confidential PDF records to clean, de-identified Markdown, verify the result through automated validation and a brief human review, and upload the Markdown to an LLM project — all through a double-click wizard that requires no technical knowledge to operate.

The significance of this milestone is the shift from building infrastructure to using it. Every student in the active caseload now has a foundation in place: documents processed, LLM projects initialized, and a working student knowledge base established through Workflow 001. Future development builds on top of this foundation rather than constructing it. The system is no longer a prototype being tested against one student; it is a production tool serving a real caseload.

---

## 13. Recommended Next Phase

Version 1.1 should focus on expanding the LLM workflow library to leverage the completed processing and initialization foundation. The document-processing pipeline is stable. New caseload additions should continue to flow through the existing wizard without modification unless production reveals a genuine new class of issue.

**High-priority workflow candidates for Version 1.1:**

- **Workflow 002 — Update Student Project.** For adding new documents to an already-initialized project without re-running the full initialization. Needed any time a new progress report, re-evaluation, or IEP amendment is processed.
- **Workflow 003 — Draft Present Levels.** Structured prompt for generating a present-levels draft from the project knowledge base, grounded in documented evidence.
- **Workflow 004 — Analyze Goal Progress.** Structured analysis of current goal status based on progress report data, with explicit evidence citations and a recommended revision status for each goal.
- **Workflow 005 — Meeting Preparation.** Pre-meeting briefing workflow: current student snapshot, anticipated discussion points, outstanding questions, and documentation checklist.

These four workflows represent the primary recurring tasks in special education case management. Together they constitute the core LLM-assisted workflow layer that Version 1.0's document processing was built to support.

**Ongoing production practice:**

- Process new documents through the wizard as they arrive.
- Watch for validation warnings that indicate a new class of alias gap, and document them in the improvement log as before.
- Do not modify the de-identification pipeline unless production reveals a genuine new issue.
