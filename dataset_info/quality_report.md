# 质量与验收报告

日期：2026-12-03　　验收结果：**18 / 18 PASS**（`reports/acceptance.csv`、`acceptance.json`）

---

## 1. 验收矩阵

| 编号 | 检查项 | 结果 | 证据 |
|---|---|---|---|
| V01 | 十个类别目录存在，图片数与标注一致 | PASS | C01 2 / C02 148 / C03 144 / C04 150 / C05 393 / C06 150 / C07 147 / C08 154 / C09 152 / C10 139 |
| V02 | 全部图像存在、可解码、尺寸一致、SHA-256 一致 | PASS | 1,579 张，0 问题 |
| V03 | manifest.sha256 覆盖全部图像且哈希正确 | PASS | 1,594 条，缺 0，错 0 |
| V04 | 划分合计 = 标注总数，label 与 crop_id 一致 | PASS | 1,144 + 239 + 196 = 1,579 |
| V05 | 无精确重复、无同组跨集、无跨集近重复 | PASS | dup_sha 0，group_cross 0，near_cross 0，test 含新增 0 |
| V06 | 阶段词表合法、苗期有证据、健康未虚构 | PASS | 6 种合法阶段；苗期缺证据 0；健康全 UNKNOWN |
| V07 | C01/C07/C08/C10 身份口径 | PASS | C07 品种全 UNKNOWN；C08 7 个种、C10 4 个种均为种级 |
| V08 | 包内图像均有再分发依据、无 ND、署名完整 | PASS | 无再分发禁止 0，ND 0，缺署名 0 |
| V09 | 未入库图像保留元数据与许可 | PASS | licenses.csv 中 145 条 in_package=NO |
| V10 | 逐图对账闭合 | PASS | 1,373/257/94 → 1,321/245/13 = 1,579 |
| V11 | 逐作物统计与标注一致 | PASS | 10 行 |
| V12 | V1.0 冻结文件未改动 | PASS | 2,970 条，变更 0，缺失 0 |
| V13 | 宽高与原图一致（未裁切缩放） | PASS | 1,566 条可比，0 不符；13 张无来源尺寸用实测值 |
| V14 | 来源与阶段分布可解释 | PASS | 3 个来源，7 种来源×阶段组合 |
| V15 | 交付文件齐全 | PASS | README / annotations / licenses / 3 个划分 / manifest |
| V16 | 许可统计三层闭合 | PASS | 可商用 139 / SA 249 / 非商业 1,191，合计 1,579 |
| V17 | 包内无未核实许可 | PASS | UNVERIFIED 0，NOT_VERIFIABLE 0 |
| V18 | C05 与 13 张繁育图的核实结论 | PASS | C05 245 张 `PUBLISHER_CONFIRMED`；13 张 `PHOTO_API_MATCH`，身份标 CASUAL 9 / NEEDS_ID 4 |

---

## 2. 原图完整性

- 逐张 `PIL.verify()` + `load()` 全解码，1,579/1,579 成功，0 张截断或损坏。
- 逐张 SHA-256 与来源元数据比对：1,566 张有记录值，0 不符；13 张多作物审计图原本无哈希，按实测记录。
- 宽高与来源元数据一致：0 处裁切或缩放。图像为原始字节复制，未做增强。

## 3. 去重

| 检查 | 结果 |
|---|---|
| SHA-256 精确重复 | 0 |
| 感知哈希（dHash 64 位）≤6 的簇 | 3 簇 |
| 其中同一观测/同一植株（同组同划分） | 3 簇，保留，记录为 `KEPT_SAME_PLANT_GROUP` |
| 跨组或跨划分近重复 | 0，故未删除任何图 |
| C05 与 V1.0 的最小汉明距离 | ≥14（来源侧已核） |

3 个簇为同一 iNaturalist 观测的连拍（C03 两组、C04 一组），同属一个 `plant_group` 且落在同一划分，不构成泄漏，作为多视角保留。

## 4. 身份与泄漏

