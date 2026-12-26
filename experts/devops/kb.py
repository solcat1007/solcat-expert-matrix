# -*- coding: UTF-8 -*-
"""
DevOps 故障排查专家系统
==================================================
复用 SOLCAT 专家系统内核（engine/core.py）构建的领域知识库。
共 31 条产生式规则（30 条领域规则 + 1 条隐藏彩蛋规则）。
运行 `python3 kb.py --export` 导出 kb.json。
"""
import json, os, sys

_HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(_HERE, "engine"),
           os.path.join(_HERE, "..", "expert-system", "engine")):
    if os.path.isdir(_p):
        sys.path.insert(0, _p)
        break
from core import (KnowledgeBase, Rule, Condition, Action, Operator,
                  Fact, InferenceEngine, EGG_BANNER)

_RULES_JSON = r"""[{"id":"DEV-01","name":"依赖下载失败","cf":0.9,"diag":"依赖源或构建网络问题","advice":"【排查】检查制品仓库连通性、代理与凭证、依赖版本锁定；【修复】切换镜像源、修复凭证、清理缓存重试；【预防】本地依赖缓存与仓库高可用。","conds":[["故障现象","contains","依赖下载失败"],["环节","==","构建"]],"priority":40,"level":"常规处理","desc":"","egg":null,"tags":["常规处理","DEV-01"]},{"id":"DEV-02","name":"编译报错","cf":0.92,"diag":"代码或编译环境问题导致构建失败","advice":"【排查】查看编译日志首个错误、核对 JDK/Node 版本与依赖冲突；【修复】修正代码或锁定构建环境版本；【预防】容器化构建环境与依赖锁定文件。","conds":[["故障现象","contains","编译报错"],["环节","==","构建"]],"priority":45,"level":"常规处理","desc":"","egg":null,"tags":["常规处理","DEV-02"]},{"id":"DEV-03","name":"单元测试失败","cf":0.88,"diag":"单元测试失败阻断流水线","advice":"【排查】查看失败用例与环境差异、检查测试数据；【修复】修复用例或代码、隔离有状态测试；【预防】测试分层与稳定性治理。","conds":[["故障现象","contains","单元测试失败"],["环节","==","构建"]],"priority":38,"level":"常规处理","desc":"","egg":null,"tags":["常规处理","DEV-03"]},{"id":"DEV-04","name":"镜像构建失败","cf":0.91,"diag":"Dockerfile 镜像构建失败","advice":"【排查】docker build 日志定位失败层、检查基础镜像与网络；【修复】修正 Dockerfile、使用多阶段构建；【预防】基础镜像固定版本与构建缓存。","conds":[["故障现象","contains","镜像构建失败"],["平台","==","Docker"]],"priority":44,"level":"常规处理","desc":"","egg":null,"tags":["常规处理","DEV-04"]},{"id":"DEV-05","name":"Jenkins流水线卡住","cf":0.85,"diag":"Jenkins 流水线卡死或 executor 耗尽","advice":"【排查】检查 executor/agent 在线状态、查看流水线日志与节点负载；【修复】重启 agent、清理卡住任务、扩容 executor；【预防】节点健康检查与超时设置。","conds":[["故障现象","contains","流水线卡住"],["平台","==","Jenkins"]],"priority":35,"level":"观察","desc":"","egg":null,"tags":["观察","DEV-05"]},{"id":"DEV-06","name":"制品丢失","cf":0.84,"diag":"制品仓库或归档配置问题","advice":"【排查】核对制品上传步骤与仓库保留策略、查看归档日志；【修复】修复上传配置、补传制品；【预防】制品元数据校验与保留策略告警。","conds":[["故障现象","contains","制品丢失"]],"priority":32,"level":"观察","desc":"","egg":null,"tags":["观察","DEV-06"]},{"id":"DEV-07","name":"部署脚本失败","cf":0.9,"diag":"部署脚本或权限故障","advice":"【排查】查看部署日志与凭证权限、检查目标主机连通性；【修复】修正脚本与权限、回滚半成品；【预防】部署前 dry-run 与权限最小化。","conds":[["故障现象","contains","部署失败"],["环节","==","部署"]],"priority":47,"level":"常规处理","desc":"","egg":null,"tags":["常规处理","DEV-07"]},{"id":"DEV-08","name":"新版本发布失败触发回滚","cf":0.92,"diag":"新版本发布失败触发回滚","advice":"【排查】对比发布前后日志与监控、检查新版本变更点；【修复】确认回滚成功、修复缺陷后重新灰度；【预防】灰度发布与自动回滚阈值。","conds":[["故障现象","contains","部署后回滚"],["变更历史","==","刚发布新版本"]],"priority":55,"level":"优先处理","desc":"","egg":null,"tags":["优先处理","DEV-08"]},{"id":"DEV-09","name":"K8s滚动更新卡住","cf":0.89,"diag":"Kubernetes 滚动更新卡住","advice":"【排查】kubectl rollout status/describe 查看 Pod 状态与事件；【修复】修正探针/资源配额、必要时暂停或回滚；【预防】金丝雀发布与发布窗口管控。","conds":[["故障现象","contains","滚动发布卡住"],["平台","==","Kubernetes"]],"priority":48,"level":"常规处理","desc":"","egg":null,"tags":["常规处理","DEV-09"]},{"id":"DEV-10","name":"容器OOMKilled","cf":0.95,"diag":"容器内存限制过低或内存泄漏","advice":"【排查】kubectl describe 查看 OOMKilled、分析内存曲线与 heap dump；【修复】调高 memory limits、修复泄漏；【预防】内存基线监控与 limits 合理化。","conds":[["故障现象","contains","容器OOMKilled"]],"priority":62,"level":"紧急事故","desc":"","egg":null,"tags":["紧急事故","DEV-10"]},{"id":"DEV-11","name":"容器反复重启","cf":0.9,"diag":"容器启动失败或探针配置错误","advice":"【排查】kubectl logs --previous 查看上次崩溃日志、检查启动命令与探针；【修复】修正启动参数/探针阈值；【预防】启动探针与就绪探针分离。","conds":[["故障现象","contains","容器反复重启"]],"priority":52,"level":"优先处理","desc":"","egg":null,"tags":["优先处理","DEV-11"]},{"id":"DEV-12","name":"Pod调度失败","cf":0.93,"diag":"Pod 调度失败（资源不足）","advice":"【排查】kubectl describe pod 查看 Events、检查节点资源与污点容忍；【修复】扩容节点、调整 requests/limits；【预防】资源配额规划与 HPA。","conds":[["故障现象","contains","Pod Pending"],["平台","==","Kubernetes"]],"priority":56,"level":"优先处理","desc":"","egg":null,"tags":["优先处理","DEV-12"]},{"id":"DEV-13","name":"CrashLoopBackOff","cf":0.94,"diag":"容器启动即崩溃","advice":"【排查】查看上一轮容器日志与退出码、检查配置挂载与依赖服务；【修复】修复启动错误或依赖不可用；【预防】启动依赖检查与配置校验。","conds":[["故障现象","contains","Pod CrashLoopBackOff"]],"priority":58,"level":"优先处理","desc":"","egg":null,"tags":["优先处理","DEV-13"]},{"id":"DEV-14","name":"镜像拉取失败","cf":0.93,"diag":"Pod 镜像拉取失败","advice":"【排查】检查镜像名/tag、imagePullSecrets 与仓库连通性；【修复】修正凭证或镜像地址；【预防】镜像仓库高可用与凭证轮换提醒。","conds":[["故障现象","contains","Pod ImagePullBackOff"]],"priority":57,"level":"优先处理","desc":"","egg":null,"tags":["优先处理","DEV-14"]},{"id":"DEV-15","name":"健康检查失败","cf":0.88,"diag":"探针配置或就绪状态异常","advice":"【排查】检查 liveness/readiness 探针路径与阈值、确认服务监听；【修复】修正探针配置、延长启动窗口；【预防】探针分级配置与演练。","conds":[["故障现象","contains","健康检查失败"]],"priority":43,"level":"常规处理","desc":"","egg":null,"tags":["常规处理","DEV-15"]},{"id":"DEV-16","name":"新版本代码缺陷","cf":0.9,"diag":"新版本代码缺陷导致接口 500","advice":"【排查】查看应用错误日志与调用链、对比发布版本；【修复】热修复或回滚至稳定版本；【预防】灰度验证与接口回归测试。","conds":[["故障现象","contains","接口500错误"],["变更历史","==","刚发布新版本"]],"priority":54,"level":"优先处理","desc":"","egg":null,"tags":["优先处理","DEV-16"]},{"id":"DEV-17","name":"线上服务故障","cf":0.92,"diag":"线上服务不可用","advice":"【排查】确认影响范围、检查服务实例与依赖、查看监控大盘；【修复】扩容/重启/切换流量；【预防】限流熔断与多可用区部署。","conds":[["故障现象","contains","服务不可用"],["环节","==","运行"]],"priority":60,"level":"紧急事故","desc":"","egg":null,"tags":["紧急事故","DEV-17"]},{"id":"DEV-18","name":"告警风暴","cf":0.89,"diag":"资源瓶颈引发监控告警暴增","advice":"【排查】关联告警时间线、定位 CPU/内存/IO 瓶颈根因；【修复】处理根因、抑制衍生告警；【预防】告警收敛与分级降噪。","conds":[["故障现象","contains","监控告警暴增"],["故障现象","contains","CPU飙高"]],"priority":46,"level":"常规处理","desc":"","egg":null,"tags":["常规处理","DEV-18"]},{"id":"DEV-19","name":"应用内存泄漏","cf":0.91,"diag":"应用内存泄漏","advice":"【排查】抓取 heap dump 与内存增长曲线、分析对象引用；【修复】修复泄漏代码并重启释放；【预防】内存监控与定期压测。","conds":[["故障现象","contains","内存泄漏"],["环节","==","运行"]],"priority":50,"level":"优先处理","desc":"","egg":null,"tags":["优先处理","DEV-19"]},{"id":"DEV-20","name":"配置漂移","cf":0.87,"diag":"配置漂移或未纳入版本管理","advice":"【排查】对比生产配置与基线、审计近期变更；【修复】回归基线配置并纳入配置管理；【预防】GitOps 与配置漂移检测。","conds":[["故障现象","contains","配置漂移"],["变更历史","==","刚变更配置"]],"priority":42,"level":"常规处理","desc":"","egg":null,"tags":["常规处理","DEV-20"]},{"id":"DEV-21","name":"密钥泄露风险","cf":0.96,"diag":"敏感信息/密钥泄露风险","advice":"【排查】定位泄露位置与泄露范围、检查提交历史；【修复】立即轮换密钥、清除历史记录、排查滥用；【预防】密钥扫描钩子与密钥管理服务。","conds":[["故障现象","contains","密钥泄露告警"]],"priority":66,"level":"紧急事故","desc":"","egg":null,"tags":["紧急事故","DEV-21"]},{"id":"DEV-22","name":"变更引发发布事故","cf":0.94,"diag":"变更引发的发布事故","advice":"【排查】回溯变更记录与监控、定位引入问题的变更项；【修复】回滚问题变更、修复后重新发布；【预防】变更评审、灰度与快速回滚能力。","conds":[["故障现象","contains","发布事故"],["变更历史","==","刚发布新版本"]],"priority":64,"level":"紧急事故","desc":"","egg":null,"tags":["紧急事故","DEV-22"]},{"id":"DEV-23","name":"回滚方案失效","cf":0.92,"diag":"回滚失败或备份缺失","advice":"【排查】查看回滚日志与备份可用性、确认失败步骤；【修复】采用备用回滚路径或重建环境；【预防】定期回滚演练与备份校验。","conds":[["故障现象","contains","回滚失败"]],"priority":58,"level":"优先处理","desc":"","egg":null,"tags":["优先处理","DEV-23"]},{"id":"DEV-24","name":"非变更因素故障","cf":0.8,"diag":"非变更因素导致的服务故障","advice":"【排查】检查基础设施、依赖服务与网络、排除近期变更；【修复】恢复依赖或基础设施；【预防】依赖健康探针与第三方 SLA 监控。","conds":[["故障现象","contains","服务不可用"],["变更历史","==","无变更"]],"priority":28,"level":"观察","desc":"","egg":null,"tags":["观察","DEV-24"]},{"id":"DEV-25","name":"扩容资源不足","cf":0.88,"diag":"扩容导致资源/配额不足","advice":"【排查】检查节点资源、命名空间配额与 LIMIT 范围；【修复】调整配额或扩容节点；【预防】容量规划与配额监控。","conds":[["故障现象","contains","Pod Pending"],["变更历史","==","刚扩容"]],"priority":45,"level":"常规处理","desc":"","egg":null,"tags":["常规处理","DEV-25"]},{"id":"DEV-26","name":"CI缓存污染与依赖漂移","cf":0.87,"level":"常规处理","diag":"构建缓存污染或依赖版本未锁定","advice":"【排查】对比两次构建的依赖树、检查 lock 文件与 CI 缓存命中键，确认是否存在缓存复用旧包或拉取到浮动版本；【修复】以 lock 文件固定依赖并给缓存键加入 lock 哈希，必要时清理 runner 缓存后干净重建；【预防】构建环境容器化、启用依赖完整性校验与可复现构建。","conds":[["故障现象","contains","构建结果不稳定"],["环节","==","构建"]],"priority":41,"desc":"","egg":null,"tags":["常规处理","DEV-26"]},{"id":"DEV-27","name":"节点磁盘压力驱逐Pod","cf":0.93,"level":"优先处理","diag":"节点磁盘或 inode 压力触发 Pod 驱逐","advice":"【排查】kubectl describe pod 查看 Evicted 事件，检查节点 df -h / df -i、容器日志与临时卷占用；【修复】清理无用镜像与过期日志、为耗盘工作负载挂载独立 PVC，必要时迁移 Pod 并扩容节点磁盘；【预防】设置日志轮转与 ephemeral-storage requests/limits，配置磁盘水位告警。","conds":[["故障现象","contains","Pod被驱逐"],["平台","==","Kubernetes"]],"priority":57,"desc":"","egg":null,"tags":["优先处理","DEV-27"]},{"id":"DEV-28","name":"数据库连接池耗尽","cf":0.92,"level":"紧急事故","diag":"数据库连接池耗尽引发接口超时","advice":"【排查】查看连接池活跃/等待数与慢查询日志，核对连接泄漏、事务未提交与数据库最大连接数；【修复】优先扩容或限流保住核心链路，修复未关闭连接的代码路径并回收异常会话；【预防】连接池超时与泄漏检测、慢查询治理、按服务分池与压测容量基线。","conds":[["故障现象","contains","接口响应超时"],["环节","==","运行"]],"priority":61,"desc":"","egg":null,"tags":["紧急事故","DEV-28"]},{"id":"DEV-29","name":"TLS证书过期握手失败","cf":0.94,"level":"紧急事故","diag":"证书过期或证书链不完整致 TLS 握手失败","advice":"【排查】用 openssl s_client 或 curl -v 查看证书有效期与链完整性，确认负载均衡/Ingress 各实例证书是否一致；【修复】立即更新证书并热加载或滚动重启代理，必要时临时启用自动续签证书；【预防】证书到期前 30/14/7 天分级告警、接入 ACME 自动续签与续签后握手巡检。","conds":[["故障现象","contains","TLS握手失败"],["环节","==","运行"]],"priority":63,"desc":"","egg":null,"tags":["紧急事故","DEV-29"]},{"id":"DEV-30","name":"发布后慢查询致延迟飙升","cf":0.89,"level":"优先处理","diag":"发布后慢查询或索引缺失致接口延迟飙升","advice":"【排查】对比发布前后接口 P95/P99 与数据库慢查询，定位新增 SQL 与执行计划变化（是否走全表扫描）；【修复】先按预案回滚或降级该接口，补建合适索引、改写查询后再灰度验证；【预防】上线前 EXPLAIN 评审、索引变更纳入迁移脚本与灰度压测。","conds":[["故障现象","contains","接口响应超时"],["变更历史","==","刚发布新版本"]],"priority":59,"desc":"","egg":null,"tags":["优先处理","DEV-30"]},{"id":"DEV-31","name":"Docker镜像层暴涨与构建缓慢","cf":0.87,"level":"常规处理","diag":"Dockerfile未做多阶段构建致镜像臃肿","advice":"构建慢且镜像体积过大常因依赖缓存失效或打包进了编译工具链：改用 multi-stage 多阶段构建、将变动频率低的 COPY package/requirements 前置，并清理包管理器缓存。","conds":[["平台","==","Docker"],["故障现象","contains","构建失败"]],"priority":24,"desc":"","egg":null},{"id":"DEV-32","name":"GitHub Actions流水线产物失效","cf":0.86,"level":"常规处理","diag":"CI工作流权限或制品缓存键冲突","advice":"检查 workflow GITHUB_TOKEN permissions 权限声明与 actions/cache key 哈希前缀，避免并发矩阵任务覆盖同一缓存路径。","conds":[["平台","==","GitHub Actions"],["故障现象","contains","制品丢失"]],"priority":23,"desc":"","egg":null},{"id":"DEV-33","name":"发布后CPU飙高伴接口500","cf":0.92,"level":"优先处理","diag":"新版本死循环或正则表达式回溯炸弹","advice":"刚发布新版本即出现应用 CPU 满载伴随接口 500：抓取线上火焰图/pprof 定位热点函数，先按灰度回滚止血再修复高复杂度逻辑。","conds":[["变更历史","==","刚发布新版本"],["故障现象","contains","CPU飙高"],["故障现象","contains","接口500错误"]],"priority":33,"desc":"","egg":null},{"id":"DEV-34","name":"TLS握手失败阻断发布回滚核查","cf":0.95,"level":"紧急事故","diag":"证书失效叠加发布故障引发全站入口不可用","advice":"【二阶推导】TLS 握手失败同时伴随服务不可用时，回滚业务代码无法修复证书本身：立即在 Ingress/CDN 网关侧紧急下发有效证书链并检查 cert-manager 自动续期日志。","conds":[["诊断:证书过期或证书链不完整致 TLS 握手失败","==","证书过期或证书链不完整致 TLS 握手失败"],["故障现象","contains","服务不可用"]],"priority":40,"desc":"二阶推理","egg":null},{"id":"DEV-35","name":"慢查询延迟飙升拖垮K8s探针重启","cf":0.94,"level":"紧急事故","diag":"下游慢SQL级联引发K8s存活探针雪崩重启","advice":"【三阶推导】发布后慢查询引发接口响应超时并反过来触发容器存活探针（livenessProbe）超时重启，会形成越重启越雪崩的死循环：立即回滚变更或临时放宽 livenessProbe 阈值并补齐数据库索引。","conds":[["诊断:发布后慢查询或索引缺失致接口延迟飙升","==","发布后慢查询或索引缺失致接口延迟飙升"],["故障现象","contains","容器反复重启"]],"priority":41,"desc":"三阶推理","egg":null},{"id":"DEV-EGG","name":"DEVCAT-YAML 隐藏协议","cf":0.98,"diag":"DevOps 诊断隐藏模式已激活","advice":"★ SOLCAT DevOps 隐藏协议已启用：愿构建常绿，发布无忧，YAML 永无缩进之殇。","conds":[["关键词","contains","DEVCAT-YAML"]],"priority":99,"level":"彩蛋模式","desc":"","egg":"★ SOLCAT DevOps 隐藏协议已启用：愿构建常绿，发布无忧，YAML 永无缩进之殇。","tags":["彩蛋模式","DEV-EGG"]}]"""
_FACTS_JSON = r"""{"multi":[{"key":"故障现象","label":"观察到的故障现象（可多选）","options":["构建失败","依赖下载失败","编译报错","单元测试失败","镜像构建失败","部署失败","部署后回滚","容器OOMKilled","容器反复重启","Pod Pending","Pod CrashLoopBackOff","Pod ImagePullBackOff","服务不可用","接口500错误","监控告警暴增","CPU飙高","内存泄漏","配置漂移","密钥泄露告警","发布事故","流水线卡住","制品丢失","健康检查失败","滚动发布卡住","回滚失败","构建结果不稳定","Pod被驱逐","接口响应超时","TLS握手失败"]}],"single":[{"key":"环节","label":"故障发生环节","options":["构建","部署","运行"]},{"key":"平台","label":"使用平台","options":["Docker","Kubernetes","Jenkins","GitLab CI","GitHub Actions","Ansible"]},{"key":"变更历史","label":"近期变更历史","options":["刚发布新版本","刚变更配置","刚扩容","无变更"]}],"number":[],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"隐藏协议口令…"}],"demo":{"故障现象":["容器OOMKilled","内存泄漏","监控告警暴增"],"环节":"运行","平台":"Kubernetes","变更历史":"刚发布新版本"}}"""
LEVEL_CF = {'紧急事故': 1.0, '优先处理': 0.92, '常规处理': 0.85, '观察': 0.78, '彩蛋模式': 0.98}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("DevOps 故障排查专家系统", "研发效能助手 · 根因分析 / 处置步骤 / 回滚与修复")
    kb.version = "2.2"
    kb.author = "SOLCAT Expert Systems Lab"
    for d in json.loads(_RULES_JSON):
        conds = [Condition(c[0], Operator(c[1]), c[2],
                           c[3] if len(c) > 3 else True,
                           c[4] if len(c) > 4 else False) for c in d["conds"]]
        acts = [
            Action("诊断", d["diag"], 1.0),
            Action("诊断:" + d["diag"], d["diag"], 1.0),
            Action("分级", d["level"], LEVEL_CF.get(d["level"], 0.8)),
            Action("建议#" + d["id"], d["advice"], 1.0, "recommend"),
        ]
        if d.get("egg"):
            acts.append(Action("彩蛋", d["egg"], 1.0))
        kb.add(Rule(d["id"], d["name"], conds, acts, cf=d["cf"],
                    priority=d["priority"], description=d["desc"],
                    tags={d["id"], d["level"]}))
    return kb


