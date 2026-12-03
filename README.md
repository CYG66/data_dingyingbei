# 智育良种——十种特色作物公开图像数据集（TenCrop Dataset V1.0.1）

本仓库收录「智育良种」项目的十种特色作物图像数据集，用于作物物种识别与苗期形态相关的研究性实验。数据全部来自公开授权来源（iNaturalist 开放数据、GBIF 聚合记录、Aarhus 大学玉米幼苗公开数据等），不含自采数据，也不含人工摆拍或合成图像。

- 图片总数：**1,574 张**
- 类别数：**10**
- 划分：**Train 1,141 / Val 239 / Test 194**
- 标注与许可：逐图记录在 `dataset_info/annotations.csv`、`dataset_info/licenses.csv`
- 数据包：通过 [Release v1.0.1](../../releases/tag/v1.0.1) 提供，单个 ZIP，约 1.18 GB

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
| C10 | 薄荷 | *Mentha* spp.（4 种） | 134 |

类别编号 C01–C10 与 `label` 字段的 0–9 一一对应，顺序即上表顺序。

## 二、数据划分

| 划分 | 图片数 | 说明 |
| --- | --- | --- |
| train | 1,141 | 含全部新增的玉米苗期图与繁育阶段图 |
| val | 239 | 与 train 按观测/植株分组隔离 |
| test | 194 | 仅由早期冻结的评估子集构成，无新增图片 |

划分以 `plant_group`（观测或植株分组）为单位隔离，同一观测的多张连拍不会跨 train/test 出现，避免同株泄漏。

## 三、v1.0.1 变更

从 v1.0.0（1,579 张）中剔除 5 张 C10 薄荷图：ALA 图像元数据的 `license`、`recognisedLicence`、`rights`、`rightsHolder` 全为空，仅有 GBIF 记录级 CC BY 4.0，且 `media[].license` 为空、原始平台无许可声明。图像级授权无法证实，故不纳入公开发布包。

影响：总数 1,579 → 1,574；C10 139 → 134；train −3、test −2。这 5 张在 `dataset_info/licenses.csv` 中保留记录并标 `in_package=NO`，原因写入 `dataset_info/class_statistics.csv` 与构建报告。

## 四、仓库内容

```
dataset_info/
  annotations.csv          逐图标注主表（1,574 行，含类别、阶段、身份、许可、划分）
  licenses.csv             逐图许可索引（1,724 行，含包外 150 条）
  class_statistics.csv     逐作物统计：数量、划分、许可、排除原因
  license_summary.csv      许可分层汇总
  license_totals.json      许可三类合计
  dataset_manifest.sha256  包内 1,605 个文件的 SHA-256
  dataset_structure.md     包内结构与字段说明
  quality_report.md        v1.0.1 质量与验收报告（12/12 PASS）
  acceptance.csv           验收逐项结果
scripts/
  verify_dataset.py        校验 ZIP：哈希、条目数、图片数、标注一致性
  verify_v101.py           重跑 v1.0.1 的 12 项验收
  read_dataset.py          读取标注与划分的最小示例
  license_audit.py         从 licenses.csv 重算许可统计并与 totals 对账
```

## 五、下载

数据包作为 Release 附件发布：`TenCrop_Dataset_Final_v1.0.1.zip`

- 大小：1,263,090,305 字节（1,204.6 MiB）
- SHA-256：`e18b1af4b257f938e94d0e55fb8017d553b0372b2becb260db4ffe4ad3a0623a`
- ZIP 条目：1,606（图像 1,574 张，其余为标注、许可、报告与脚本）
- 下载地址：https://github.com/CYG66/data_dingyingbei/releases/download/v1.0.1/TenCrop_Dataset_Final_v1.0.1.zip

下载后先核对哈希，再跑完整性校验：

```bash
sha256sum TenCrop_Dataset_Final_v1.0.1.zip
# Windows PowerShell
Get-FileHash TenCrop_Dataset_Final_v1.0.1.zip -Algorithm SHA256

python scripts/verify_dataset.py --zip /path/to/TenCrop_Dataset_Final_v1.0.1.zip
```

