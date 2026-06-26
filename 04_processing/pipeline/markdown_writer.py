"""Converts cleaned, de-identified lines into structured Markdown.

Heading level is inferred from font size relative to the document's
most common (body text) font size: larger text becomes a heading,
with bigger jumps producing higher-level headings (H1/H2/H3).
"""

from collections import Counter

from pipeline.extract import Line

MAX_HEADING_LEVEL = 3
SECTION_HEADING_PATTERN_CHARS = 0.6  # fraction of line that is uppercase to treat as a heading
MAX_HEADING_WORDS = 6  # headings are short; longer lines are body/table text even if large or all-caps


def _body_font_size(lines: list[Line]) -> float:
    if not lines:
        return 0.0
    sizes = Counter(line.font_size for line in lines)
    return sizes.most_common(1)[0][0]


def _is_all_caps_heading(text: str) -> bool:
    letters = [c for c in text if c.isalpha()]
    if len(letters) < 3:
        return False
    upper_ratio = sum(1 for c in letters if c.isupper()) / len(letters)
    return upper_ratio >= SECTION_HEADING_PATTERN_CHARS


def _heading_level(font_size: float, body_size: float) -> int:
    if body_size <= 0:
        return 0
    ratio = font_size / body_size
    if ratio >= 1.6:
        return 1
    if ratio >= 1.3:
        return 2
    if ratio >= 1.1:
        return 3
    return 0


def lines_to_markdown(lines: list[Line]) -> str:
    if not lines:
        return ""

    body_size = _body_font_size(lines)
    out: list[str] = []
    last_page = None

    for line in lines:
        if line.page_number != last_page:
            last_page = line.page_number

        is_short = len(line.text.split()) <= MAX_HEADING_WORDS

        level = _heading_level(line.font_size, body_size) if is_short else 0
        if level == 0 and is_short and _is_all_caps_heading(line.text):
            level = 2
        if level == 0 and is_short and line.is_bold:
            level = 2

        if level:
            out.append(f"{'#' * level} {line.text.strip()}")
        else:
            out.append(line.text.strip())

    # Collapse the line list into paragraphs: consecutive non-heading
    # lines are joined with a single space, headings stay on their own line.
    markdown_parts: list[str] = []
    buffer: list[str] = []

    def flush_buffer():
        if buffer:
            markdown_parts.append(" ".join(buffer))
            buffer.clear()

    for entry in out:
        if entry.startswith("#"):
            flush_buffer()
            markdown_parts.append(entry)
        else:
            buffer.append(entry)
    flush_buffer()

    return "\n\n".join(markdown_parts) + "\n"
