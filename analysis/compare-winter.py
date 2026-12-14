"""Reproduce the 5 F comparison from the CSV in this repository. Uses only Python's standard library."""
import csv
from collections import defaultdict
from pathlib import Path
from statistics import median

snapshot = Path(__file__).resolve().parents[1] / 'us-air-conditioners-btu-seer2-2026' / 'us-air-conditioners.csv'
groups = defaultdict(list)
with snapshot.open(encoding='utf-8-sig', newline='') as source:
    for row in csv.DictReader(source):
        if row['type'] == 'mini split' and row['cooling_btu'] and row['heat_5f_btu'] and row['cop_5f']:
            groups[int(row['cooling_btu'])].append(int(row['heat_5f_btu']))
print('Cooling BTU/h | Count | 5 F minimum | Median | Maximum')
for size, values in sorted(groups.items()):
    print(f'{size:,} | {len(values)} | {min(values):,} | {median(values):,} | {max(values):,}')
