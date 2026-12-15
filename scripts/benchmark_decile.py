#!/usr/bin/env python3
"""Decile placement of a performance rate against the 2026 MIPS quality benchmark file (pkgs/benchmarks/, stamped 2026-12-13), honouring the
file's Inverse column: for an inverse measure a LOWER rate is better and the decile ranges descend. Deciles 1 and 2 are not published in the
file (a rate below the decile 3 range is reported as "below decile 3"). Point conversion is not done here (pricing stage, from the stamped user guide).
Usage: python3 scripts/benchmark_decile.py MEASURE_ID COLLECTION_TYPE RATE_PERCENT   (e.g. 001 eCQM 24.52)"""
import csv, sys, glob, re
mid, ctype, rate = sys.argv[1], sys.argv[2], float(sys.argv[3])
f = sorted(glob.glob("pkgs/benchmarks/*MIPS Quality Benchmarks*.csv"))[-1]
row = next(r for r in csv.DictReader(open(f, encoding="utf-8-sig")) if r["Measure ID"].strip() == mid and r["Collection Type"].strip() == ctype)
inverse = row["Inverse"].strip() == "Yes"
def parse(s):
    s = s.strip()
    if s.startswith("<="): return (-1e9, float(s[2:]))
    if s.startswith(">="): return (float(s[2:]), 1e9)
    a, b = [float(x) for x in re.split(r"\s*-\s*", s)]; return (min(a, b), max(a, b))
dec = None
for i in range(3, 11):
    lo, hi = parse(row[f"Decile {i}"])
    if lo - 1e-9 <= rate <= hi + 1e-9: dec = i; break
if dec is None: dec = "below decile 3" if (rate > parse(row["Decile 3"])[1] if inverse else rate < parse(row["Decile 3"])[0]) else "unplaced"
print(f"measure {mid} ({ctype}; inverse {'Yes' if inverse else 'No'}; benchmark type {row['Benchmark Type']}; average {row['Average Performance Rate']}): rate {rate:.2f}% -> decile {dec}")
print("ranges:", " | ".join(f"D{i} {row[f'Decile {i}'].strip()}" for i in range(3, 11)))
