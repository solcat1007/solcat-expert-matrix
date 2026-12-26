# -*- coding: UTF-8 -*-
"""
数据库故障诊断专家系统
==================================================
复用 SOLCAT 专家系统内核（engine/core.py）构建的领域知识库。
共 26 条产生式规则，含 1 条隐藏彩蛋规则。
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

_RULES_JSON = r"""[{"id":"DBA-01","name":"连接池耗尽","cf":0.93,"diag":"数据库连接池耗尽","advice":"【排查】检查应用连接池配置(maxActive/maxLifetime)与数据库 max_connections、SHOW PROCESSLIST；【修复】调大连接池上限、及时关闭连接、引入连接复用；【预防】设置连接泄漏检测与告警，压测验证峰值连接数。","conds":[["症状","contains","连接数打满"],["症状","contains","连接池耗尽"]],"priority":60,"level":"紧急处理","desc":"","egg":null,"tags":["紧急处理","DBA-01"]},{"id":"DBA-02","name":"服务未启动或崩溃","cf":0.94,"diag":"数据库服务未启动或进程崩溃","advice":"【排查】systemctl status 查服务状态、查看 error log 与 dmesg OOM 记录；【修复】按日志修复配置后重启服务，必要时从备份恢复；【预防】配置 systemd 自动拉起与磁盘/内存告警。","conds":[["症状","contains","连接被拒绝"],["症状","contains","服务无法启动"]],"priority":62,"level":"紧急处理","desc":"","egg":null,"tags":["紧急处理","DBA-02"]},{"id":"DBA-03","name":"端口被网络阻断","cf":0.86,"diag":"网络或防火墙阻断数据库端口","advice":"【排查】telnet/nc 探测端口、检查 iptables/security group、确认 bind-address；【修复】放行端口、修正监听地址；【预防】网络变更前后做连通性校验。","conds":[["症状","contains","端口不可达"],["症状","contains","连接超时"]],"priority":45,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","DBA-03"]},{"id":"DBA-04","name":"账号权限配置错误","cf":0.85,"diag":"账号权限或认证配置错误","advice":"【排查】核对用户授权 GRANT/SHOW GRANTS、检查 host 白名单与认证插件；【修复】按最小权限重新授权；【预防】权限变更纳入审计与版本管理。","conds":[["症状","contains","权限不足"]],"priority":30,"level":"常规排查","desc":"","egg":null,"tags":["常规排查","DBA-04"]},{"id":"DBA-05","name":"索引失效","cf":0.92,"diag":"索引缺失或失效导致慢查询","advice":"【排查】EXPLAIN 分析执行计划、检查 WHERE 隐式转换与函数使用、ANALYZE TABLE 更新统计信息；【修复】补充合适索引、改写 SQL；【预防】上线前 SQL 审核与慢查询基线告警。","conds":[["症状","contains","慢查询激增"],["症状","contains","索引失效"]],"priority":58,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","DBA-05"]},{"id":"DBA-06","name":"全表扫描","cf":0.9,"diag":"全表扫描导致性能下降","advice":"【排查】EXPLAIN 确认 type=ALL、检查是否有可用索引、统计信息是否过期；【修复】建立索引或分区、优化查询条件；【预防】大表变更走在线 DDL 并监控扫描行数。","conds":[["症状","contains","慢查询激增"],["症状","contains","全表扫描"]],"priority":55,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","DBA-06"]},{"id":"DBA-07","name":"慢查询引发CPU飙高","cf":0.91,"diag":"慢查询导致 CPU 飙高","advice":"【排查】top/pt-tools 定位高 CPU 线程、抓取 slow log 与 processlist；【修复】限流或 Kill 问题 SQL、优化索引与 SQL；【预防】设置查询超时与资源组隔离。","conds":[["症状","contains","CPU飙高"],["症状","contains","慢查询激增"]],"priority":57,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","DBA-07"]},{"id":"DBA-08","name":"事务死锁","cf":0.94,"diag":"事务死锁","advice":"【排查】SHOW ENGINE INNODB STATUS 查看死锁日志、分析加锁顺序；【修复】统一业务加锁顺序、拆大事务、重试机制；【预防】监控死锁次数并设置告警。","conds":[["症状","contains","死锁报错"]],"priority":56,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","DBA-08"]},{"id":"DBA-09","name":"在线DDL锁表","cf":0.92,"diag":"在线 DDL 引发长事务锁表","advice":"【排查】查看 information_schema.innodb_trx 长事务、检查 DDL 进度；【修复】调度低峰执行、使用 Online DDL/pt-osc；【预防】变更窗口审批与 MDL 锁监控。","conds":[["症状","contains","锁等待超时"],["操作场景","==","在线DDL"]],"priority":54,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","DBA-09"]},{"id":"DBA-10","name":"大事务锁表","cf":0.9,"diag":"批量导入大事务导致锁等待","advice":"【排查】检查未提交事务、批量任务大小与锁等待；【修复】分批提交、降低单事务行数；【预防】批量作业限流并避开业务高峰。","conds":[["症状","contains","锁等待超时"],["操作场景","==","批量导入"]],"priority":53,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","DBA-10"]},{"id":"DBA-11","name":"高峰主从延迟","cf":0.88,"diag":"业务高峰主从复制延迟","advice":"【排查】SHOW SLAVE STATUS 看 Seconds_Behind_Master、对比主库写入速率；【修复】读分流、并行复制、提升从库性能；【预防】延迟阈值告警与读写分离策略。","conds":[["症状","contains","主从延迟"],["操作场景","==","业务高峰"]],"priority":50,"level":"常规排查","desc":"","egg":null,"tags":["常规排查","DBA-11"]},{"id":"DBA-12","name":"大库复制延迟","cf":0.86,"diag":"大数据量导致主从复制延迟","advice":"【排查】检查单表大小、binlog 格式与大事务、从库 IO/CPU；【修复】分库分表、开启并行复制、优化大事务；【预防】大表治理与复制延迟监控。","conds":[["症状","contains","主从延迟"],["数据量级","==","大于1TB"]],"priority":49,"level":"常规排查","desc":"","egg":null,"tags":["常规排查","DBA-12"]},{"id":"DBA-13","name":"binlog写满","cf":0.94,"diag":"binlog 写满导致复制中断","advice":"【排查】df -h 查看磁盘、检查 expire_logs_days 与 binlog 保留策略；【修复】清理过期 binlog、扩容磁盘；【预防】设置 binlog 保留时长与磁盘水位告警。","conds":[["症状","contains","复制中断"],["症状","contains","binlog写满"]],"priority":61,"level":"紧急处理","desc":"","egg":null,"tags":["紧急处理","DBA-13"]},{"id":"DBA-14","name":"主从数据冲突","cf":0.92,"diag":"主从数据冲突导致复制停止","advice":"【排查】查看复制报错 SQL 与冲突记录、核对主从数据；【修复】按策略跳过冲突或修复数据后重启复制；【预防】禁止从库写入、启用只读与冲突检测。","conds":[["症状","contains","复制中断"],["症状","contains","数据不一致"]],"priority":59,"level":"紧急处理","desc":"","egg":null,"tags":["紧急处理","DBA-14"]},{"id":"DBA-15","name":"磁盘满致备份失败","cf":0.93,"diag":"磁盘空间不足导致备份失败","advice":"【排查】df -h 检查备份目录、查看备份日志报错；【修复】清理旧备份、扩容或改用远程存储；【预防】备份空间水位告警与定期清理策略。","conds":[["症状","contains","磁盘空间不足"],["症状","contains","备份失败"]],"priority":60,"level":"紧急处理","desc":"","egg":null,"tags":["紧急处理","DBA-15"]},{"id":"DBA-16","name":"磁盘空间耗尽","cf":0.95,"diag":"磁盘空间耗尽","advice":"【排查】df/du 定位大文件、检查 binlog/临时表/慢日志；【修复】清理可删文件并扩容、临时调小保留周期；【预防】多级磁盘告警与容量规划。","conds":[["症状","contains","磁盘空间不足"],["症状","contains","binlog写满"]],"priority":63,"level":"紧急处理","desc":"","egg":null,"tags":["紧急处理","DBA-16"]},{"id":"DBA-17","name":"备份权限不足","cf":0.87,"diag":"备份账号权限不足","advice":"【排查】查看备份日志权限错误、核对备份账号所需权限；【修复】授予 BACKUP/LOCK TABLES/SELECT 等必要权限；【预防】备份账号单独管理并定期演练恢复。","conds":[["症状","contains","备份失败"],["症状","contains","权限不足"]],"priority":40,"level":"常规排查","desc":"","egg":null,"tags":["常规排查","DBA-17"]},{"id":"DBA-18","name":"升级备份兼容问题","cf":0.85,"diag":"版本升级导致备份兼容性问题","advice":"【排查】核对新旧版本备份工具与格式、查看升级文档；【修复】升级前后使用兼容模式导出导入并验证；【预防】升级前做备份可恢复性演练。","conds":[["症状","contains","备份文件损坏"],["操作场景","==","版本升级"]],"priority":38,"level":"常规排查","desc":"","egg":null,"tags":["常规排查","DBA-18"]},{"id":"DBA-19","name":"内存不足OOM","cf":0.94,"diag":"内存不足导致 OOM","advice":"【排查】dmesg 查 OOM killer、检查 buffer pool 与 Swap 使用；【修复】调低缓冲池、扩容内存、优化查询；【预防】内存水位告警与 Swap 监控。","conds":[["症状","contains","内存溢出OOM"],["症状","contains","Swap频繁"]],"priority":60,"level":"紧急处理","desc":"","egg":null,"tags":["紧急处理","DBA-19"]},{"id":"DBA-20","name":"Redis缓存击穿","cf":0.91,"diag":"Redis 缓存击穿","advice":"【排查】监控 key 访问与击穿日志、检查热点 key 过期策略；【修复】互斥锁重建、热点 key 永不过期、布隆过滤；【预防】热点探测与多级缓存。","conds":[["数据库类型","==","Redis"],["症状","contains","缓存击穿"]],"priority":52,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","DBA-20"]},{"id":"DBA-21","name":"Redis缓存雪崩","cf":0.92,"diag":"Redis 缓存雪崩","advice":"【排查】检查大量 key 同时过期、Redis 是否不可用；【修复】过期时间加随机值、服务降级与熔断、集群高可用；【预防】错峰过期与降级预案演练。","conds":[["数据库类型","==","Redis"],["症状","contains","缓存雪崩"]],"priority":53,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","DBA-21"]},{"id":"DBA-22","name":"字符集不一致","cf":0.88,"diag":"字符集/编码配置不一致导致乱码","advice":"【排查】检查库/表/字段/连接字符集与客户端编码；【修复】统一 utf8mb4 并转换已有数据；【预防】建库规范与连接串显式指定编码。","conds":[["症状","contains","乱码"]],"priority":35,"level":"常规排查","desc":"","egg":null,"tags":["常规排查","DBA-22"]},{"id":"DBA-23","name":"主从切换数据不一致","cf":0.89,"diag":"主从切换导致数据不一致","advice":"【排查】对比切换前后位点与数据、检查半同步配置；【修复】按不一致范围修复数据、校正复制拓扑；【预防】切换前校验延迟与数据一致性。","conds":[["症状","contains","数据不一致"],["操作场景","==","主从切换"]],"priority":51,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","DBA-23"]},{"id":"DBA-24","name":"数据表损坏","cf":0.9,"diag":"数据表/索引损坏","advice":"【排查】CHECK TABLE 检查、查看错误日志；【修复】REPAIR/OPTIMIZE TABLE 或从备份重建；【预防】定期一致性校验与 UPS 保障。","conds":[["症状","contains","表损坏"]],"priority":48,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","DBA-24"]},{"id":"DBA-25","name":"缓冲池配置不足","cf":0.86,"diag":"大数据量缓冲池配置不足","advice":"【排查】检查 innodb_buffer_pool_size 命中率与数据量级；【修复】调大缓冲池比例至内存 60-75%、预热热数据；【预防】容量评估与命中率监控。","conds":[["症状","contains","内存溢出OOM"],["数据量级","==","大于1TB"]],"priority":44,"level":"常规排查","desc":"","egg":null,"tags":["常规排查","DBA-25"]},{"id":"DBA-26","name":"在线DDL锁表阻塞业务","cf":0.92,"level":"优先排查","diag":"在线DDL元数据锁(MDL)阻塞写请求","advice":"业务高峰期执行 ALTER TABLE 极易与长事务互锁导致全表 MDL 等待雪崩：立即定位并 kill 阻塞长事务，后续大表结构变更统一改用 pt-osc 或 gh-ost 无锁工具。","conds":[["操作场景","==","在线DDL"],["症状","contains","锁等待超时"]],"priority":28,"desc":"","egg":null},{"id":"DBA-27","name":"Redis缓存雪崩击穿突发","cf":0.93,"level":"紧急处理","diag":"缓存击穿或大面积同时失效引发雪崩","advice":"热点 Key 过期或大量 Key 同时 TTL 到期会将流量瞬间砸穿到底层库：启用互斥锁重建或逻辑过期，对缓存 TTL 加随机抖动并开启降级熔断。","conds":[["数据库类型","==","Redis"],["症状","contains","缓存雪崩"]],"priority":31,"desc":"","egg":null},{"id":"DBA-28","name":"Binlog写满致磁盘爆满停写","cf":0.96,"level":"紧急处理","diag":"Binlog日志堆积占满磁盘空间","advice":"磁盘写满会直接导致数据库 hang 死甚至拒绝写入：切勿直接 rm 删除 binlog 文件（会破坏主从与恢复），使用 PURGE BINARY LOGS 安全清理并设置 binlog_expire_logs_seconds。","conds":[["症状","contains","binlog写满"],["症状","contains","磁盘空间不足"]],"priority":35,"desc":"","egg":null},{"id":"DBA-29","name":"连接池耗尽伴慢查询雪崩联动","cf":0.95,"level":"紧急处理","diag":"全表慢查询拖死数据库连接池连锁雪崩","advice":"【二阶推导】连接池耗尽并发出现全表扫描慢查询时，单纯扩容连接数只会加剧 CPU 与锁争抢雪崩：立即限流或熔断慢 SQL 来源接口，补建联合索引释放活跃线程。","conds":[["诊断:数据库连接池耗尽","==","数据库连接池耗尽"],["症状","contains","全表扫描"]],"priority":36,"desc":"二阶推理","egg":null},{"id":"DBA-30","name":"大库缓冲不足伴Swap颠簸","cf":0.93,"level":"优先排查","diag":"TB级大库内存淘汰与Swap抖动连锁退化","advice":"【三阶推导】TB 级库若内存缓冲不足再触发操作系统频繁 Swap 换页，会导致 QPS 断崖式暴跌甚至 OOM 被杀：下调 vm.swappiness=1，核查 buffer_pool 与连接内存上限并开启只读分流。","conds":[["诊断:大数据量缓冲池配置不足","==","大数据量缓冲池配置不足"],["症状","contains","Swap频繁"]],"priority":34,"desc":"三阶推理","egg":null},{"id":"DBA-EGG","name":"SQLCAT-DBA 隐藏协议","cf":0.98,"diag":"数据库诊断隐藏模式已激活","advice":"★ 你发现了 SOLCAT 数据库诊断隐藏协议：所有故障终将被定位，索引永不止息。","conds":[["关键词","contains","SQLCAT-DBA"]],"priority":99,"level":"彩蛋模式","desc":"","egg":"★ 你发现了 SOLCAT 数据库诊断隐藏协议：所有故障终将被定位，索引永不止息。","tags":["彩蛋模式","DBA-EGG"]}]"""
_FACTS_JSON = r"""{"multi": [{"key": "症状", "label": "观察到的数据库症状（可多选）", "options": ["连接被拒绝", "连接数打满", "连接超时", "慢查询激增", "CPU飙高", "死锁报错", "锁等待超时", "主从延迟", "复制中断", "磁盘空间不足", "索引失效", "全表扫描", "内存溢出OOM", "Swap频繁", "备份失败", "备份文件损坏", "乱码", "数据不一致", "服务无法启动", "端口不可达", "权限不足", "表损坏", "binlog写满", "连接池耗尽", "缓存击穿", "缓存雪崩"]}], "single": [{"key": "数据库类型", "label": "数据库类型", "options": ["MySQL", "PostgreSQL", "Redis", "MongoDB", "Oracle", "SQL Server"]}, {"key": "版本", "label": "主要版本", "options": ["MySQL 5.7", "MySQL 8.0", "PG 12", "PG 14", "Redis 6.x", "Redis 7.x", "其他"]}, {"key": "数据量级", "label": "数据量级", "options": ["小于1GB", "1-100GB", "100GB-1TB", "大于1TB"]}, {"key": "操作场景", "label": "当前操作场景", "options": ["日常查询", "批量导入", "业务高峰", "在线DDL", "备份窗口", "主从切换", "版本升级"]}], "number": [{"key": "持续分钟", "label": "故障持续时长（分钟，选填）", "min": 0, "max": 100000}], "text": [{"key": "关键词", "label": "特殊关键词（可选）", "placeholder": "隐藏协议口令…"}], "demo": {"症状": ["慢查询激增", "索引失效", "CPU飙高"], "数据库类型": "MySQL", "版本": "MySQL 8.0", "数据量级": "100GB-1TB", "操作场景": "业务高峰"}}"""
LEVEL_CF = {'紧急处理': 1.0, '优先排查': 0.92, '常规排查': 0.85, '观察': 0.78, '彩蛋模式': 0.98}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("数据库故障诊断专家系统", "DBA 排障助手 · 故障定位 / 排查步骤 / 修复与预防")
    kb.version = "2.1"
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
        print("◈ 数据库故障诊断专家系统 v2.1")
        print("=" * 62)
        print("输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【故障定位】")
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
        print("\n【排查 / 修复 / 预防】")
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
