# US air conditioner and heat pump specs and prices (compare.ac)

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

Canonical live source (updated daily): **https://compare.ac/data**  
Direct live downloads:
- CSV: https://compare.ac/data/us-air-conditioners.csv
- JSON: https://compare.ac/data/us-air-conditioners.json
- OpenAPI 3.1 Spec: https://compare.ac/openapi.json
- Read-only MCP Server (13 HVAC tools): https://compare.ac/api/mcp

## Dataset Summary (Version 2026-12-13)

- **Total verified US models:** 423 models across 33 brands
- **Models with live in-stock US store prices:** 296 (median tracked lowest price: $679)
- **Efficiency & cold-climate coverage:** 97 CEER ratings, 105 SEER2 ratings, 105 ENERGY STAR certified models, 32 certified 5°F cold-climate heat-pump ratings
- **Columns:** 40 verified technical and pricing fields (zero imputed or estimated missing specs)

### Breakdown by System Type
- **window**: 179 models
- **mini split**: 108 models
- **through-the-wall**: 54 models
- **portable**: 50 models
- **PTAC**: 22 models
- **multi-zone mini split**: 8 models
- **monoblock**: 2 models

## Methodology & Data Provenance

One row per US air conditioner and heat pump model (window, through-the-wall, PTAC, portable and ductless mini split) that compare.ac compares: cooling capacity in BTU/h, a portable's DOE-tested Seasonally Adjusted Cooling Capacity (SACC), efficiency ratings (CEER, SEER2, EER2, HSPF2, ENERGY STAR), certified heating output at 5°F and 17°F for mini splits, supply voltage and plug, the power drawn while cooling, verified indoor noise, an estimated annual running cost, and the lowest in-stock price compare.ac tracked at US stores with its price history. Ratings come from ENERGY STAR and US Department of Energy certification records and from each retailer's specification sheet for the exact variant; prices are read daily from the stores' own product feeds.

Every column matches the exact figure displayed on each model's canonical page on [compare.ac](https://compare.ac). Missing manufacturer ratings stay empty rather than being estimated from BTU size. Full methodology: https://compare.ac/methodology

## Files Included

| File | Description |
|---|---|
| `us-air-conditioners.csv` | RFC 4180 CSV with 423 rows and 40 columns |
| `us-air-conditioners.json` | Structured JSON with full column dictionary, version, license, and citation metadata |
| `datapackage.json` | Frictionless Data Tabular Data Package schema descriptor |
| `CITATION.cff` | Machine-readable Citation File Format metadata |

## License & Citation

Published under **Creative Commons Attribution 4.0 International (CC BY 4.0)**. Free to use, share, and adapt (including commercially) with credit to **compare.ac** and a link to https://compare.ac/data.

```text
compare.ac (2026). US air conditioner and heat pump specs and prices (compare.ac). Version 2026-12-13. https://compare.ac/data. License CC BY 4.0.
```
