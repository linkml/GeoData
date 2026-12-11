"""Validation tests for SSSOM cross-schema mapping files.

Checks every *.sssom.tsv file in mappings/ for:
  1. Required columns are present.
  2. All mapping predicate_ids are valid SKOS mapping predicates.
  3. Every gd: subject_id references a known class, slot, or enum value
     in src/geodata/schema/geodata.yaml.
  4. No subject_id or object_id cell is empty.
"""

import csv
import pytest
import yaml
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent
MAPPINGS_DIR = REPO_ROOT / "mappings"
SCHEMA_FILE = REPO_ROOT / "src" / "geodata" / "schema" / "geodata.yaml"

REQUIRED_COLUMNS = {"subject_id", "predicate_id", "object_id", "mapping_justification"}

VALID_PREDICATES = {
    "skos:exactMatch",
    "skos:closeMatch",
    "skos:broadMatch",
    "skos:narrowMatch",
    "skos:relatedMatch",
}


def load_schema_terms() -> set[str]:
    """Return the set of all gd: CURIEs defined in geodata.yaml."""
    with open(SCHEMA_FILE) as fh:
        schema = yaml.safe_load(fh)

    terms: set[str] = set()

    for class_name in (schema.get("classes") or {}):
        terms.add(f"gd:{class_name}")

    for slot_name in (schema.get("slots") or {}):
        terms.add(f"gd:{slot_name}")

    for enum_name, enum_def in (schema.get("enums") or {}).items():
        terms.add(f"gd:{enum_name}")
        for pv_name in ((enum_def or {}).get("permissible_values") or {}):
            terms.add(f"gd:{enum_name}#{pv_name}")

    return terms


def parse_sssom(filepath: Path) -> list[dict]:
    """Parse an SSSOM TSV, skipping # comment lines."""
    with open(filepath) as fh:
        data_lines = [ln for ln in fh if not ln.startswith("#")]
    rows = []
    for row in csv.DictReader(data_lines, delimiter="\t"):
        # Skip in-body section-header comment rows
        if row.get("subject_id", "").startswith("#"):
            continue
        rows.append(row)
    return rows


SSSOM_FILES = sorted(MAPPINGS_DIR.glob("*.sssom.tsv"))


@pytest.mark.parametrize("filepath", SSSOM_FILES, ids=lambda p: p.name)
def test_required_columns(filepath):
    """Every SSSOM file must contain the four required SSSOM columns."""
    rows = parse_sssom(filepath)
    assert rows, f"{filepath.name} contains no data rows"
    missing = REQUIRED_COLUMNS - rows[0].keys()
    assert not missing, f"Missing columns in {filepath.name}: {missing}"


@pytest.mark.parametrize("filepath", SSSOM_FILES, ids=lambda p: p.name)
def test_valid_predicates(filepath):
    """All predicate_ids must be valid SKOS mapping predicates."""
    rows = parse_sssom(filepath)
    bad = [
        (i + 1, row["predicate_id"])
        for i, row in enumerate(rows)
        if row.get("predicate_id", "").strip() not in VALID_PREDICATES
    ]
    assert not bad, (
        f"Invalid predicate(s) in {filepath.name}:\n"
        + "\n".join(f"  row {r}: '{p}'" for r, p in bad)
    )


@pytest.mark.parametrize("filepath", SSSOM_FILES, ids=lambda p: p.name)
def test_no_empty_ids(filepath):
    """subject_id and object_id must not be blank."""
    rows = parse_sssom(filepath)
    bad = [
        i + 1
        for i, row in enumerate(rows)
        if not row.get("subject_id", "").strip()
        or not row.get("object_id", "").strip()
    ]
    assert not bad, f"Empty subject_id or object_id on rows {bad} of {filepath.name}"


@pytest.mark.parametrize("filepath", SSSOM_FILES, ids=lambda p: p.name)
def test_gd_subjects_exist_in_schema(filepath):
    """Every gd: subject_id must correspond to a term in geodata.yaml."""
    schema_terms = load_schema_terms()
    rows = parse_sssom(filepath)
    unknown = [
        row["subject_id"]
        for row in rows
        if row.get("subject_id", "").startswith("gd:")
        and row["subject_id"].strip() not in schema_terms
    ]
    assert not unknown, (
        f"Unknown gd: subject(s) in {filepath.name} "
        f"(not found in geodata.yaml):\n  " + "\n  ".join(unknown)
    )
