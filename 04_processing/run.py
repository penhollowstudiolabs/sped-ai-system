"""CLI entry point: PDF -> extract -> clean -> de-identify -> Markdown.

Usage:
    python run.py <input_pdf> <case_terms_yaml> <output_markdown>

All processing happens locally. The input PDF and any extracted PII
are never printed to stdout; only the final de-identified Markdown is
written to disk at the given output path.
"""

import argparse
import sys
from pathlib import Path

from pipeline.clean import remove_repeated_and_boilerplate
from pipeline.deidentify import deidentify_text, load_case_terms, load_generic_rules
from pipeline.extract import extract_pdf
from pipeline.markdown_writer import lines_to_markdown
from pipeline.validate import scan_for_remaining_aliases, scan_for_remaining_patterns

GENERIC_RULES_PATH = Path(__file__).resolve().parent.parent / "02_assets" / "deidentification_rules.yaml"


def run(input_pdf: str, case_terms_path: str, output_markdown: str) -> None:
    extracted = extract_pdf(input_pdf)
    cleaned_lines = remove_repeated_and_boilerplate(extracted)

    generic_rules = load_generic_rules(str(GENERIC_RULES_PATH))
    case_terms = load_case_terms(case_terms_path)

    for line in cleaned_lines:
        line.text = deidentify_text(line.text, generic_rules, case_terms)

    markdown = lines_to_markdown(cleaned_lines)

    output_path = Path(output_markdown)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(markdown, encoding="utf-8")

    print(f"Done. Pages processed: {extracted.page_count}. Output written to: {output_path}")

    alias_warnings = scan_for_remaining_aliases(markdown, case_terms)
    pattern_warnings = scan_for_remaining_patterns(markdown)

    if alias_warnings:
        print(f"\nWARNING: {len(alias_warnings)} possible un-redacted student/parent alias(es) found:")
        for w in alias_warnings:
            print(f"  line {w.line_number}: '{w.term}'")
    else:
        print("Validation scan: no remaining student/parent aliases found.")

    if pattern_warnings:
        print(f"\nWARNING: {len(pattern_warnings)} possible un-redacted identifier(s) found:")
        for w in pattern_warnings:
            print(f"  line {w.line_number} ({w.category}): '{w.matched_text}'")
    else:
        print("Validation scan: no remaining phone/email/address/DOB/ID-like patterns found.")


def main() -> None:
    parser = argparse.ArgumentParser(description="De-identify a special education PDF into clean Markdown.")
    parser.add_argument("input_pdf", help="Path to the source PDF (e.g. in 03_intake/)")
    parser.add_argument("case_terms", help="Path to the case-specific terms YAML file")
    parser.add_argument("output_markdown", help="Path to write the cleaned Markdown (e.g. in 05_safe_output/)")
    args = parser.parse_args()

    try:
        run(args.input_pdf, args.case_terms, args.output_markdown)
    except FileNotFoundError as e:
        print(f"Error: file not found - {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
