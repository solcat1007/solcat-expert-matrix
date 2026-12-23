# SOLCAT 专家系统矩阵（Expert Matrix）

> **唯一权威母版**：本仓库收拢 SOLCAT 全部领域专家系统的知识库、推理内核、案例资料库与命令行工具。
> 后续定时任务以本矩阵为源进行扩充与质量验收，再**分发复制**到各独立 `*-expert` 仓库，保证全局一致。

## 规模总览

| 指标 | 数值 |
| :--- | ---: |
| 专家系统数量 | **39** |
| 产生式规则总数 | **975** |
| 案例资料库总量 | **166,000** |
| 已达 1 万条阶段目标 | **4 / 39** |
| 资料库阶梯目标 | 3,600 → 1 万 → 10 万 → 20 万 |
| 共享推理内核 | `kernel/engine.js`（MD5 `ae204bb4c610a4d6d6c82f3b742c7f1c`） |

所有专家共用同一套 SOLCAT 推理内核：**正向链 / 反向链推理、MYCIN 确信度因子（CF，0.6–0.99）、优先级冲突消解、解释追踪、专属彩蛋与科普免责声明**。

## 目录结构

```
solcat-expert-matrix/
├── README.md             # 本文件：矩阵总览与领域索引
├── matrix.json           # 机器可读清单（规则数、案例数、文件 SHA256、分片清单）
├── kernel/               # 共享推理内核基准（engine.js + core.py）
├── experts/<slug>/       # 39 个专家系统完整实质文件（kb.json/kb.py/engine.js/cli.py/cases.json…）
└── tools/
    ├── sync_matrix.py    # 分发器：矩阵 → 各独立 *-expert 仓库（增量、按 SHA 比对）
    └── verify_matrix.py  # 高质量验收：内核一致性、清单校验、CF 校验、cli.py --demo 实测
```

## 专家系统索引

