# 2027 US Heat Pump State Rebate, Mini-Split BTU & Crawlspace Dehumidifier Cost Dataset

Open, machine-readable US residential HVAC reference data published by [compare.ac](https://compare.ac) under **CC-BY-4.0**.

## Important 2026/2027 Federal Section 25C Statutory Note
Under **Public Law 119-21** (signed July 4, 2025), the federal Section 25C Heat Pump Tax Credit (30% up to $2,000) terminated for equipment placed in service after **December 31, 2025**. Systems installed by December 31, 2025 remain eligible on 2025 IRS Form 5695. For 2026 and 2027 installations, homeowner savings come from active **state, electric utility, and IRA HOMES/HEEHRA** heat pump rebate programs documented in this dataset.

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
- Public Read-Only MCP Server (12 tools, no auth): `https://compare.ac/api/mcp`
- Machine-Readable Answer Corpus: https://compare.ac/llms-full.txt

## License
Creative Commons Attribution 4.0 International (CC-BY-4.0). Attribute `compare.ac` with a link to the relevant calculator or dataset URL.

## Companion 2027 Technical Guides
- [2027 US Winter Heating Costs & Active State Heat Pump Rebates (Post-Section 25C)](guides/2027-winter-heating-costs-and-state-heat-pump-rebates.md)
- [2027 Garage Heater Cost, BTU Sizing & Cold-Climate Mini-Split Guide](guides/2027-garage-heater-cost-btu-sizing-and-mini-split-guide.md)
- [2027 Crawlspace & Basement Dehumidifier Sizing, Cost & Utility Rebate Guide (AHAM vs Saturation PPD)](guides/2027-crawlspace-dehumidifier-sizing-aham-vs-saturation-guide.md)
