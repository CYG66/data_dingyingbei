# 许可与署名声明 / License Notice

本文件说明「智育良种——十作物公开图像数据集」（TenCrop Dataset）的许可结构。**它不是数据集的许可证**：本数据集没有、也不能有覆盖全集的单一许可证。

## 1. 图片版权归属

数据包中的每一张图片，著作权归其原始拍摄者或原始发布机构所有。本仓库与本项目不主张任何图片的著作权，只做收集、整理、去重、标注与许可核对。

使用任何一张图片，都必须遵守该图在 `dataset_info/licenses.csv` 中对应行记录的许可条款。该表逐图给出：

| 字段 | 含义 |
| --- | --- |
| `license_code` / `license_name` / `license_url` | 许可标识与原文地址 |
| `redistribution` | 允许的再分发类型（YES / YES_SHAREALIKE / YES_NONCOMMERCIAL / NO） |
| `commercial` | 是否允许商业使用（YES / YES_SHAREALIKE / NO） |
| `attribution_string` | 应当原样保留的署名串 |
| `rights_holder` / `publisher` | 权利人与发布平台 |
| `evidence_level` / `license_verification` / `evidence_url` | 许可证据等级与证据地址 |
| `in_package` | 该图是否在 ZIP 包内（NO 为仅保留元数据的排除项） |

## 2. 许可分层

| 许可 | 张数 | 再分发 | 商用 | 主要义务 |
| --- | --- | --- | --- | --- |
| CC0 1.0 | 48 | 允许 | 允许 | 无（署名仍被感谢） |
| CC BY 4.0 | 91 | 允许 | 允许 | 署名、标注修改 |
| CC BY-SA 4.0 | 249 | 允许 | 允许 | 署名 + 相同方式共享 |
| CC BY-NC 4.0 | 1,178 | 允许 | **禁止** | 署名 + 非商业 |
| CC BY-NC-SA 4.0 | 13 | 允许 | **禁止** | 署名 + 非商业 + 相同方式共享 |

合计 1,579 张。另有 21 张 ND（禁止演绎）许可图片未进入数据包，仅保留元数据。

## 3. 使用规则

1. **署名**：再分发或公开展示时，保留 `attribution_string` 原文，并注明来源平台与许可名称及链接。
2. **相同方式共享（SA）**：249 张 CC BY-SA 图片，若对其作修改、裁剪、再混合并对外发布，衍生作品须以相同许可发布。仅用于内部训练、评估不触发 SA 的对外发布义务；对外发布模型或衍生图像时须自行评估。
3. **非商业（NC）**：1,191 张 NC 图片**不得用于商业目的**，包括付费产品、商业模型服务、商业数据转售。学术研究、教学与非营利用途可用。
4. **不得整体再许可**：不得将本数据集整体声明为 MIT、Apache-2.0、CC0、CC BY 或任何单一许可。允许的表述是"混合许可数据集，逐图许可见 licenses.csv"。
5. **不得移除署名**：裁剪、缩放、增强后仍须保留署名信息。

## 4. 需要特别注意的两处证据边界

**玉米（C05，245 张，CC BY-SA）**：发布方 Aarhus 大学页面原文为 "The images and annotations are distributed under the Creative Commons BY-SA license"，**未写版本号**。4.0 版本取自 Hugging Face 数据卡（`license: cc-by-sa-4.0`）与 Kaggle 镜像声明。引用时不得声称"发布方明确写明 4.0"。

**薄荷（C10，5 张，ALA 来源）**：ALA 图像元数据 `license`、`recognisedLicence`、`rights`、`rightsHolder` 全为空；对应 GBIF 记录在记录级声明 CC BY 4.0，但 `media[].license` 为空；原始平台页面未见明确许可声明。故这 5 张仅为**记录级许可证据**，图像级未证实。在完成补充核实前，不得将其作为"授权充分"的素材对外发布。当前发布状态见 `RELEASE_NOTES.md`。

## 5. 代码许可

`scripts/` 下的校验与读取脚本为本项目原创代码，采用 MIT 许可，可自由使用与修改。**该 MIT 许可仅适用于代码，不适用于任何图片或标注数据。**

## 6. 移除请求

如你是某张图片的权利人，认为其收录或再分发超出授权范围，请在本仓库提交 Issue 并注明 `image_id`，我们将在核实后从数据包与索引中移除，并发布新版本。
