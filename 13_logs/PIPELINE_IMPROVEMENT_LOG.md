# Pipeline Improvement Log

## Purpose

This document records issues discovered during real-world use of the SPED document-processing pipeline.

Use this log to track:
- confirmed pipeline bugs
- confidentiality/de-identification gaps
- workflow improvements
- validation behavior
- naming convention changes
- decisions that affect future processing

This file should record what actually happened, not speculative future features.

---

## 2026-06-29

### Issue 001 — Student alias leakage

**Category:** Confirmed Bug  
**Status:** Fixed

**Discovery:**  
Processed documents for STUDENT_0002 still contained unredacted student-name variants.

Examples included:
- first-name-only references
- alternate surname/header variants
- last-first formats
- OCR spacing/header variants

**Root Cause:**  
The pipeline relied too heavily on exact replacement strings and did not account for multiple aliases or document-header name formats.

**Fix:**  
- Added support for multiple student aliases.
- Added support for multiple parent/guardian aliases.
- Added last-first and first-only alias coverage.
- Improved matching to tolerate irregular OCR spacing.

**Prevented Future Work:**  
Reduces the need to manually search every processed document for missed first-name or header-name variants.

---

### Issue 002 — Staff names were being over-redacted

**Category:** Workflow Decision  
**Status:** Fixed

**Discovery:**  
The pipeline was treating school staff and professional team members as identifiers to redact.

**Decision:**  
By default, redact only:
- student identifiers
- parent/guardian identifiers
- direct contact/location identifiers tied to student or parent

Do not redact by default:
- teachers
- case managers
- school psychologists
- speech-language pathologists
- nurses
- administrators
- other professional staff

**Reason:**  
Professional names are useful for IEP context and are not the primary confidentiality target for external LLM use.

**Prevented Future Work:**  
Keeps useful educational-team context intact while still protecting student and parent identifiers.

---

### Issue 003 — Output filenames did not identify the student

**Category:** Workflow Improvement  
**Status:** Fixed

**Discovery:**  
Processed Markdown files were difficult to manage because filenames did not clearly show which student they belonged to.

**Fix:**  
Changed output filename convention to:

`<student_number>_<YYYY-MM-DD>_<DOCTYPE>.md`

Examples:
- `0002_2021-11-02_MDA.md`
- `0002_2025-10-07_IEP.md`
- `0002_2026-03-01_PROGRESS.md`

**Prevented Future Work:**  
Makes it easier to manage processed files across a full caseload without opening each file to confirm the student.

---

### Issue 004 — Parent phone number and home address leakage

**Category:** Confirmed Bug  
**Status:** Fixed

**Discovery:**  
The processed IEP for STUDENT_0002 retained what appeared to be a real parent/guardian home address and phone number.

**Root Cause:**  
The existing pattern rules did not fully catch:
- phone numbers with no separators
- irregularly formatted addresses
- address lines where city/state/ZIP did not follow expected street-suffix patterns
- OCR spacing variants

**Fix:**  
Added or expanded pattern-based redaction for:
- phone numbers with or without separators
- email addresses
- street addresses
- PO Box addresses
- city/state/ZIP address fragments
- DOB fields
- district IDs
- SSIDs
- bare ID-style digit sequences

**Prevented Future Work:**  
Reduces the need to manually inspect parent contact sections for addresses, phone numbers, and ID values.

---

### Issue 005 — No post-processing validation stage

**Category:** Workflow Improvement  
**Status:** Fixed

**Discovery:**  
Early pipeline output required manual inspection because there was no automatic validation pass after de-identification.

**Fix:**  
Added post-processing validation to scan processed Markdown for:
- remaining student aliases
- remaining parent/guardian aliases
- possible phone numbers
- possible email addresses
- possible street addresses
- possible DOB fields
- possible district/student ID numbers

Validation reports warnings but does not automatically modify the document.

**Prevented Future Work:**  
Creates a repeatable safety check before uploading Markdown files to an external LLM.

---

### Issue 006 — Validation false positive in STUDENT_0001 MDA

**Category:** Validation Behavior  
**Status:** Closed — Expected Behavior

**Discovery:**  
The validator flagged one line in `0001_2025-05-22_MDA.md`.

Manual review confirmed the flagged line was not an address or identifier. It occurred in the CELF/speech-language assessment table area and appeared to be test-score/table language.

**Decision:**  
Keep the validator conservative.

False positives are acceptable if they prompt quick human review and reduce the risk of missed identifiers.

**Prevented Future Work:**  
Confirms the validation process can be trusted as a safety net while still requiring brief human review before upload.

