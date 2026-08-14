# Next Steps

This document tracks upcoming tasks and action items for the project.

## Immediate Next Steps

- Begin Workflow 008 planning (expected: Annual IEP Drafting / Assembly Support). Define: purpose; scope; inputs; outputs; assembly-vs-drafting boundaries; relationship to Workflows 003–007; district-guidance use; section-level readiness rules; artifact handling; human-review boundaries — before creating any files.
- Keep using Workflow 003, Workflow 004, Workflow 005, Workflow 006, and Workflow 007 only with source-readiness, explicit drafting-authorization (005), reporting-target validity (006), or explicit meeting-type/amendment-scope validity (007), and human-review gates.
- Preserve the disposable Claude Project and simulation Drive/local artifacts used for the Workflow 002 test until they're no longer needed as acceptance evidence.
- Continue processing new/current approved student PDFs through `Process_Document.bat` as they come in, confirming the wizard and validation steps hold up across real cases.
- Watch for any case where the wizard's auto-generated `case_terms.yaml` (built from what's typed into the new-student prompts) misses a name that appears in the document - add it manually when noticed.

## Completed (this round)

- Workflow 007 (Draft IEP Meeting Preparation Brief) drafted, a synthesis/organization workflow that assembles meeting-preparation material from the current profile, current IEP, and whatever reviewed upstream workflow outputs already exist, without making eligibility, placement, service, accommodation, or goal decisions.
- Workflow 007 run template created.
- Workflow 007 Annual Plan Review dry-run tested on a controlled case with reviewed Workflow 003 and Workflow 004 artifacts, raw progress evidence, transition content, stale/missing narrative input, and an unresolved sensitive item: correctly synthesized and explicitly attributed upstream findings without re-running any upstream workflow; Executive Brief + detailed-reference structure functioned as intended; sensitive/restricted information stayed isolated from general narrative; absence of saved Workflow 005/006 artifacts was represented accurately.
- Workflow 007 Amendment dry-run tested on a controlled case with a genuine, narrow Accommodations-scope issue: Amendment Scope requirement functioned correctly; the resulting brief was materially narrower than the APR brief; irrelevant APR-style sections were omitted rather than populated artificially; the shared meeting checklist was successfully trimmed for Amendment use.
- Decision-prep vs. decision-making boundary held in both dry runs.
- No Workflow 007 revision was required after either dry run.
- Commits: `13a26eb`, `1496344`.
- Workflow 007 is considered dry-run validated for controlled, human-reviewed use at this stage — not autonomous or final production automation.
- Workflow 006 (Draft Goal Progress Reports) drafted, a lightweight, repeatable workflow that reports current progress status only for one explicitly named reporting period, without producing a Workflow 004 disposition.
- Workflow 006 run template created.
- Workflow 006 positive/happy-path dry-run tested on a controlled case using directly comparable progress data — produced a clean, evidence-supported progress comment.
- Workflow 006 missing-evidence dry-run tested on a controlled case: correctly distinguished a genuinely blank, already-reached reporting period (Case A) from zero progress or a too-new goal (Case B), without conflating them.
- Workflow 006 metric-mismatch dry-run tested on a controlled case: correctly preserved short-term-objective-level/non-comparable evidence without converting it into annual-goal progress, using the Reduced Output path.
- No Workflow 006 revision was required after any of the three validation cases.
- Commits: `fb426f9`, `0e37ef4`.
- Workflow 006 is considered dry-run validated for controlled, human-reviewed use at this stage — not autonomous or final production automation.
- Workflow 005 (Draft Annual Goals) drafted, a constrained drafting workflow strictly downstream of a human-reviewed Workflow 004 disposition plus explicit case-manager drafting authorization.
- Workflow 005 run template created.
- Workflow 005 negative dry-run tested on a controlled case: confirmed the workflow correctly hard-stops drafting for an Insufficient Evidence / Human Review disposition even when explicit authorization is given, and preserves missing progress data as missing.
- Workflow 005 revised after the negative dry run to add a Blocked-Goal Output Shape for goal areas where drafting is stopped.
- Workflow 005 positive dry-run tested on a controlled case (Continue with Revision disposition): human review of the drafted goal identified an unsupported baseline/construct-comparability defect (an existing numeric baseline was preserved across a materially changed measured behavior).
- Workflow 005 revised again to add baseline-to-revised-behavior comparability and multi-component scoring-coherence safeguards, including a required stop/flag for a non-comparable baseline.
- Workflow 005 rerun on the same positive case confirmed the corrected workflow now declines to draft and returns the required flag instead of carrying an incompatible baseline forward.
- Commits: `2d9d063`, `46d19a5`, `10bad82`, `e7afb6b`.
- Workflow 005 is considered validated for controlled, human-reviewed use at this stage — not autonomous or final production automation.
- Workflow 004 (Goal Review / Goal Alignment) drafted.
- Workflow 004 run template created.
- Workflow 004 dry-run tested end-to-end on a controlled case, using the normal production path (human-reviewed Workflow 003 Present Levels artifact) and the full current goal set.
- Workflow 004 revised after the dry run (Substantial-vs.-Partial Progress interpretive heuristic; direct-source-only program/pathway rule).
- Commit: `f238b97`.
- Workflow 003 run template created.
- Commit: `ca219f2`.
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
