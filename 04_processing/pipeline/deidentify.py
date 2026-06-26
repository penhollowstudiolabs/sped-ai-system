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

    terms = [CaseTerm(match=t["match"], replacement=t["replacement"]) for t in data.get("terms", [])]
    # Longest match first so multi-word names are replaced before any
    # shorter substring (e.g. first name) variant.
    terms.sort(key=lambda t: len(t.match), reverse=True)
    return terms


def deidentify_text(text: str, generic_rules: list[GenericRule], case_terms: list[CaseTerm]) -> str:
    result = text

    for term in case_terms:
        pattern = re.compile(r"\b" + re.escape(term.match) + r"\b", re.IGNORECASE)
        result = pattern.sub(term.replacement, result)

    for rule in generic_rules:
        result = rule.pattern.sub(rule.replacement, result)

    return result
