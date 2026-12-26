# -*- coding: UTF-8 -*-
"""
网络故障诊断专家系统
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

_RULES_JSON = r"""[{"id":"NET-01","name":"物理链路故障","cf":0.93,"diag":"物理链路故障（网线/接口）","advice":"【排查】检查网线/光模块/接口灯、ethtool 与链路日志；【修复】更换线缆或端口、重做水晶头；【预防】标签管理与链路冗余。","conds":[["故障现象","contains","完全无法上网"],["网络层级","==","物理层"]],"priority":62,"level":"紧急中断","desc":"","egg":null,"tags":["紧急中断","NET-01"]},{"id":"NET-02","name":"DHCP服务异常","cf":0.91,"diag":"DHCP 服务异常导致获取不到 IP","advice":"【排查】检查 DHCP 地址池是否耗尽、服务端日志与 67/68 端口；【修复】释放/扩容地址池、重启 DHCP 服务；【预防】地址池余量告警与租期规划。","conds":[["故障现象","contains","获取不到IP"]],"priority":52,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","NET-02"]},{"id":"NET-03","name":"IP地址冲突","cf":0.94,"diag":"IP 地址冲突","advice":"【排查】arping 检测冲突、核对 DHCP 与静态地址分配；【修复】释放冲突地址、规范静态 IP 登记；【预防】DHCP Snooping 与地址台账。","conds":[["故障现象","contains","IP地址冲突"]],"priority":56,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","NET-03"]},{"id":"NET-04","name":"DNS解析故障","cf":0.93,"diag":"DNS 配置或服务故障","advice":"【排查】nslookup/dig 测试、检查 /etc/resolv.conf 与 DNS 服务器连通性；【修复】更换可用 DNS、清理缓存；【预防】多 DNS 冗余与解析监控。","conds":[["故障现象","contains","DNS解析失败"]],"priority":54,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","NET-04"]},{"id":"NET-05","name":"单机访问策略异常","cf":0.82,"diag":"单机访问策略或缓存异常","advice":"【排查】对比同网段其他主机、检查本机hosts/代理/防火墙与浏览器缓存；【修复】清理本机配置与缓存；【预防】终端标准化与配置基线。","conds":[["故障现象","contains","无法访问特定网站"],["作用域","==","单机"]],"priority":30,"level":"观察","desc":"","egg":null,"tags":["观察","NET-05"]},{"id":"NET-06","name":"防火墙策略阻断","cf":0.92,"diag":"防火墙策略阻断","advice":"【排查】检查 iptables/firewalld/安全组规则与命中日志；【修复】放行必要端口与源地址；【预防】策略变更评审与定期审计。","conds":[["故障现象","contains","防火墙拦截"]],"priority":55,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","NET-06"]},{"id":"NET-07","name":"路由或网关配置错误","cf":0.91,"diag":"路由表或默认网关配置错误","advice":"【排查】route -n / ip route 检查、traceroute 定位断点；【修复】修正默认网关与静态路由；【预防】配置备份与变更校验。","conds":[["故障现象","contains","路由不可达"]],"priority":53,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","NET-07"]},{"id":"NET-08","name":"二层环路","cf":0.95,"diag":"交换机二层环路","advice":"【排查】查看 MAC 地址表漂移与 STP 状态、定位环路端口；【修复】启用 STP/RSTP、拔除环路连线；【预防】环路保护与端口安全策略。","conds":[["故障现象","contains","网络环路"],["设备类型","==","交换机"]],"priority":64,"level":"紧急中断","desc":"","egg":null,"tags":["紧急中断","NET-08"]},{"id":"NET-09","name":"广播风暴","cf":0.94,"diag":"广播风暴","advice":"【排查】抓包统计广播包比例、检查 VLAN 与异常设备；【修复】隔离风暴源、配置广播抑制与 VLAN 划分；【预防】风暴控制阈值告警。","conds":[["故障现象","contains","广播风暴"],["设备类型","==","交换机"]],"priority":62,"level":"紧急中断","desc":"","egg":null,"tags":["紧急中断","NET-09"]},{"id":"NET-10","name":"ARP异常","cf":0.88,"diag":"ARP 欺骗或缓存异常","advice":"【排查】arp -a 对比网关 MAC、抓包检查异常 ARP 应答；【修复】清除 ARP 缓存、绑定静态 ARP、排查中毒主机；【预防】DHCP Snooping + DAI。","conds":[["故障现象","contains","ARP异常"]],"priority":46,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","NET-10"]},{"id":"NET-11","name":"WiFi覆盖或干扰","cf":0.9,"diag":"WiFi 信号弱或干扰","advice":"【排查】测量 RSSI/SNR、扫描信道占用与干扰源；【修复】调整 AP 位置与信道、增加 AP 覆盖；【预防】无线勘测与信道规划。","conds":[["故障现象","contains","WiFi信号弱"]],"priority":42,"level":"常规排查","desc":"","egg":null,"tags":["常规排查","NET-11"]},{"id":"NET-12","name":"AP上行链路故障","cf":0.89,"diag":"无线 AP 上行链路故障","advice":"【排查】检查 AP 上联口状态与 PoE 供电、查看 AP 日志；【修复】修复上联链路或供电；【预防】AP 链路监控与冗余上联。","conds":[["故障现象","contains","WiFi连上无网络"],["设备类型","==","无线AP"]],"priority":48,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","NET-12"]},{"id":"NET-13","name":"VPN认证配置故障","cf":0.91,"diag":"VPN 连接认证或配置故障","advice":"【排查】查看 VPN 客户端日志、核对账号/证书/加密套件；【修复】重新下发配置或续期证书；【预防】证书到期提醒与配置标准化。","conds":[["故障现象","contains","VPN连接失败"]],"priority":50,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","NET-13"]},{"id":"NET-14","name":"VPN隧道不稳定","cf":0.87,"diag":"VPN 隧道断连/不稳定","advice":"【排查】检查 MTU、心跳保活与网络抖动；【修复】调整 MTU/MSS、开启 DPD 保活；【预防】链路质量监控与多线路备份。","conds":[["故障现象","contains","VPN断连"]],"priority":44,"level":"常规排查","desc":"","egg":null,"tags":["常规排查","NET-14"]},{"id":"NET-15","name":"NAT会话表满","cf":0.9,"diag":"NAT 转换失败或会话表满","advice":"【排查】查看 NAT 会话表使用率与超时设置；【修复】扩容会话表、缩短超时、排查异常连接；【预防】会话水位告警。","conds":[["故障现象","contains","NAT转换失败"]],"priority":51,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","NET-15"]},{"id":"NET-16","name":"链路拥塞","cf":0.92,"diag":"链路拥塞导致高延迟与丢包","advice":"【排查】ping/traceroute/mtr 定位丢包 hop、查看接口带宽利用率；【修复】限速/扩容/QoS 保障；【预防】带宽监控与流量基线。","conds":[["故障现象","contains","高延迟"],["故障现象","contains","丢包严重"]],"priority":57,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","NET-16"]},{"id":"NET-17","name":"带宽耗尽","cf":0.93,"diag":"带宽被占满导致网速慢","advice":"【排查】查看接口流量与 Top 会话、识别大流量应用；【修复】限流、升级带宽、应用错峰；【预防】流量告警与 QoS 策略。","conds":[["故障现象","contains","网速慢"],["故障现象","contains","带宽打满"]],"priority":55,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","NET-17"]},{"id":"NET-18","name":"服务端口未监听","cf":0.9,"diag":"服务端口未监听或被阻断","advice":"【排查】ss -lntp 确认监听、nc 探测端口、查防火墙；【修复】启动服务或放行端口；【预防】端口探活监控。","conds":[["故障现象","contains","端口不通"],["网络层级","==","传输层"]],"priority":49,"level":"常规排查","desc":"","egg":null,"tags":["常规排查","NET-18"]},{"id":"NET-19","name":"TLS证书问题","cf":0.86,"diag":"TLS 证书过期或不受信任","advice":"【排查】openssl s_client 查看证书链与有效期；【修复】续期证书、补全中间证书；【预防】证书到期自动提醒与续期。","conds":[["故障现象","contains","证书错误"]],"priority":38,"level":"常规排查","desc":"","egg":null,"tags":["常规排查","NET-19"]},{"id":"NET-20","name":"局域网交换/VLAN故障","cf":0.88,"diag":"局域网交换或 VLAN 配置故障","advice":"【排查】检查 VLAN 划分、Trunk 允许列表与端口成员；【修复】修正 VLAN/Trunk 配置；【预防】配置模板与变更回滚。","conds":[["故障现象","contains","内网互通失败"],["作用域","==","局域网"]],"priority":47,"level":"常规排查","desc":"","egg":null,"tags":["常规排查","NET-20"]},{"id":"NET-21","name":"出口网关或运营商故障","cf":0.9,"diag":"出口网关或运营商链路故障","advice":"【排查】检查出口设备状态与运营商线路、分别测试多出口；【修复】切换备用线路或联系运营商；【预防】多运营商冗余与出口监控。","conds":[["故障现象","contains","外网互通失败"],["作用域","==","全网"]],"priority":58,"level":"优先排查","desc":"","egg":null,"tags":["优先排查","NET-21"]},{"id":"NET-22","name":"物理接触不良","cf":0.89,"diag":"物理接触不良导致时断时续","advice":"【排查】检查接口松动、线缆弯折与误码计数；【修复】紧固或更换线缆模块；【预防】机房规范布线与定期巡检。","conds":[["故障现象","contains","时断时续"],["网络层级","==","物理层"]],"priority":45,"level":"常规排查","desc":"","egg":null,"tags":["常规排查","NET-22"]},{"id":"NET-23","name":"全网出口故障","cf":0.94,"diag":"全网出口故障","advice":"【排查】检查出口路由/NAT/防火墙与运营商、确认影响范围；【修复】切换备用出口、回滚变更；【预防】出口高可用与故障演练。","conds":[["故障现象","contains","完全无法上网"],["作用域","==","全网"]],"priority":63,"level":"紧急中断","desc":"","egg":null,"tags":["紧急中断","NET-23"]},{"id":"NET-24","name":"严重丢包链路故障","cf":0.95,"diag":"严重丢包链路故障","advice":"【排查】mtr 逐跳定位、检查接口错误计数与光功率；【修复】更换故障链路或设备；【预防】链路质量基线监控。","conds":[["故障现象","contains","丢包严重"],["丢包率",">",5]],"priority":65,"level":"紧急中断","desc":"","egg":null,"tags":["紧急中断","NET-24"]},{"id":"NET-25","name":"防火墙全阻断","cf":0.91,"diag":"防火墙故障或策略全阻断","advice":"【排查】检查防火墙健康状态与默认策略、查看会话与日志；【修复】恢复策略或旁路设备；【预防】配置回滚点与带外管理。","conds":[["故障现象","contains","完全无法上网"],["设备类型","==","防火墙"]],"priority":60,"level":"紧急中断","desc":"","egg":null,"tags":["紧急中断","NET-25"]},{"id":"NET-26","name":"VPN连接失败或频繁断连","cf":0.89,"level":"优先排查","diag":"VPN隧道协商超时或MTU分片阻断","advice":"VPN 握手失败或连通后打不开内网系统，多为 UDP 500/4500 端口被阻断或外网路径 MTU 过大导致分片丢失：检查防火墙放行、将隧道 MTU 下调至 1360–1400 并核对证书有效期。","conds":[["故障现象","contains","VPN连接失败"],["网络层级","==","网络层"]],"priority":26,"desc":"","egg":null},{"id":"NET-27","name":"无线AP信道干扰与信号弱","cf":0.87,"level":"常规排查","diag":"2.4G同频拥塞或AP发射功率错配","advice":"WiFi 信号格满但网速慢或高延迟：用扫描仪避开同频重叠信道（2.4G 仅选 1/6/11，优先切换 5GHz 80MHz 频宽），排查金属屏蔽与过远漫游粘连问题。","conds":[["设备类型","==","无线AP"],["故障现象","contains","WiFi信号弱"]],"priority":24,"desc":"","egg":null},{"id":"NET-28","name":"广播风暴与网络环路阻断","cf":0.96,"level":"紧急中断","diag":"二层交换机环路引发广播风暴瘫痪全网","advice":"全网突然时断时续、交换机端口指示灯狂闪同步满负载：极可能是下联桌下小交换机误接成环！立即分批拔除异常端口或开启 STP/BPDU Guard 与风暴抑制定位环路源头。","conds":[["设备类型","==","交换机"],["故障现象","contains","网络环路"]],"priority":35,"desc":"","egg":null},{"id":"NET-29","name":"严重丢包叠加高延迟链路定位","cf":0.93,"level":"优先排查","diag":"广域出口拥塞或光衰过大引发重传雪崩","advice":"【二阶推导】已确认丢包率超 5% 的严重丢包并伴随高延迟，TCP 滑动窗口会频繁退避至最低速率：分段执行 mtr/traceroute 定位首跳丢包节点，检查光模块收发功率（dBm）与带宽是否打满。","conds":[["诊断:严重丢包链路故障","==","严重丢包链路故障"],["故障现象","contains","高延迟"]],"priority":36,"desc":"二阶推理","egg":null},{"id":"NET-30","name":"防火墙全阻断兼全网影响紧急回退","cf":0.96,"level":"紧急中断","diag":"全网策略误下发致出口断网紧急回滚","advice":"【三阶推导】防火墙全阻断导致全网范围无法上网，极可能是刚变更 ACL/NAT 规则顺序错误（如 deny any 置于顶部）：立即通过带外管理口（Console/OOB）恢复上一版可用配置备份。","conds":[["诊断:防火墙故障或策略全阻断","==","防火墙故障或策略全阻断"],["作用域","==","全网"]],"priority":38,"desc":"三阶推理","egg":null},{"id":"NET-EGG","name":"NETCAT-PING 隐藏协议","cf":0.98,"diag":"网络诊断隐藏模式已激活","advice":"★ SOLCAT 网络隐藏协议已连接：ping 永不丢包，路由永无环路。","conds":[["关键词","contains","NETCAT-PING"]],"priority":99,"level":"彩蛋模式","desc":"","egg":"★ SOLCAT 网络隐藏协议已连接：ping 永不丢包，路由永无环路。","tags":["彩蛋模式","NET-EGG"]}]"""
_FACTS_JSON = r"""{"multi": [{"key": "故障现象", "label": "观察到的网络故障现象（可多选）", "options": ["完全无法上网", "时断时续", "DNS解析失败", "无法访问特定网站", "IP地址冲突", "获取不到IP", "网速慢", "高延迟", "丢包严重", "路由不可达", "防火墙拦截", "WiFi信号弱", "WiFi连上无网络", "VPN连接失败", "VPN断连", "NAT转换失败", "网络环路", "广播风暴", "ARP异常", "端口不通", "证书错误", "内网互通失败", "外网互通失败", "带宽打满"]}], "single": [{"key": "网络层级", "label": "故障所处网络层级", "options": ["物理层", "链路层", "网络层", "传输层", "应用层"]}, {"key": "设备类型", "label": "涉及设备类型", "options": ["路由器", "交换机", "防火墙", "服务器", "客户端", "无线AP"]}, {"key": "作用域", "label": "故障作用域", "options": ["单机", "局域网", "全网", "外网"]}], "number": [{"key": "丢包率", "label": "观测丢包率（%，选填）", "min": 0, "max": 100}], "text": [{"key": "关键词", "label": "特殊关键词（可选）", "placeholder": "隐藏协议口令…"}], "demo": {"故障现象": ["丢包严重", "高延迟", "网速慢"], "网络层级": "网络层", "设备类型": "路由器", "作用域": "全网", "丢包率": 12}}"""
LEVEL_CF = {'紧急中断': 1.0, '优先排查': 0.92, '常规排查': 0.85, '观察': 0.78, '彩蛋模式': 0.98}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("网络故障诊断专家系统", "网络排障助手 · 故障定位 / 诊断命令 / 修复建议")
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
        print("◈ 网络故障诊断专家系统 v2.1")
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
        print("\n【诊断命令 / 修复建议】")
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