def diagnose(facts, verbose=True):
    """facts: dict 形式的事实，如 {"症状": ["慢查询激增"], "数据库类型": "MySQL"}"""
    kb = build_kb()
    eng = InferenceEngine(kb)
    flist = [Fact(k, v) for k, v in facts.items()]
    wm = eng.forward(flist)
    primary = wm.get("诊断")
    level = wm.get("分级")
    egg = wm.get("彩蛋")
    cands = sorted(
        [(k[3:], f.cf) for k, f in wm.items() if k.startswith("诊断:")],
        key=lambda x: x[1], reverse=True)
    advice = sorted(
        [(f.value, f.cf) for k, f in wm.items() if k.startswith("建议#")],
        key=lambda x: x[1], reverse=True)
    if verbose:
        print("=" * 62)
        print("◈ DevOps 故障排查专家系统 v2.2")
        print("=" * 62)
        print("输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【根因分析】")
        if egg:
            print("  ★ " + egg.value)
        elif primary:
            print("  • %s  置信度 %.1f%%" % (primary.value, primary.cf * 100))
        else:
            print("  (证据不足，未得到结论)")
        if level:
            print("  ◆ 处置等级: %s" % level.value)
        if len(cands) > 1:
            print("\n【候选结论（MYCIN CF）】")
            for name, cf in cands:
                print("  - %-24s %6.1f%%  %s" % (name, cf * 100, "#" * int(cf * 30)))
        print("\n【处置 / 回滚与修复】")
        for text, cf in advice:
            print("  → %s  (CF=%.1f%%)" % (text, cf * 100))
        print("\n【推理轨迹】")
        for line in eng.get_explanation().timeline():
            print("  " + line)
        print("=" * 62)
    return {"primary": primary.value if primary else None,
            "cf": round(primary.cf, 3) if primary else 0,
            "level": level.value if level else None,
            "candidates": cands, "advice": advice,
            "egg": egg.value if egg else None,
            "trace": eng.get_explanation().to_dict(),
            "kb_size": len(kb)}


if __name__ == "__main__":
    if "--export" in sys.argv:
        kb = build_kb()
        out = os.path.join(_HERE, "kb.json")
        kb_json = json.loads(kb.to_json())
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose(FACT_CONFIG["demo"])
