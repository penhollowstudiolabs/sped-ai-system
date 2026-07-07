# Next Steps

This document tracks upcoming tasks and action items for the project.

## Immediate Next Steps

- Start building out the real caseload: process new students' PDFs through `Process_Document.bat` as they come in, confirming the wizard holds up across many real cases (not just the one test case).
- Watch for any case where the wizard's auto-generated `case_terms.yaml` (built from what's typed into the new-student prompts) misses a name that appears in the document - add it manually when noticed.

## Completed (this round)

- Built `Process_Document.bat` + `04_processing/wizard.py`: a double-click, plain-language wizard that handles student lookup/creation, PDF intake, case-terms setup, and output naming without requiring any command-line input. Tested end-to-end against the existing STUDENT_0001 case.

## Version 1.1 Candidates

- **Alias entry improvement** — The wizard currently pauses after generating `case_terms.yaml` and asks the user to open and manually edit the file to add any additional aliases. A guided alias-entry step built into the wizard itself would remove the need to hand-edit YAML. The wizard could prompt: "Are there any nicknames, alternate names, or additional family members to add?" and accept them interactively. This is a usability improvement only; no pipeline logic would change.
- Paragraph-level structure detection (splitting long blocks of body text into separate paragraphs, not just detecting headings).
- Markdown table rendering for goal grids / service-minutes tables instead of flattened paragraph text.

## Future Considerations

- A simple local interface (e.g. a small desktop GUI or a guided script) so the user doesn't need to construct command-line arguments by hand. Not started; explicitly anticipated by the user as a likely eventual need.
- A defined process for handling teacher reports, which the user redacts manually rather than running through this pipeline.

## Completed

- Version 1 of the PDF -> de-identified Markdown pipeline, validated against MDA, IEP, and progress report document types for one test case.
- Student key/registry system (`STUDENT_000N`) for tracking cases without exposing real names in filenames or Git history.
- Initial Git commit of pipeline code and reusable templates.
