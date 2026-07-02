"""Applies generic regex rules and per-case explicit term redaction."""

import re
from dataclasses import dataclass

import yaml


@dataclass
class GenericRule:
    name: str
    pattern: re.Pattern
    replacement: str


@dataclass
class CaseTerm:
    match: str
    replacement: str
    no_boundary: bool = False


def load_generic_rules(rules_path: str) -> list[GenericRule]:
    with open(rules_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    rules = []
    for entry in data.get("generic_rules", []):
        rules.append(
            GenericRule(
                name=entry["name"],
                pattern=re.compile(entry["pattern"], re.IGNORECASE),
                replacement=entry["replacement"],
            )
        )
    return rules


def load_case_terms(case_terms_path: str) -> list[CaseTerm]:
    with open(case_terms_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    terms = [
        CaseTerm(
            match=t["match"],
            replacement=t["replacement"],
            no_boundary=t.get("no_boundary", False),
        )
        for t in data.get("terms", [])
    ]
    # Longest match first so multi-word names are replaced before any
    # shorter substring (e.g. first name) variant.
    terms.sort(key=lambda t: len(t.match), reverse=True)
    return terms


def _term_pattern(match_text: str, no_boundary: bool = False) -> re.Pattern:
    if no_boundary:
        # OCR-concatenated variants (e.g. "LielPutra") are often embedded
        # inside larger OCR-compressed tokens with no surrounding word
        # boundary. Plain substring matching is intentional here — these
        # highly specific name strings won't appear as substrings of
        # unrelated words.
        return re.compile(re.escape(match_text), re.IGNORECASE)
    # Tolerate variable whitespace between words (common in OCR output)
    # by joining escaped words with \s+ instead of matching a literal
    # single space.
    words = match_text.split(" ")
    escaped = r"\s+".join(re.escape(w) for w in words)
    return re.compile(r"\b" + escaped + r"\b", re.IGNORECASE)


def deidentify_text(text: str, generic_rules: list[GenericRule], case_terms: list[CaseTerm]) -> str:
    result = text

    for term in case_terms:
        pattern = _term_pattern(term.match, no_boundary=term.no_boundary)
        result = pattern.sub(term.replacement, result)

    for rule in generic_rules:
        result = rule.pattern.sub(rule.replacement, result)

    return result
