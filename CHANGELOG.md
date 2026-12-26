# CHANGELOG · SOLCAT 专家系统矩阵

## 2026-12-26 · Wave 2 餐饮与风味域（8 领域）深度扩充与 1 万条案例达成

- **知识库深化（+40 条规则，全 8 域具备 2 阶 / 3 阶多跳推导链）**：为 `baking`（22→27，链深 3）、`beer`（22→27，链深 2）、`chef`（28→33，链深 3）、`cocktail`（22→27，链深 2）、`coffee`（26→31，链深 2）、`perfume`（22→27，链深 2）、`tea`（26→31，链深 2）、`wine`（22→27，链深 2）各新增 5 条领域规则，全部通过 7 项静态形式化审计（0 ERROR / 0 WARN）。
- **案例资料库扩充（3,600 → 10,000）**：`baking`、`chef`、`cocktail`、`perfume`、`tea`、`wine` 升至 10,000 条，`beer`、`coffee` 基于新规则库重派生 10,000 条（餐饮与风味域 8 / 8 全部达标）；优化 `corpus/gen_corpus.py` 对 `in` 操作符与多跳前件的自然叙述生成。
- **矩阵规模**：41 个专家、1,101 条规则、288,400 条案例（22 / 41 领域达到 10,000 条）。

## 2026-12-26 · Wave 1 自然与生态域（7 领域）深度扩充与 1 万条案例达成

- **知识库深化（+35 条规则，引入 2 阶 / 3 阶多跳推导链）**：为 `aquarium`（22→27，链深 3）、`astronomy`（26→31，链深 3）、`bicycle`（23→28，链深 2）、`camping`（22→27，链深 3）、`fishing`（22→27，链深 2）、`plant`（26→31，链深 3）、`weather`（26→31，链深 2）各新增 5 条领域规则（含跨规则中间结论消费的多跳推理），全 7 域通过 7 项形式化静态审计（0 ERROR / 0 WARN）。
- **案例资料库扩充（3,600 → 10,000）**：`aquarium`、`astronomy`、`camping`、`fishing`、`weather` 五个领域由 3,600 条扩至 10,000 条，`bicycle`、`plant` 基于新规则库重新派生 10,000 条（自然与生态域 7 / 7 全部达标）；修复 `corpus/gen_corpus.py` 年龄/时长区间边界裁剪及多跳前置条件文本格式。
- **矩阵规模**：41 个专家、1,061 条规则、250,000 条案例（16 / 41 领域达到 10,000 条）。

## 2026-12-26 · 全矩阵工程化完善（统一 CLI / 41 域覆盖 / 跨端 CI / 文档对齐）

- **全 41 领域 `cli.py --demo` 统一就绪**：补全 `car`、`career`、`chef`、`emergency`、`logic-puzzle`、`pet`、`psychology`、`study` 8 个领域的 `--demo` 无交互演示分支，并移除 `cli.py` 启动/退出时自动覆写 `kb.json` 的副作用。
- **矩阵统一命令行工具**：新增 `tools/matrix_cli.py`（支持 `--list` / `--inspect` / `--demo` / `--run` / `--backward` / `--audit` / `--json`）与共享静态审计模块 `tools/kb_audit.py`（41 个知识库 0 ERROR / 0 WARN）。
- **语料模板与元数据 100% 覆盖**：`corpus/domain_config.py` 补全此前缺失的 14 个领域配置（27 → 41 全覆盖）；`matrix.json` 补全全部 41 个专家的 `domain` 分类字段，新增 `tools/update_manifest.py` 自动重算清单。
- **跨端验收与换行符规范**：升级 `tools/verify_matrix.py` 与 `.github/workflows/ci.yml`，在原有校验基础上新增 7 项 KB 静态审计、`core.py` 内核一致、`kb.py`/`kb.json` 规则数一致、`cli.py --demo` 全量实测及 Node.js `kernel/engine.js` 双端对拍验证；新增 `.gitattributes` 统一 LF 换行符。
- **文档去重与对齐**：清理 38 个专家子目录 `README.md` 残留的已下线前端站点说明，并同步 `coffee` / `dba` / `network` / `plant` 等领域的 `10,000` 案例数与 `photo` 规则数。

## 2026-12-26 · 新增无人机专家系统（每日矩阵丰富）

- **新建第 41 个领域专家系统**：`experts/drone/`「无人机飞行与故障诊断专家系统」，22 条真实产生式规则 + 1 条专属彩蛋规则（`SOLCAT-DRONE-2K26` / 口令 `solcat飞行`），覆盖电池供电、动力系统、导航飞控、链路通信、航线气象、影像与点检六大链路。
- **案例资料库按当前阶梯目标直达 1 万条**：通过 `corpus/gen_corpus.py`（`CASES_TARGET=10000`）派生 10,000 条结构化教学案例，案例 ID、CF 与诊断依据完整，叙述唯一率 94.35%。
- **语料配置扩充**：`corpus/domain_config.py` 新增 `drone-expert` 领域叙述模板与视觉配置。
- **清单与文档同步**：`matrix.json` 更新至 41 个专家、1,026 条规则、218,000 条案例并登记全部文件 SHA256；`README.md` 同步领域索引与规模统计。
- **合规**：仅写入 `experts/drone/` 与矩阵公共实质文件，无任何网站前端文件，未新建独立专家仓库，未触碰大归类保护仓库。

## 2026-12-26 · 资料库阶梯扩充与质量门禁加固（每周自主开发）

- **资料库阶梯扩充（3,600 → 10,000）**：`coffee`、`network`、`dba`、`plant` 四个领域各由 3,600 条扩至 10,000 条，合计新增 25,600 条结构化教学案例；矩阵总量 182,400 → **208,000** 条，达到 1 万条阶段目标的专家 6/40 → **10/40**。
- **许可证与基础文件补齐**：为 `beer`、`bicycle`、`pc-build`、`perfume`、`sleep`、`watch` 六个领域补齐缺失的 `LICENSE`（MIT）与 `.gitignore`，消除许可证声明缺口。
- **工具链入库**：新增 `corpus/gen_corpus.py`（支持 `CASES_TARGET` 环境变量、>20,000 条自动分片、确定性输出、不生成前端文件）与 `corpus/domain_config.py`；`tools/push_matrix.py` 同步推送 corpus 工具链。
- **验收门禁加固**：`tools/verify_matrix.py` 新增必备文件检查（LICENSE/.gitignore）、案例条目 CF 区间/诊断依据/唯一 ID 校验、分片条数校验与 corpus 工具链存在性检查。
- **清单与文档同步**：`matrix.json` 全量重算文件 SHA256/大小与案例总数；`README.md` 更新规模统计、领域索引与扩充约定。
- **合规**：仅在矩阵 `experts/<slug>/` 内写入实质文件，未新增网站前端文件，未重建独立专家仓库，未执行发布或部署。
