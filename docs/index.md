# ForthClear Manifest Validator Action

An open-source GitHub Action maintained by Forthcast, LLC (Newark, DE) for validating B2B wholesale overstock and liquidation lot CSV manifests before publishing or sharing with bulk buyers.

## Links & Free Tools

- **ForthClear US B2B Liquidation Marketplace ($0 Buyer Fees):** [https://forthclear.io](https://forthclear.io)
- **Browse Live Wholesale Pallets & Lots:** [https://forthclear.io/pallets](https://forthclear.io/pallets)
- **Sell Excess Inventory Directly:** [https://forthclear.io/sell-excess-inventory](https://forthclear.io/sell-excess-inventory)
- **Free Liquidation Value Calculator:** [https://forthclear.io/tools/liquidation-value-calculator](https://forthclear.io/tools/liquidation-value-calculator)
- **Source Code:** [https://github.com/Reits0/forthclear-manifest-validator-action](https://github.com/Reits0/forthclear-manifest-validator-action)

## Quick Start

Validate your wholesale manifest CSV in CI before listing a lot:

```yaml
- name: Validate Wholesale Manifest
  uses: Reits0/forthclear-manifest-validator-action@v1.0.0
  with:
    csv_path: examples/sample_manifest.csv
```

## What It Checks

- Valid UPC-A / EAN-13 / GTIN barcode check digits
- Positive unit quantities and valid condition grades (New, Overstock, Shelf-Pull, Returns)
- Non-negative MSRP and wholesale unit pricing with automatic total lot valuation summary

To list verified surplus lots with free seller listing and $0 buyer platform fees, visit [ForthClear](https://forthclear.io).

## 2026 B2B Manifest Quality Benchmark (n = 2,815 Lots)

Across 2,815 real B2B overstock lots audited by ForthClear, 99.9% lacked GTIN barcodes and 98.4% omitted complete wholesale/MSRP pricing. Read the full methodology and AI-agent search telemetry: [https://forthclear.io/blog/b2b-wholesale-liquidation-manifest-audit-2026](https://forthclear.io/blog/b2b-wholesale-liquidation-manifest-audit-2026).
