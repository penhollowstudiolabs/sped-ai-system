"""Removes repeated headers/footers, page numbers, and boilerplate lines.

Strategy: any *long* line of text that appears on a large fraction of
pages (near-verbatim) is almost certainly a running header/footer
rather than unique document content, so it is dropped. Pure
page-number lines are dropped unconditionally. Short repeated lines
(e.g. field labels like "Goal Area:" reused on every page of a
report) are deliberately left alone here - they are real document
structure, not boilerplate, and are handled by heading detection
downstream.
"""

import re
from collections import Counter

from pipeline.extract import ExtractedDocument, Line
from pipeline.markdown_writer import MAX_HEADING_WORDS

PAGE_NUMBER_PATTERN = re.compile(r"^(page\s+)?\d+(\s*(of|/)\s*\d+)?$", re.IGNORECASE)

# Fraction of pages a line must appear on (verbatim) to be considered
# a repeated header/footer rather than real content.
REPETITION_THRESHOLD = 0.4


def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower())


def remove_repeated_and_boilerplate(doc: ExtractedDocument) -> list[Line]:
    if doc.page_count == 0:
        return []

    normalized_counts = Counter(_normalize(line.text) for line in doc.lines)
    min_repeats = max(2, int(doc.page_count * REPETITION_THRESHOLD))

    kept: list[Line] = []
    for line in doc.lines:
        normalized = _normalize(line.text)

        if PAGE_NUMBER_PATTERN.match(normalized):
            continue

        is_long = len(line.text.split()) > MAX_HEADING_WORDS
        if is_long and normalized_counts[normalized] >= min_repeats:
            continue

        kept.append(line)

    return kept