- `plant_group` 跨划分：0 例。
- test 集 196 张全部来自 V1.0 冻结划分，新增 245 + 13 张一律进 train/val。
- 13 张多作物图中有部分与 V1.0 属同一观测号，已继承原组与原划分，避免同株跨集。
- **限制**：分组只到"观测记录"级；C05 的 245 张身份未知，分组为感知哈希启发式。不能声称单株级独立。

## 5. 许可分层

| 层级 | 张数 | 说明 |
|---|---|---|
| 可直接再分发且可商用（CC0 / CC BY） | **139** | CC0 48 + CC BY 91 |
| 可再分发、需相同方式共享（CC BY-SA 4.0） | **249** | 原 4 张 + C05 245 张；商用须履行 SA |
| 可再分发、仅非商业（CC BY-NC / NC-SA） | **1,191** | CC BY-NC 1,178 + CC BY-NC-SA 13 |
| 不可打包（ND） | 21 | 只在 licenses.csv 留痕，无文件 |

合计 1,579 张，与 `metadata/license_summary.csv`、`license_totals.json` 一致。

- 无条件商用候选 139 张（CC0 + CC BY），与 V1.1 的"商用候选 143"相差 4 张，差额正是需履行 SA 的 CC BY-SA 4.0 图；V1.1 把 SA 计入"条件性商用候选"，本报告拆开列示。
- C05 的 245 张本轮完成版本核实，由 `UNVERIFIED` 升级为 **CC BY-SA 4.0**，计入 SA 层，不再单列"版本未落实"。

## 5.1 授权核实记录

| 对象 | 核实方式 | 结果 |
|---|---|---|
| C05 玉米 245 张 | 抓取发布方页面版权段 + Hugging Face 数据卡（hf-mirror）`license` 字段 | 页面确认 CC BY-SA；数据卡 `cc-by-sa-4.0`；判定 `PUBLISHER_CONFIRMED_CC_BY_SA` |
| 13 张繁育阶段图 | 逐张请求 iNaturalist 照片 API，按 photo id 匹配 | 13/13 与库内记录一致；`PHOTO_API_MATCH` |
| 5 张 C10 薄荷（ALA） | ALA 图像元数据 + GBIF 记录媒体与许可 | 图像级许可为空；GBIF 记录许可 CC BY 4.0 且媒体列表含该图；`OCCURRENCE_LEVEL_MATCH` |

原始返回与逐条结论见 `metadata/license_verification.json` / `.csv`。

## 6. 数据缺口（如实记录）

1. **C01 仅 2 张**，且都不是苗期。该类别不足以训练或评估。
2. **1,321 张阶段 UNKNOWN**，占 83.7%。只有 C05 245 张与 13 张繁育图有阶段证据。
3. **健康标签全为 UNKNOWN**，没有任何来源提供病害/健康标注。
4. **无株高、叶面积、生物量**字段，未从图像反推。
5. **C10 薄荷无繁育阶段图**，九作物审计未找到可信证据。
6. **test 集不含新增数据**，评估结果不能外推到玉米苗期与繁育阶段图。
7. **物种身份依赖来源**（iNaturalist 观测、GBIF 分类），未做标本级复核。
8. **C08 有 5 张超出原定 4 个栽培种范围**：*L. philadelphicum* 4 张、*L. grayi* 1 张，来自繁育阶段审计；物种元数据按来源保留，未合并为属级。
9. **13 张繁育图的物种未经社区确认**：iNaturalist `quality_grade` 为 casual 9 张、needs_id 4 张、research 0 张。`species_verification` 列已逐张标注，不得表述为 research-grade。

## 7. 复现

```bash
python scripts/build_final.py          # 重建（只读访问历史目录）
python scripts/make_reconciliation.py  # 逐图对账
python scripts/make_manifest.py        # 重算哈希清单
python scripts/validate_final.py       # V01–V15 验收
python scripts/make_zip.py             # 打包
```

## 8. 不可声称的事项

- 不能声称本数据集为"十作物苗期数据集"：苗期仅 251 张，C01/C02/C03/C06/C07/C08/C10 苗期为 0。
- 不能声称"十类均衡"：C01 2 张、C05 393 张，相差 196 倍。
- 不能声称图像级病害、株高或扩繁阶段标注。
- 不能声称 test 集能评估新增玉米与繁育阶段数据。