| 领域目录 | 专家系统名称 | 规则数 | 案例数 | 独立分发仓库 |
| :--- | :--- | ---: | ---: | :--- |
| [aquarium](experts/aquarium/) | 水族箱生态诊断专家系统 | 22 | 3,600 | [aquarium-expert](https://github.com/solcat1007/aquarium-expert) |
| [astronomy](experts/astronomy/) | 天文观测诊断专家系统 | 26 | 3,600 | [astronomy-expert](https://github.com/solcat1007/astronomy-expert) |
| [baking](experts/baking/) | 烘焙翻车诊断专家系统 | 22 | 3,600 | [baking-expert](https://github.com/solcat1007/baking-expert) |
| [beer](experts/beer/) | 精酿啤酒品鉴诊断专家系统 | 22 | 10,000 | [beer-expert](https://github.com/solcat1007/beer-expert) |
| [camping](experts/camping/) | 露营装备与故障研判专家系统 | 22 | 3,600 | [camping-expert](https://github.com/solcat1007/camping-expert) |
| [car](experts/car/) | 汽车故障诊断专家系统 | 32 | 3,600 | [car-expert](https://github.com/solcat1007/car-expert) |
| [career](experts/career/) | IT 职业规划专家系统 | 27 | 3,600 | [career-expert](https://github.com/solcat1007/career-expert) |
| [chef](experts/chef/) | 智能菜谱搭配专家系统 | 28 | 3,600 | [chef-expert](https://github.com/solcat1007/chef-expert) |
| [chess](experts/chess/) | 国际象棋局面诊断专家系统 | 28 | 3,600 | [chess-expert](https://github.com/solcat1007/chess-expert) |
| [cocktail](experts/cocktail/) | 鸡尾酒调制与配方诊断专家系统 | 22 | 3,600 | [cocktail-expert](https://github.com/solcat1007/cocktail-expert) |
| [coffee](experts/coffee/) | 咖啡冲煮诊断专家系统 | 26 | 3,600 | [coffee-expert](https://github.com/solcat1007/coffee-expert) |
| [dba](experts/dba/) | 数据库故障诊断专家系统 | 26 | 3,600 | [dba-expert](https://github.com/solcat1007/dba-expert) |
| [devops](experts/devops/) | DevOps 故障排查专家系统 | 26 | 3,600 | [devops-expert](https://github.com/solcat1007/devops-expert) |
| [emergency](experts/emergency/) | 急救处置指导专家系统 | 29 | 3,600 | [emergency-expert](https://github.com/solcat1007/emergency-expert) |
| [financial](experts/financial/) | 个人理财规划专家系统 | 28 | 3,600 | [financial-expert](https://github.com/solcat1007/financial-expert) |
| [fishing](experts/fishing/) | 钓鱼鱼情研判专家系统 | 22 | 3,600 | [fishing-expert](https://github.com/solcat1007/fishing-expert) |
| [fitness](experts/fitness/) | 健身训练专家系统 | 28 | 3,600 | [fitness-expert](https://github.com/solcat1007/fitness-expert) |
| [language](experts/language/) | 外语学习诊断专家系统 | 21 | 3,600 | [language-expert](https://github.com/solcat1007/language-expert) |
| [legal](experts/legal/) | 法律咨询专家系统 | 29 | 3,600 | [legal-expert](https://github.com/solcat1007/legal-expert) |
| [logic-puzzle](experts/logic-puzzle/) | 骑士与骗子 | 21 | 3,600 | [logic-puzzle-expert](https://github.com/solcat1007/logic-puzzle-expert) |
| [med](experts/med/) | 常见症状问诊专家系统 | 26 | 3,600 | [med-expert](https://github.com/solcat1007/med-expert) |
| [music](experts/music/) | 音乐学习诊断专家系统 | 26 | 10,000 | [music-expert](https://github.com/solcat1007/music-expert) |
| [network](experts/network/) | 网络故障诊断专家系统 | 26 | 3,600 | [network-expert](https://github.com/solcat1007/network-expert) |
| [nutrition](experts/nutrition/) | 营养膳食诊断专家系统 | 26 | 3,600 | [nutrition-expert](https://github.com/solcat1007/nutrition-expert) |
| [pc-build](experts/pc-build/) | 电脑装机兼容性诊断专家系统 | 22 | 3,600 | [pc-build-expert](https://github.com/solcat1007/pc-build-expert) |
| [perfume](experts/perfume/) | 香水选香与香调诊断专家系统 | 22 | 3,600 | [perfume-expert](https://github.com/solcat1007/perfume-expert) |
| [pet](experts/pet/) | 宠物健康问诊专家系统（猫狗） | 26 | 3,600 | [pet-expert](https://github.com/solcat1007/pet-expert) |
| [photo](experts/photo/) | 摄影参数诊断专家系统 | 27 | 10,000 | [photo-expert](https://github.com/solcat1007/photo-expert) |
| [plant](experts/plant/) | 植物病虫害诊断专家系统 | 26 | 3,600 | [plant-expert](https://github.com/solcat1007/plant-expert) |
| [prompt](experts/prompt/) | AI 提示词工程诊断专家系统 | 22 | 3,600 | [prompt-expert](https://github.com/solcat1007/prompt-expert) |
| [psychology](experts/psychology/) | 心理调适专家系统 | 27 | 3,600 | [psychology-expert](https://github.com/solcat1007/psychology-expert) |
| [sec](experts/sec/) | 网络安全事件研判专家系统 | 25 | 3,600 | [sec-expert](https://github.com/solcat1007/sec-expert) |
| [skincare](experts/skincare/) | 护肤与皮肤问题诊断专家系统 | 22 | 3,600 | [skincare-expert](https://github.com/solcat1007/skincare-expert) |
| [sleep](experts/sleep/) | 睡眠质量诊断专家系统 | 22 | 10,000 | [sleep-expert](https://github.com/solcat1007/sleep-expert) |
| [study](experts/study/) | 学习方法诊断专家系统 | 27 | 3,600 | [study-expert](https://github.com/solcat1007/study-expert) |
| [tea](experts/tea/) | 茶叶冲泡诊断专家系统 | 26 | 3,600 | [tea-expert](https://github.com/solcat1007/tea-expert) |
| [watch](experts/watch/) | 腕表选购与养护诊断专家系统 | 22 | 3,600 | [watch-expert](https://github.com/solcat1007/watch-expert) |
| [weather](experts/weather/) | 天气现象研判专家系统 | 26 | 3,600 | [weather-expert](https://github.com/solcat1007/weather-expert) |
| [wine](experts/wine/) | 葡萄酒品鉴与侍酒诊断专家系统 | 22 | 3,600 | [wine-expert](https://github.com/solcat1007/wine-expert) |

## 分发与同步机制

矩阵是**源**，各 `*-expert` 独立仓库是**分发副本**。定时任务只修改矩阵，再执行分发：

```bash
export GH_TOKEN=<your_token>
python3 tools/verify_matrix.py          # 1. 高质量验收（全部通过才分发）
python3 tools/sync_matrix.py            # 2. 全矩阵分发复制（按 git blob SHA 增量）
python3 tools/sync_matrix.py --only med # 3. 只分发单个领域
python3 tools/sync_matrix.py --check    # 4. 只校验差异，不写入
```

分发器只推送实质文件（白名单：`kb.json`、`kb.py`、`engine.js`、`cli.py`、`cases.json`、`cases-XX.json`、`README.md`、`LICENSE`、`PROJECT_DNA.md`、`engine/*.py` 等），**严禁**生成或恢复网站前端文件（`index.html`、`cases.js`、`cases-view.js`、`manifest.webmanifest`、`sw.js`、`icon.svg`、`css/`、`js/`），**严禁**部署线上体验站点或 GitHub Pages。

## 扩充流程（定时任务遵循）

1. 先读个人主页 README，确认定位与品牌调性一致。
2. 扩充矩阵内 `experts/<slug>/` 的规则与案例资料库，或按同一结构新增领域目录；超过 20,000 条案例时按 `cases-XX.json` 分片（单片 ≤ 2 万条、< 100MB）。
3. 更新 `matrix.json` 的统计与文件 SHA256 清单。
4. 运行 `tools/verify_matrix.py` 全量验收：内核 md5 一致、规则 CF 0.6–0.99、案例 total 与分片之和一致、无网站文件、`cli.py --demo` 本地推理输出置信度与依据。
5. 验收通过后运行 `tools/sync_matrix.py` 分发复制到各独立仓库，并核对远程 sha 一致。

> 以上均为科普 / 教学演示项目，不构成医疗、法律、金融、安全、维修或职业方面的专业建议。
