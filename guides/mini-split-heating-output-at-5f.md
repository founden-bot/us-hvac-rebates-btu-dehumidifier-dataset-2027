# How much heat does a 12,000 BTU mini split deliver at 5°F?

Seven US mini splits in the [December 2026 equipment file](../us-air-conditioners-btu-seer2-2026/us-air-conditioners.csv) share a cooling capacity of 12,000 BTU/h. Their recorded heating output at 5°F ranges from **6,600 to 12,000 BTU/h**. The highest figure is about 82% above the lowest. The middle one is 8,900 BTU/h.

## A quick way to read a quote

Say an installer calculates that a room needs 9,500 BTU/h at 5°F. A system that supplies 8,900 at that temperature falls short by 600 BTU/h. A system that supplies 10,100 clears the same load by 600. Both figures come from the same 12,000 BTU/h cooling class in the file. The room load is an example.

Ask for the indoor and outdoor model numbers together, then find that exact pairing in the manufacturer's heating performance table. Check its output at the outdoor temperature used in your load calculation. A minimum operating temperature tells you how far down the unit can operate. You still need the heat output there to size it.

## The spread across sizes

The [calculation](../analysis/compare-winter.py) keeps mini splits with cooling capacity, heat output at 5°F and coefficient of performance at 5°F recorded. These are all the cooling sizes in the file with at least five observations. Each row in the source counts once.

| Cooling BTU/h | Models | Low at 5°F | Median at 5°F | High at 5°F |
| ---: | ---: | ---: | ---: | ---: |
| 9,000 | 12 | 6,200 | 7,100 | 11,500 |
| 12,000 | 7 | 6,600 | 8,900 | 12,000 |
| 18,000 | 5 | 12,800 | 17,000 | 18,000 |
| 24,000 | 5 | 16,100 | 17,000 | 24,200 |

Every output column is in BTU/h. This is a sample from the compare.ac catalog, including equipment with no current price. A blank temperature field is missing data. Model families can appear more than once. The figures describe the available sample and do not estimate market shares.

## Where the cold-climate label fits

The [ENERGY STAR heat pump criteria](https://www.energystar.gov/products/air_source_heat_pumps/key-product-criteria) compare heat at 5°F with heating capacity at 47°F. The cooling figure in this table serves a different purpose. It groups products the way shoppers often see them advertised. Dividing the two columns would give the wrong retention ratio.

For a specific home, ask each bidder to show the design temperature, room load, paired equipment output and any backup heat in the same quote. Use the [model comparison at 5°F](https://compare.ac/guides/how-cold-can-a-mini-split-heat?utm_source=github&utm_medium=guide&utm_campaign=winter5f) to check the output. The [state rebate calculator](https://compare.ac/rebates?utm_source=github&utm_medium=guide&utm_campaign=winter5f) lets you compare installed prices after estimated incentives. Confirm any incentive with the program before ordering equipment.

To reproduce the table, run `python3 analysis/compare-winter.py` from the repository root.