## 六、使用说明

解压后顶层目录为 `TenCrop_Dataset_v1.0.1/`，图像位于 `images/C01 … images/C10`，文件名与 `annotations.csv` 的 `file_path` 一致。

```python
import csv
rows = list(csv.DictReader(open("annotations.csv", encoding="utf-8")))
train = [r for r in rows if r["split"] == "train"]
print(len(rows), len(train))          # 1574 1141
print(rows[0]["file_path"], rows[0]["label"])
```

最小训练用法：以 `file_path` 读图，`label`（0–9）为类别，按 `split` 切分。图像尺寸不统一，建议统一缩放后再送入模型。

注意：

- `label` 是类别编号，不是生理状态。
- `growth_stage`、`health_label` 是来源记录中客观存在的标注，不是推断值；`UNKNOWN` 表示来源没有该信息。
- 不要按 `plant_group` 之外的方式重新随机划分，否则可能引入同株泄漏。

## 七、许可

混合许可，不存在可覆盖全集的单一许可证。

| 许可 | 张数 | 再分发 | 商用 | 义务 |
| --- | --- | --- | --- | --- |
| CC0 1.0 | 48 | 允许 | 允许 | 无 |
| CC BY 4.0 | 86 | 允许 | 允许 | 署名 |
| CC BY-SA 4.0 | 249 | 允许 | 允许（须相同方式共享） | 署名 + SA |
| CC BY-NC 4.0 | 1,178 | 允许 | **禁止** | 署名 + 非商业 |
| CC BY-NC-SA 4.0 | 13 | 允许 | **禁止** | 署名 + 非商业 + SA |

汇总：可直接商用 **134** 张、需相同方式共享 **249** 张、仅限非商业 **1,191** 张，合计 1,574。另有 150 条包外记录（含 21 张 ND）只保留元数据。

逐图许可、署名串、权利人、证据地址见 `dataset_info/licenses.csv`；政策见 [`LICENSE_NOTICE.md`](LICENSE_NOTICE.md)。

- 图片版权归各原拍摄者或发布机构所有，本仓库不主张任何图片著作权。
- 使用任何一张图片，都要按该行履行署名（及 SA / NC）义务。
- **不得将本数据集整体再许可为 MIT、Apache-2.0、CC0 或任何单一许可。**
- 商业使用前按 `licenses.csv` 过滤 `commercial` 列，仅保留 `YES` / `YES_SHAREALIKE`。

## 八、局限性与已知问题

1. **C01 巴西人参只有 2 张**，按类指标无统计意义，报告应单独说明或排除。
2. **大部分图像不具备经核实的苗期标签**：1,574 张中仅 251 张有来源记录支持的 SEEDLING 标注，其余 1,316 张阶段为 `UNKNOWN`。不能把成熟植株照片当作幼苗。
3. **健康标签全部为 `UNKNOWN`**，数据集没有任何"健康/病害"标注，不得据此宣称病害识别能力。
4. **C07 红象草只有物种级证据**：147 张全为 *Cenchrus purpureus*，`cultivar` 一律 `UNKNOWN`，不能称"红象草"品种。
5. **C05 玉米的 245 张苗期图缺乏真实植株编号**：`identity_status=IDENTITY_UNKNOWN`，分组基于感知哈希启发式，不能宣称独立植株测试。
6. **C08 百合包含 7 个种**，*L. philadelphicum* 4 张、*L. grayi* 1 张超出原定 4 个栽培种范围。
7. **13 张繁育阶段图（紫苏、百合、番薯）在 iNaturalist 为 casual / needs_id**，物种未经社区复核，`species_verification` 列已逐张标注。
8. **`scientific_name` 格式不统一**（部分带命名人），聚合前需规范化。
9. 图像分辨率、设备、光照与背景差异大，跨类外观不可比。
10. 本数据集不代表十种作物的扩繁、育苗或栽培效果已经过验证。

## 九、引用

```
智育良种项目. TenCrop Dataset V1.0.1: 十种特色作物公开图像数据集. 2026.
https://github.com/CYG66/data_dingyingbei
```
