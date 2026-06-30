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

## Working Rule

A processed document is not ready for LLM use until:

1. student and parent aliases are entered,
2. the document is processed locally,
3. validation passes or warnings are manually cleared,
4. the output is briefly reviewed,
5. only the cleaned Markdown is uploaded.
