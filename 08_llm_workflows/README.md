# LLM Workflows

This folder contains reusable LLM workflows, not just prompts.

A **workflow** is a repeatable procedure for completing a specific SPED
case-management task with an LLM (e.g. drafting present levels,
summarizing progress, prepping for a meeting). A prompt is just one
piece of a workflow - the workflow also defines what inputs you need
before you start, what steps to follow, and how to judge whether the
output is good enough to use.

## What each workflow file should include

Each workflow file should be its own Markdown document containing:

- **Purpose** - what this workflow accomplishes and when to use it.
- **Required Inputs** - what documents, data, or context need to be
  ready before starting (e.g. which de-identified Markdown files,
  which student project).
- **Workflow Steps** - the repeatable sequence of actions to follow.
- **LLM Prompt** - the actual prompt text to use with the LLM.
- **Expected Output** - what a correct/complete result looks like.
- **Quality Check** - how to verify the output before relying on it
  or sharing it.
- **Next Workflow, if applicable** - which workflow file to move to
  next, if this one is part of a larger sequence.

## File naming

Workflow files are numbered in normal order of use, e.g.:

- `001 - Initialize Student Project.md`
- `002 - Add New Documents.md`
- `003 - Draft Present Levels.md`

## Available Workflows

| # | Workflow | Status | Output |
|---|---|---|---|
| 000 | [District and Site Guidance Synthesis](000%20-%20District%20and%20Site%20Guidance%20Synthesis.md) | Draft | `02_assets\district_knowledge\DISTRICT_GUIDANCE.md` |
| 001 | [Initialize Student Project](001%20-%20Initialize%20Student%20Project.md) | Production | LLM project knowledge base (student-specific) |
