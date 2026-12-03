# 智育良种——十种特色作物公开图像数据集（TenCrop Dataset V1.0.0）

本仓库收录「智育良种」项目构建的十种特色作物图像数据集，用于作物物种识别与苗期形态相关的研究性实验。数据全部来自公开授权来源（iNaturalist 开放数据、GBIF 聚合记录、ALA 图像服务、Aarhus 大学玉米幼苗公开数据等），不含任何自采数据，也不含人工摆拍或合成图像。

- 图片总数：**1,579 张**
- 类别数：**10**
- 划分：**Train 1,144 / Val 239 / Test 196**
- 标注与许可：逐图记录在 `dataset_info/annotations.csv`、`dataset_info/licenses.csv`
- 数据包：通过 [Releases](../../releases) 提供，单个 ZIP，约 1.21 GB（当前发布状态见第八节）

> 本数据集是**图像分类数据**，不是栽培试验数据。它不能用于证明任何作物的扩繁效果、育苗成活率或产量表现。

## 一、类别与数量

| ID | 作物 | 学名（以数据为准） | 图片数 |
| --- | --- | --- | --- |
| C01 | 巴西人参 | *Hebanthe erianthos* | 2 |
| C02 | 山苍子 | *Litsea cubeba* | 148 |
| C03 | 五指毛桃 | *Ficus simplicissima* | 144 |
| C04 | 番薯 | *Ipomoea batatas* | 150 |
| C05 | 玉米 | *Zea mays* | 393 |
| C06 | 金毛狗 | *Cibotium barometz* | 150 |
| C07 | 红象草 | *Cenchrus purpureus* | 147 |
| C08 | 百合 | *Lilium* spp.（7 种） | 154 |
| C09 | 紫苏 | *Perilla frutescens* | 152 |
| C10 | 薄荷 | *Mentha* spp.（4 种） | 139 |

类别编号 C01–C10 与 `label` 字段的 0–9 一一对应，顺序即上表顺序。

## 二、数据划分

| 划分 | 图片数 | 说明 |
| --- | --- | --- |
| train | 1,144 | 含全部新增的玉米苗期图与繁育阶段图 |
| val | 239 | 与 train 按植株/观测分组隔离 |
| test | 196 | 仅由早期冻结的评估子集构成 |

划分以 `plant_group`（观测或植株分组）为单位隔离，同一观测的多张连拍不会跨 train/test 出现，避免同株泄漏。

## 三、仓库内容

```
dataset_info/
  annotations.csv          逐图标注主表（1,579 行，含类别、阶段、身份、许可、划分）
  licenses.csv             逐图许可索引（含未入库的 145 条，in_package 标记是否在包内）
  class_statistics.csv     逐作物统计：数量、划分、许可、排除原因
  license_summary.csv      许可分层汇总
  license_totals.json      许可三类合计
  dataset_manifest.sha256  包内 1,594 个文件的 SHA-256
  dataset_structure.md     ZIP 内部结构与字段说明
  quality_report.md        构建与验收报告（18 项自动验收）
  acceptance.csv           验收逐项结果
scripts/
  verify_dataset.py        校验 ZIP：哈希、条目数、图片数、标注一致性
  read_dataset.py          读取标注与划分的最小示例
  license_audit.py         从 licenses.csv 重算许可统计并与 totals 对账
```

## 四、下载

数据包作为 Release 附件发布，文件名 `TenCrop_Dataset_Final_v1.0.zip`。

- 大小：1,265,873,714 字节（1,207.2 MiB）
- SHA-256：`926c6a66da4802f73036c95a46a6e52d8229603f2d5f97e8a938aa5f1414afce`
- ZIP 条目：1,607（其中图像 1,579 张，其余为标注、许可、报告与脚本）

下载后请先核对哈希：

```bash
sha256sum TenCrop_Dataset_Final_v1.0.zip
# Windows PowerShell
Get-FileHash TenCrop_Dataset_Final_v1.0.zip -Algorithm SHA256
```

再执行完整性校验：

```bash
python scripts/verify_dataset.py --zip /path/to/TenCrop_Dataset_Final_v1.0.zip
```

校验脚本会重算 ZIP 的 SHA-256、统计图像数量、核对标注行数与类别覆盖，不通过则以非零状态退出。

## 五、使用说明

解压后目录为 `TenCrop_Dataset_Final/`，图像位于 `images/C01 … images/C10`，文件名与 `annotations.csv` 的 `file_path` 一致。

```python
import csv, os
rows = list(csv.DictReader(open("annotations.csv", encoding="utf-8")))
train = [r for r in rows if r["split"] == "train"]
print(len(rows), len(train))          # 1579 1144
print(rows[0]["file_path"], rows[0]["label"])
```

最小训练用法：以 `file_path` 读图，`label`（0–9）为类别，按 `split` 切分。图像尺寸不统一，建议统一缩放后再送入模型。

注意事项：

- `label` 是类别编号，不是作物生理状态。
- `growth_stage`、`health_label` 是**来源记录中是否存在的客观标注**，不是推断值；`UNKNOWN` 表示来源没有该信息。
- 不建议按 `plant_group` 之外的方式重新随机划分，否则可能引入同株泄漏。

## 六、许可

本数据集为**混合许可**，不同图片许可不同，不存在可覆盖全集的单一许可证。

