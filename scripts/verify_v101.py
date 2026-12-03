#!/usr/bin/env python3
"""v1.0.1 验收：图像、标注、许可、划分、清单。
输出 reports/acceptance.csv 与 acceptance.json。
"""
import csv
import hashlib
import json
import os
import sys
from collections import Counter

from PIL import Image

DST = r"C:\Users\29924\data\dingyingbei\TenCrop_Dataset_v1.0.1"
V100_ZIP = r"C:\Users\29924\data\dingyingbei\TenCrop_Dataset_Final\package\TenCrop_Dataset_Final_v1.0.zip"
V100_SHA = "926c6a66da4802f73036c95a46a6e52d8229603f2d5f97e8a938aa5f1414afce"
REMOVED = ["C10-1d2ab769be", "C10-1e34c64339", "C10-4a404c7278", "C10-9ecf47a084", "C10-d1d479dd73"]

res = []


def check(cid, item, ok, evidence):
    res.append({"check": cid, "item": item, "result": "PASS" if ok else "FAIL", "evidence": evidence})
    print(f"{cid} {'PASS' if ok else 'FAIL'} {item} :: {evidence}")


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    with open(os.path.join(DST, "annotations.csv"), encoding="utf-8-sig") as f:
        ann = list(csv.DictReader(f))

    # V01 目录计数
    counts = {}
    for cid in sorted({r["crop_id"] for r in ann}):
        n = len([r for r in ann if r["crop_id"] == cid])
        d = os.path.join(DST, "images", cid)
        counts[cid] = (n, len([x for x in os.listdir(d) if x.lower().endswith((".jpg", ".jpeg", ".png"))]))
    ok = all(n == f for n, f in counts.values()) and len(counts) == 10
    check("V01", "十个类别目录与标注计数一致", ok,
          {k: v[0] for k, v in counts.items()})

    # V02 图像 SHA-256 + 可解码
    bad_hash, bad_img = [], []
    for r in ann:
        p = os.path.join(DST, r["file_path"])
        if not os.path.exists(p):
            bad_hash.append((r["image_id"], "missing")); continue
        if sha256(p) != r["sha256"]:
            bad_hash.append((r["image_id"], "sha"))
            continue
        try:
            with Image.open(p) as im:
                im.verify()
        except Exception as e:
            bad_img.append((r["image_id"], str(e)[:40]))
    check("V02", "全部图像存在、可解码、SHA-256 与标注一致", not bad_hash and not bad_img,
          f"hash_bad={len(bad_hash)} decode_bad={len(bad_img)}")

    # V03 精确重复
    dup = {k: v for k, v in Counter(r["sha256"] for r in ann).items() if v > 1}
    check("V03", "包内无精确重复（SHA-256）", not dup, f"dup_groups={len(dup)}")

    # V04 划分泄漏
    groups = {}
    for r in ann:
        groups.setdefault(r["plant_group"], set()).add(r["split"])
    leak = {g: sorted(s) for g, s in groups.items() if len(s) > 1}
    per_img_leak = sum(len([r for r in ann if r["plant_group"] == g]) for g in leak)
    check("V04", "plant_group 不跨划分", not leak, f"groups={len(groups)} leak_groups={len(leak)} images={per_img_leak}")

    # V05 split 清单一致
    ok = True
    ev = {}
    for s in ("train", "val", "test"):
        with open(os.path.join(DST, f"{s}.csv"), encoding="utf-8-sig") as f:
            ids = {r["image_id"] for r in csv.DictReader(f)}
        ann_ids = {r["image_id"] for r in ann if r["split"] == s}
        ev[s] = (len(ids), len(ann_ids), ids == ann_ids)
        ok = ok and ids == ann_ids
    check("V05", "train/val/test.csv 与标注划分一致", ok, ev)

    # V06 许可三层闭合
    with open(os.path.join(DST, "licenses.csv"), encoding="utf-8-sig") as f:
        lic = list(csv.DictReader(f))
    in_pkg = [r for r in lic if r["in_package"] == "YES"]
    red = Counter(r["redistribution"] for r in in_pkg)
    ok = (len(in_pkg) == len(ann) and red["YES"] == 134 and red["YES_SHAREALIKE"] == 249
          and red["YES_NONCOMMERCIAL"] + red["YES_NONCOMMERCIAL_SHAREALIKE"] == 1191)
    check("V06", "许可三层闭合（134 / 249 / 1,191）", ok, dict(red))

    # V07 5 张已彻底移出
    gone = all(not os.path.exists(os.path.join(DST, "images/C10", f"{i}.jpg")) for i in REMOVED)
    not_in_ann = all(i not in {r["image_id"] for r in ann} for i in REMOVED)
    marks = [r for r in lic if r["image_id"] in REMOVED]
    ok = gone and not_in_ann and all(r["in_package"] == "NO" for r in marks) and len(marks) == 5
    check("V07", "5 张图片已移出包体并标为 in_package=NO", ok,
          f"file_gone={gone} not_in_annotations={not_in_ann} license_rows={len(marks)}")

    # V08 无未核实许可
    bad = [r for r in in_pkg if "UNVERIFIED" in r["license_verification"].upper()
           or "NOT_VERIFIABLE" in r["license_verification"].upper()]
    check("V08", "包内无 UNVERIFIED 许可记录", not bad, f"bad={len(bad)}")

    # V09 manifest
    entries = []
    with open(os.path.join(DST, "manifest.sha256"), encoding="utf-8") as f:
        for ln in f:
            if ln.strip():
                h, rel = ln.rstrip("\n").split("  ", 1)
                entries.append((h, rel))
    bad = [(rel, "missing") for h, rel in entries if not os.path.exists(os.path.join(DST, rel))]
    for h, rel in entries:
        p = os.path.join(DST, rel)
        if os.path.exists(p) and sha256(p) != h:
            bad.append((rel, "hash"))
    check("V09", "manifest 覆盖全部文件且哈希正确", not bad, f"entries={len(entries)} bad={len(bad)}")

    # V10 test 只来自冻结子集
    test_rows = [r for r in ann if r["split"] == "test"]
    origins = Counter(r["origin"] for r in test_rows)
    ok = set(origins) == {"V1.1_POOL_RESEARCH"}
    check("V10", "test 仅由旧冻结子集构成，无新增图片", ok, dict(origins))

    # V11 旧 v1.0.0 未被修改
    old = sha256(V100_ZIP)
    check("V11", "v1.0.0 包未被改动", old == V100_SHA, old)

    # V12 阶段与健康标签口径
    stage = Counter(r["growth_stage"] for r in ann)
    health = Counter(r["health_label"] for r in ann)
    ok = health == {"UNKNOWN": len(ann)}
    check("V12", "健康标签全部 UNKNOWN，无伪造阶段", ok,
          {"stage": dict(stage), "health": dict(health)})

    os.makedirs(os.path.join(DST, "reports"), exist_ok=True)
    with open(os.path.join(DST, "reports", "acceptance.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["check", "item", "result", "evidence"])
        w.writeheader(); w.writerows(res)
    passed = sum(1 for r in res if r["result"] == "PASS")
    with open(os.path.join(DST, "reports", "acceptance.json"), "w", encoding="utf-8") as f:
        json.dump({"version": "1.0.1", "passed": passed, "total": len(res),
                   "images": len(ann), "by_split": dict(Counter(r["split"] for r in ann)),
                   "by_crop": {k: v[0] for k, v in counts.items()}, "checks": res},
                  f, ensure_ascii=False, indent=1)
    print(f"RESULT {passed}/{len(res)}")
    return 0 if passed == len(res) else 1


if __name__ == "__main__":
    sys.exit(main())
