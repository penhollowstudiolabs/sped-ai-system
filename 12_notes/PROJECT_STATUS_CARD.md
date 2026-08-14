# Project Status Card

This document provides a quick-reference snapshot of the current state of the project.

## Current Phase

Phase 2: district guidance foundation plus reusable LLM workflow development. Current work includes the accepted district guidance knowledge base and the reusable student-project workflow layer, including Workflow 001, Workflow 002, Workflow 003, Workflow 004, Workflow 005, Workflow 006, and Workflow 007.

### Repository checkpoint (as of this note)

- Latest accepted workflow commit: `1496344` — "Add Workflow 007 run template"
- Project notes calibrated after that workflow commit and its subsequent dry-run validation (dry runs themselves produced no repository changes).
- No remote configured.

### Phase 2 completed

- Workflow 000 (District and Site Guidance Synthesis) accepted as the district guidance foundation — see Acceptance below.
- Created `02_assets/district_knowledge/source/` and added five definitive source files (IUSD Best Practice Guidelines OCR capture, Accommodations/Modifications Internal Resource, IEP Bank, IEP Document Considerations, Progress On Goals Resource Guide).
- Generated `02_assets/district_knowledge/DISTRICT_GUIDANCE.md` through Workflow 000, Mode A (Initial Build).
- Reviewed the generated guidance against source, corrected two flagged risk items (ESY dates, affirm timeline), and committed the source packet and guidance together.
- Workflow 001's project-profile export convention remains established: `05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md`.
- Workflow 002 (Update Student Project) drafted, operationally simulated, revised based on simulation findings, and committed.
- Workflow 003 (Draft Present Levels) drafted (`08_llm_workflows\003 - Draft Present Levels.md`), currently v0.2, Status: Draft. Dry-run tested using read-only approved de-identified safe-output files, with no files edited, created, staged, or committed during the test. The dry run surfaced a need for an explicit rule on sensitive clinical/mental-health/safety/self-harm/threat/abuse/medical-risk content documented in older sources but unresolved in newer records; that rule was added and committed in `03ad93a`. Workflow 003 remains a draft workflow, not final production automation.
- Workflow 003 run template added: `09_templates\003 - Draft Present Levels Run Template.md`, committed in `ca219f2`. Workflow 003 is now usable through a reusable prompt card for controlled real-case use, subject to normal human review at each use.
- Workflow 004 (Goal Review / Goal Alignment) drafted (`08_llm_workflows\004 - Goal Review and Goal Alignment.md`), an analytical, decision-support workflow that sits between Present Levels and any future annual-goal drafting — it does not draft or rewrite goals. A reusable run template was added (`09_templates\004 - Goal Review and Goal Alignment Run Template.md`). Both were dry-run tested end-to-end on a controlled case using the normal production path (a human-reviewed Workflow 003 Present Levels artifact). The dry run confirmed the workflow reviews the full current goal set together, distinguishes documented progress from insufficient current evidence without fabricating missing data, applies district-guidance goal-construction checks without inventing the unreproduced IUSD Goal Quality Rubric, and did not overreach into goal drafting or final IEP decisions. The dry run surfaced two narrow issues — ambiguity between the Substantial Progress and Partial Progress categories, and a risk of inferring program/pathway status from indirect evidence — both corrected in `f238b97`. Workflow 004 remains a draft workflow, not final production automation.
- Workflow 005 (Draft Annual Goals) drafted (`08_llm_workflows\005 - Draft Annual Goals.md`), a constrained drafting workflow strictly downstream of a human-reviewed Workflow 004 disposition plus explicit case-manager drafting authorization for a specific goal area — a Workflow 004 finding alone is never treated as authorization. A reusable run template was added (`09_templates\005 - Draft Annual Goals Run Template.md`). Workflow 005 completed a full validation cycle across two controlled cases:
  - **Negative dry run** (STUDENT_0014): confirmed the workflow correctly honors an Insufficient Evidence / Human Review disposition and hard-stops drafting even when explicit authorization is given, preserving missing progress data as missing rather than guessing. This exposed a documentation gap (no defined output shape for a blocked goal), corrected by adding the Blocked-Goal Output Shape to Expected Output (`10bad82`).
  - **Positive dry run** (STUDENT_0007, Reading Comprehension goal, Continue with Revision disposition): an initial drafting attempt preserved the goal's existing numeric baseline while materially changing the measured behavior (adding a supporting-evidence requirement) — human review identified this as an unsupported baseline/construct-comparability defect, since a baseline measured under one behavior definition cannot be assumed valid for a materially different one.
  - This defect was corrected by adding baseline-to-revised-behavior comparability and multi-component scoring-coherence safeguards to Workflow 005 (`e7afb6b`), including a required stop/flag (`REVISED BEHAVIOR REQUIRES A NEW OR DIRECTLY COMPARABLE BASELINE — HUMAN REVIEW REQUIRED`) when a revision changes what is measured and no comparable baseline exists.
  - A rerun of the same positive case under the corrected rules confirmed the workflow now correctly declines to draft and returns the required flag instead of silently carrying an incompatible baseline forward.
  - No further Workflow 005 revision is currently needed. Workflow 005 is considered **validated for controlled, human-reviewed use** at this stage — not autonomous or final production automation.
