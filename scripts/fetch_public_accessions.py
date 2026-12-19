#!/usr/bin/env python3
"""Resolve and list pinned public archive accessions for independent replay.

This utility reads tables/public_accessions.tsv and prints deterministic archive
queries (ENA Portal API, PRIDE API, NCBI Datasets CLI, or UCSC URLs) for a
selected case or for all twelve cases. No raw instrument files are downloaded;
--fetch-metadata queries lightweight JSON metadata only.
"""

from __future__ import annotations

import argparse
import csv
import json
import pathlib
import re
import sys
import urllib.request


ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "tables" / "public_accessions.tsv"


def load_manifest() -> list[dict[str, str]]:
    with MANIFEST.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def suggested_command(row: dict[str, str]) -> str:
    archive = row["archive"].upper()
    acc = row["accession"].strip()
    if acc.startswith("tables/") and acc.endswith(".tsv"):
        if acc.endswith("c007_panel_397_accessions.tsv"):
            return (
                f"cut -f2 {acc} | tail -n +2 > c007_accs.txt && "
                "datasets download genome accession --inputfile c007_accs.txt --include genome,gff3"
            )
        return f"# Companion accession manifest: inspect {acc} directly (column run_accession / assembly)"
    if archive == "PRIDE":
        return f"curl -sS 'https://www.ebi.ac.uk/pride/ws/archive/v2/projects/{acc}/files?pageSize=200'"
    if archive in {"ENA", "SRA", "BIOPROJECT"} and acc.startswith(("ERR", "SRR", "DRR", "ERP", "SRP", "PRJ")):
        return (
            "curl -sS 'https://www.ebi.ac.uk/ena/portal/api/filereport"
            f"?accession={acc}&result=read_run&fields=run_accession,fastq_ftp,fastq_md5,read_count,base_count'"
        )
    if acc.startswith(("GCF_", "GCA_")):
        return f"datasets download genome accession {acc} --include genome,gff3,protein"
    return f"# See primary public URL: {row['url']}"


def fetch_json_metadata(row: dict[str, str], timeout: int = 20) -> dict[str, object]:
    archive = row["archive"].upper()
    acc = row["accession"].strip()
    if acc.startswith("tables/") and acc.endswith(".tsv"):
        comp_path = ROOT / acc
        n_rows = 0
        if comp_path.is_file():
            with comp_path.open("r", encoding="utf-8", newline="") as fh:
                n_rows = max(0, sum(1 for _ in fh) - 1)
        return {"accession": acc, "status": "companion_manifest", "path": acc, "rows": n_rows}
    if archive == "PRIDE":
        url = f"https://www.ebi.ac.uk/pride/ws/archive/v2/projects/{acc}"
    elif archive in {"ENA", "SRA", "BIOPROJECT"} and acc.startswith(("ERR", "SRR", "DRR", "ERP", "SRP")):
        url = (
            "https://www.ebi.ac.uk/ena/portal/api/filereport"
            f"?accession={acc}&result=read_run&format=json&fields=run_accession,fastq_md5,read_count,base_count"
        )
    else:
        return {"accession": acc, "status": "manual_url", "url": row["url"]}

    req = urllib.request.Request(url, headers={"User-Agent": "conjectures-raw-verification/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        payload = resp.read().decode("utf-8", errors="replace")
    return {"accession": acc, "http_status": resp.status, "bytes": len(payload), "preview": payload[:240]}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect pinned public accessions for raw-data replay.")
    parser.add_argument("--case", help="Filter to a single case ID, e.g. c/35 or c035.")
    parser.add_argument("--commands", action="store_true", help="Print shell commands for archive queries.")
    parser.add_argument(
        "--fetch-metadata",
        action="store_true",
        help="Query lightweight PRIDE/ENA JSON metadata for selected entries.",
    )
    args = parser.parse_args(argv)

    rows = load_manifest()
    if args.case:
        norm = args.case.strip().lower()
        m = re.fullmatch(r"c/?0*(\d+)", norm)
        if not m:
            print(f"Invalid case format '{args.case}'. Expected e.g. c/35 or c035.", file=sys.stderr)
            return 2
        norm = f"c/{int(m.group(1))}"
        rows = [r for r in rows if r["case_id"].lower() == norm]
        if not rows:
            print(f"No manifest rows found for case '{args.case}'.", file=sys.stderr)
            return 2

    if args.fetch_metadata:
        out = [fetch_json_metadata(r) for r in rows]
        print(json.dumps(out, indent=2))
        return 0

    for r in rows:
        print(f"{r['case_id']}\t{r['archive']}\t{r['accession']}\t{r['resource_type']}\t{r['url']}")
        if args.commands:
            print(f"  {suggested_command(r)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
