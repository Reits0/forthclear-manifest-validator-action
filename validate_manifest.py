#!/usr/bin/env python3
"""Validate B2B overstock and liquidation CSV manifests (GTIN-8/12/13/14 check digits, condition grades, quantities, prices)."""
import csv
import os
import re
import sys

VALID_CONDITIONS = {
    "new", "new_overstock", "overstock", "open_box", "refurbished",
    "customer_returns", "shelf_pulls", "salvage", "used_like_new", "used_good",
}


def valid_gtin(code: str) -> tuple[bool, str]:
    c = code.strip()
    if not c:
        return True, ""
    if "e+" in c.lower() or "." in c:
        return False, f"scientific notation or decimal corrupted barcode: {c}"
    if not re.fullmatch(r"\d{8}|\d{12}|\d{13}|\d{14}", c):
        return False, f"invalid GTIN length ({len(c)} digits): {c}"
    digits = [int(d) for d in c]
    check = digits[-1]
    body = digits[:-1][::-1]
    total = sum(d * (3 if i % 2 == 0 else 1) for i, d in enumerate(body))
    expected = (10 - (total % 10)) % 10
    if check != expected:
        return False, f"bad GTIN check digit for {c} (expected {expected}, got {check})"
    return True, ""


def main() -> int:
    path = os.environ.get("INPUT_MANIFEST_PATH", "").strip()
    strict = os.environ.get("INPUT_STRICT", "true").strip().lower() == "true"

    if not path or not os.path.exists(path):
        print(f"::error::Manifest CSV not found: {path}")
        return 2

    valid_rows = 0
    errors = []

    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for idx, row in enumerate(reader, start=2):
            row_errs = []
            title = (row.get("title") or row.get("name") or "").strip()
            if not title:
                row_errs.append("missing title")
            try:
                qty = int(float((row.get("quantity") or row.get("qty") or "0").strip()))
                if qty <= 0:
                    row_errs.append(f"quantity must be > 0 (got {qty})")
            except ValueError:
                row_errs.append("invalid quantity")
            try:
                price = float((row.get("unit_price") or row.get("price") or "0").strip())
                if price <= 0:
                    row_errs.append(f"unit_price must be > 0 (got {price})")
            except ValueError:
                row_errs.append("invalid unit_price")

            cond = (row.get("condition") or "").strip().lower().replace(" ", "_").replace("-", "_")
            if cond and cond not in VALID_CONDITIONS:
                row_errs.append(f"unrecognized condition '{cond}'")

            gtin = (row.get("gtin") or row.get("upc") or row.get("ean") or "").strip()
            ok_g, msg_g = valid_gtin(gtin)
            if not ok_g:
                row_errs.append(msg_g)

            if row_errs:
                errors.append((idx, title or "(blank)", "; ".join(row_errs)))
            else:
                valid_rows += 1

    md = [
        "## Wholesale Manifest Validation Summary",
        "",
        f"- **Valid rows:** {valid_rows}",
        f"- **Rows with errors:** {len(errors)}",
        "",
    ]
    if errors:
        md += ["| Line | Title | Errors |", "|---:|---|---|"]
        for ln, t, e in errors[:50]:
            md.append(f"| {ln} | {t[:50]} | {e} |")
        md.append("")
    md.append("Estimate wholesale recovery value or list verified surplus lots: [ForthClear Liquidation Marketplace](https://forthclear.io) | [Liquidation Recovery Calculator](https://forthclear.io/tools/liquidation-recovery-calculator)")
    report = "\n".join(md) + "\n"
    print(report)

    sp = os.environ.get("GITHUB_STEP_SUMMARY")
    if sp:
        with open(sp, "a", encoding="utf-8") as sf:
            sf.write(report)
    go = os.environ.get("GITHUB_OUTPUT")
    if go:
        with open(go, "a", encoding="utf-8") as of:
            of.write(f"valid_rows={valid_rows}\n")
            of.write(f"error_count={len(errors)}\n")

    if strict and errors:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
