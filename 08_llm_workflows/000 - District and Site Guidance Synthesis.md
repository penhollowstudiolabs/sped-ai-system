# Workflow 000 — District and Site Guidance Synthesis

**Version:** 0.2 (Draft)  
**Status:** Draft  
**Last Updated:** 2026-08-09

---

# Purpose

Synthesize authoritative district-level and site-specific documents into `DISTRICT_GUIDANCE.md` — the canonical district/site guidance reference used by all future LLM workflows in this system.

`DISTRICT_GUIDANCE.md` is a curated knowledge artifact, not a generated summary. It captures how this district and site approach IEP writing, present levels, goal development, services, accommodations, meeting preparation, and compliance. It is uploaded alongside de-identified student documents in future workflows to ensure LLM output reflects local expectations rather than generic IEP standards.

This workflow is used in two modes:

**Initial build** — Run once when setting up the system for the first time, or when no `DISTRICT_GUIDANCE.md` yet exists. The output is a complete first draft of the guidance reference.

**Update** — Run when the district releases new guidance, site practices change, or a gap is discovered in the existing reference. In update mode, this workflow proposes specific changes to the existing document for your review. You decide what to accept, revise, or reject before saving the updated file.

`DISTRICT_GUIDANCE.md` is never blindly overwritten. It is a maintained reference that accumulates accuracy over time.

This workflow is LLM-agnostic. It can be run with Claude, ChatGPT, Gemini, or any other capable LLM.

---

# When to Use This Workflow

- When setting up the system for the first time (initial build)
- When the district adopts new IEP writing standards or releases updated guidance documents (update)
- When site practices change in a meaningful way (update)
- When a gap or error in `DISTRICT_GUIDANCE.md` is discovered during another workflow (update)
- When a new case manager begins using the system and needs to build the guidance reference from their specific context (initial build)

---

# Required Inputs

Gather as many of the following as are available. Not all are required — work with what you have.

**For an initial build or update, upload:**

- District-level IEP writing guide or handbook
- Present levels of academic achievement and functional performance (PLAAFP) guidance
- Goal-writing standards or rubrics
- Service delivery and minutes guidelines
- Accommodation and modification guidance
- Compliance reminders or timelines
- Any district-issued IEP templates with embedded instructions
- Site procedures for IEP meetings
- Site-specific forms or checklists used at your school
- Notes or guidance from your administrator or program specialist about local expectations
- Your own notes about local terminology, formatting conventions, or practices that differ from written guidance
- Feedback you have received on past IEPs from your administrator or program specialist

**For an update only, also upload:**

