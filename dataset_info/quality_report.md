# v1.0.1 质量与验收报告

版本：v1.0.1
基线：v1.0.0（1,579 张）
变更：剔除 5 张图像级许可无法核实的 C10 薄荷图
验收：**12 / 12 PASS**

## 1. 最终规模

| 项目 | v1.0.0 | v1.0.1 |
| --- | --- | --- |
| 图片 | 1,579 | **1,574** |
| train | 1,144 | 1,141 |
| val | 239 | 239 |
| test | 196 | 194 |
| 类别 | 10 | 10 |
| 图像字节 | 1,263,011,417 | 1,262,388,098 |
| 包外记录 | 145 | 150 |

逐类：C01 2、C02 148、C03 144、C04 150、C05 393、C06 150、C07 147、C08 154、C09 152、C10 134。

## 2. 剔除的 5 张

| image_id | 原划分 | 原因 |
| --- | --- | --- |
| C10-1d2ab769be | train | ALA 图像级许可为空，仅 GBIF 记录级 CC BY 4.0 |
| C10-1e34c64339 | train | 同上 |
| C10-4a404c7278 | test | 同上 |
| C10-9ecf47a084 | train | 同上 |
| C10-d1d479dd73 | test | 同上 |

处理：文件移出包体；`annotations.csv` 不含这些行；`licenses.csv` 保留 5 行且 `in_package=NO`；`metadata/excluded.csv` 新增 5 条 `layer=license` 记录；`metadata/reconciliation.csv` 对应行改为 `EXCLUDED`。

## 3. 许可闭合

| 层级 | 张数 |
| --- | --- |
| 可直接商用（CC0 48 + CC BY 86） | 134 |
| 需相同方式共享（CC BY-SA 249） | 249 |
| 仅限非商业（CC BY-NC 1,178 + CC BY-NC-SA 13） | 1,191 |
| 合计 | 1,574 |

包内无 `UNVERIFIED` / `NOT_VERIFIABLE` 许可记录（V08 PASS）。

## 4. 验收明细

| 检查 | 项目 | 结果 | 证据 |
| --- | --- | --- | --- |
| V01 | 十个类别目录与标注计数一致 | PASS | C01 2 … C10 134 |
| V02 | 图像存在、可解码、SHA-256 与标注一致 | PASS | hash_bad=0 decode_bad=0 |
| V03 | 无精确重复 | PASS | dup_groups=0 |
| V04 | plant_group 不跨划分 | PASS | 1,091 组，泄漏 0 |
| V05 | 划分清单与标注一致 | PASS | 1141/239/194 |
| V06 | 许可三层闭合 | PASS | 134/249/1,191 |
| V07 | 5 张已移出并标记 | PASS | 文件不存在、标注无行、许可 5 行标 NO |
| V08 | 无未核实许可 | PASS | bad=0 |
| V09 | manifest 覆盖且哈希正确 | PASS | 1,602 条，bad=0 |
| V10 | test 仅来自旧冻结子集 | PASS | 194 张全部 V1.1_POOL_RESEARCH |
| V11 | v1.0.0 包未被改动 | PASS | 926c6a66… 保持原值 |
| V12 | 健康标签全 UNKNOWN、无伪造阶段 | PASS | health=UNKNOWN 1,574 |

明细见 `reports/acceptance.csv`。

## 5. 未改变的事实

- 阶段分布：SEEDLING 251、BULB_SPROUT 4、CUTTING 1、ROOTED_CUTTING 1、SEED_GERMINATION 1、UNKNOWN 1,316。
- 身份：OBSERVATION_LEVEL 1,329、IDENTITY_UNKNOWN 245（C05）。
- 无任何株高、叶面积、生物量、环境序列字段。
- 未重新标注、未修改任何图片内容、未调整类别定义。

## 6. 仍需注意

- C01 仅 2 张。
- C05 的 245 张苗期图无真实植株编号，跨划分隔离仅为图像级。
- C08 含 7 个种。
- 13 张繁育阶段图为 iNaturalist casual / needs_id。
