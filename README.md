# SOLCAT 专家系统矩阵（Expert Matrix）

> **唯一权威仓库**：本仓库收拢 SOLCAT 全部领域专家系统的知识库、推理内核、案例资料库与命令行工具。
> 账号已完成大归类：原独立 `*-expert` 仓库已全部迁入本仓库并删除，后续定时任务只在此矩阵内扩充与验收，不再创建独立专家仓库。

## 规模总览

| 指标 | 数值 |
| :--- | ---: |
| 专家系统数量 | **40** |
| 产生式规则总数 | **998** |
| 案例资料库总量 | **176,000** |
| 已达 1 万条阶段目标 | **5 / 40** |
| 资料库阶梯目标 | 3,600 → 1 万 → 10 万 → 20 万 |
| 共享推理内核 | `kernel/engine.js`（MD5 `ae204bb4c610a4d6d6c82f3b742c7f1c`） |

所有专家共用同一套 SOLCAT 推理内核：**正向链 / 反向链推理、MYCIN 确信度因子（CF，0.6–0.99）、优先级冲突消解、解释追踪、专属彩蛋与科普免责声明**。

## 目录结构

```
solcat-expert-matrix/
├── README.md             # 本文件：矩阵总览与领域索引
├── matrix.json           # 机器可读清单（规则数、案例数、文件 SHA256、分片清单）
├── kernel/               # 共享推理内核基准（engine.js + core.py）
├── experts/<slug>/       # 40 个专家系统完整实质文件（kb.json/kb.py/engine.js/cli.py/cases.json…）
└── tools/
    ├── verify_matrix.py  # 高质量验收：内核一致性、清单校验、CF 校验、cli.py 本地推理实测
    ├── push_matrix.py    # 本地矩阵 → 本仓库（Git Data API 原子提交）
    └── sync_matrix.py    # 历史分发器（已停用，默认禁止创建独立仓库）
```

## 专家系统索引

