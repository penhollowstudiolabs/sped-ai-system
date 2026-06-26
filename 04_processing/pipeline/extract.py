"""PDF text extraction with per-line font-size metadata.

Uses pdfplumber to pull text per page while preserving enough layout
information (line text + dominant font size) to later infer headings.
"""

from dataclasses import dataclass

import pdfplumber


@dataclass
class Line:
    page_number: int
    text: str
    font_size: float
    is_bold: bool


@dataclass
class ExtractedDocument:
    lines: list[Line]
    page_count: int


def _line_font_size(chars: list[dict]) -> float:
    if not chars:
        return 0.0
    sizes = [c.get("size", 0.0) for c in chars]
    return round(sum(sizes) / len(sizes), 1)


def _line_is_bold(chars: list[dict]) -> bool:
    if not chars:
        return False
    bold_count = sum(1 for c in chars if "bold" in c.get("fontname", "").lower())
    return bold_count / len(chars) >= 0.6


def extract_pdf(pdf_path: str) -> ExtractedDocument:
    lines: list[Line] = []

    with pdfplumber.open(pdf_path) as pdf:
        page_count = len(pdf.pages)

        for page_index, page in enumerate(pdf.pages):
            words = page.extract_words(use_text_flow=False)
            if not words:
                continue

            # Group words into lines by their vertical position (top).
            rows: dict[float, list[dict]] = {}
            for word in words:
                key = round(word["top"], 1)
                rows.setdefault(key, []).append(word)

            for top in sorted(rows.keys()):
                row_words = sorted(rows[top], key=lambda w: w["x0"])
                text = " ".join(w["text"] for w in row_words).strip()
                if not text:
                    continue

                chars_in_row = [
                    c
                    for c in page.chars
                    if round(c["top"], 1) == top
                ]
                font_size = _line_font_size(chars_in_row)
                is_bold = _line_is_bold(chars_in_row)

                lines.append(
                    Line(page_number=page_index + 1, text=text, font_size=font_size, is_bold=is_bold)
                )

    return ExtractedDocument(lines=lines, page_count=page_count)
