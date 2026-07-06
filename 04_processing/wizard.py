"""Interactive, plain-language wrapper around the de-identification pipeline.

Run this instead of calling run.py directly. It asks plain questions
(which student, which PDF, what kind of document) and handles all the
file moving, registry updates, and case-terms setup for you.

Nothing typed here is sent anywhere - it all stays on this computer.
"""

import re
import shutil
from datetime import datetime
from pathlib import Path

import yaml

from pipeline.clean import remove_repeated_and_boilerplate
from pipeline.deidentify import deidentify_text, load_case_terms, load_generic_rules
from pipeline.extract import extract_pdf
from pipeline.markdown_writer import lines_to_markdown
from pipeline.validate import scan_for_remaining_aliases, scan_for_remaining_patterns

ROOT = Path(__file__).resolve().parent.parent
INTAKE_DIR = ROOT / "03_intake"
CASES_DIR = ROOT / "06_cases"
OUTPUT_DIR = ROOT / "05_safe_output"
ASSETS_DIR = ROOT / "02_assets"
REGISTRY_PATH = CASES_DIR / "case_registry.yaml"
GENERIC_RULES_PATH = ASSETS_DIR / "deidentification_rules.yaml"
CASE_TERMS_TEMPLATE = ASSETS_DIR / "case_terms.example.yaml"

DOC_TYPES = ["MDA", "IEP", "progress_report", "other"]

# Student first names at or above this length get a no_boundary alias so that
# OCR-compressed forms like "CristianSomething" are caught even without a
# surrounding word boundary. Names shorter than this threshold are too likely
# to appear as substrings of unrelated words to safely use no_boundary.
# Parent first-name aliases are not affected by this constant — see Issue 011.
_STUDENT_FIRST_NAME_NO_BOUNDARY_MIN_LEN = 5

DOC_TYPE_FILENAME_TAGS = {
    "MDA": "MDA",
    "IEP": "IEP",
    "progress_report": "PROGRESS",
}


def load_registry() -> dict:
    if not REGISTRY_PATH.exists():
        return {"students": {}}
    with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {"students": {}}
    data.setdefault("students", {})
    return data


def save_registry(data: dict) -> None:
    with open(REGISTRY_PATH, "w", encoding="utf-8") as f:
        yaml.dump(data, f, sort_keys=False)


def next_key(registry: dict) -> str:
    existing_numbers = []
    for key in registry["students"]:
        try:
            existing_numbers.append(int(key.split("_")[1]))
        except (IndexError, ValueError):
            continue
    next_number = max(existing_numbers, default=0) + 1
    return f"STUDENT_{next_number:04d}"


