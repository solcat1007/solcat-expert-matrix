# -*- coding: UTF-8 -*-
"""
网络安全事件研判专家系统
==================================================
复用 SOLCAT 专家系统内核（engine/core.py）构建的领域知识库。
共 25 条产生式规则，含 1 条隐藏彩蛋规则。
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

_RULES_JSON = r'''[{"id":"SEC-01","name":"钓鱼邮件投递","cf":0.92,"level":"封禁","diag":"钓鱼邮件投递","advice":"撤回同类邮件、删除投递规则；封禁发件域名；对点击用户强制改密并开展钓鱼演练。","conds":[["特征","contains","可疑附件",true,false],["特征","contains","邮件伪装发件人",true,false]],"priority":20,"desc":"","egg":null},{"id":"SEC-02","name":"钓鱼导致账号失陷","cf":0.95,"level":"隔离处置","diag":"钓鱼攻击导致账号失陷","advice":"立即隔离终端、重置账号凭证、吊销会话令牌；排查邮箱转发规则与后续横向行为。","conds":[["特征","contains","钓鱼链接点击",true,false],["特征","contains","异常登录",true,false],["特征","contains","陌生IP",true,false]],"priority":50,"desc":"","egg":null},{"id":"SEC-03","name":"暴力破解成功","cf":0.94,"level":"隔离处置","diag":"暴力破解成功（账号失陷）","advice":"封禁来源 IP、强制重置密码、启用 MFA；核查异常时段的操作日志。","conds":[["特征","contains","大量失败登录",true,false],["特征","contains","异常登录",true,false],["时段","==","深夜",true,false]],"priority":48,"desc":"","egg":null},{"id":"SEC-04","name":"暴力破解未遂","cf":0.88,"level":"封禁","diag":"暴力破解（未遂）","advice":"封禁攻击 IP、检查账号锁定策略；评估是否启用登录失败阈值与验证码。","conds":[["特征","contains","大量失败登录",true,false],["特征","contains","账号锁定",true,false]],"priority":18,"desc":"","egg":null},{"id":"SEC-05","name":"勒索病毒加密","cf":0.98,"level":"立即上报","diag":"勒索病毒事件","advice":"立即断网隔离、保留勒索信与样本、不要支付赎金；启动应急预案并上报管理层。","conds":[["特征","contains","文件被加密",true,false],["特征","contains","勒索留言",true,false]],"priority":70,"desc":"","egg":null},{"id":"SEC-06","name":"勒索蠕虫扩散","cf":0.98,"level":"立即上报","diag":"勒索蠕虫大面积扩散","advice":"全网隔离受感染网段、关闭 445/3389 等横向端口；统一杀毒并上报监管。","conds":[["特征","contains","文件被加密",true,false],["特征","contains","横向扫描",true,false],["影响范围","==","大面积",true,false]],"priority":72,"desc":"","egg":null},{"id":"SEC-07","name":"木马后门（C2 通信）","cf":0.95,"level":"隔离处置","diag":"木马后门/C2 通信","advice":"隔离主机、抓取内存与网络 IOC；封禁 C2 域名/IP，溯源投递渠道。","conds":[["特征","contains","外联C2",true,false],["特征","contains","进程注入",true,false]],"priority":52,"desc":"","egg":null},{"id":"SEC-08","name":"挖矿木马","cf":0.93,"level":"隔离处置","diag":"挖矿木马感染","advice":"终止挖矿进程、清除定时任务与启动项；检查是否被横向投递其他载荷。","conds":[["特征","contains","挖矿进程",true,false],["特征","contains","外联C2",true,false]],"priority":44,"desc":"","egg":null},{"id":"SEC-09","name":"Webshell 入侵","cf":0.96,"level":"隔离处置","diag":"Webshell 入侵","advice":"下线 Web 目录可疑脚本、保留访问日志取证；修复上传漏洞与弱口令。","conds":[["特征","contains","webshell告警",true,false],["资产类型","==","服务器",true,false]],"priority":54,"desc":"","egg":null},{"id":"SEC-10","name":"内网横向移动","cf":0.96,"level":"隔离处置","diag":"内网横向移动","advice":"隔离涉事主机与网段、重置域账号、检查 SMB/WMI 远程执行痕迹。","conds":[["特征","contains","横向扫描",true,false],["特征","contains","提权行为",true,false]],"priority":56,"desc":"","egg":null},{"id":"SEC-11","name":"域控沦陷","cf":0.99,"level":"立即上报","diag":"域控制器沦陷（最高级）","advice":"立即隔离域控、重置 KRBTGT 双次密码、启用应急目录恢复；上报并启动红蓝对抗复盘。","conds":[["特征","contains","域控异常",true,false],["特征","contains","特权账号异地登录",true,false]],"priority":80,"desc":"","egg":null},{"id":"SEC-12","name":"数据泄露","cf":0.97,"level":"立即上报","diag":"敏感数据泄露","advice":"封禁外发通道、留存 DB 审计与流量日志；按数据合规要求上报并通知相关方。","conds":[["特征","contains","数据库导出",true,false],["特征","contains","异常外发流量",true,false]],"priority":76,"desc":"","egg":null},{"id":"SEC-13","name":"DDoS 攻击","cf":0.96,"level":"封禁","diag":"DDoS 攻击","advice":"启用高防/限流与 Anycast 清洗；联系 ISP 上游封堵；保障核心业务带宽。","conds":[["特征","contains","流量激增",true,false],["影响范围","==","大面积",true,false]],"priority":64,"desc":"","egg":null},{"id":"SEC-14","name":"DNS 隧道外传","cf":0.94,"level":"封禁","diag":"DNS 隧道数据外传","advice":"封禁可疑域名与递归查询；分析 DNS 日志中的长子域名与高频 TXT 记录。","conds":[["特征","contains","DNS隧道",true,false],["特征","contains","异常外发流量",true,false]],"priority":46,"desc":"","egg":null},{"id":"SEC-15","name":"反弹 Shell","cf":0.96,"level":"隔离处置","diag":"反弹 Shell 控制","advice":"断开主机网络、抓取进程树与连接；排查持久化项，重建系统更稳妥。","conds":[["特征","contains","反弹Shell",true,false],["资产类型","==","服务器",true,false]],"priority":55,"desc":"","egg":null},{"id":"SEC-16","name":"弱口令风险","cf":0.85,"level":"封禁","diag":"弱口令暴露风险","advice":"强制修改弱口令、启用 MFA 与密码复杂度策略；排查暴露在公网的数据库。","conds":[["特征","contains","弱口令",true,false],["资产类型","==","数据库",true,false]],"priority":15,"desc":"","egg":null},{"id":"SEC-17","name":"深夜异常运维登录","cf":0.9,"level":"核实观察","diag":"深夜异常登录（待核实）","advice":"联系当事人确认是否为合法运维；核对跳板机记录与工单系统。","conds":[["特征","contains","异常登录",true,false],["特征","contains","陌生IP",true,false],["时段","==","深夜",true,false]],"priority":30,"desc":"","egg":null},{"id":"SEC-18","name":"周末异常登录","cf":0.82,"level":"核实观察","diag":"周末异常登录（待核实）","advice":"核实是否有审批的周末变更；检查登录来源地理位置与设备指纹。","conds":[["特征","contains","异常登录",true,false],["时段","==","周末",true,false]],"priority":12,"desc":"","egg":null},{"id":"SEC-19","name":"工控主机遭入侵","cf":0.97,"level":"立即上报","diag":"工控主机入侵（高危）","advice":"物理隔离工控网络、禁止 U 盘交叉使用；保留 PLC 日志并上报安全主管部门。","conds":[["资产类型","==","工控主机",true,false],["特征","contains","进程注入",true,false]],"priority":74,"desc":"","egg":null},{"id":"SEC-20","name":"供应链投毒","cf":0.9,"level":"隔离处置","diag":"疑似供应链投毒","advice":"暂停使用可疑组件/镜像、锁定依赖版本；对构建机与发布链路做完整审计。","conds":[["特征","contains","可疑附件",true,false],["特征","contains","外联C2",true,false],["时段","==","深夜",true,false]],"priority":42,"desc":"","egg":null},{"id":"SEC-21","name":"内网扫描探测","cf":0.84,"level":"封禁","diag":"内网扫描探测","advice":"封禁扫描源、检查网络设备的 ACL；确认是否为授权漏扫任务。","conds":[["特征","contains","横向扫描",true,false],["资产类型","==","网络设备",true,false]],"priority":14,"desc":"","egg":null},{"id":"SEC-22","name":"缓冲区溢出攻击","cf":0.9,"level":"隔离处置","diag":"缓冲区溢出攻击尝试","advice":"确认目标服务是否被打穿、提升补丁等级；部署 WAF 规则并留存攻击载荷。","conds":[["特征","contains","缓冲区溢出告警",true,false],["资产类型","==","服务器",true,false]],"priority":38,"desc":"","egg":null},{"id":"SEC-23","name":"撞库攻击","cf":0.86,"level":"封禁","diag":"撞库攻击","advice":"启用 IP 限速与验证码；对命中账号强制改密，排查是否有撞库成功。","conds":[["特征","contains","大量失败登录",true,false],["时段","==","工作时间",true,false],["影响范围","==","少量主机",true,false]],"priority":16,"desc":"","egg":null},{"id":"SEC-24","name":"云凭证泄露","cf":0.95,"level":"立即上报","diag":"云平台凭证泄露","advice":"轮换 AK/SK 与临时令牌、检查云审计日志中的异常 API 调用；开启 MFA。","conds":[["资产类型","==","云平台",true,false],["特征","contains","异常登录",true,false],["特征","contains","异常外发流量",true,false]],"priority":68,"desc":"","egg":null},{"id":"SEC-25","name":"内网横向扫描与域控高危预警","cf":0.96,"level":"立即上报","diag":"内网横向移动逼近域控制器高危事件","advice":"当域控制器或核心服务器监测到 SMB/WinRM 横向扫描并发出提权行为告警时，攻击者已进入 Kill Chain 后期：立即隔离受控跳板机、禁用可疑域管凭据并导出全网 Kerberos 票据日志。","conds":[["特征","contains","横向扫描"],["特征","contains","域控异常"]],"priority":38,"desc":"","egg":null},{"id":"SEC-26","name":"恶意挖矿进程占满算力告警","cf":0.91,"level":"隔离处置","diag":"主机被植入加密货币挖矿木马","advice":"发现挖矿进程伴随外联矿池流量：切勿仅 kill 进程了事（常伴定时任务/systemd 守护拉起），需全面排查 crontab、SSH authorized_keys、Web 漏洞入口并断网清理持久化项。","conds":[["特征","contains","挖矿进程"],["资产类型","==","服务器"]],"priority":32,"desc":"","egg":null},{"id":"SEC-27","name":"Webshell告警与反弹Shell联动","cf":0.97,"level":"立即上报","diag":"Web应用已被攻破并建立交互式后门","advice":"Webshell 告警叠加反弹 Shell 表明攻击者已获得服务器交互控制权：立即摘除该节点负载均衡/WAF 封禁源 IP，保留内存与 Web 访问日志取证并排查上传漏洞与反序列化入口。","conds":[["特征","contains","webshell告警"],["特征","contains","反弹Shell"]],"priority":39,"desc":"","egg":null},{"id":"SEC-28","name":"钓鱼失陷叠加外发流量数据窃密","cf":0.96,"level":"立即上报","diag":"钓鱼失陷主机已进入敏感数据外传阶段","advice":"【二阶推导】钓鱼攻击导致账号失陷后又检测到异常外发流量或 DNS 隧道，说明攻击已从入口突破升级为实质性数据外泄：立即在网关阻断外联 C2 并强制全盘重置该账号及关联会话 Token。","conds":[["诊断:钓鱼攻击导致账号失陷","==","钓鱼攻击导致账号失陷"],["特征","contains","异常外发流量"]],"priority":40,"desc":"二阶推理","egg":null},{"id":"SEC-29","name":"深夜爆破失陷叠加数据库导出升级","cf":0.98,"level":"立即上报","diag":"高危拖库事件（爆破失陷兼批量导出）","advice":"【三阶推导】深夜暴力破解成功并直接发起数据库导出行为属于最高等级数据泄露事件：立即阻断数据库外联访问、吊销所有静态账号密钥、冻结快照留存证据并按合规要求启动安全应急通告。","conds":[["诊断:暴力破解成功（账号失陷）","==","暴力破解成功（账号失陷）"],["特征","contains","数据库导出"]],"priority":42,"desc":"三阶推理","egg":null},{"id":"SEC-EGG","name":"APT-SOLCAT（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"APT-SOLCAT（国家级彩蛋威胁）","advice":"警报：检测到传说级 APT-SOLCAT！该组织只用 Konami 秘籍通信。本条为幽默彩蛋，请勿写入真实 IOC 库。","conds":[["关键词","contains","APT-SOLCAT",true,false]],"priority":999,"desc":"隐藏彩蛋规则：输入 APT-SOLCAT 触发","egg":"🕵️ 隐藏报告已生成：APT-SOLCAT —— 攻击链：↑↑↓↓←→←→BA → 彩蛋权限提升。"}]'''
_FACTS_JSON = r'''{"multi": [{"key": "特征", "label": "观察到的事件特征", "options": ["异常登录", "大量失败登录", "陌生IP", "可疑附件", "钓鱼链接点击", "邮件伪装发件人", "文件被加密", "勒索留言", "外联C2", "异常外发流量", "webshell告警", "提权行为", "横向扫描", "域控异常", "进程注入", "挖矿进程", "弱口令", "数据库导出", "缓冲区溢出告警", "反弹Shell", "DNS隧道", "流量激增", "账号锁定", "特权账号异地登录"]}], "single": [{"key": "资产类型", "label": "受影响资产", "options": ["办公终端", "服务器", "数据库", "域控制器", "网络设备", "云平台", "工控主机", "邮件网关"]}, {"key": "时段", "label": "发生时段", "options": ["工作时间", "深夜", "周末", "节假日"]}, {"key": "影响范围", "label": "影响范围", "options": ["单机", "少量主机", "大面积"]}], "number": [], "text": [{"key": "关键词", "label": "威胁情报关键词（可选）", "placeholder": "IOC / 组织名…"}], "demo": {"特征": ["文件被加密", "勒索留言", "横向扫描", "提权行为"], "资产类型": "服务器", "时段": "深夜", "影响范围": "少量主机"}}'''
LEVEL_CF = {'立即上报': 1.0, '隔离处置': 0.95, '封禁': 0.9, '核实观察': 0.8, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("网络安全事件研判专家系统", "SOC 分析师助手 · 威胁研判 / 处置建议 / 推理轨迹")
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
    """facts: dict 形式的事实，如 {"症状": ["发烧", "咳嗽"], "体温": 39}"""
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
        print("◈ 网络安全事件研判专家系统 v2.1")
        print("=" * 62)
        print("输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【威胁研判】")
        if egg:
            print("  ★ " + egg.value)
        elif primary:
            print("  • %s  置信度 %.1f%%" % (primary.value, primary.cf * 100))
        else:
            print("  (证据不足，未得到结论)")
        if level:
            print("  ◆ 处置建议等级: %s" % level.value)
        if len(cands) > 1:
            print("\n【候选结论】")
            for name, cf in cands:
                print("  - %-24s %6.1f%%  %s" % (name, cf * 100, "#" * int(cf * 30)))
        print("\n【处置建议】")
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
        with open(out, "w", encoding="utf-8") as f:
            f.write(kb.to_json())
        kb_json = json.loads(kb.to_json())
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose({'特征': ['文件被加密', '勒索留言', '横向扫描', '提权行为'], '资产类型': '服务器', '时段': '深夜', '影响范围': '少量主机'})