- Workflow 006 (Draft Goal Progress Reports) drafted (`08_llm_workflows\006 - Draft Goal Progress Reports.md`), a lightweight, repeatable workflow that reports **current progress status only** for one explicitly named reporting period — it does not produce a Workflow 004 disposition and does not decide what should happen to a goal. A reusable run template was added (`09_templates\006 - Draft Goal Progress Reports Run Template.md`). Both committed (`fb426f9`, `0e37ef4`). Workflow 006 completed a three-case dry-run validation cycle on controlled cases:
  - **Positive/happy-path case:** directly comparable baseline/current/criterion data produced a clean, evidence-supported progress comment with no reduced-output handling needed.
  - **Missing-evidence case:** a genuinely blank, already-reached reporting period was correctly reported as missing (Case A) rather than being treated as zero progress or as a goal too new for evidence to exist yet (Case B) — the two were not conflated.
  - **Metric-mismatch case:** short-term-objective-level evidence that used a different task/unit/method than the annual goal's own metric was preserved as available-but-non-comparable evidence and correctly excluded from any annual-goal progress calculation, using the Reduced Output path rather than a forced comparison.
  - No Workflow 006 revision was required after any of the three cases. Workflow 006 is considered **dry-run validated for controlled, human-reviewed use** — not autonomous or final production automation.
- Workflow 007 (Draft IEP Meeting Preparation Brief) drafted (`08_llm_workflows\007 - Draft IEP Meeting Preparation Brief.md`), a **synthesis and organization workflow** that assembles a meeting-preparation brief from the current project profile, current IEP, and whatever reviewed upstream outputs already exist (Workflow 003 Present Levels, Workflow 004 Goal Review, Workflow 005 goal drafts, Workflow 006 progress reports) — it does not make eligibility, placement, service, accommodation, or goal decisions, and it does not re-run any upstream workflow itself. A reusable run template was added (`09_templates\007 - Draft IEP Meeting Preparation Brief Run Template.md`). Both committed (`13a26eb`, `1496344`). Workflow 007 completed a two-path dry-run validation cycle on controlled cases:
  - **Annual Plan Review synthesis test:** using a case with reviewed Workflow 003 and Workflow 004 artifacts, raw progress evidence, transition content, stale/missing narrative input, and an unresolved sensitive item, the workflow correctly synthesized and explicitly attributed upstream findings without re-running any upstream workflow; the Executive Brief + detailed-reference structure functioned as intended; sensitive/restricted information stayed isolated from general narrative and was never narrated as current or resolved; and the absence of saved Workflow 005/006 artifacts was represented accurately rather than papered over.
  - **Narrow Amendment-scope test:** using a case with a genuine, narrowly documented accommodation gap, the workflow correctly required an explicit Amendment Scope, produced a brief materially narrower than the APR case, omitted irrelevant APR-style sections rather than populating them artificially, and trimmed the shared meeting checklist for the narrow scope.
  - The decision-prep vs. decision-making boundary held throughout both tests — no statement in either brief read as a settled team decision.
  - No Workflow 007 revision was required after either dry run. Workflow 007 is considered **dry-run validated for controlled, human-reviewed use** — not autonomous or final production automation.

### Human-review flags carried forward (in `DISTRICT_GUIDANCE.md`, Section 8)

- Tentative ESY dates for 2026–2027 must be verified before operational use.
- The affirm timeline has unclear "within Z days" source text and must be verified before using a specific number of days.
- The "BSLC" acronym referenced in the source is undefined.
- Progress report calendar dates are referenced by the source via linked documents but not captured in the guidance.
- Accommodation/modification language should be re-checked whenever the source document updates.
- Graduation credit requirements (225-credit diploma, 130-credit Alternative Pathway) should be checked against current district policy annually.

