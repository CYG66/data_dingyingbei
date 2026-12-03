#!/usr/bin/env python3
"""读取 TenCrop Dataset 标注与划分的最小示例（仅依赖标准库）。

用法:
    python read_dataset.py --root /path/to/TenCrop_Dataset_Final
    python read_dataset.py --root . --split train --crop C05
"""
import argparse
import csv
import os
from collections import Counter


def load(root):
    path = os.path.join(root, "annotations.csv")
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def summary(rows):
    print(f"总图片: {len(rows)}")
    print("划分:", dict(Counter(r["split"] for r in rows)))
    print("逐类:")
    for crop in sorted({r["crop_id"] for r in rows}):
        sub = [r for r in rows if r["crop_id"] == crop]
        name = sub[0]["crop_name"]
        splits = Counter(r["split"] for r in sub)
        stage = sum(1 for r in sub if r["growth_stage"] == "SEEDLING")
        print(f"  {crop} {name}: {len(sub):4d}  "
              f"train={splits['train']:4d} val={splits['val']:3d} test={splits['test']:3d} "
              f"苗期={stage}")


def iter_images(root, rows):
    """按行产出 (绝对路径, label, split)，可直接接入训练循环。"""
    for r in rows:
        yield os.path.join(root, r["file_path"]), int(r["label"]), r["split"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".", help="解压后的 TenCrop_Dataset_Final 目录")
    ap.add_argument("--split", default=None, choices=["train", "val", "test"])
    ap.add_argument("--crop", default=None, help="如 C05")
    args = ap.parse_args()

    rows = load(args.root)
    if args.split:
        rows = [r for r in rows if r["split"] == args.split]
    if args.crop:
        rows = [r for r in rows if r["crop_id"] == args.crop]
    summary(rows)

    missing = [p for p, _, _ in iter_images(args.root, rows) if not os.path.exists(p)]
    print(f"图像文件缺失: {len(missing)}")


if __name__ == "__main__":
    main()
