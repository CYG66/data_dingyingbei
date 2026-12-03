#!/usr/bin/env python3
"""从 licenses.csv 重算许可统计，并与 license_totals.json 对账。

用法:
    python license_audit.py --root /path/to/TenCrop_Dataset_Final
"""
import argparse
import csv
import json
import os
from collections import Counter


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    args = ap.parse_args()

    with open(os.path.join(args.root, "licenses.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    in_pkg = [r for r in rows if r["in_package"] == "YES"]
    by_license = Counter(r["license_code"] for r in in_pkg)
    by_redist = Counter(r["redistribution"] for r in in_pkg)
    commercial = sum(1 for r in in_pkg if r["commercial"] == "YES")
    sharealike = sum(1 for r in in_pkg if r["commercial"] == "YES_SHAREALIKE")
    noncommercial = sum(1 for r in in_pkg if r["commercial"] == "NO")

    print(f"licenses.csv 总行数: {len(rows)}")
    print(f"包内图片: {len(in_pkg)}  包外: {len(rows) - len(in_pkg)}")
    print("按许可:", dict(by_license))
    print("按再分发类型:", dict(by_redist))
    print(f"可直接商用: {commercial}  需相同方式共享: {sharealike}  仅非商业: {noncommercial}")

    totals_path = os.path.join(args.root, "metadata", "license_totals.json")
    if not os.path.exists(totals_path):
        totals_path = os.path.join(args.root, "license_totals.json")
    if os.path.exists(totals_path):
        with open(totals_path, encoding="utf-8") as f:
            tot = json.load(f)
        ok = (tot["images"] == len(in_pkg)
              and tot["by_license"] == dict(by_license)
              and tot["direct_commercial"] == commercial)
        print("与 license_totals.json 对账:", "PASS" if ok else "FAIL")
        if not ok:
            print("  json:", tot["images"], tot["by_license"], tot["direct_commercial"])
    else:
        print("未找到 metadata/license_totals.json，跳过对账")


if __name__ == "__main__":
    main()