### Acceptance

- Workflow 000 / `DISTRICT_GUIDANCE.md` remains accepted as the Phase 2 working foundation. Acceptance date: 2026-08-09.
- The six flags above remain as carried-forward verification items, not blockers to acceptance.
- Workflow 002's mechanism passed a controlled operational simulation (Stage A / Stage B artifact boundary, backup convention, and LLM-project-sync steps were exercised end-to-end).
- Workflow 002's authoritative instructions (`08_llm_workflows\002 - Update Student Project.md`) were revised after the simulation findings — see `SYSTEM_NOTES.md` for the durable Stage A/Stage B and carry-forward decisions.
- Commit reference: `e0f9957 Revise Workflow 002 after acceptance simulation`.
- Workflow 002 is ready for future production use, subject to normal human review at each use.

### Recommended next action

- Begin Workflow 008 planning (expected: Annual IEP Drafting / Assembly Support). Define purpose, scope, inputs, outputs, assembly-vs-drafting boundaries, relationship to Workflows 003–007, district-guidance use, section-level readiness rules, artifact handling, and human-review boundaries before creating any files.
- Preserve the Workflow 002 simulation artifacts until they are no longer needed as acceptance evidence.

## Phase 1 (prior phase, still current)

Local PDF -> de-identified Markdown pipeline. Version 1 is built, validated against the three most-used document types (MDA, IEP, progress report), and in active use for approved student documents across the caseload. Student artifacts (source PDFs, de-identified Markdown, case terms) remain local and gitignored.

## Active Priorities

- Continue validating `Process_Document.bat` / `wizard.py` during real document intake.
- Watch for alias or validator gaps as new approved documents are processed.
- Keep project documentation current as reusable LLM workflows are accepted.

## Blockers

None currently. Pipeline and reusable workflow development are operational, with normal human-review gates still required.

## Recent Updates

- Drafted Workflow 007 (Draft IEP Meeting Preparation Brief), added its run template, and completed a two-path dry-run validation cycle (Annual Plan Review synthesis; narrow Amendment scope) with no revision required; committed through `1496344` (see Current Phase above).
- Drafted Workflow 006 (Draft Goal Progress Reports), added its run template, and completed a full three-case dry-run validation cycle (positive, missing-evidence, metric-mismatch) with no revision required; committed through `0e37ef4` (see Current Phase above).
- Drafted Workflow 005 (Draft Annual Goals), added its run template, and completed a full negative + positive dry-run validation cycle across two controlled cases (STUDENT_0014, STUDENT_0007), including a Blocked-Goal Output Shape addition and a baseline/construct-comparability safeguard; committed through `e7afb6b` (see Current Phase above).
- Drafted Workflow 004 (Goal Review / Goal Alignment), added its run template, dry-run tested it on a controlled case, and revised it based on the dry-run findings; committed through `f238b97` (see Current Phase above).
- Added the Workflow 003 run template (`09_templates\003 - Draft Present Levels Run Template.md`), committed in `ca219f2` (see Current Phase above).
- Drafted Workflow 003 (Draft Present Levels), dry-run tested, and revised to v0.2 after the dry-run finding; committed in `03ad93a` (see Current Phase above).
- Drafted, operationally simulated, and revised Workflow 002 (Update Student Project); committed in `e0f9957` (see Current Phase above).
- Documented the Workflow 001 project-profile export convention (`08_llm_workflows\001 - Initialize Student Project.md`, `00_foundation\PROJECT_VERSION_1.0.md`).
- Committed the first Phase 2 knowledge asset: `DISTRICT_GUIDANCE.md` plus its five source files, generated via Workflow 000 Mode A and reviewed before commit (see Current Phase above).
- Built `04_processing/pipeline/` (extract, clean, deidentify, markdown_writer) plus `run.py` CLI entry point.
- Established two-tier redaction: generic regex rules (`02_assets/deidentification_rules.yaml`) + per-student explicit terms (`06_cases/<KEY>/case_terms.yaml`).
- Established `STUDENT_000N` key system with a master registry (`06_cases/case_registry.yaml`, gitignored) so real names never appear in filenames, folder names, or Git history.
- Fixed two structural bugs found during testing: long table-row text being misclassified as headings (IEP), and short repeated field labels being stripped as boilerplate (progress report).
- Initial commit of pipeline code, generic rules, and templates to Git (PDFs, registry, and per-student terms excluded via `.gitignore`).
- Wrote `04_processing/README.md` with plain-language run instructions.
