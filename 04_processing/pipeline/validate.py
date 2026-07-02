"""Post-processing validation: scans de-identified output for any
student/parent/guardian identifier that may have survived redaction.

Two kinds of checks:

1. Alias checks - did any configured student/parent name (from
   case_terms.yaml) survive? Professional/staff name terms are
   intentionally not flagged here, since this system does not
   redact staff by default.

2. Pattern checks - does the output still contain anything that
   *looks like* a phone number, email, street address, DOB, or
   numeric student/district/SSID ID? These use deliberately broader,
   looser heuristics than the redaction rules themselves (see
   CANDIDATE_PATTERNS below), so this catches formats the redaction
   rules didn't anticipate, not just re-confirm what they already
   handled.

Neither check auto-removes anything - they only report line numbers
and the matched text so a human can review and, if needed, fix the
redaction rules or case terms.
"""

import re
from dataclasses import dataclass

from pipeline.deidentify import CaseTerm, _term_pattern


_ONE_SIDE_BOUNDARY_MIN_LEN = 5


def _term_validation_pattern(match_text: str, no_boundary: bool = False) -> re.Pattern:
    """Return a pattern used only for post-processing validation (not redaction).

    Four tiers:
    - no_boundary terms (OCR variants): plain substring, same as redaction.
    - multi-word terms (contains a space): both-sides word boundary, same as
      redaction. OCR-compressed forms are already covered by their no_boundary
      variants.
    - single-word terms >= _ONE_SIDE_BOUNDARY_MIN_LEN chars: one-side
      boundary. Matches if there is a non-word character on at least one side.
      Catches names at the edge of OCR-compressed tokens (e.g. "Name:Karina"
      or "...Vitaliy)") while still filtering names purely embedded inside
      unrelated long words.
    - single-word terms < _ONE_SIDE_BOUNDARY_MIN_LEN chars: both-sides word
      boundary (same as redaction). Short names (e.g. "Liel" at 4 chars)
      appear as accidental substrings far too often with one-side matching.
    """
    if no_boundary:
        return re.compile(re.escape(match_text), re.IGNORECASE)
    if " " in match_text:
        words = match_text.split(" ")
        escaped = r"\s+".join(re.escape(w) for w in words)
        return re.compile(r"\b" + escaped + r"\b", re.IGNORECASE)
    esc = re.escape(match_text)
    if len(match_text) >= _ONE_SIDE_BOUNDARY_MIN_LEN:
        return re.compile(r"(?<!\w)" + esc + r"|" + esc + r"(?!\w)", re.IGNORECASE)
    return re.compile(r"\b" + esc + r"\b", re.IGNORECASE)

STUDENT_OR_PARENT_PREFIXES = ("[STUDENT_", "[PARENT_NAME]")

# Deliberately loose heuristics, independent of the actual redaction
# regexes in deidentification_rules.yaml, used only to flag suspicious
# residual content for manual review.
CANDIDATE_PATTERNS = {
    "possible_phone": re.compile(r"\b\d{3}\D{0,3}\d{3}\D{0,4}\d{4}\b"),
    "possible_email": re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b"),
    "possible_street_address": re.compile(
        r"\b\d{1,6}\s+([A-Za-z0-9.#-]+\s+){1,6}(St|Street|Ave|Avenue|Rd|Road|Blvd|Boulevard|Dr|Drive|Ln|Lane|Ct|Court|Way|Cir|Circle|Pl|Place|Ter|Terrace|Pkwy|Parkway|Hwy|Highway|Loop|Trl|Trail)\.?\b",
        re.IGNORECASE,
    ),
    "possible_city_state_zip": re.compile(r"\b[A-Za-z][A-Za-z\s.]{1,25},\s*[A-Z]{2}\s*\d{5}(-\d{4})?\b"),
    "possible_po_box": re.compile(r"\bP\.?\s*O\.?\s*Box\s+\d+\b", re.IGNORECASE),
    "possible_dob": re.compile(r"\b\d{1,2}/\d{1,2}/\d{2,4}\b"),
    "possible_id_number": re.compile(r"\b\d{6,10}\b"),
}


@dataclass
class AliasWarning:
    line_number: int
    term: str


@dataclass
class PatternWarning:
    line_number: int
    category: str
    matched_text: str


def _is_student_or_parent_term(term: CaseTerm) -> bool:
    return any(term.replacement.startswith(p) for p in STUDENT_OR_PARENT_PREFIXES)


def scan_for_remaining_aliases(markdown: str, case_terms: list[CaseTerm]) -> list[AliasWarning]:
    relevant_terms = [t for t in case_terms if _is_student_or_parent_term(t)]
    warnings: list[AliasWarning] = []

    lines = markdown.splitlines()
    for term in relevant_terms:
        pattern = _term_validation_pattern(term.match, no_boundary=term.no_boundary)
        for line_number, line in enumerate(lines, start=1):
            if pattern.search(line):
                warnings.append(AliasWarning(line_number=line_number, term=term.match))

    return warnings


def scan_for_remaining_patterns(markdown: str) -> list[PatternWarning]:
    warnings: list[PatternWarning] = []
    lines = markdown.splitlines()

    for category, pattern in CANDIDATE_PATTERNS.items():
        for line_number, line in enumerate(lines, start=1):
            for m in pattern.finditer(line):
                warnings.append(
                    PatternWarning(line_number=line_number, category=category, matched_text=m.group(0))
                )

    return warnings
