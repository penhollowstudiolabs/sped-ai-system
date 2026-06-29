# How to Process a Document

This converts a confidential PDF (MDA, IEP, progress report) into a
de-identified Markdown file that is safe to paste into an LLM
(ChatGPT, Claude, Gemini, etc.). Everything runs locally — the
original PDF and the names/identifiers it contains never leave this
computer.

**What gets redacted:** only the student and their parent(s)/guardian(s).
School staff and other professionals (teachers, evaluators, related-service
providers) are left visible by default, unless that same person is also
listed as a parent/guardian for this student.

## Easiest way: double-click the wizard

1. Download/save the student's PDF somewhere you can find it (e.g.
   your Downloads folder).
2. Double-click **`Process_Document.bat`** in this folder.
3. Answer the questions it asks:
   - Which student (pick from the list, or choose `NEW` and type in
     their real name/DOB/school/etc. — this stays only on this
     computer)
   - The full path to the PDF (you can drag the file into the window,
     or copy/paste its path)
   - What type of document it is (MDA, IEP, progress report, or other)
   - The date on the document
4. It will move the PDF into the right folder, ask you to confirm the
   redaction list is set up for that student, and then produce the
   cleaned `.md` file - it tells you exactly where the file landed.
5. After processing, it runs a validation scan and tells you if any
   student/parent name appears to have been missed - if you see a
   warning, add that exact wording to the student's `case_terms.yaml`
   and reprocess.
6. **Open that file yourself and skim it** before uploading it
   anywhere. The validation scan only checks for what it's been told
   about - you are the last check.
7. Upload only the `.md` file to your LLM. Never the original PDF.

For a new student, the wizard creates their `case_terms.yaml`
automatically from what you type in (name, parent, school, etc.) but
pauses so you can open and add anything else that appears in their
documents (nicknames, other relatives, additional staff) before it
processes the file.

## Manual / advanced way (command line)

If you ever need to run it without the wizard:

```
.venv\Scripts\python.exe run.py "<path to PDF>" "<path to that student's case_terms.yaml>" "<path to output .md file>"
```

Example:

```
.venv\Scripts\python.exe run.py "C:\SPED_AI_SYSTEM\03_intake\STUDENT_0001\EM_IEP.pdf" "C:\SPED_AI_SYSTEM\06_cases\STUDENT_0001\case_terms.yaml" "C:\SPED_AI_SYSTEM\05_safe_output\STUDENT_0001\IEP_2026-04-21.md"
```

Output filenames follow the convention `<student number>_<YYYY-MM-DD>_<DOCTYPE>.md`
(date = the document's own report or meeting date), e.g.
`0001_2025-05-22_MDA.md`, `0002_2026-03-01_PROGRESS.md`.

## Files involved, in plain terms

| File | What it's for |
|---|---|
| `02_assets\deidentification_rules.yaml` | Generic redaction rules (SSNs, phone numbers, emails, dates) that apply to every document automatically. You shouldn't need to touch this. |
| `02_assets\case_terms.example.yaml` | Blank template to copy for each new student. |
| `06_cases\case_registry.yaml` | The master list linking each `STUDENT_000N` key to a real student. Never shared, never uploaded. |
| `06_cases\<KEY>\case_terms.yaml` | That student's specific names to redact. |
| `03_intake\<KEY>\` | Where original PDFs live. Never shared, never uploaded. |
| `05_safe_output\<KEY>\` | Where the cleaned, de-identified Markdown files land. Safe to use in an LLM. |

## Known limitations (as of this version)

- Very long narrative paragraphs are not split into multiple
  paragraphs — only headings are detected. A long section may come
  out as one large block of text.
- Table-heavy content is flattened into plain text/paragraphs, not
  rendered as a Markdown table.
- The redaction list is only as good as what's typed into each
  student's `case_terms.yaml` — always do a manual skim of the output
  before treating it as safe.
