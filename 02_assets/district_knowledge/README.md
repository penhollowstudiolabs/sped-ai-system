# District Knowledge

This folder contains the curated district and site guidance reference used by LLM workflows.

## Folder Structure

| Location | Purpose |
|---|---|
| `DISTRICT_GUIDANCE.md` | Canonical district/site guidance reference. Created and maintained through Workflow 000. |
| `source\` | Raw/source district, site, and professional guidance documents used as inputs to Workflow 000. |

## How this folder is used

`DISTRICT_GUIDANCE.md` is uploaded alongside de-identified student documents when running workflows such as Draft Present Levels, Analyze Goal Progress, or Meeting Preparation. It ensures LLM output reflects local district expectations rather than generic IEP standards.

## Source materials vs. canonical guidance

Raw source documents in `source\` are preserved for traceability but are **not automatically canonical**. They should not be uploaded directly to an LLM as district guidance. Synthesized guidance becomes canonical only after Workflow 000 produces `DISTRICT_GUIDANCE.md` and the case manager reviews and accepts the output.

## How to update

Run Workflow 000 — District and Site Guidance Synthesis whenever the district releases new guidance or site practices change. The workflow produces proposed updates for your review; do not overwrite `DISTRICT_GUIDANCE.md` automatically.
