"""PDF text extraction with per-line font-size metadata.

Uses pdfplumber to pull text per page while preserving enough layout
information (line text + dominant font size) to later infer headings.

Image-only / scanned PDFs contain no embedded text. When extracted
character count is below _OCR_MIN_CHARS_PER_PAGE, the document is
automatically routed through full-page OCR (Tesseract via pytesseract,
with pages rendered by pypdfium2). OCR output uses font_size=0.0 and
is_bold=False; heading detection falls back to the all-caps signal only.
"""

import shutil
import sys
from dataclasses import dataclass

import pdfplumber

# Average embedded characters per page below this → treat as image-only
# and trigger OCR. Real text documents have hundreds of chars per page;
# this threshold is intentionally conservative.
_OCR_MIN_CHARS_PER_PAGE = 20
_OCR_DPI = 300
# Tesseract default install location on Windows (UB-Mannheim installer).
_TESSERACT_DEFAULT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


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


def _find_tesseract() -> str | None:
    path = shutil.which("tesseract")
    if path:
        return path
    import os
    if os.path.exists(_TESSERACT_DEFAULT_PATH):
        return _TESSERACT_DEFAULT_PATH
    return None


def _ocr_pdf(pdf_path: str, page_count: int) -> list[Line]:
    """Render each page to an image and run Tesseract OCR on it.

    Called only when embedded text extraction yields near-empty output.
    Font size and bold metadata are unavailable from OCR; both default to
    0.0 / False so heading detection falls back to the all-caps signal only.
    """
    try:
        import pytesseract
        import pypdfium2 as pdfium
    except ImportError as exc:
        print(
            f"OCR dependencies not available ({exc}). "
            "Run: pip install pytesseract pypdfium2",
            file=sys.stderr,
        )
        return []

    tesseract_cmd = _find_tesseract()
    if not tesseract_cmd:
        print(
            "Tesseract binary not found. Install from "
            "https://github.com/UB-Mannheim/tesseract/wiki "
            "then re-run the pipeline.",
            file=sys.stderr,
        )
        return []

    pytesseract.pytesseract.tesseract_cmd = tesseract_cmd

    lines: list[Line] = []
    pdf_doc = pdfium.PdfDocument(pdf_path)

    for page_index in range(page_count):
        print(f"  OCR: page {page_index + 1}/{page_count}...", end="\r", flush=True)
        page = pdf_doc[page_index]
        bitmap = page.render(scale=_OCR_DPI / 72, rotation=0)
        pil_image = bitmap.to_pil()
        page.close()

        ocr_text = pytesseract.image_to_string(pil_image, lang="eng")
        for raw_line in ocr_text.splitlines():
            text = raw_line.strip()
            if text:
                lines.append(
                    Line(
                        page_number=page_index + 1,
                        text=text,
                        font_size=0.0,
                        is_bold=False,
                    )
                )

    pdf_doc.close()
    print()  # clear progress line
    return lines


def extract_pdf(pdf_path: str) -> ExtractedDocument:
    lines: list[Line] = []

    with pdfplumber.open(pdf_path) as pdf:
        page_count = len(pdf.pages)

        # Detect image-only PDFs: count embedded characters before extracting.
        total_chars = sum(len(p.chars) for p in pdf.pages)
        if total_chars < page_count * _OCR_MIN_CHARS_PER_PAGE:
            print(
                f"No embedded text detected "
                f"({total_chars} chars across {page_count} page(s)). "
                "Running full-page OCR..."
            )
            ocr_lines = _ocr_pdf(pdf_path, page_count)
            print(
                f"OCR complete. "
                f"Extracted {len(ocr_lines)} line(s) across {page_count} page(s)."
            )
            return ExtractedDocument(lines=ocr_lines, page_count=page_count)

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