- The current version of `DISTRICT_GUIDANCE.md` from `02_assets\district_knowledge\`
- The new document(s) that contain the changed or additional guidance

**Local storage:**  
Before running this workflow, place your source documents in:

```
02_assets\district_knowledge\source\
```

This folder is the designated local home for raw district and site guidance files. Storing them there keeps source materials traceable and available for future updates or re-synthesis. Files placed there are not automatically canonical — they become the basis for `DISTRICT_GUIDANCE.md` only after this workflow is run and the output is reviewed.

Do not upload student-specific documents to this workflow. This workflow is for district and site guidance only.

---

# Mode A: Initial Build

Use this mode when `DISTRICT_GUIDANCE.md` does not yet exist.

## Tasks

### 1. Summarize District IEP Philosophy

Based on the uploaded documents, summarize the district's overall philosophy and priorities for IEP development.

Include:
- What the district emphasizes as the purpose of the IEP
- How the district expects teams to center student strengths and needs
- Whether the district uses any specific frameworks or approaches (e.g., standards-based IEPs, strengths-based language, UDL)
- Any explicit statements about compliance priorities or common areas of concern

---

### 2. Present Levels Guidance

Summarize the district's expectations for writing present levels of academic achievement and functional performance (PLAAFP).

Include:
- Required components of a present levels statement
- Expected sources of data (assessment, observation, progress monitoring, parent input, teacher input)
- Language expectations (objective vs. subjective language, grade-level references, baseline language)
- Common errors or pitfalls the district has identified
- Any required sentence structures, section headers, or organizational formats
- How parent and student voice should be incorporated

---

### 3. Goal-Writing Standards

Summarize the district's expectations for IEP goal writing.

Include:
- Required components of a measurable annual goal (condition, behavior, criterion, timeline)
- How goals should connect to present levels
- Expectations for how many goals are appropriate
- How goals relate to the general education curriculum or grade-level standards
- Short-term objectives or benchmarks: whether required, when required, and how to write them
- Evaluation procedures and data-collection expectations
- Common goal-writing errors the district has identified

---

### 4. Services and Supports

Summarize the district's guidance on documenting services, accommodations, and modifications.

Include:
- How to document special education services (frequency, duration, location, provider)
- District expectations for accommodation vs. modification distinction
- Common accommodations used at this site and how they are typically written
- Supplementary aids and services: how they are documented and what qualifies
- Extended school year (ESY): district criteria and documentation expectations
- Least restrictive environment (LRE) language and placement documentation expectations

---

### 5. Meeting Preparation and Process

Summarize district and site expectations for IEP meeting preparation and facilitation.

Include:
- Who must be invited and how far in advance
- Required prior written notice timing
- Documents or drafts that should be prepared before the meeting
- Site-specific practices for how meetings are structured or facilitated
- How parent questions and concerns are typically documented
- How disagreements or parent refusals are handled at this site
- Procedural safeguards reminders

---

### 6. Compliance Reminders

List the district's most frequently cited compliance priorities and timelines.

Include:
- Annual review timelines
- Triennial assessment timelines
- Notice requirements
- Consent requirements
- Any areas where the district has flagged common compliance errors
- Any current district or state monitoring priorities

---

### 7. Local Terminology and Conventions

Document terminology, abbreviations, and conventions specific to this district or site.

Include:
- Document types and their local names (e.g., what the district calls its MDAs, progress reports, or other assessments)
- Program names (resource, SDC, RSP, pull-out, push-in, inclusion — and which terms are used locally)
- Position titles used at this site
- Abbreviations or acronyms that appear in local documents but are not standard statewide
- Formatting conventions (e.g., how goals are numbered, how services are listed)

---

### 8. Gaps and Uncertainties

Identify any guidance areas where the uploaded documents are silent, ambiguous, or inconsistent.

For each gap:
- State what is missing
- Note whether it is a question for the program specialist, the administrator, or another source
- Note whether a reasonable default exists based on IDEA or state requirements

Do not invent guidance that was not present in the uploaded documents.

---

# Mode B: Update

Use this mode when `DISTRICT_GUIDANCE.md` already exists and you have new or changed guidance to incorporate.

## Tasks

### 1. Review the Existing Reference

Read the current `DISTRICT_GUIDANCE.md` and the new document(s) provided.

Identify:
- Sections in `DISTRICT_GUIDANCE.md` that are contradicted by the new document
- Sections that should be expanded with new information from the new document
- Sections that the new document confirms as still accurate (no change needed)
- New sections that should be added if the new document covers a topic not yet in the reference

---

### 2. Propose Changes

For each identified change, present it in a clear before/after format:

**Section:** [section name]  
**Change type:** Correction / Addition / Expansion / Deletion  
**Current text:** [exact current wording, or "none" if this is a new section]  
**Proposed text:** [the proposed replacement or addition]  
**Source:** [the document this change is drawn from]  
**Reason:** [brief explanation of why this change is warranted]

Do not present a revised version of the full document. Present only the proposed changes, one at a time, so each can be reviewed individually.

---

### 3. Flag Conflicts

If the new document contradicts the current `DISTRICT_GUIDANCE.md` without clearly superseding it (e.g., different dates, unclear which is authoritative), flag the conflict explicitly. Do not resolve it.

---

### 4. Confirm What Is Unchanged

Briefly state which sections of `DISTRICT_GUIDANCE.md` the new document confirms or leaves unaffected. This confirms the review was complete.

---

# Rules (Both Modes)

- Use only the uploaded documents.
- Do not include any student-specific information in the output.
- Do not invent district or site policies that are not documented.
- Clearly distinguish between district policy, site practice, and personal working notes.
- If two documents conflict, note the conflict rather than resolving it.
- Preserve uncertainty where guidance is incomplete.
- In update mode, never present a silently rewritten full document. Present proposed changes only.

---

# Expected Output

**Mode A (initial build):**  
A complete draft of `DISTRICT_GUIDANCE.md`, structured with the eight sections above. Save it to:

```
02_assets\district_knowledge\DISTRICT_GUIDANCE.md
```

The document should:
- read as a professional reference, not a summary of an upload session
- be usable as a standalone upload alongside student documents in future workflows
- contain no student names, identifiers, or case-specific information

**Mode B (update):**  
A list of proposed changes in before/after format, ready for your review. After you review and approve each change, manually apply the accepted changes to `DISTRICT_GUIDANCE.md` and save the updated file. Do not overwrite the file with an LLM-generated replacement.

---

# Quality Check

Before saving the output of either mode:

- Confirm all eight sections contain substantive content (initial build) or that the proposed changes are clearly sourced (update)
- Confirm no student-specific information is present
- Confirm gaps and conflicts are identified rather than resolved silently
- Confirm local terminology is captured specifically enough to be useful in a future workflow
- Read through the document (or the proposed changes) yourself before uploading it to any future workflow

---

# How to Use DISTRICT_GUIDANCE.md in Future Workflows

When running a future workflow such as Draft Present Levels or Meeting Preparation, upload to the LLM:

1. The relevant de-identified student Markdown file(s)
2. `02_assets\district_knowledge\DISTRICT_GUIDANCE.md`

Tell the LLM to use the guidance document to ensure all output reflects district expectations and local conventions, not generic IEP standards.

---

# Next Workflow

This workflow has no fixed successor. `DISTRICT_GUIDANCE.md` is a shared input for multiple future workflows:

- **Workflow 003 — Draft Present Levels**
- **Workflow 004 — Analyze Goal Progress**
- **Workflow 005 — Meeting Preparation**