| 许可 | 张数 | 再分发 | 商用 | 义务 |
| --- | --- | --- | --- | --- |
| CC0 1.0 | 48 | 允许 | 允许 | 无 |
| CC BY 4.0 | 91 | 允许 | 允许 | 署名 |
| CC BY-SA 4.0 | 249 | 允许 | 允许（须相同方式共享） | 署名 + SA |
| CC BY-NC 4.0 | 1,178 | 允许 | **禁止** | 署名 + 非商业 |
| CC BY-NC-SA 4.0 | 13 | 允许 | **禁止** | 署名 + 非商业 + SA |

汇总口径：可直接商用 **139** 张、需相同方式共享 **249** 张、仅限非商业 **1,191** 张，合计 1,579。另有 21 张 ND 许可图片未进入数据包，仅在 `licenses.csv` 中保留元数据（`in_package=NO`）。

逐图许可、署名串、权利人、证据地址见 `dataset_info/licenses.csv`；许可政策与署名要求见 [`LICENSE_NOTICE.md`](LICENSE_NOTICE.md)。

要点：

- 图片版权归各原拍摄者或数据发布机构所有，本仓库不主张任何图片的著作权。
- 使用其中任何一张图片，都必须按该图所在行履行署名（及 SA / NC）义务。
- **不得将本数据集整体再许可为 MIT、Apache-2.0、CC0 或任何单一许可。**
- 商业使用前必须按 `licenses.csv` 过滤 `commercial` 列，仅保留 `YES` / `YES_SHAREALIKE` 的行。

## 七、局限性与已知问题

这些限制是数据本身的性质，不应在论文或汇报中被省略：

1. **C01 巴西人参只有 2 张**，任何按类计算的指标对该类别都没有统计意义，报告中应单独说明或直接排除。
2. **大部分图像不具备经核实的苗期标签**：1,579 张中仅 251 张有来源记录支持的苗期（SEEDLING）标注，其余 1,321 张阶段为 `UNKNOWN`。不能把成熟植株照片当作幼苗使用。
3. **全部图片的健康标签均为 `UNKNOWN`**：数据集中没有任何"健康/病害"标注，不得据此训练或宣称病害识别能力。
4. **C07 红象草只有物种级证据**：全部 147 张为 *Cenchrus purpureus*，`cultivar` 字段一律 `UNKNOWN`。数据不能证明这些是"红象草"品种，只能证明是象草属该物种。
5. **C05 玉米的 245 张苗期图缺乏真实植株编号**：`identity_status=IDENTITY_UNKNOWN`，分组依据是感知哈希启发式，因此不能宣称测试集是独立植株测试，跨划分隔离只在图像层面成立。
6. **C08 百合包含 7 个种**，其中 *L. philadelphicum* 4 张、*L. grayi* 1 张超出原定的 4 个栽培种范围；如需严格口径请按 `scientific_name` 过滤。
7. **13 张繁育阶段图（紫苏、百合、番薯）在 iNaturalist 上的 `quality_grade` 为 casual / needs_id**，物种名未经社区复核，`species_verification` 列已逐张标注。需要严格物种证据的使用者应排除这些行。
8. **C10 中 5 张薄荷图仅有记录级许可证据**（见下节），公开发布状态待定。
9. 图像分辨率、拍摄设备、光照与背景差异很大，跨类外观统计不可比。
10. **`scientific_name` 字符串格式不统一**：部分行带命名人（如 `Zea mays L.`），部分不带（`Zea mays`）。做物种聚合时需先规范化，不要直接按字符串分组。
11. 本数据集不代表十种作物的扩繁、育苗或栽培效果已经过验证；它只是公开图像的整理与许可治理结果。

## 八、发布状态与许可门禁

发布门禁对 C10 中 5 张来自 ALA 图像服务的薄荷图未通过：

- ALA 图像元数据的 `license`、`recognisedLicence`、`rights`、`rightsHolder` 均为空；
- 其 GBIF 记录（如 occurrence 6433047391）在**记录级**声明 CC BY 4.0，但 `media[].license` 为空；
- 原始平台（naturemapr）页面未检索到明确许可声明。

因此这 5 张只能算"记录级许可、图像级未证实"。ALA 图像门户的许可分类只有"已识别许可 / 未识别许可"两类，未提供"无独立许可即沿用记录许可"的条款，无法据此补上图像级依据。

当前状态：

| 项目 | 状态 |
| --- | --- |
| 仓库文档与元数据 | 已发布到 `main` |
| Release `v1.0.0` | 已创建，**Draft（未公开）** |
| ZIP 附件 | 已上传，1,265,873,714 字节 |
| GitHub 侧 SHA-256 摘要 | `926c6a66…4afce`，与本地一致 |
| 公开发布 | **暂停，等待许可决策** |

待定方案：取得 ALA / naturemapr 或拍摄者的图像级授权后按现状公开（1,579 张）；或剔除这 5 张另出 v1.0.1（1,574 张，需重新计算哈希）。

## 九、引用

如使用本数据集，请引用本仓库，并按 `licenses.csv` 中的 `attribution_string` 逐图署名原始作者与来源平台。

```
智育良种项目. TenCrop Dataset V1.0.0: 十种特色作物公开图像数据集. 2026.
https://github.com/CYG66/data_dingyingbei
```
