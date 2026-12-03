#!/usr/bin/env python3
"""校验 TenCrop Dataset 发布包。

用法:
    python verify_dataset.py --zip TenCrop_Dataset_Final_v1.0.zip
    python verify_dataset.py --zip x.zip --deep        # 逐文件核对 SHA-256

检查项:
  1. ZIP 整体 SHA-256
  2. ZIP 可读、无损坏条目
  3. 包内图像数量
  4. annotations.csv 行数与 file_path 一致性
  5. 类别覆盖 C01–C10 与 label 0–9 一一对应
  6. --deep: 按 manifest.sha256 逐文件重算哈希
不通过时以非零状态退出。
"""
import argparse
import csv
import hashlib
import io
import sys
import zipfile

EXPECTED_SHA256 = "926c6a66da4802f73036c95a46a6e52d8229603f2d5f97e8a938aa5f1414afce"
EXPECTED_IMAGES = 1579
IMAGE_EXT = (".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".webp")


def sha256_file(path, chunk=1024 * 1024):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(chunk), b""):
            h.update(block)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", required=True)
    ap.add_argument("--expected-sha256", default=EXPECTED_SHA256)
    ap.add_argument("--expected-images", type=int, default=EXPECTED_IMAGES)
    ap.add_argument("--deep", action="store_true", help="逐文件核对 manifest.sha256")
    args = ap.parse_args()

    fails = []

    digest = sha256_file(args.zip)
    ok = digest == args.expected_sha256.lower()
    print(f"[{'PASS' if ok else 'FAIL'}] SHA-256 {digest}")
    if not ok:
        fails.append("sha256_mismatch")

    zf = zipfile.ZipFile(args.zip)
    bad = zf.testzip()
    print(f"[{'PASS' if bad is None else 'FAIL'}] ZIP 完整性 testzip={bad}")
    if bad:
        fails.append("zip_corrupt")

    names = zf.namelist()
    prefix = names[0].split("/", 1)[0] if names and "/" in names[0] else ""
    def resolve(rel):
        """包内相对路径 -> ZIP 内路径（自动补顶层目录）。"""
        return rel if rel in names else (f"{prefix}/{rel}" if prefix else rel)

    images = [n for n in names if n.lower().endswith(IMAGE_EXT) and "/images/" in n]
    ok = len(images) == args.expected_images
    print(f"[{'PASS' if ok else 'FAIL'}] 图像数 {len(images)} (期望 {args.expected_images})")
    if not ok:
        fails.append("image_count")

    ann_name = next((n for n in names if n.endswith("annotations.csv")), None)
    if ann_name is None:
        print("[FAIL] 未找到 annotations.csv")
        fails.append("annotations_missing")
        rows = []
    else:
        with zf.open(ann_name) as f:
            rows = list(csv.DictReader(io.TextIOWrapper(f, encoding="utf-8")))
        ok = len(rows) == args.expected_images
        print(f"[{'PASS' if ok else 'FAIL'}] 标注行数 {len(rows)}")
        if not ok:
            fails.append("annotation_rows")

        missing = [r["file_path"] for r in rows if resolve(r["file_path"]) not in names]
        ok = not missing
        print(f"[{'PASS' if ok else 'FAIL'}] 标注路径全部存在于包内 (缺失 {len(missing)})")
        if not ok:
            fails.append("path_missing")

        pairs = sorted({(r["crop_id"], r["label"]) for r in rows})
        expected = [(f"C{i:02d}", str(i - 1)) for i in range(1, 11)]
        ok = pairs == expected
        print(f"[{'PASS' if ok else 'FAIL'}] 类别 C01–C10 与 label 0–9 对应")
        if not ok:
            fails.append("label_mapping")

    if args.deep:
        man_name = next((n for n in names if n.endswith("manifest.sha256")), None)
        if man_name is None:
            print("[FAIL] 未找到 manifest.sha256")
            fails.append("manifest_missing")
        else:
            text = zf.read(man_name).decode("utf-8").splitlines()
            entries = [ln.split("  ", 1) for ln in text if ln.strip()]
            bad_entries = []
            for h, rel in entries:
                target = resolve(rel)
                if target not in names:
                    bad_entries.append((rel, "missing"))
                    continue
                got = hashlib.sha256(zf.read(target)).hexdigest()
                if got != h:
                    bad_entries.append((rel, "hash"))
            ok = not bad_entries
            print(f"[{'PASS' if ok else 'FAIL'}] manifest 逐文件校验 ({len(entries)} 条)")
            if not ok:
                fails.append("manifest")
                for rel, why in bad_entries[:10]:
                    print(f"    {why}: {rel}")

    zf.close()
    print("-" * 40)
    if fails:
        print("RESULT: FAIL " + ",".join(fails))
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