---

## 2026-06-30

### Issue 007 — OCR-concatenated names not covered by alias generation

**Category:** Workflow Improvement  
**Status:** Fixed

**Discovery:**  
Manually-entered case_terms.yaml files only covered spaced name variants (e.g. "Lorigene Salgado"). OCR text extraction sometimes drops the space between words (e.g. "LorigeneSalgado"), which the alias list did not account for.

**Fix:**  
Alias generation now automatically adds a no-space variant for every multi-word alias (student and parent/guardian), in addition to the existing full name, first name, last name, "Last, First", and title + surname variants. Applied uniformly via a single post-processing step (`add_ocr_concatenated_variants`) so it covers every alias generated, not just specific name fields.

**Prevented Future Work:**  
Removes the need to manually notice and add a concatenated-name variant after spotting one in a processed document.

---

### Issue 008 — Date entry was rigid (YYYY-MM-DD only)

**Category:** Workflow Improvement  
**Status:** Fixed

**Discovery:**  
The wizard's date prompt only accepted `YYYY-MM-DD`, rejecting the more common `MM-DD-YYYY` and `MM/DD/YYYY` formats typically seen on source documents, requiring manual mental conversion before typing.

**Fix:**  
The wizard now accepts `MM-DD-YYYY`, `MM/DD/YYYY`, or `YYYY-MM-DD` and normalizes internally to `YYYY-MM-DD`, which continues to be used everywhere else (filenames, etc.) exactly as before. Format detection is unambiguous (each format has a distinct digit-group pattern), with `datetime.strptime` validating that the date itself is real (e.g. rejects month 13).

**Prevented Future Work:**  
Avoids manual date-format conversion before every wizard run.

---

### Issue 009 — Wizard wording for existing students without a case_terms.yaml was overly mandatory

**Category:** Workflow Improvement  
**Status:** Fixed

**Discovery:**  
The fallback path for a student key that exists but has no `case_terms.yaml` yet (not created via the NEW student flow) copied a blank template and said only "please fill it in before trusting the output," without explaining why this specific case is different from a normally-generated alias list.

