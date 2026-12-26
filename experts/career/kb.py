# -*- coding: UTF-8 -*-
"""
IT 职业规划专家系统 —— 领域知识库
==================================
复用 /workspace/newrepos/expert-system/engine/core.py 的推理内核。
事实：技能栈（多选） + 兴趣偏好 + 工作年限 + 学历背景 + 期望（多选）。
结论：推荐岗位 + 置信度 + 能力差距 + 学习路径建议。
27 条产生式规则，仅供参考。
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "engine"))
from core import KnowledgeBase, Rule, Condition, Action, Operator, Fact, InferenceEngine  # noqa: E402


EGG_SECRET = "solcat全栈龙"
EGG_DEV = "开发者模式"


def build_career_kb() -> KnowledgeBase:
    kb = KnowledgeBase(
        "IT 职业规划专家系统",
        "基于技能、兴趣、经验、学历与期望，用 CF 不确定性推理推荐 IT 职业方向 —— 仅供参考",
    )
    kb.version = "2.1"
    kb.author = "SOLCAT Expert Systems Lab"
    kb.meta = {
        "disclaimer": "职业规划仅供参考，实际发展取决于个人努力、行业环境与时机的综合作用。",
        "egg": EGG_SECRET,
    }

    C = KnowledgeBase.condition
    A = KnowledgeBase.action
    O = Operator

    def r(rule_id, name, conds, acts, cf=0.9, priority=0, desc=""):
        kb.add(Rule(rule_id, name, conds, acts, cf=cf, priority=priority,
                    description=desc, tags={"职业规划", "IT"}))

    def skill(name):
        return C("技能", O.CONTAINS, name)

    def want(name):
        return C("期望", O.CONTAINS, name)

    def job(name):
        return A("岗位:" + name, name, 1.0, "assert")

    def advice(rule_id, text):
        return A("建议·" + rule_id, text, 1.0, "recommend")

    # ========== 前端方向 ==========
    r("CAR-01", "前端工程师", [
        skill("HTML/CSS"), skill("JavaScript"), C("兴趣", O.EQ, "前端交互"),
    ], [
        job("前端工程师"),
        advice("CAR-01", "能力差距：需熟悉浏览器渲染、响应式布局与至少一种现代框架。学习路径：HTML/CSS → JavaScript 基础 → React/Vue → TypeScript → 工程化与性能优化。"),
    ], cf=0.92, priority=12, desc="基础前端组合")

    r("CAR-02", "高级前端工程师(React)", [
        skill("React"), skill("JavaScript"), skill("TypeScript"),
        C("兴趣", O.EQ, "前端交互"), C("工作年限", O.IN, ["3-5年", "5年以上"]),
    ], [
        job("高级前端工程师(React)"),
        advice("CAR-02", "能力差距：需具备架构设计、组件库沉淀与跨端方案经验。学习路径：深入 React 原理 → 状态管理 → 微前端 → 性能监控 → 技术管理或专家路线。"),
    ], cf=0.94, priority=14)

    r("CAR-03", "Vue 前端工程师", [
        skill("Vue"), skill("JavaScript"), C("兴趣", O.EQ, "前端交互"),
    ], [
        job("Vue 前端工程师"),
        advice("CAR-03", "能力差距：Vue3 组合式 API、Pinia 状态管理与 Vite 工程化。学习路径：Vue3 + TypeScript → Vite → 组件库开发 → Node.js 全栈拓展。"),
    ], cf=0.88, priority=10)

    r("CAR-04", "全栈工程师", [
        skill("JavaScript"), skill("Node.js"), skill("SQL"),
        C("兴趣", O.IN, ["前端交互", "底层系统"]),
    ], [
        job("全栈工程师"),
        advice("CAR-04", "能力差距：需打通前后端与数据库，掌握接口设计与部署。学习路径：Node.js/Express → REST/GraphQL → SQL 优化 → Docker 部署 → 云原生。"),
    ], cf=0.90, priority=13)

    # ========== 后端方向 ==========
    r("CAR-05", "Java 后端工程师", [
        skill("Java"), skill("Spring Boot"), skill("SQL"), C("兴趣", O.EQ, "底层系统"),
    ], [
        job("Java 后端工程师"),
        advice("CAR-05", "能力差距：JVM 调优、并发编程与分布式中间件。学习路径：Java 基础 → Spring Boot → MySQL/Redis → 消息队列 → 微服务与高并发实战。"),
    ], cf=0.92, priority=13)

    r("CAR-06", "Go 后端工程师", [
        skill("Go"), skill("Linux"), C("兴趣", O.EQ, "底层系统"), want("高薪"),
    ], [
        job("Go 后端工程师"),
        advice("CAR-06", "能力差距：并发模型、网络编程与云原生生态。学习路径：Go 基础 → goroutine/channel → 微服务框架 → Kubernetes → 云原生可观测性。"),
    ], cf=0.90, priority=12)

    r("CAR-07", "Python 后端工程师", [
        skill("Python"), skill("SQL"), C("兴趣", O.EQ, "底层系统"),
    ], [
        job("Python 后端工程师"),
        advice("CAR-07", "能力差距：Web 框架、异步编程与数据库建模。学习路径：Python 进阶 → FastAPI/Django → SQLAlchemy → 异步与缓存 → 容器化部署。"),
    ], cf=0.86, priority=10)

    r("CAR-21", "C++ 后台/游戏开发", [
        skill("C++"), C("兴趣", O.IN, ["底层系统", "硬件开发"]),
    ], [
        job("C++ 后台/游戏开发"),
        advice("CAR-21", "能力差距：内存管理、STL 与系统级编程。学习路径：C++11/17 → 数据结构与算法 → 网络编程 → 性能剖析 → 游戏引擎或高频后台方向。"),
    ], cf=0.88, priority=11)

    # ========== 算法 / 数据 ==========
    r("CAR-08", "算法工程师(深度学习)", [
        skill("机器学习"), skill("PyTorch"),
        C("兴趣", O.EQ, "算法模型"), C("学历", O.IN, ["硕士", "博士"]),
    ], [
        job("算法工程师(深度学习)"),
        advice("CAR-08", "能力差距：需扎实数学基础与论文复现能力；若缺少深度学习实战，建议补上。学习路径：线性代数/概率论 → 经典模型 → PyTorch 实战 → 顶会论文复现 → 业务落地与模型压缩。"),
    ], cf=0.95, priority=16, desc="高学历 + 算法栈匹配")

    r("CAR-09", "机器学习工程师", [
        skill("机器学习"), skill("Python"), C("兴趣", O.EQ, "算法模型"),
        C("学历", O.EQ, "本科"),
    ], [
        job("机器学习工程师"),
        advice("CAR-09", "能力差距：工程化落地能力（特征平台、模型服务）。学习路径：Python 数据栈 → scikit-learn → 模型部署(Flask/FastAPI) → MLOps → 业务指标优化。"),
    ], cf=0.82, priority=9)

    r("CAR-10", "数据工程师", [
        skill("SQL"), skill("Python"), skill("数据分析"), C("兴趣", O.EQ, "数据洞察"),
    ], [
        job("数据工程师"),
        advice("CAR-10", "能力差距：数据仓库建模与 ETL 调度。学习路径：SQL 进阶 → Python 数据处理 → Spark/Flink → 数仓分层 → 数据质量与治理。"),
    ], cf=0.90, priority=12)

    r("CAR-11", "数据分析师", [
        skill("Excel"), skill("数据分析"), C("兴趣", O.EQ, "数据洞察"),
        C("学历", O.IN, ["大专", "本科"]),
    ], [
        job("数据分析师"),
        advice("CAR-11", "能力差距：业务理解与可视化表达。学习路径：Excel 高级函数 → SQL → Python(pandas) → Tableau/Power BI → 业务分析方法论。"),
    ], cf=0.85, priority=10)

    r("CAR-22", "算法研究员(稳定向)", [
        skill("机器学习"), C("学历", O.EQ, "硕士"), want("稳定"),
        C("兴趣", O.EQ, "算法模型"),
    ], [
        job("算法研究员(稳定向)"),
        advice("CAR-22", "能力差距：偏研究机构或大厂基础研究岗，竞争较激烈。学习路径：夯实数学 → 发表论文/开源项目 → 实习积累 → 关注科研院所与头部实验室。"),
    ], cf=0.84, priority=10)

    # ========== 运维 / 测试 / 产品 / 安全 / 嵌入式 ==========
    r("CAR-12", "DevOps 运维工程师", [
        skill("Docker"), skill("Kubernetes"), skill("Linux"), C("兴趣", O.EQ, "自动化运维"),
    ], [
        job("DevOps 运维工程师"),
        advice("CAR-12", "能力差距：CI/CD 流水线与可观测性体系。学习路径：Linux 基础 → Shell/Python 脚本 → Docker → Kubernetes → Prometheus/Grafana → IaC。"),
    ], cf=0.93, priority=14)

    r("CAR-13", "系统运维工程师", [
        skill("Linux"), C("兴趣", O.EQ, "自动化运维"), C("工作年限", O.EQ, "1-3年"),
    ], [
        job("系统运维工程师"),
        advice("CAR-13", "能力差距：网络基础与自动化脚本。学习路径：Linux 管理 → TCP/IP → Shell/Python 自动化 → Ansible → 监控告警 → 向 DevOps 演进。"),
    ], cf=0.84, priority=9)

    r("CAR-14", "测试工程师", [
        skill("测试框架"), C("兴趣", O.EQ, "质量保障"),
    ], [
        job("测试工程师"),
        advice("CAR-14", "能力差距：测试用例设计与缺陷分析。学习路径：测试基础理论 → 用例设计方法 → 接口测试(Postman) → 性能测试 → 质量体系建设。"),
    ], cf=0.88, priority=10)

    r("CAR-15", "自动化测试工程师", [
        skill("Selenium"), skill("测试框架"), skill("Python"), C("兴趣", O.EQ, "质量保障"),
    ], [
        job("自动化测试工程师"),
        advice("CAR-15", "能力差距：框架封装与 CI 集成。学习路径：Python 基础 → Selenium/Pytest → Page Object 模式 → Jenkins CI → 测试平台开发。"),
    ], cf=0.92, priority=13)

    r("CAR-16", "产品经理", [
        skill("Figma"), skill("Axure"), skill("沟通协作"), C("兴趣", O.EQ, "产品规划"),
    ], [
        job("产品经理"),
        advice("CAR-16", "能力差距：需求分析与数据驱动决策。学习路径：用户调研 → PRD 撰写 → 原型设计 → 数据分析 → 项目管理 → 商业敏感度。"),
    ], cf=0.90, priority=12)

    r("CAR-17", "数据产品经理", [
        skill("数据分析"), skill("沟通协作"), C("兴趣", O.EQ, "产品规划"),
    ], [
        job("数据产品经理"),
        advice("CAR-17", "能力差距：指标体系与数据产品架构。学习路径：SQL → 指标体系搭建 → BI 产品案例 → 埋点方案 → 数据驱动增长。"),
    ], cf=0.82, priority=9)

    r("CAR-18", "渗透测试工程师", [
        skill("网络安全"), skill("渗透测试"), C("兴趣", O.EQ, "攻防安全"),
    ], [
        job("渗透测试工程师"),
        advice("CAR-18", "能力差距：需在合法授权范围内实践。学习路径：网络协议 → Web 安全(OWASP Top10) → 靶场练习 → 渗透工具链 → 安全认证与合规。"),
    ], cf=0.93, priority=14)

    r("CAR-19", "安全运维工程师", [
        skill("网络安全"), skill("Linux"), C("兴趣", O.EQ, "攻防安全"),
    ], [
        job("安全运维工程师"),
        advice("CAR-19", "能力差距：安全基线、日志分析与应急响应。学习路径：Linux 安全加固 → 防火墙/IDS → SIEM 日志分析 → 应急响应 → 等保合规。"),
    ], cf=0.86, priority=11)

    r("CAR-20", "嵌入式工程师", [
        skill("嵌入式"), skill("C语言"), C("兴趣", O.EQ, "硬件开发"),
    ], [
        job("嵌入式工程师"),
        advice("CAR-20", "能力差距：单片机/RTOS 与硬件调试。学习路径：C 语言进阶 → 单片机(STM32) → 原理图阅读 → RTOS → 驱动开发 → 示波器调试。"),
    ], cf=0.93, priority=14)

    # ========== 期望 / 应届综合 ==========
    r("CAR-23", "高薪导向：后端/全栈进阶", [
        want("高薪"), C("兴趣", O.IN, ["底层系统", "前端交互"]),
        C("工作年限", O.IN, ["3-5年", "5年以上"]),
    ], [
        job("高薪导向：后端/全栈进阶"),
        advice("CAR-23", "能力差距：需形成不可替代的技术深度。学习路径：选定主栈深耕 → 架构设计 → 高并发/分布式实战 → 技术影响力(开源/分享) → 跳槽或晋升谈判。"),
    ], cf=0.80, priority=8)

    r("CAR-24", "应届生：前端起步", [
        C("工作年限", O.EQ, "应届生"), skill("HTML/CSS"), C("兴趣", O.EQ, "前端交互"),
    ], [
        job("应届生：前端起步"),
        advice("CAR-24", "能力差距：缺少项目经验。学习路径：做一个完整项目上线 → Git 与协作规范 → 算法基础 → 面试题准备 → 实习/校招投递。"),
    ], cf=0.80, priority=8)

    r("CAR-25", "应届生：测试起步", [
        C("工作年限", O.EQ, "应届生"), C("兴趣", O.EQ, "质量保障"),
    ], [
        job("应届生：测试起步"),
        advice("CAR-25", "能力差距：理论基础与工具使用。学习路径：软件测试基础 → 测试用例练习 → 接口测试工具 → Python 自动化入门 → 项目实战。"),
    ], cf=0.78, priority=7)

    r("CAR-26", "AI Agent 与 LLM 应用工程师", [
        C("技能", O.CONTAINS, "Python"), C("技能", O.CONTAINS, "TypeScript"), C("兴趣", O.EQ, "算法模型"), C("期望", O.CONTAINS, "创新"),
    ], [
        job("AI Agent / LLM 应用工程师"),
        advice("CAR-26", "能力差距：工具编排与评测体系建设。学习路径：Prompt/结构化输出 → RAG 与混合检索 → MCP 工具协议与多智能体工作流 → 自动化评测集。"),
    ], cf=0.92, priority=14)

    r("CAR-27", "云原生平台架构师", [
        C("技能", O.CONTAINS, "Go"), C("技能", O.CONTAINS, "Kubernetes"), C("技能", O.CONTAINS, "Docker"), C("工作年限", O.EQ, "5年以上"),
    ], [
        job("云原生平台工程师 / SRE 架构师"),
        advice("CAR-27", "能力差距：多集群治理与可观测性。学习路径：K8s Operator 开发 → Service Mesh / eBPF → 混沌工程与 FinOps 成本治理。"),
    ], cf=0.94, priority=15)

    r("CAR-28", "跨端桌面与工具链工程师", [
        C("技能", O.CONTAINS, "Rust"), C("技能", O.CONTAINS, "TypeScript"), C("兴趣", O.EQ, "前端交互"),
    ], [
        job("Rust + Web 工具链与桌面应用工程师"),
        advice("CAR-28", "能力差距：系统性能与 FFI 边界。学习路径：Tauri / WebAssembly → 异步 I/O 与本地索引 → 打包签名与增量更新体系。"),
    ], cf=0.89, priority=12)

    r("CAR-29", "算法工程化 MLOps 双轨进阶", [
        C("岗位:算法工程师(深度学习)", O.EQ, "算法工程师(深度学习)"), C("技能", O.CONTAINS, "Docker"), C("技能", O.CONTAINS, "Kubernetes"),
    ], [
        job("大模型推理优化 / MLOps 资深工程师"),
        advice("CAR-29", "【二阶推导】在深度学习算法背景上叠加 Docker/K8s 容器编排能力，极具稀缺竞争力：重点突破 vLLM/TensorRT 量化部署与分布式训练容错调度。"),
    ], cf=0.95, priority=18, desc="二阶推理")

    r("CAR-30", "全栈后端高薪架构跃迁", [
        C("岗位:全栈工程师", O.EQ, "全栈工程师"), C("工作年限", O.EQ, "5年以上"), C("期望", O.CONTAINS, "高薪"),
    ], [
        job("全栈技术负责人 (Tech Lead)"),
        advice("CAR-30", "【三阶推导】5 年以上全栈经验叠加高薪目标，应从单点编码转向端到端架构决策与团队提效：强化领域建模、高并发容量规划与跨团队技术方案评审。"),
    ], cf=0.93, priority=19, desc="三阶推理")

    # ========== 彩蛋（隐藏规则）==========
    r("CAR-EGG-01", "【隐藏】SOLCAT 全栈龙 · 创世工程师", [
        C("彩蛋关键词", O.EQ, EGG_SECRET),
    ], [
        job("SOLCAT 全栈龙 · 创世工程师"),
        advice("CAR-EGG-01", "隐藏职业解锁：你已同时掌握前端、后端、算法与运维的龙之气息。建议需求：无限算力、三块显示器、以及一杯永不冷却的咖啡。"),
    ], cf=0.99, priority=99, desc="输入暗号 solcat全栈龙 解锁")

    r("CAR-EGG-02", "【隐藏】开发者模式", [
        C(EGG_DEV, O.TRUE, True),
    ], [
        job("SOLCAT 实验室首席架构师"),
        advice("CAR-EGG-02", "Konami 秘籍生效：全部规则已展开，你的职业路径由你自己书写。推理，是一件很酷的事。"),
    ], cf=0.99, priority=98, desc="Konami ↑↑↓↓←→←→BA 解锁")

    return kb


def plan(profile: dict, verbose: bool = True) -> dict:
    """给定个人画像事实字典，运行职业规划推理。"""
    kb = build_career_kb()
    eng = InferenceEngine(kb)
    facts = [Fact(k, v) for k, v in profile.items()]
    wm = eng.forward(facts)

    jobs = [
        {"name": f.value, "cf": round(f.cf, 3), "source": f.source}
        for k, f in wm.items() if k.startswith("岗位:") and f.cf > 0
    ]
    jobs.sort(key=lambda x: -x["cf"])
    advices = [
        {"text": f.value, "cf": round(f.cf, 3)}
        for k, f in wm.items() if k.startswith("建议·") and f.cf > 0
    ]
    advices.sort(key=lambda x: -x["cf"])

    if verbose:
        print("=" * 62)
        print("🧭  IT 职业规划专家系统  v2.1")
        print("=" * 62)
        print("输入画像:", profile)
        print("\n【推荐岗位】")
        for j in jobs:
            print(f"  • {j['name']}  匹配度 {j['cf']:.1%}  ({j['source']})")
        print("\n【能力差距与学习路径】")
        for a in advices:
            print(f"  → {a['text']}  ({a['cf']:.0%})")
        print("\n【推理轨迹】")
        for line in eng.get_explanation().timeline():
            print("  " + line)
        print("\n仅供参考，实际发展取决于个人努力、行业环境与时机的综合作用。")

    return {
        "jobs": jobs,
        "advice": advices,
        "trace": eng.get_explanation().to_dict(),
        "kb_size": len(kb),
    }


def export_kb(path=None):
    kb = build_career_kb()
    path = path or os.path.join(os.path.dirname(os.path.abspath(__file__)), "kb.json")
    kb.save(path)
    return path


if __name__ == "__main__":
    export_kb()
    print("已导出 kb.json，规则数:", len(build_career_kb()))
    plan({
        "技能": ["Python", "SQL", "机器学习", "深度学习", "PyTorch"],
        "兴趣": "算法模型",
        "工作年限": "3-5年",
        "学历": "硕士",
        "期望": ["高薪", "创新"],
    })
