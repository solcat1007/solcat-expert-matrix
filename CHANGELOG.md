# CHANGELOG · SOLCAT 专家系统矩阵

## 2026-12-26 · 资料库阶梯扩充与质量门禁加固（每周自主开发）

- **资料库阶梯扩充（3,600 → 10,000）**：`coffee`、`network`、`dba`、`plant` 四个领域各由 3,600 条扩至 10,000 条，合计新增 25,600 条结构化教学案例；矩阵总量 182,400 → **208,000** 条，达到 1 万条阶段目标的专家 6/40 → **10/40**。
- **许可证与基础文件补齐**：为 `beer`、`bicycle`、`pc-build`、`perfume`、`sleep`、`watch` 六个领域补齐缺失的 `LICENSE`（MIT）与 `.gitignore`，消除许可证声明缺口。
- **工具链入库**：新增 `corpus/gen_corpus.py`（支持 `CASES_TARGET` 环境变量、>20,000 条自动分片、确定性输出、不生成前端文件）与 `corpus/domain_config.py`；`tools/push_matrix.py` 同步推送 corpus 工具链。
- **验收门禁加固**：`tools/verify_matrix.py` 新增必备文件检查（LICENSE/.gitignore）、案例条目 CF 区间/诊断依据/唯一 ID 校验、分片条数校验与 corpus 工具链存在性检查。
- **清单与文档同步**：`matrix.json` 全量重算文件 SHA256/大小与案例总数；`README.md` 更新规模统计、领域索引与扩充约定。
- **合规**：仅在矩阵 `experts/<slug>/` 内写入实质文件，未新增网站前端文件，未重建独立专家仓库，未执行发布或部署。
