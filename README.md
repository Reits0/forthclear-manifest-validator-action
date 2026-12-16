# ForthClear Wholesale Manifest & GTIN Validator

A zero-dependency GitHub Action for brands, 3PLs, and liquidators to validate B2B wholesale overstock and customer-return CSV manifests before publishing lots or syncing feeds.

Checks performed:
- **GTIN-8 / UPC-12 / EAN-13 / GTIN-14 check-digit math** (catches Excel scientific notation like `3.8E+12` and dropped leading zeroes)
- **Quantity and unit price validation** (`> 0`)
- **Standardized B2B condition grades** (`new_overstock`, `shelf_pulls`, `open_box`, `customer_returns`, `refurbished`, `salvage`)

Maintained by [ForthClear](https://forthclear.io) (operated by Forthcast, LLC, Newark, Delaware), the B2B overstock and wholesale liquidation marketplace (free to list, 5% fee only when a lot sells). Try the free [Liquidation Value Calculator](https://forthclear.io/tools/liquidation-value-calculator) or read the [Manifested vs Unmanifested Lots Guide](https://forthclear.io/guides/manifested-vs-unmanifested-lots).

## Usage

```yaml
name: Validate Liquidation Manifest
on: [push, workflow_dispatch]

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: Reits0/forthclear-manifest-validator-action@v1.0.0
        with:
          manifest-path: examples/sample_manifest.csv
          strict: 'true'
```

## License

MIT

## December 2026 U.S. Census Inventory Report (CB26-204)

See our official NAICS category breakdown of the December 16, 2026 U.S. Census Business Inventories release (CB26-204) covering where Q1 2027 wholesale liquidation supply is building: [https://forthclear.io/blog/us-census-business-inventories-december-2026-liquidation-supply](https://forthclear.io/blog/us-census-business-inventories-december-2026-liquidation-supply).
