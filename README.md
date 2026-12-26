# SOLCAT 专家系统矩阵（Expert Matrix）

[![CI](https://github.com/solcat1007/solcat-expert-matrix/actions/workflows/ci.yml/badge.svg)](https://github.com/solcat1007/solcat-expert-matrix/actions/workflows/ci.yml)
![Experts](https://img.shields.io/badge/experts-41-0f766e)
![Rules](https://img.shields.io/badge/rules-1231-2563eb)
![Cases](https://img.shields.io/badge/cases-410000-b45309)
![License](https://img.shields.io/badge/license-MIT-green)

> **唯一权威仓库**：账号大归类后，本仓库收拢 SOLCAT 全部 **41 个领域专家系统** 的知识库、推理内核、案例资料库与命令行工具。原独立 `*-expert` 仓库已归档合并至 `experts/<slug>/` 并停止单独分发。

## 规模总览

| 指标 | 数值 |
| :--- | ---: |
| 专家系统数量 | **41** |
| 产生式规则总数 | **1,231** |
| 案例资料库总量 | **410,000** |
| 已达 1 万条阶段目标 | **41 / 41**（`aquarium` / `astronomy` / `baking` / `beer` / `bicycle` / `camping` / `car` / `career` / `chef` / `chess` / `cocktail` / `coffee` / `dba` / `devops` / `drone` / `emergency` / `financial` / `fishing` / `fitness` / `language` / `legal` / `logic-puzzle` / `med` / `music` / `network` / `nutrition` / `pc-build` / `perfume` / `pet` / `photo` / `plant` / `prompt` / `psychology` / `sec` / `skincare` / `sleep` / `study` / `tea` / `watch` / `weather` / `wine`） |
| 资料库阶梯目标 | 3,600 → 1 万 → 10 万 → 20 万 |
| 共享推理内核 | `kernel/engine.js`（MD5 `ae204bb4c610a4d6d6c82f3b742c7f1c`） |

所有专家共用同一套 SOLCAT 推理内核：**正向链 / 反向链推理、MYCIN 确信度因子（CF，0.6–0.99）、优先级冲突消解、解释追踪、专属彩蛋与科普免责声明**。

## 目录结构

```
solcat-expert-matrix/
├── .github/workflows/ci.yml  # 自动化全矩阵验收（Python + Node.js 双端内核、静态审计、CLI 实测）
├── .gitattributes            # 强制 LF 换行符，确保跨平台 SHA256/MD5 一致
├── README.md                 # 本文件：矩阵总览与领域索引
├── CHANGELOG.md              # 矩阵版本与阶梯扩充台账
├── matrix.json               # 机器可读清单（领域分类、规则数、案例数、文件 SHA256、分片清单）
├── kernel/                   # 共享推理内核基准（engine.js + core.py）
├── corpus/                   # 案例资料库阶梯扩充工具链（CASES_TARGET，>2 万条自动分片）
│   ├── gen_corpus.py         # 确定性案例生成器，仅输出 cases.json / cases-XX.json
│   └── domain_config.py      # 41 个领域的全覆盖叙述模板与视觉配置
├── experts/<slug>/           # 41 个专家系统完整实质文件（kb.json/kb.py/engine.js/cli.py/cases.json…）
└── tools/
    ├── matrix_cli.py         # 矩阵统一 CLI：--list / --inspect / --demo / --run / --audit
    ├── kb_audit.py           # 产生式知识库 7 项形式化静态一致性审计器
    ├── verify_matrix.py      # 全量质量验收：内核一致性、静态审计、CLI --demo、JS 跨端实测
    ├── update_manifest.py    # 清单重算器：自动同步规则/案例数、domain 与 SHA256
    ├── push_matrix.py        # Git Data API 原子推送（含 corpus 工具链与分片）
    └── sync_matrix.py        # 只读校验器：确认独立 *-expert 仓库未被误重建
```

## 专家系统索引（41 个领域）

| 领域目录 | 专家系统名称 | 所属域 | 规则数 | 案例数 | 归档状态 |
| :--- | :--- | :--- | ---: | ---: | :--- |
| [aquarium](experts/aquarium/) | 水族箱生态诊断专家系统 | `nature` | 27 | 10,000 | 已并入 `experts/aquarium/` |
| [astronomy](experts/astronomy/) | 天文观测诊断专家系统 | `nature` | 31 | 10,000 | 已并入 `experts/astronomy/` |
| [baking](experts/baking/) | 烘焙翻车诊断专家系统 | `food` | 27 | 10,000 | 已并入 `experts/baking/` |
| [beer](experts/beer/) | 精酿啤酒品鉴诊断专家系统 | `food` | 27 | 10,000 | 已并入 `experts/beer/` |
| [bicycle](experts/bicycle/) | 自行车故障诊断与养护专家系统 | `nature` | 28 | 10,000 | 已并入 `experts/bicycle/` |
| [camping](experts/camping/) | 露营装备与故障研判专家系统 | `nature` | 27 | 10,000 | 已并入 `experts/camping/` |
| [car](experts/car/) | 汽车故障诊断专家系统 | `tech` | 37 | 10,000 | 已并入 `experts/car/` |
| [career](experts/career/) | IT 职业规划专家系统 | `tech` | 32 | 10,000 | 已并入 `experts/career/` |
| [chef](experts/chef/) | 智能菜谱搭配专家系统 | `food` | 33 | 10,000 | 已并入 `experts/chef/` |
| [chess](experts/chess/) | 国际象棋局面诊断专家系统 | `learning` | 33 | 10,000 | 已并入 `experts/chess/` |
| [cocktail](experts/cocktail/) | 鸡尾酒调制与配方诊断专家系统 | `food` | 27 | 10,000 | 已并入 `experts/cocktail/` |
| [coffee](experts/coffee/) | 咖啡冲煮诊断专家系统 | `food` | 31 | 10,000 | 已并入 `experts/coffee/` |
| [dba](experts/dba/) | 数据库故障诊断专家系统 | `tech` | 31 | 10,000 | 已并入 `experts/dba/` |
| [devops](experts/devops/) | DevOps 故障排查专家系统 | `tech` | 36 | 10,000 | 已并入 `experts/devops/` |
| [drone](experts/drone/) | 无人机飞行与故障诊断专家系统 | `tech` | 28 | 10,000 | 已并入 `experts/drone/` |
| [emergency](experts/emergency/) | 急救处置指导专家系统 | `health` | 34 | 10,000 | 已并入 `experts/emergency/` |
| [financial](experts/financial/) | 个人理财规划专家系统 | `learning` | 33 | 10,000 | 已并入 `experts/financial/` |
| [fishing](experts/fishing/) | 钓鱼鱼情研判专家系统 | `nature` | 27 | 10,000 | 已并入 `experts/fishing/` |
| [fitness](experts/fitness/) | 健身训练专家系统 | `health` | 33 | 10,000 | 已并入 `experts/fitness/` |
| [language](experts/language/) | 外语学习诊断专家系统 | `learning` | 26 | 10,000 | 已并入 `experts/language/` |
| [legal](experts/legal/) | 法律咨询专家系统 | `learning` | 34 | 10,000 | 已并入 `experts/legal/` |
| [logic-puzzle](experts/logic-puzzle/) | 骑士与骗子 | `learning` | 26 | 10,000 | 已并入 `experts/logic-puzzle/` |
| [med](experts/med/) | 常见症状问诊专家系统 | `health` | 31 | 10,000 | 已并入 `experts/med/` |
| [music](experts/music/) | 音乐学习诊断专家系统 | `learning` | 31 | 10,000 | 已并入 `experts/music/` |
| [network](experts/network/) | 网络故障诊断专家系统 | `tech` | 31 | 10,000 | 已并入 `experts/network/` |
| [nutrition](experts/nutrition/) | 营养膳食诊断专家系统 | `health` | 31 | 10,000 | 已并入 `experts/nutrition/` |
| [pc-build](experts/pc-build/) | 电脑装机兼容性诊断专家系统 | `tech` | 27 | 10,000 | 已并入 `experts/pc-build/` |
| [perfume](experts/perfume/) | 香水选香与香调诊断专家系统 | `food` | 27 | 10,000 | 已并入 `experts/perfume/` |
| [pet](experts/pet/) | 宠物健康问诊专家系统（猫狗） | `health` | 31 | 10,000 | 已并入 `experts/pet/` |
| [photo](experts/photo/) | 摄影参数诊断专家系统 | `learning` | 32 | 10,000 | 已并入 `experts/photo/` |
| [plant](experts/plant/) | 植物病虫害诊断专家系统 | `nature` | 31 | 10,000 | 已并入 `experts/plant/` |
| [prompt](experts/prompt/) | AI 提示词工程诊断专家系统 | `tech` | 27 | 10,000 | 已并入 `experts/prompt/` |
| [psychology](experts/psychology/) | 心理调适专家系统 | `health` | 32 | 10,000 | 已并入 `experts/psychology/` |
| [sec](experts/sec/) | 网络安全事件研判专家系统 | `tech` | 30 | 10,000 | 已并入 `experts/sec/` |
| [skincare](experts/skincare/) | 护肤与皮肤问题诊断专家系统 | `health` | 27 | 10,000 | 已并入 `experts/skincare/` |
| [sleep](experts/sleep/) | 睡眠质量诊断专家系统 | `health` | 27 | 10,000 | 已并入 `experts/sleep/` |
| [study](experts/study/) | 学习方法诊断专家系统 | `learning` | 32 | 10,000 | 已并入 `experts/study/` |
| [tea](experts/tea/) | 茶叶冲泡诊断专家系统 | `food` | 31 | 10,000 | 已并入 `experts/tea/` |
| [watch](experts/watch/) | 腕表选购与养护诊断专家系统 | `tech` | 27 | 10,000 | 已并入 `experts/watch/` |
| [weather](experts/weather/) | 天气现象研判专家系统 | `nature` | 31 | 10,000 | 已并入 `experts/weather/` |
| [wine](experts/wine/) | 葡萄酒品鉴与侍酒诊断专家系统 | `food` | 27 | 10,000 | 已并入 `experts/wine/` |

## 快速体验与质量验收

```bash
# 矩阵统一入口：列出全部 41 领域 / 查看事实结构 / 推理 / 静态审计
python tools/matrix_cli.py --list
python tools/matrix_cli.py --inspect drone
python tools/matrix_cli.py --demo devops
python tools/matrix_cli.py --audit all

# 运行单个领域的本地推理演示（零依赖，41 个领域均支持 --demo）
cd experts/devops && python cli.py --demo

# 执行全矩阵 41 领域完整质量验收（内核一致性、SHA256、静态审计、CLI --demo、Python/JS 双端推理实测）
python tools/verify_matrix.py --require-node
```

## 扩充与维护约定

1. 本仓库为唯一权威母版，`experts/<slug>/` 仅维护实质文件（`kb.json`、`kb.py`、`engine.js`、`cli.py`、`cases.json`、`cases-XX.json`、`README.md`、`LICENSE`、`PROJECT_DNA.md`、`engine/core.py`），不存放前端网站资源（`index.html`、`cases.js`、`sw.js` 等）。
2. 阶梯扩充案例资料库：`CASES_TARGET=10000 python3 -B corpus/gen_corpus.py experts/<slug>`（目标 3,600 / 1 万 / 10 万 / 20 万，生成器确定且仅输出实质数据文件，不写前端资源）。
3. 每次扩充规则或案例后同步更新 `matrix.json` 清单，并通过 `python3 -B tools/verify_matrix.py` 验证通过后用 `python3 tools/push_matrix.py` 原子推送矩阵母版。
4. 超过 20,000 条案例时按 `cases-XX.json` 分片（单片 ≤ 2 万条、< 100MB），`push_matrix.py` 自动推送分片。

> 以上均为科普 / 教学演示项目，不构成医疗、法律、金融、安全、维修或职业方面的专业建议。