| 领域目录 | 专家系统名称 | 规则数 | 案例数 |
| :--- | :--- | ---: | ---: |
| [aquarium](experts/aquarium/) | 水族箱生态诊断专家系统 | 22 | 3,600 |
| [astronomy](experts/astronomy/) | 天文观测诊断专家系统 | 26 | 3,600 |
| [baking](experts/baking/) | 烘焙翻车诊断专家系统 | 22 | 3,600 |
| [beer](experts/beer/) | 精酿啤酒品鉴诊断专家系统 | 22 | 10,000 |
| [bicycle](experts/bicycle/) | 自行车故障诊断与养护专家系统 | 23 | 10,000 |
| [camping](experts/camping/) | 露营装备与故障研判专家系统 | 22 | 3,600 |
| [car](experts/car/) | 汽车故障诊断专家系统 | 32 | 3,600 |
| [career](experts/career/) | IT 职业规划专家系统 | 27 | 3,600 |
| [chef](experts/chef/) | 智能菜谱搭配专家系统 | 28 | 3,600 |
| [chess](experts/chess/) | 国际象棋局面诊断专家系统 | 28 | 3,600 |
| [cocktail](experts/cocktail/) | 鸡尾酒调制与配方诊断专家系统 | 22 | 3,600 |
| [coffee](experts/coffee/) | 咖啡冲煮诊断专家系统 | 26 | 3,600 |
| [dba](experts/dba/) | 数据库故障诊断专家系统 | 26 | 3,600 |
| [devops](experts/devops/) | DevOps 故障排查专家系统 | 26 | 3,600 |
| [emergency](experts/emergency/) | 急救处置指导专家系统 | 29 | 3,600 |
| [financial](experts/financial/) | 个人理财规划专家系统 | 28 | 3,600 |
| [fishing](experts/fishing/) | 钓鱼鱼情研判专家系统 | 22 | 3,600 |
| [fitness](experts/fitness/) | 健身训练专家系统 | 28 | 3,600 |
| [language](experts/language/) | 外语学习诊断专家系统 | 21 | 3,600 |
| [legal](experts/legal/) | 法律咨询专家系统 | 29 | 3,600 |
| [logic-puzzle](experts/logic-puzzle/) | 骑士与骗子 | 21 | 3,600 |
| [med](experts/med/) | 常见症状问诊专家系统 | 26 | 3,600 |
| [music](experts/music/) | 音乐学习诊断专家系统 | 26 | 10,000 |
| [network](experts/network/) | 网络故障诊断专家系统 | 26 | 3,600 |
| [nutrition](experts/nutrition/) | 营养膳食诊断专家系统 | 26 | 3,600 |
| [pc-build](experts/pc-build/) | 电脑装机兼容性诊断专家系统 | 22 | 3,600 |
| [perfume](experts/perfume/) | 香水选香与香调诊断专家系统 | 22 | 3,600 |
| [pet](experts/pet/) | 宠物健康问诊专家系统（猫狗） | 26 | 3,600 |
| [photo](experts/photo/) | 摄影参数诊断专家系统 | 27 | 10,000 |
| [plant](experts/plant/) | 植物病虫害诊断专家系统 | 26 | 3,600 |
| [prompt](experts/prompt/) | AI 提示词工程诊断专家系统 | 22 | 3,600 |
| [psychology](experts/psychology/) | 心理调适专家系统 | 27 | 3,600 |
| [sec](experts/sec/) | 网络安全事件研判专家系统 | 25 | 3,600 |
| [skincare](experts/skincare/) | 护肤与皮肤问题诊断专家系统 | 22 | 3,600 |
| [sleep](experts/sleep/) | 睡眠质量诊断专家系统 | 22 | 10,000 |
| [study](experts/study/) | 学习方法诊断专家系统 | 27 | 3,600 |
| [tea](experts/tea/) | 茶叶冲泡诊断专家系统 | 26 | 3,600 |
| [watch](experts/watch/) | 腕表选购与养护诊断专家系统 | 22 | 3,600 |
| [weather](experts/weather/) | 天气现象研判专家系统 | 26 | 3,600 |
| [wine](experts/wine/) | 葡萄酒品鉴与侍酒诊断专家系统 | 22 | 3,600 |

## 单一仓库维护机制

全部专家系统只在**本矩阵仓库**内维护，不再分发到独立仓库：

```bash
export GH_TOKEN=<your_token>
python3 tools/verify_matrix.py   # 1. 高质量验收（全部通过才推送）
python3 tools/push_matrix.py     # 2. 推送矩阵母版到本仓库（Git Data API 原子提交）
```

矩阵只推送实质文件（白名单：`kb.json`、`kb.py`、`engine.js`、`cli.py`、`cases.json`、`cases-XX.json`、`README.md`、`LICENSE`、`PROJECT_DNA.md`、`engine/*.py` 等），**严禁**生成或恢复网站前端文件（`index.html`、`cases.js`、`cases-view.js`、`manifest.webmanifest`、`sw.js`、`icon.svg`、`css/`、`js/`），**严禁**部署线上体验站点或 GitHub Pages。

## 扩充流程（定时任务遵循）

1. 先读个人主页 README，确认定位与品牌调性一致。
2. 扩充矩阵内 `experts/<slug>/` 的规则与案例资料库，或按同一结构新增领域目录；超过 20,000 条案例时按 `cases-XX.json` 分片（单片 ≤ 2 万条、< 100MB）。
3. 更新 `matrix.json` 的统计与文件 SHA256 清单。
4. 运行 `tools/verify_matrix.py` 全量验收：内核 md5 一致、规则 CF 0.6–0.99、案例 total 与分片之和一致、无网站文件、`cli.py` 本地推理输出置信度与依据。
5. 验收通过后运行 `tools/push_matrix.py` 推送矩阵，并核对远程文件 SHA 与本地一致。

> 以上均为科普 / 教学演示项目，不构成医疗、法律、金融、安全、维修或职业方面的专业建议。
