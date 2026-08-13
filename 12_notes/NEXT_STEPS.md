# Next Steps

This document tracks upcoming tasks and action items for the project.

## Immediate Next Steps

- Create a reusable Workflow 003 run template / prompt card for real case use.
- Use Workflow 003 cautiously on a controlled real case only after confirming profile currency and source readiness.
- Do not move to Workflow 004 goal drafting until the Workflow 003 run template exists.
- Preserve the disposable Claude Project and simulation Drive/local artifacts used for the Workflow 002 test until they're no longer needed as acceptance evidence.
- Continue processing new/current approved student PDFs through `Process_Document.bat` as they come in, confirming the wizard and validation steps hold up across real cases.
- Watch for any case where the wizard's auto-generated `case_terms.yaml` (built from what's typed into the new-student prompts) misses a name that appears in the document - add it manually when noticed.

## Completed (this round)

- Workflow 003 (Draft Present Levels) drafted.
- Workflow 003 dry-run tested using read-only approved de-identified safe-output files.
- Workflow 003 revised to v0.2 after the dry-run finding (sensitive clinical/safety content handling rule).
- Commit: `03ad93a`.
- Workflow 002 (Update Student Project) operational simulation completed.
- Stage A (Proposed Update Package) / Stage B (Accepted Profile-Only Artifact) artifact boundary validated end-to-end.
- Human review caught and corrected first-pass issues found during simulation (see `SYSTEM_NOTES.md` Decisions for the resulting carry-forward and Stage A/Stage B rules).
- Workflow 002 revised and committed in `e0f9957`.
- Built `Process_Document.bat` + `04_processing/wizard.py`: a double-click, plain-language wizard that handles student lookup/creation, PDF intake, case-terms setup, and output naming without requiring any command-line input. Tested end-to-end against the existing STUDENT_0001 case.

## Version 1.1 Candidates

- **Alias entry improvement** — The wizard currently pauses after generating `case_terms.yaml` and asks the user to open and manually edit the file to add any additional aliases. A guided alias-entry step built into the wizard itself would remove the need to hand-edit YAML. The wizard could prompt: "Are there any nicknames, alternate names, or additional family members to add?" and accept them interactively. This is a usability improvement only; no pipeline logic would change.
- Paragraph-level structure detection (splitting long blocks of body text into separate paragraphs, not just detecting headings).
- Markdown table rendering for goal grids / service-minutes tables instead of flattened paragraph text.

## Future Considerations

- A simple local interface (e.g. a small desktop GUI or a guided script) so the user doesn't need to construct command-line arguments by hand. Not started; explicitly anticipated by the user as a likely eventual need.
- A defined process for handling teacher reports, which the user redacts manually rather than running through this pipeline.

## Completed

- Version 1 of the PDF -> de-identified Markdown pipeline, initially validated against MDA, IEP, and progress report document types and now in active use for approved student documents.
- Student key/registry system (`STUDENT_000N`) for tracking cases without exposing real names in filenames or Git history.
- Initial Git commit of pipeline code and reusable templates.