**Fix:**  
Clarified the message: explains that this particular file is a blank template (no aliases auto-generated, since this student wasn't created through the NEW student flow) and that names must be filled in before the document can be de-identified. This is distinct from the NEW student flow's wording, which already explains that auto-generated aliases should cover most cases and manual edits are only for unusual variants.

**Prevented Future Work:**  
Reduces confusion about why one fallback path requires editing while the normal new-student flow does not.

---

## Current Pipeline Philosophy

The pipeline uses three layers of protection.

### Layer 1 — Alias-based redaction

Used for:
- student names
- student name variants
- parent/guardian names
- parent/guardian name variants

### Layer 2 — Pattern-based redaction

Used for:
- phone numbers
- email addresses
- home/street addresses
- DOB fields
- student IDs
- district IDs
- SSIDs

### Layer 3 — Validation and human review

After processing:
- read validation results
- inspect any warning lines
- skim obvious high-risk sections such as headers, contact sections, parent input, and signature/contact pages
- upload only the cleaned Markdown to an external LLM

---

## 2026-07-02

### Issue 010 — OCR-concatenated name aliases not matching when embedded inside larger tokens

**Category:** Confirmed Bug  
**Status:** Fixed (primary case); two edge-case variants documented below, not yet fixed

**Discovery:**  
During production processing of STUDENT_0010's MDA, a post-processing substring search (no word boundaries) found 66 occurrences of the concatenated alias "LielPutra" and many more of individual name components. The existing alias-pattern matcher (`\bLielPutra\b`) reported zero matches, meaning all 66 occurrences were bypassed during redaction and validation.

**Root Cause — primary:**  
The pipeline uses `\b` word boundaries on both sides of every alias pattern (regular and OCR-concatenated). Boundaries fire at the border between a word character and a non-word character. When OCR compression produces a token such as `SchoolNameLielPutraDateOfBirth` (the entire field concatenated into one word), both ends of "LielPutra" are surrounded by word characters, so `\b` never fires on either side.

The OCR-concatenated aliases added in Issue 007 (e.g. "LielPutra") were intended to catch space-removed name variants, but they still used `\b`, so they matched only when the name appeared as a standalone token — not when embedded in a larger OCR run.

**Fix:**  
Added a `no_boundary` field to the `CaseTerm` dataclass (default `False`). When set, `_term_pattern` compiles a plain `re.escape(match_text)` pattern with no word-boundary anchors — a case-insensitive substring match.

`add_ocr_concatenated_variants` in `wizard.py` now sets `no_boundary: true` on every alias it generates. This propagates to all newly generated and regenerated `case_terms.yaml` files automatically.

Both `deidentify.py` (redaction) and `validate.py` (validation) use the `no_boundary` flag, so both layers are consistent.

**Result:**  
After regenerating STUDENT_0010's case_terms.yaml and reprocessing:
- Substring occurrences of "LielPutra": 66 → 0
- Substring occurrences of "Putra": 68 → 0
- Both validation scans clean for student aliases

**Backward compatibility:**  
Existing case_terms.yaml files without the `no_boundary` field default to `False`, preserving previous behavior. Files created or regenerated after this fix automatically include the flag on OCR-concatenated variants.

---

### Issue 011 — Edge cases: OCR corruption and name at boundary of compressed token

**Category:** Known Limitation / Future Work  
**Status:** Detected — not auto-fixed; validator now flags both types

**Discovery:**  
After fixing Issue 010, a strengthened validator still flagged 3 remaining parent-name occurrences in STUDENT_0010's MDA:
- Line 67: `Name:KarinaPutrra` — OCR corrupted "Putra" to "Putrra" (doubled r). Neither `\bKarina\b` nor the alias "KarinaPutra" matched, because the OCR artifact changed the string and merged it into a larger token.
- Line 93: `erdadVitaliy)` — "Vitaliy" at the END of an OCR-compressed token. The char before "V" is a word character ("d"), so `\bVitaliy\b` fails. Our OCR-concatenated variant "VitaliyPutra" does not match here because "Putra" is not adjacent.
- Line 965: `.Karinaprovides` — "Karina" at the START of an OCR-compressed token (a sentence like "Karina provides..." collapsed by OCR). The char before "K" is a non-word char (dot), but the char after "a" is a word char ("p"), so `\bKarina\b` fails.

**Root cause pattern — edge case A (OCR character corruption):**  
The alias "KarinaPutra" (no_boundary) would not match "KarinaPutrra" because the corrupted character (extra "r") changes the string. No regex alias-based approach can catch arbitrary character corruption without fuzzy matching, which introduces unacceptable false-positive risk.

**Root cause pattern — edge case B (name at boundary of a non-name token):**  
The alias generation creates "first name" and "last name" as standalone word-boundary aliases and "FirstLast" as a no_boundary alias. This covers name+name concatenation but not name+other-word (e.g. "Karinaprovides") or otherword+name (e.g. "erdadVitaliy") concatenations.

**Validation improvement:**  
`scan_for_remaining_aliases` now uses `_term_validation_pattern` instead of `_term_pattern`. For single-word terms ≥ 5 characters (constant `_ONE_SIDE_BOUNDARY_MIN_LEN`), validation uses a one-side boundary pattern: matches if a non-word character is present on at least one side. This catches "Name:Karina" and "Vitaliy)" while filtering false positives from short names (e.g. "Liel" at 4 chars) appearing inside common document words.

**Result of validation improvement:**  
The 3 genuine parent-name occurrences are now correctly flagged as warnings. The validator reports them by line number and term so the user can manually inspect those lines before upload.

**Recommendation for future architectural fix:**  
Both edge cases (OCR corruption and name at boundary of another word) predominantly occur in page headers and footers that pdfplumber extracts as part of the page body. Detecting and stripping or separately redacting header/footer regions using pdfplumber's bounding-box data would eliminate most of these occurrences without requiring fuzzy name matching.

**Current working rule:**  
When the validator reports alias warnings after the primary alias and OCR-variant matching passes, inspect the flagged lines manually. For lines that contain a clearly partial or corrupted name form, manually edit the Markdown before upload.

---

## 2026-07-06

### Issue 012 — Student first name missed when glued to adjacent OCR text

**Category:** Confirmed Bug  
**Status:** Fixed

**Discovery:**  
After fixing Issue 010, STUDENT_0011's processed MDA still contained 66 substring occurrences of the student's first name "Cristian" across 29 lines. The full-name OCR variant "CristianRuiz" (no_boundary) correctly caught all concatenated first+last forms (0 remaining). The standalone first-name alias "Cristian" used `\bCristian\b`, which requires a non-word character on both sides. In OCR-compressed narrative text, the student's first name frequently appears glued to adjacent words — e.g. "Cristianprovides" (sentence starting with first name, space removed) or within a larger OCR token — so both boundaries never fire simultaneously.

**Root Cause:**  
Issue 010 fixed the case where *first name + last name* are concatenated ("CristianRuiz"). It did not fix the case where the first name is merged with *other text* (not the last name). The first-name standalone alias still used `\b...\b`, so "CristianSomething" or "SomethingCristian" were missed entirely.

**Fix:**  
Added constant `_STUDENT_FIRST_NAME_NO_BOUNDARY_MIN_LEN = 5` in `wizard.py`.

`generate_student_aliases` now sets `no_boundary: True` on the student first-name term when `len(first_name) >= _STUDENT_FIRST_NAME_NO_BOUNDARY_MIN_LEN`. Names below the threshold (e.g. "Liel" at 4 chars) continue using word-boundary matching to avoid false-positive replacements — short first names appear as accidental substrings of common document words too often to use substring matching safely.

Parent first-name aliases are not affected by this change. Evidence from STUDENT_0010 showed 3 parent-name edge cases (see Issue 011), but the occurrence rate was low and no parent-first-name-only evidence justifies the broader change yet.

**Result:**  
After regenerating STUDENT_0011's case_terms.yaml and reprocessing:
- "Cristian" substring count: 66 → 0
- "Ruiz" substring count: 0 → 0 (unchanged)
- "CristianRuiz" substring count: 0 → 0 (unchanged)
- `[STUDENT_0011]` replacement tags: 114 → 180 (66 newly caught occurrences)
- Alias validation: 29 warnings → 0
- Pattern validation: 0 → 0

**Threshold rationale:**  
First names of 5+ characters are specific enough that substring matching is unlikely to corrupt unrelated words. First names of 1–4 characters (e.g. "Liel", "Hu") are too short and remain word-boundary matched.

---

## 2026-07-06

### Issue 013 — Image-only / scanned PDFs produced empty output

**Category:** Confirmed Bug  
**Status:** Fixed

**Discovery:**  
Attempting to process STUDENT_0012's MDA (and other PDFs in that case folder) produced an empty or near-empty Markdown file. Inspection showed the PDF had 27 pages and 0 embedded text characters — it is a scanned image-only PDF. The pipeline's pdfplumber extraction returned no words and no lines, which was silently treated as a completed extraction.

**Root Cause:**  
`extract_pdf` relied entirely on pdfplumber's text extraction. Scanned PDFs store pages as image data with no embedded text layer. pdfplumber returns 0 characters without error, so the pipeline proceeded to produce a valid but empty Markdown file. No detection or fallback existed.

**Fix:**  
Added an image-only detection and OCR fallback path to `extract.py`:

1. Before text extraction, count total embedded characters across all pages.
2. If `total_chars < page_count × _OCR_MIN_CHARS_PER_PAGE` (threshold: 20 chars/page), the document is treated as image-only.
3. Print: `"No embedded text detected (N chars across P page(s)). Running full-page OCR..."`
4. Render each page to a PIL image at 300 DPI using `pypdfium2`.
5. OCR each image with Tesseract via `pytesseract`.
6. Return `Line` objects with `font_size=0.0` and `is_bold=False`; heading detection falls back to the all-caps signal only (safe — `markdown_writer._heading_level` already guards `body_size <= 0`).
7. Continue with the normal clean → de-identify → validate pipeline unchanged.

On failure (Tesseract not installed, or Python packages missing), clear error messages are printed with install instructions and the pipeline returns an empty document rather than crashing.

**Dependencies added:**  
- `pytesseract` (Python wrapper for Tesseract)  
- `pypdfium2` (PDF-to-image rendering, already present in venv)  
- Tesseract v5.4.0 binary (Windows, UB-Mannheim installer, system-level)  
Both packages added to `requirements.txt`.

**Result:**  
STUDENT_0012 MDA (27 image-only pages, 0 embedded chars):
- OCR detection fired correctly
- 1,222 lines extracted across 27 pages
- 64,614-character Markdown output produced
- 194 `[STUDENT_0012]` replacements, 37 `[PARENT_NAME]` replacements
- Alias validation: 0 warnings
- Pattern validation: 0 warnings

**Limitation:**  
OCR text does not carry font-size or bold metadata. Heading structure in OCR-processed documents relies on the all-caps signal only. Section headings that are not in all-caps will render as body text rather than headings. This is acceptable for reading comprehension in an LLM context.

---

## Working Rule

A processed document is not ready for LLM use until:

1. student and parent aliases are entered,
2. the document is processed locally,
3. validation passes or warnings are manually cleared,
4. the output is briefly reviewed,
5. only the cleaned Markdown is uploaded.
