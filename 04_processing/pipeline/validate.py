"""Post-processing validation: scans de-identified output for any
student or parent/guardian alias that survived redaction.

Only checks terms whose replacement targets a student key
(e.g. "[STUDENT_0002]") or "[PARENT_NAME]". Professional/staff name
terms (if ever present) are intentionally not flagged here, since
this system does not redact staff by default.
"""

import re
from dataclasses import dataclass

from pipeline.deidentify import CaseTerm, _term_pattern

STUDENT_OR_PARENT_PREFIXES = ("[STUDENT_", "[PARENT_NAME]")


@dataclass
class AliasWarning:
    line_number: int
    term: str


def _is_student_or_parent_term(term: CaseTerm) -> bool:
    return any(term.replacement.startswith(p) for p in STUDENT_OR_PARENT_PREFIXES)


def scan_for_remaining_aliases(markdown: str, case_terms: list[CaseTerm]) -> list[AliasWarning]:
    relevant_terms = [t for t in case_terms if _is_student_or_parent_term(t)]
    warnings: list[AliasWarning] = []

    lines = markdown.splitlines()
    for term in relevant_terms:
        pattern = _term_pattern(term.match)
        for line_number, line in enumerate(lines, start=1):
            if pattern.search(line):
                warnings.append(AliasWarning(line_number=line_number, term=term.match))

    return warnings
