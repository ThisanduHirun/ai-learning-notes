#!/usr/bin/env python3
"""Auto MPG lab. Data: Quinlan (1993), UCI, doi:10.24432/C5859H, CC BY 4.0.
Run: python auto_mpg_lab.py 1980
"""
import argparse
import csv
from pathlib import Path
from statistics import mean

def fit_and_score(rows, cutoff):
    train = [(w, mpg) for w, mpg, y in rows if y < cutoff]
    test = [(w, mpg) for w, mpg, y in rows if y >= cutoff]
    mean_w = mean(w for w, _ in train)
    mean_mpg = mean(mpg for _, mpg in train)
    slope = sum((w - mean_w) * (mpg - mean_mpg) for w, mpg in train)
    slope /= sum((w - mean_w) ** 2 for w, _ in train)
    intercept = mean_mpg - slope * mean_w
    errors = [mpg - (intercept + slope * w) for w, mpg in test]
    base = mean(abs(mpg - mean_mpg) for _, mpg in test)
    return len(train), len(test), base, mean(map(abs, errors)), mean(errors)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("cutoff", type=int, nargs="?", default=1980, choices=(1977, 1980, 1982))
    args = p.parse_args()
    with Path(__file__).with_name("auto-mpg.csv").open(newline="", encoding="utf-8") as f:
        rows = [(float(r["weight_lb"]), float(r["mpg"]), int(r["model_year"])) for r in csv.DictReader(f)]
    if len(rows) != 398:
        raise ValueError("Expected all 398 records in auto-mpg.csv")
    train, test, base, line, bias = fit_and_score(rows, args.cutoff)
    print(f"{train} fit, {test} holdout")
    print(f"Training mean MAE: {base:.2f} MPG")
    print(f"Weight-only line MAE: {line:.2f} MPG")
    print(f"Mean observed minus predicted: {bias:+.2f} MPG")

if __name__ == "__main__":
    main()
