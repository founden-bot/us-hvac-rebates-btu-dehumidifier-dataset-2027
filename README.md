# 2027 US Heat Pump State Rebate, Mini-Split BTU & Crawlspace Dehumidifier Cost Dataset

## January 2027 Additions (Verified January 2, 2027)

- **Zenodo Permanent Archive & DOI:** [`10.5281/zenodo.25895905`](https://zenodo.org/records/25895905)
- **Runnable Colab / Jupyter Explorer:** [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/founden-bot/us-hvac-rebates-btu-dehumidifier-dataset-2027/blob/main/notebooks/jan-2027-hvac-btu-db-and-oem-parts-explorer.ipynb)
- **Curated Research Channel (Are.na):** https://www.are.na/compare-ac-hvac/2027-hvac-air-conditioner-oem-fault-code-parts-benchmarks-au-nz-za-us
- **OEM HVAC & Appliance Fault-Code Replacement Parts (158 dual-retailer-verified OEM parts across 14 appliance types & 35 brands):**
  - CSV: [`data/us-hvac-oem-fault-code-parts-2027.csv`](data/us-hvac-oem-fault-code-parts-2027.csv)
  - Guide with live monetized diagnostic & part pages: [`guides/2027-oem-fault-code-replacement-parts-guide.md`](guides/2027-oem-fault-code-replacement-parts-guide.md) | [compare.ac/error-codes](https://compare.ac/error-codes)
- **Northern Hemisphere Winter 2027 Cold-Climate Mini-Split Comparison (179 models: BTU, SEER2, HSPF2, min heating temp F, indoor noise dB, live pricing):**
  - CSV: [`data/us-winter-2027-cold-climate-mini-split-comparison.csv`](data/us-winter-2027-cold-climate-mini-split-comparison.csv)
  - Guide: [`guides/2027-cold-climate-mini-split-btu-db-seer2-comparison.md`](guides/2027-cold-climate-mini-split-btu-db-seer2-comparison.md) | [compare.ac/mini-split-air-conditioners](https://compare.ac/mini-split-air-conditioners)
- **Southern Hemisphere Summer 2027 Air Conditioner Comparison (AU, NZ & ZA 230V/50Hz: kW, room m2/m3, noise dB, AUD/NZD/ZAR hourly costs):**
  - Guide: [`guides/au-nz-za-summer-2027-ac-heatwave-comparison.md`](guides/au-nz-za-summer-2027-ac-heatwave-comparison.md) | [AU](https://compare.ac/au/best-portable-air-conditioner-renters) | [NZ](https://compare.ac/nz/summer-ac-deals) | [ZA](https://compare.ac/za/summer-ac-deals)
- **Dedicated Remote MCP Server & A2A Repo (`48` keyless read-only tools):** [founden-bot/compare-ac-mcp](https://github.com/founden-bot/compare-ac-mcp) (`https://compare.ac/api/mcp`)


Open, machine-readable US residential HVAC reference data published by [compare.ac](https://compare.ac) under **CC-BY-4.0**.

## Interactive Winter 2027 Heating Cost, Backup Power & Diesel Heater Calculator

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/founden-bot/us-hvac-rebates-btu-dehumidifier-dataset-2027/blob/main/winter-heating-and-backup-power-calculator-2027.ipynb)

Run the live interactive calculator directly in Google Colab (zero setup) or open the zero-dependency single-file HTML5 calculator (`interactive/winter-heating-backup-power-calculator.html`):

- **Interactive Notebook (Colab / Jupyter):** [`winter-heating-and-backup-power-calculator-2027.ipynb`](winter-heating-and-backup-power-calculator-2027.ipynb)
- **Standalone HTML5 Calculator:** [`interactive/winter-heating-backup-power-calculator.html`](interactive/winter-heating-backup-power-calculator.html)
- **Dec 26 - Jan 5 Benchmark CSV:** [`data/winter-2027-backup-power-and-heating-benchmark.csv`](data/winter-2027-backup-power-and-heating-benchmark.csv)

| Winter 2027 Decision | Key Verified Benchmark | Live Prices & Store Comparison |
|---|---|---|
| **Mini-Split vs Oil / Propane / Space Heater** | Northeast HSPF2 10.5 mini split: **$24.94/MMBTU** vs **$45.76** oil (83% AFUE) & **$76.76** electric resistance (EIA Winter 2026-27) | [Mini-Split Heating Cost Calculator](https://compare.ac/guides/mini-split-heating-cost?utm_source=github&utm_medium=readme&utm_campaign=winter2027) |
| **Winter Outage Backup Power (Furnace + Fridge + Lights)** | **1,375 W running / 2,850 W surge** (requires 2,400W+ / 3,600W+ surge LiFePO4 station; 2,048 Wh gives ~2.3 hrs cycling) | [Backup Power Station Runtime Guide](https://compare.ac/guides/power-station-for-space-heater-ac-furnace?utm_source=github&utm_medium=readme&utm_campaign=winter2027) |
| **Portable Diesel Heater (Advertised 8 kW vs Real DOE kW)** | 0.35 to 0.48 L/h fuel burn delivers **3.13 to 4.29 kW** actual DOE heat (excludes UK-stopped XMZ-D1 / XMZ-D2 listings) | [38 VEVOR Diesel Heaters Compared](https://compare.ac/vevor-diesel-heaters?utm_source=github&utm_medium=readme&utm_campaign=winter2027) |
| **Whole-House Central Heat Pumps** | 22 matched central heat pump systems (1.5 to 5 ton) by line-set & heat-kit configuration | [Central Heat Pump Price Matrix](https://compare.ac/central-heat-pumps?utm_source=github&utm_medium=readme&utm_campaign=winter2027) |
| **HVAC Contractor Field-Service Software** | Solo to 10-tech total monthly cost across Jobber, Housecall Pro, QuoteIQ, FreshBooks & ServiceTitan | [HVAC Contractor Software Pricing](https://compare.ac/hvac-software?utm_source=github&utm_medium=readme&utm_campaign=winter2027) |

## Australian summer 2026-27: portable air conditioners

[12 portable air conditioners sold in Australia, on their makers' own figures](guides/australia-portable-air-conditioners-2026-27.md): cooling in kW, room size, power input, cost an hour, noise, width and weight, with a pick for a bedroom, a larger room, the lowest power use for its cooling and a model that also heats. [CSV](data/australia-portable-air-conditioners-2026-27.csv). [Where to buy in Australia](https://compare.ac/au/best-portable-air-conditioner-renters?utm_source=github&utm_medium=guide&utm_campaign=readme_au).

## Comparing seasonal performance

- [Late-December 2026 & January 2027 US Winter Clearance, OEM Filter & Heating Cost Benchmark](guides/dec-2026-jan-2027-winter-clearance-filter-and-heating-benchmark.md) tracks 1,152 stocked winter home-climate models, 155 live store markdowns, OEM purifier/humidifier replacement-filter schedules, and EIA regional 2026-27 heating costs.

- [US mini splits at 5°F](guides/mini-split-heating-output-at-5f.md) groups models by cooling size, then compares their heating output. [Reproduce the results](analysis/compare-winter.py) with the [423-model CSV](us-air-conditioners-btu-seer2-2026/us-air-conditioners.csv).
- [Australian and New Zealand split system costs](guides/au-nz-cooling-label-costs.md) works through two example energy labels and the price difference their electricity savings cover. It uses local label conventions independently of the US data.

## Important 2026/2027 Federal Section 25C Statutory Note
Under **Public Law 119-21** (signed July 4, 2025), the federal Section 25C Heat Pump Tax Credit (30% up to $2,000) terminated for equipment placed in service after **December 31, 2025**. Systems installed by December 31, 2025 remain eligible on 2025 IRS Form 5695. The state and utility figures in the original release are a historical snapshot. Funding windows and eligibility change. Check the [current state notes](https://compare.ac/rebates?utm_source=github&utm_medium=guide&utm_campaign=winter5f) and confirm available funds with your program before committing to a quote.

## Files Included
- `data/state-heat-pump-rebates-2026-2027.csv`: Active 2026/2027 state, utility, and HEEHRA heat pump rebate tiers (Maine Efficiency Maine, Mass Save, NYSERDA Clean Heat, TECH Clean California, Efficiency Vermont, Colorado, and general HEEHRA caps) alongside 2025 Form 5695 historical rules.
- `data/mini-split-btu-sizing-and-costs-2027.csv`: Room square-footage bands, standard mini-split BTU classes (9,000 to 36,000 BTU), cold-climate sizing multipliers, and published US installed cost ranges.
- `data/crawlspace-dehumidifier-aham-vs-saturation-2027.csv`: Encapsulated vs vented crawlspace sizing by area and humidity, mapping AHAM/DOE pints-per-day (PPD) ratings against 90F/90% RH saturation ratings.
- `data/live-hvac-models-dec-2026.csv`: Live observed December 2026 US retail prices for mini-split heat pumps and crawlspace/whole-home dehumidifiers sampled from compare.ac.
- `data/summary.json`: Machine-readable dataset metadata and live category counts.
- `CITATION.cff`: Citation metadata (ready for Zenodo / academic / editorial citation).

## Interactive Tools & Live API
- Mini-Split BTU & Cold-Climate Size Calculator: https://compare.ac/calculators/btu-mini-split-size
- Section 25C Sunset & 2026/2027 State Rebate Calculator: https://compare.ac/calculators/25c-heat-pump-tax-credit
- Crawlspace & Basement Dehumidifier Size Calculator: https://compare.ac/calculators/crawlspace-dehumidifier-size
- Free Embeddable Sizing Widgets: https://compare.ac/embed
- Public Read-Only MCP Server (no auth): `https://compare.ac/api/mcp`
- Machine-Readable Answer Corpus: https://compare.ac/llms-full.txt

## License
Creative Commons Attribution 4.0 International (CC-BY-4.0). Attribute `compare.ac` with a link to the relevant calculator or dataset URL.

## Companion 2027 Technical Guides
- [2027 US Winter Heating Costs & Active State Heat Pump Rebates (Post-Section 25C)](guides/2027-winter-heating-costs-and-state-heat-pump-rebates.md)
- [2027 Garage Heater Cost, BTU Sizing & Cold-Climate Mini-Split Guide](guides/2027-garage-heater-cost-btu-sizing-and-mini-split-guide.md)
- [2027 Crawlspace & Basement Dehumidifier Sizing, Cost & Utility Rebate Guide (AHAM vs Saturation PPD)](guides/2027-crawlspace-dehumidifier-sizing-aham-vs-saturation-guide.md)


## December 2026 Additions (2027 Equipment Specs)

- [`data/central-heat-pumps-2027.csv`](data/central-heat-pumps-2027.csv): 22 US whole-house ducted central heat pump systems (1.5 to 5 tons: MRCOOL VersaPro, MRCOOL Hyper Heat, MRCOOL Universal, Senville Central, Friedrich Breeze) with ENERGY STAR AHRI certificate numbers, SEER2, EER2, HSPF2, rated cooling and 47°F/17°F/5°F heating BTU capacities, 5°F COP, and live comparison links on [compare.ac/central-heat-pumps](https://compare.ac/central-heat-pumps).
- [`data/vevor-diesel-heaters-2027.csv`](data/vevor-diesel-heaters-2027.csv): 38 VEVOR US diesel air heaters comparing marketed kW claims against DOE lower-heating-value fuel-burn output (3.1 to 4.3 kW real output on units sold as 8 kW), fuel burn rates (L/hr), tank runtime hours, 110V AC / 12V DC support, built-in CO alarm, max altitude ratings, UK OPSS safety-report exclusions, and live comparison links on [compare.ac/vevor-diesel-heaters](https://compare.ac/vevor-diesel-heaters).

## 2027 US HVAC Repair Costs (91 Companies, 26 Repair Categories)

- File: [`data/us-hvac-repair-costs-2027.csv`](data/us-hvac-repair-costs-2027.csv) (CC-BY-4.0, verified Dec 2026 from 91 published US HVAC company price schedules)
- Covers median low/high US repair ranges for furnace flame sensors, igniters, pressure switches, limit switches, gas valves, blower motors, heat exchangers, compressors, reversing valves, and defrost boards.
- Live interactive references on [compare.ac](https://compare.ac): [HVAC Repair Cost Guide](https://compare.ac/hvac-repair-cost), [Furnace Blowing Cold Air Checklist](https://compare.ac/guides/furnace-blowing-cold-air), [Heat Pump vs Gas Furnace Costs](https://compare.ac/guides/heat-pump-vs-gas-furnace), [Best Garage Heater at 5°F](https://compare.ac/guides/best-garage-heater), [Home Warranty HVAC Coverage](https://compare.ac/guides/home-warranty-hvac-coverage), and [US HVAC Installation Quotes](https://compare.ac/hvac-installation-quotes).
