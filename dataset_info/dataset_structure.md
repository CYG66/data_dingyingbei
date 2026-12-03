# 数据包结构说明

ZIP 解压后得到单一顶层目录 `TenCrop_Dataset_v1.0.1/`。

```
TenCrop_Dataset_Final/
├── README.md                  数据集说明
├── LICENSE_NOTICE.md          许可与署名声明
├── RELEASE_NOTES.md           版本说明
├── annotations.csv            逐图标注主表（1,574 行）
├── licenses.csv               逐图许可索引（1,724 行，含包外 150 条）
├── train.csv / val.csv / test.csv   划分清单（image_id 列表）
├── manifest.sha256            包内文件 SHA-256（1,605 行）
├── images/
│   ├── C01/ … C10/            原图，按类别分目录
├── metadata/
│   ├── per_crop_stats.csv     逐作物统计
│   ├── license_summary.csv    许可分层汇总
│   ├── license_totals.json    许可三类合计
│   ├── license_verification.csv/.json   逐项授权核实证据
│   ├── excluded.csv           未入库清单与原因
│   ├── reconciliation.csv     逐图来源对账
│   ├── near_duplicate_clusters.csv
│   └── build_summary.json
├── reports/
│   ├── quality_report.md      构建与验收报告
│   ├── reconciliation.md      数量对账说明
│   ├── acceptance.csv / .json 18 项自动验收结果
└── scripts/
    ├── build_final.py         构建脚本
    ├── verify_licenses.py     许可核实
    ├── validate_final.py      验收脚本
    ├── make_manifest.py       生成清单
    ├── make_zip.py            打包
    └── verify_zip.py          ZIP 校验
```

## 关键字段（annotations.csv）

| 字段 | 说明 | 取值约定 |
| --- | --- | --- |
| `image_id` | 图像唯一标识 | 形如 `C05-xxxxxxxx`、`V2C05-s02-r01589` |
| `file_path` | 包内相对路径 | 与 ZIP 内路径一致 |
| `crop_id` / `crop_name` | 类别编号与中文名 | C01–C10 |
| `label` | 分类标签 | 0–9，与 C01–C10 顺序对应 |
| `scientific_name` | 学名 | 部分带命名人，聚合前需规范化 |
| `taxon_rank` | 分类阶元 | species / genus / UNKNOWN |
| `cultivar` | 品种 | 绝大多数为 UNKNOWN，C07 全为 UNKNOWN |
| `growth_stage` | 生长阶段 | SEEDLING 251、BULB_SPROUT 4、CUTTING 1、ROOTED_CUTTING 1、SEED_GERMINATION 1、UNKNOWN 1,316 |
| `stage_evidence` | 阶段判定依据 | 来源记录字段原文或"无阶段字段" |
| `health_label` | 健康标签 | **全部 UNKNOWN**，无任何病害标注 |
| `identity_status` | 植株身份状态 | OBSERVATION_LEVEL 1,329 / IDENTITY_UNKNOWN 245 |
| `plant_group` | 分组键 | 划分隔离单位，同组不跨 train/test |
| `source_dataset` / `source_record_id` / `source_url` | 来源追溯 | 可回溯到原始记录页 |
| `sha256` / `dhash` | 原图哈希与感知哈希 | 用于去重与近重复审查 |
| `license_code` … `license_verification` | 许可与核实方式 | 见 licenses.csv |
| `species_verification` | 物种核实等级 | SOURCE_RECORD_SPECIES_VERIFIED / UNVERIFIED 等 |
| `split` / `origin` | 划分与来源批次 | train/val/test；V1.1_POOL_RESEARCH / V2_C05_MAIZE / V2_MULTICROP_VERIFIED |

## 单位与缺失值约定

- 本数据集**不含任何物理测量值**：没有株高、叶面积、鲜重、干重、生物量字段，也没有环境时间序列。所有此类量在本数据集中不存在，不得由图像推断后写入。
- 缺失统一记为字符串 `UNKNOWN`，不写 0，不写空串，不做前向填充。
- `growth_stage` 的 `UNKNOWN` 表示"来源记录没有阶段信息"，**不等于**"非苗期"，更不等于"成熟植株"。
- 不提供像素与真实尺寸的换算比例，因此不能从图像反推绝对尺寸。
