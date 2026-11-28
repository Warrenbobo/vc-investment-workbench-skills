#!/usr/bin/env python3
"""Validate the configured default IC Deck Markdown template and its SHA-256 manifest."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "assets" / "templates" / "default_ic_deck_template.md"
MANIFEST = ROOT / "assets" / "templates" / "template_manifest.json"


def validate_template(path: Path, manifest_path: Path | None = None) -> list[str]:
    errors: list[str] = []
    if not path.is_file():
        return [f"Default template file not found: {path}"]
    try:
        raw = path.read_bytes()
        content = raw.decode("utf-8-sig")
    except (UnicodeError, OSError) as exc:
        return [f"Cannot read UTF-8 Markdown template: {exc}"]
    if len(content.strip()) < 500:
        errors.append("Template is empty or too short for a usable IC Deck specification")
    if not re.search(r"^#\s+\S", content, re.M):
        errors.append("Markdown lacks a first-level title")
    if len(re.findall(r"^##\s+\S", content, re.M)) < 2:
        errors.append("Markdown lacks substantial second-level structure")
    if not any(x in content for x in ("required_content", "所需内容", "required information")):
        errors.append("No actionable content requirements detected")

    # Slide template structural integrity.
    baseline = []
    if "baseline_slide_ids" in content:
        match = re.search(r"^\s*-\s*\*\*baseline_slide_ids\*\*\s*[:：]\s*(.*)$", content, re.M)
        baseline = re.findall(r"\bS\d+\b", match.group(1)) if match else []
        if not baseline:
            errors.append("Slide budget metadata present, but baseline_slide_ids is missing/empty")
        if len(set(baseline)) != len(baseline):
            errors.append("baseline_slide_ids contains duplicates")
        declared = re.search(r"^\s*-\s*\*\*Total baseline\*\*\s*[:：]\s*(\d+)\b", content, re.M)
        if not declared:
            errors.append("Slide-mode baseline is missing Total baseline count")
        elif len(baseline) != int(declared.group(1)):
            errors.append(f"Total baseline {declared.group(1)} differs from {len(baseline)} listed IDs")
        headings = re.findall(r"^###\s+([SBA]\d+)\s*[-—]", content, re.M)
        duplicates = sorted({x for x in headings if headings.count(x) > 1})
        if duplicates:
            errors.append("Duplicate slide specification headings: " + ", ".join(duplicates))
        missing = sorted(set(baseline) - set(headings))
        if missing:
            errors.append("Missing individual specifications for baseline slides: " + ", ".join(missing))
        exhibit_defs = set(re.findall(r"^###\s+(EX-[A-Z0-9-]+)\s*[—-]", content, re.M))
        exhibit_refs = set(re.findall(r"\bEX-[A-Z0-9-]+\b", content)) - {"EX-ID"}
        undefined = sorted(exhibit_refs - exhibit_defs)
        if undefined:
            errors.append("Undefined exhibit references: " + ", ".join(undefined))

    # Mandatory Applicability Envelope.
    for marker, label in (
        ("applicability_envelope:", "Applicability Envelope block"),
        ("decision_type:", "decision_type"),
        ("argument_chain:", "argument_chain"),
        ("stage_profile:", "stage_profile"),
        ("evidence_mechanisms:", "evidence_mechanisms"),
        ("institutional_or_deal_constraints:", "institutional_or_deal_constraints"),
        ("core_fit:", "core_fit classification"),
        ("adapt_fit:", "adapt_fit classification"),
        ("out_of_scope:", "out_of_scope classification"),
    ):
        if marker not in content:
            errors.append(f"Applicability Envelope missing {label}")

    if manifest_path is not None:
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            expected = manifest.get("sha256")
            actual = hashlib.sha256(raw).hexdigest()
            if not expected or actual != expected:
                errors.append(f"Default template SHA-256 mismatch: expected {expected}, actual {actual}")
            if manifest.get("template_file") != path.name:
                errors.append("Template manifest filename does not match the selected default template")
            if manifest.get("template_mode") == "slide" and not baseline:
                errors.append("Manifest declares slide mode but no baseline slide IDs were parsed")
            if manifest.get("applicability_classes") != ["core_fit", "adapt_fit", "out_of_scope"]:
                errors.append("Template manifest applicability_classes must enumerate core_fit, adapt_fit, out_of_scope")
            if manifest.get("baseline_core_slides") and len(baseline) != int(manifest["baseline_core_slides"]):
                errors.append("Manifest baseline_core_slides differs from template baseline_slide_ids")
        except (OSError, UnicodeError, json.JSONDecodeError, TypeError, ValueError) as exc:
            errors.append(f"Cannot validate template manifest: {exc}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--template", type=Path, default=DEFAULT)
    parser.add_argument("--manifest", type=Path, default=MANIFEST)
    args = parser.parse_args()
    errors = validate_template(args.template, args.manifest)
    for error in errors:
        print("FAIL:", error)
    if errors:
        return 1
    print(f"PASS: template structure, Applicability Envelope and SHA-256 manifest ({args.template})")
    print("NOTE: Structural checks do not prove semantic fit; runtime applicability assessment remains mandatory.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
