# **Workflow 001 — Initialize Student Project**

**Version:** 1.0  
**Status:** Production  
**Last Updated:** 2026-06-29

---

# **Purpose**

Initialize a new student LLM project using the available de-identified Markdown documents.

The objective is **not** to draft any portion of the IEP.

The objective is to establish a complete, accurate, long-term understanding of the student that will serve as the foundation for every future interaction within this project.

This workflow should only be performed once for each student project.

---

# **Required Inputs**

Upload all currently available de-identified Markdown documents for the student.

Whenever possible, include:

* Most recent Multidisciplinary Assessment (MDA)  
* Current IEP  
* Current Progress Report(s)  
* Any other foundational documents available

Use only the uploaded documents.

Do not assume facts that are not supported by the documentation.

---

# **Tasks**

## **1\. Build a Comprehensive Student Profile**

Summarize the student's current functioning in the following areas:

* strengths  
* disability-related needs  
* learning characteristics  
* communication  
* executive functioning  
* academic functioning  
* social/emotional functioning  
* adaptive skills  
* behavioral characteristics  
* transition needs (when applicable)

Use narrative summaries rather than bullet-point repetition from the documents.

---

## **2\. Build a Chronological Timeline**

Create a timeline of the uploaded documents.

For each document:

* identify the date  
* summarize its purpose  
* summarize the major findings  
* identify meaningful changes over time

Focus on student growth, regression, or significant changes.

---

## **3\. Analyze Current Goals**

For every current goal:

Summarize:

* purpose  
* baseline  
* current progress  
* present status

Then identify whether the goal appears to be:

* achieved  
* progressing appropriately  
* stalled  
* likely to require revision

Support conclusions with evidence from the uploaded documents.

---

## **4\. Summarize Current Supports**

Summarize:

* accommodations  
* modifications  
* supplementary aids  
* related services  
* placement information

Explain how these supports work together to address the student's educational needs.

---

## **5\. Establish Project Working Memory**

Create a concise "Current Student Snapshot" that captures the project's present understanding of the student.

Include:

* current eligibility  
* educational placement  
* current services  
* current accommodations  
* primary strengths  
* primary needs  
* current priorities  
* major concerns

This section should serve as the project's ongoing working memory and be updated by future workflows rather than recreated from scratch. Once exported (see Export Instructions below), the saved file — not this in-chat section alone — is the persistent working-memory artifact that future workflows update incrementally.

---

## **6\. Identify Missing Information**

Identify information that is missing, incomplete, outdated, or inconsistent.

Examples include:

* teacher input  
* parent input  
* progress-monitoring data  
* assessment information  
* transition information  
* conflicting information across documents

Do not speculate.

State only what cannot currently be determined.

---

## **7\. Questions for the Case Manager**

Create a list of questions that would improve future work on this case.

Questions should focus only on information that is genuinely missing or unclear.

---

## **8\. Confidence Assessment**

Rate confidence in the current understanding of each area:

* Present Levels  
* Goals  
* Services  
* Accommodations  
* Behavior  
* Transition  
* Overall Student Understanding

Use:

* High  
* Medium  
* Low

Briefly explain each rating.

---

## **Rules**

* Use only uploaded documents.  
* Never invent facts.  
* Clearly distinguish facts from reasonable inferences.  
* If documents disagree, explain the discrepancy rather than resolving it yourself.  
* Preserve uncertainty whenever evidence is incomplete.

---

# **Expected Output**

By the conclusion of this workflow, the project should possess a coherent understanding of the student that allows future conversations to build upon existing knowledge rather than repeatedly reconstructing it.

Future workflows should update this understanding incrementally as new documents are added.

---

# **Export Instructions**

After the LLM generates the student profile, save/export the full output locally to:

`05_safe_output\<STUDENT_FOLDER>\<NUMERIC_PREFIX>_PROJECT_PROFILE.md`

Example: `05_safe_output\STUDENT_0014\0014_PROJECT_PROFILE.md`

- `<STUDENT_FOLDER>` is the student's folder key (e.g., `STUDENT_0014`).
- `<NUMERIC_PREFIX>` is the same numeric prefix already used by that student's safe-output documents (e.g., `0014`).

This exported file is the persistent working-memory artifact for the project. It remains local and gitignored, consistent with all other student case artifacts. Future workflows update this file incrementally rather than recreating it from scratch.

---

# **Quality Check**

Before considering this workflow complete, verify that:

* every uploaded document was incorporated  
* no contradictions were ignored  
* all current goals were analyzed  
* accommodations and services were summarized  
* a chronological timeline was created  
* project working memory was established  
* missing information was identified  
* questions for the case manager were generated  
* confidence ratings were provided

---

# **Next Workflow**

**Workflow 002 — Update Student Project**

Use Workflow 002 whenever additional documents are added after project initialization. Workflow 002 updates the exported `<NUMERIC_PREFIX>_PROJECT_PROFILE.md` file (see Export Instructions above) rather than recreating it.

Do not repeat Workflow 001 unless the project is intentionally being rebuilt from scratch.

