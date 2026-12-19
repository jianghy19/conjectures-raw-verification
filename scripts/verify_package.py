#!/usr/bin/env python3
"""Offline structural, link, manifest-coverage, and SHA-256 integrity verifier.

This script checks repository completeness, TSV rectangularity, relative links,
absence of local filesystem paths or CJK characters, and SHA-256 checksums. It
does not download raw instrument files or re-execute upstream bioinformatics
pipelines. All checks use explicit error accumulation rather than removable
Python assert statements, so validation behaves identically under `python3` and
`python3 -O`.
"""

from __future__ import annotations

import csv
import hashlib
import pathlib
import re
import sys


ROOT = pathlib.Path(__file__).resolve().parent.parent

EXPECTED_CASES = [
    "c004.md",
    "c007.md",
    "c020.md",
    "c026.md",
    "c035.md",
    "c040.md",
    "c043.md",
    "c094.md",
    "c127.md",
    "c136.md",
    "c180.md",
    "c220.md",
]

EXPECTED_TABLES = [
    "master_case_summary.tsv",
    "public_accessions.tsv",
    "c004_synthetic_targets.tsv",
    "c004_physics_summary.tsv",
    "c007_polarity_and_synteny.tsv",
    "c007_panel_397_accessions.tsv",
    "c020_raw_and_panel_summary.tsv",
    "c026_rnase_and_riboseq.tsv",
    "c035_alg_and_microsynteny.tsv",
    "c040_3sites_summary.tsv",
    "c043_sra_pileup_summary.tsv",
    "c043_40runs_accessions.tsv",
    "c094_splice_and_rna_forensics.tsv",
    "c127_cleavage_and_k30.tsv",
    "c136_susd_iodination.tsv",
    "c180_raw_losses_and_comp.tsv",
    "c220_primates_gnomad_dnds.tsv",
]

DISALLOWED_PATTERNS = [
    (re.compile(r"/Users/|/home/|C:\\\\Users\\\\"), "absolute local filesystem path"),
    (re.compile(r"[\u4e00-\u9fff]"), "non-English CJK character in English release package"),
]

MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_tsvs(errors: list[str]) -> tuple[int, int]:
    table_count = 0
    total_rows = 0
    for name in EXPECTED_TABLES:
        path = ROOT / "tables" / name
        if not path.is_file():
            errors.append(f"Missing expected table: tables/{name}")
            continue
        with path.open("r", encoding="utf-8", newline="") as fh:
            reader = csv.reader(fh, delimiter="\t")
            rows = list(reader)
        if len(rows) < 2:
            errors.append(f"Table has fewer than 2 rows (header + data): tables/{name}")
            continue
        ncol = len(rows[0])
        if ncol < 2:
            errors.append(f"Table has fewer than 2 columns: tables/{name}")
        for idx, row in enumerate(rows[1:], start=2):
            if len(row) != ncol:
                errors.append(f"Column count mismatch in tables/{name}:{idx} ({len(row)} vs {ncol})")
        table_count += 1
        total_rows += len(rows) - 1
    return table_count, total_rows


def verify_master_links(errors: list[str]) -> None:
    master_path = ROOT / "tables" / "master_case_summary.tsv"
    if not master_path.is_file():
        return
    with master_path.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    if len(rows) != 12:
        errors.append(f"master_case_summary.tsv expected 12 cases, found {len(rows)}")
    case_ids = set()
    for row in rows:
        case_ids.add(row["case_id"])
        for col in ("case_file", "summary_table"):
            target = ROOT / row[col]
            if not target.is_file():
                errors.append(f"Master table references missing path: {row[col]}")
    acc_path = ROOT / "tables" / "public_accessions.tsv"
    if acc_path.is_file():
        with acc_path.open("r", encoding="utf-8", newline="") as fh:
            acc_cases = {r["case_id"] for r in csv.DictReader(fh, delimiter="\t")}
        missing = sorted(case_ids - acc_cases)
        if missing:
            errors.append(f"Cases missing from public_accessions.tsv: {missing}")


def verify_markdown_and_cleanliness(errors: list[str]) -> int:
    checked = 0
    for name in EXPECTED_CASES:
        path = ROOT / "cases" / name
        if not path.is_file():
            errors.append(f"Missing expected case card: cases/{name}")
    scan_paths = [
        ROOT / "README.md",
        ROOT / "LICENSE",
        ROOT / "CITATION.cff",
        *(ROOT / "cases" / n for n in EXPECTED_CASES if (ROOT / "cases" / n).is_file()),
        *(ROOT / "tables" / n for n in EXPECTED_TABLES if (ROOT / "tables" / n).is_file()),
        ROOT / "scripts" / "fetch_public_accessions.py",
        ROOT / "scripts" / "verify_package.py",
    ]
    for path in scan_paths:
        text = path.read_text(encoding="utf-8")
        checked += 1
        if not text.strip():
            errors.append(f"Empty file: {path.relative_to(ROOT)}")
        for pattern, label in DISALLOWED_PATTERNS:
            if path.name == "verify_package.py" and "filesystem path" in label:
                continue
            m = pattern.search(text)
            if m:
                errors.append(f"Disallowed {label} ({m.group(0)!r}) in {path.relative_to(ROOT)}")
        if path.suffix == ".md":
            for m in MD_LINK_RE.finditer(text):
                href = m.group(1).strip()
                if href.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target = (path.parent / href.split("#", 1)[0]).resolve()
                if not target.exists():
                    errors.append(f"Broken relative link {href!r} in {path.relative_to(ROOT)}")
    return checked


def verify_checksums(errors: list[str]) -> int:
    sums_path = ROOT / "SHA256SUMS"
    if not sums_path.is_file():
        errors.append("Missing SHA256SUMS manifest")
        return 0
    verified = 0
    listed: set[str] = set()
    for line_no, raw in enumerate(sums_path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) < 2:
            errors.append(f"Malformed SHA256SUMS line {line_no}")
            continue
        expected_hash = parts[0].lower()
        rel = parts[1].lstrip("*")
        listed.add(rel)
        target = ROOT / rel
        if not target.is_file():
            errors.append(f"SHA256SUMS target missing: {rel}")
            continue
        actual = sha256_file(target)
        if actual != expected_hash:
            errors.append(f"SHA-256 mismatch for {rel}: expected {expected_hash}, got {actual}")
        else:
            verified += 1
    for p in sorted(ROOT.rglob("*")):
        if p.is_file() and p.name != "SHA256SUMS" and ".DS_Store" not in p.name and "__pycache__" not in p.parts:
            rel = p.relative_to(ROOT).as_posix()
            if rel not in listed:
                errors.append(f"File not covered by SHA256SUMS: {rel}")
    return verified


def main() -> int:
    errors: list[str] = []
    n_tables, n_rows = verify_tsvs(errors)
    verify_master_links(errors)
    n_checked = verify_markdown_and_cleanliness(errors)
    n_hashes = verify_checksums(errors)
    if errors:
        print(f"FAIL ({len(errors)} error(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print(
        f"PASS: 12 case cards, {n_tables} TSV tables ({n_rows} data rows), "
        f"{n_checked} files cleanliness-checked, {n_hashes} SHA-256 checksums verified."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