def prompt(label: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    value = input(f"{label}{suffix}: ").strip()
    return value or default


def choose_student(registry: dict) -> str:
    students = registry["students"]
    if students:
        print("\nExisting students on file:")
        for key, info in students.items():
            print(f"  {key} - {info.get('student_name', '(no name on file)')}")
        print("  NEW - add a new student")
        choice = prompt("\nEnter a key from the list above, or type NEW")
    else:
        print("\nNo students on file yet.")
        choice = "NEW"

    if choice.upper() == "NEW":
        return add_new_student(registry)

    if choice not in students:
        print(f"'{choice}' not found. Let's add it as a new student.")
        return add_new_student(registry)

    return choice


def generate_student_aliases(student_name: str, key: str) -> list[dict]:
    if not student_name:
        return []

    name_parts = student_name.split()
    first_name = name_parts[0]
    last_name = name_parts[-1] if len(name_parts) > 1 else ""

    terms = [{"match": student_name, "replacement": f"[{key}]"}]
    if first_name != student_name:
        first_name_term: dict = {"match": first_name, "replacement": f"[{key}]"}
        if len(first_name) >= _STUDENT_FIRST_NAME_NO_BOUNDARY_MIN_LEN:
            first_name_term["no_boundary"] = True
        terms.append(first_name_term)
    if last_name and last_name != first_name:
        terms.append({"match": last_name, "replacement": f"[{key}]"})
        terms.append({"match": f"{last_name}, {first_name}", "replacement": f"[{key}]"})

    return terms


def generate_parent_aliases(parent_name: str) -> list[dict]:
    if not parent_name:
        return []

    parent_parts = parent_name.split()
    parent_first = parent_parts[0]
    parent_last = parent_parts[-1] if len(parent_parts) > 1 else ""

    terms = [{"match": parent_name, "replacement": "[PARENT_NAME]"}]
    if parent_last:
        if parent_first != parent_last:
            terms.append({"match": parent_first, "replacement": "[PARENT_NAME]"})
        terms.append({"match": parent_last, "replacement": "[PARENT_NAME]"})
        terms.append({"match": f"{parent_last}, {parent_first}", "replacement": "[PARENT_NAME]"})
        for title in ("Ms.", "Mrs.", "Mr."):
            terms.append({"match": f"{title} {parent_last}", "replacement": "[PARENT_NAME]"})

    return terms


def add_ocr_concatenated_variants(terms: list[dict]) -> list[dict]:
    """For every multi-word alias, also add a no-space variant.

    OCR text extraction sometimes drops the space between words (e.g.
    "Lorigene Salgado" -> "LorigeneSalgado"). Generating this variant
    automatically means it doesn't have to be added by hand for every
    new student.
    """
    seen = {(t["match"].casefold(), t["replacement"]) for t in terms}
    expanded = list(terms)

    for term in terms:
        if " " not in term["match"]:
            continue
        concatenated = term["match"].replace(" ", "")
        key = (concatenated.casefold(), term["replacement"])
        if key not in seen:
            expanded.append({"match": concatenated, "replacement": term["replacement"], "no_boundary": True})
            seen.add(key)

    return expanded


def collect_parents() -> list[str]:
    parents: list[str] = []
    count = 1
    while True:
        label = f"Parent/Guardian #{count} full name"
        if count == 1:
            label += " (leave blank if none)"
        name = prompt(label)
        if not name:
            break

        parents.append(name)
        count += 1

        again = prompt("Add another parent/guardian? (Y/N)", "N")
        if again.strip().upper() != "Y":
            break

    return parents


def add_new_student(registry: dict) -> str:
    key = next_key(registry)
    print(f"\nNew student will be assigned key: {key}")
    print("Enter the student's real information (stays only on this computer, in 06_cases/case_registry.yaml):")

    student_name = prompt("Student full name")
    dob = prompt("Date of birth (e.g. 01/20/2009)")
    school = prompt("School name")
    district = prompt("District name")
    parents = collect_parents()
    evaluator = prompt("Evaluator/case manager name on the document (leave blank if none yet)")

    registry["students"][key] = {
        "student_name": student_name,
        "date_of_birth": dob,
        "school": school,
        "district": district,
        "parent_guardian": parents,
        "evaluator": evaluator,
        "notes": "",
    }
    save_registry(registry)

    case_dir = CASES_DIR / key
    case_dir.mkdir(parents=True, exist_ok=True)
    case_terms_path = case_dir / "case_terms.yaml"

    terms = generate_student_aliases(student_name, key)
    for parent_name in parents:
        terms.extend(generate_parent_aliases(parent_name))
    terms = add_ocr_concatenated_variants(terms)

    # School staff/professional names (e.g. evaluator) are kept visible by
    # default - they are not added to the redaction list here. They are
    # still recorded in the registry for reference. If a staff member is
    # also this student's parent/guardian, add them manually as a parent
    # alias instead.

    with open(case_terms_path, "w", encoding="utf-8") as f:
        yaml.dump({"terms": terms}, f, sort_keys=False)

    print(f"\nCreated {case_terms_path}")
    print(f"Generated {len(terms)} alias(es) covering the student and all parent/guardian(s) listed above")
    print("(full name, first name, last name, \"Last, First\", and Ms./Mrs./Mr. + surname for parents).")
    print("This should handle most cases automatically - school staff names (like the")
    print("evaluator) are left visible by default.")
    print(f"\nManual edits to {case_terms_path} are only needed for uncommon variants,")
    print("such as nicknames, alternate surnames, or OCR header formats. You can edit")
    print("it now, or skip and come back to it later if you notice something missed.")
    input("\nPress Enter to continue...")

    return key


def choose_pdf() -> Path:
    while True:
        raw_path = prompt("\nFull path to the PDF (you can paste it, including quotes)")
        cleaned = raw_path.strip('"')
        pdf_path = Path(cleaned)
        if pdf_path.exists() and pdf_path.suffix.lower() == ".pdf":
            return pdf_path
        print(f"Could not find a PDF at: {cleaned}\nTry again.")


def choose_doc_type() -> str:
    print("\nWhat type of document is this?")
    for i, doc_type in enumerate(DOC_TYPES, start=1):
        print(f"  {i}. {doc_type}")
    while True:
        choice = prompt("Enter a number")
        if choice.isdigit() and 1 <= int(choice) <= len(DOC_TYPES):
            doc_type = DOC_TYPES[int(choice) - 1]
            if doc_type == "other":
                doc_type = prompt("Enter a short name for this document type (e.g. assessment_plan)")
            return doc_type
        print("Please enter a valid number.")


DATE_FORMATS = [
    (re.compile(r"^\d{4}-\d{1,2}-\d{1,2}$"), "%Y-%m-%d"),
    (re.compile(r"^\d{1,2}-\d{1,2}-\d{4}$"), "%m-%d-%Y"),
    (re.compile(r"^\d{1,2}/\d{1,2}/\d{4}$"), "%m/%d/%Y"),
]


def normalize_date(date_str: str) -> str | None:
    """Accept MM-DD-YYYY, MM/DD/YYYY, or YYYY-MM-DD and normalize to
    YYYY-MM-DD. Returns None if the string doesn't match a known
    format or isn't a valid calendar date."""
    for pattern, fmt in DATE_FORMATS:
        if pattern.match(date_str):
            try:
                return datetime.strptime(date_str, fmt).strftime("%Y-%m-%d")
            except ValueError:
                return None
    return None


def choose_date() -> str:
    while True:
        date_str = prompt("Date on this document (YYYY-MM-DD, MM-DD-YYYY, or MM/DD/YYYY)")
        normalized = normalize_date(date_str)
        if normalized:
            return normalized
        print("Please enter the date as YYYY-MM-DD, MM-DD-YYYY, or MM/DD/YYYY, e.g. 2026-04-21.")


def run_pipeline(pdf_path: Path, case_terms_path: Path, output_path: Path) -> tuple[int, list, list]:
    extracted = extract_pdf(str(pdf_path))
    cleaned_lines = remove_repeated_and_boilerplate(extracted)

    generic_rules = load_generic_rules(str(GENERIC_RULES_PATH))
    case_terms = load_case_terms(str(case_terms_path))

    for line in cleaned_lines:
        line.text = deidentify_text(line.text, generic_rules, case_terms)

    markdown = lines_to_markdown(cleaned_lines)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(markdown, encoding="utf-8")

    alias_warnings = scan_for_remaining_aliases(markdown, case_terms)
    pattern_warnings = scan_for_remaining_patterns(markdown)

    return extracted.page_count, alias_warnings, pattern_warnings


def main() -> None:
    print("=" * 60)
    print("SPED Document De-identification Wizard")
    print("=" * 60)

    registry = load_registry()
    key = choose_student(registry)

    pdf_path = choose_pdf()
    doc_type = choose_doc_type()
    date_str = choose_date()

    intake_target_dir = INTAKE_DIR / key
    intake_target_dir.mkdir(parents=True, exist_ok=True)
    intake_target_path = intake_target_dir / pdf_path.name
    if pdf_path.resolve() != intake_target_path.resolve():
        shutil.move(str(pdf_path), str(intake_target_path))
        print(f"\nMoved PDF to: {intake_target_path}")

    case_terms_path = CASES_DIR / key / "case_terms.yaml"
    if not case_terms_path.exists():
        print(f"\nNo case_terms.yaml found for {key}. Copying the blank template to:")
        print(f"  {case_terms_path}")
        print("This template has no names filled in yet (this student wasn't created")
        print("through the NEW student flow, which normally generates aliases")
        print("automatically). Fill in the student/parent names before continuing,")
        print("or this document won't be de-identified.")
        case_terms_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(CASE_TERMS_TEMPLATE, case_terms_path)
        input(f"Edit {case_terms_path}, then press Enter to continue...")

    student_number = key.split("_")[1]
    filename_tag = DOC_TYPE_FILENAME_TAGS.get(doc_type, doc_type.upper())
    output_path = OUTPUT_DIR / key / f"{student_number}_{date_str}_{filename_tag}.md"

    print("\nProcessing...")
    page_count, alias_warnings, pattern_warnings = run_pipeline(intake_target_path, case_terms_path, output_path)

    print(f"\nDone. Pages processed: {page_count}")
    print(f"Output written to: {output_path}")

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

    print("\nIMPORTANT: open that file yourself and skim it before uploading it")
    print("anywhere. The redaction list only catches what you've told it about.")


if __name__ == "__main__":
    main()
