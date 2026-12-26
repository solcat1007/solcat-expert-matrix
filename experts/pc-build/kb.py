# -*- coding: UTF-8 -*-
"""电脑装机兼容性诊断专家系统
==================================================
复用 SOLCAT 专家系统内核（engine/core.py）构建的领域知识库。
共 22 条产生式规则，含 1 条隐藏彩蛋规则。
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

_RULES_JSON = r'''[{"id":"PCBUILD-01","name":"电源额定功率不足","cf":0.95,"level":"进阶方案","diag":"电源额定功率不足","advice":"高负载（游戏 / 渲染）时重启或黑屏，多为电源额定功率不足以支撑峰值功耗：整机功耗≈CPU TDP + 显卡功耗 + 100W 余量，再留 20%–30% 冗余；建议换用额定功率更高、带 80Plus 认证的电源，切勿只看峰值。","conds":[["现象","contains","高负载重启"],["电源功率","<=",450]],"priority":30,"desc":"","egg":null},{"id":"PCBUILD-02","name":"CPU 供电未接","cf":0.94,"level":"进阶方案","diag":"CPU 8pin 供电未连接","advice":"全新装机风扇转但无自检、点不亮，最常见的疏漏是主板 CPU 的 4+4pin（或 8pin）供电未插到位，以及显卡 PCI-e 辅助供电悬空：断电后重新插紧并检查卡扣，再通电试机。","conds":[["现象","contains","点不亮"],["装机阶段","==","首次点亮"]],"priority":29,"desc":"","egg":null},{"id":"PCBUILD-03","name":"内存接触不良","cf":0.92,"level":"进阶方案","diag":"内存接触不良或未插到位","advice":"开机蜂鸣器报警且无显示，多为内存未插到底、金手指氧化或插槽内有异物：断电后取下内存，用橡皮轻擦金手指，两侧卡扣完全扣合后重试；多根内存可逐根排查。","conds":[["现象","contains","开机报警"],["部件","contains","内存"]],"priority":28,"desc":"","egg":null},{"id":"PCBUILD-04","name":"内存代际不匹配","cf":0.96,"level":"进阶方案","diag":"内存代际与主板不匹配","advice":"DDR4 与 DDR5 插槽物理防呆，代际不匹配无法插入、强行点不亮：下单前务必核对主板支持的内存类型（DDR4 / DDR5）与最大容量；一代平台别买错代际。","conds":[["现象","contains","点不亮"],["内存类型","==","DDR5"],["部件","contains","内存"]],"priority":27,"desc":"","egg":null},{"id":"PCBUILD-05","name":"显卡供电不足","cf":0.91,"level":"进阶方案","diag":"显卡 PCI-e 供电不足","advice":"功耗 300W 以上的显卡通常需要 2–3 个 8pin 供电，供电不足会在高负载时重启或掉驱动：确认每根 PCI-e 供电线独立接满，勿用一根线串接双 8pin，并确保电源单路 +12V 输出能力足够。","conds":[["现象","contains","高负载重启"],["显卡功耗",">=",300]],"priority":26,"desc":"","egg":null},{"id":"PCBUILD-06","name":"BIOS 版本过旧","cf":0.9,"level":"进阶方案","diag":"BIOS 版本过旧不支持 CPU","advice":"新 CPU 装到旧主板上点不亮，常因 BIOS 版本早于该 CPU 的微码支持：用主板 BIOS FlashBack 功能免 CPU 升级到最新版本，或借用旧型号 CPU 开机刷写后再换回；升级中切勿断电。","conds":[["现象","contains","点不亮"],["平台","==","AMD"]],"priority":25,"desc":"","egg":null},{"id":"PCBUILD-07","name":"散热器压不住","cf":0.89,"level":"标准方案","diag":"CPU 温度过高降频","advice":"TDP 125W 以上的 CPU 配入门风冷极易温度墙降频：按 TDP 选够规格的散热器（如双塔风冷或 240 以上水冷），并保证机箱风道通畅；温度长期贴顶会触发保护降频甚至死机。","conds":[["现象","contains","温度过高"],["CPU TDP",">=",125]],"priority":24,"desc":"","egg":null},{"id":"PCBUILD-08","name":"散热安装不当","cf":0.91,"level":"进阶方案","diag":"散热器安装不当","advice":"温度异常偏高且涉及散热部件，先排查三件事：散热器底座保护膜是否撕掉、硅脂是否涂抹均匀、扣具压力是否四角均衡：这类安装疏漏比散热器本身规格不足更常见。","conds":[["现象","contains","温度过高"],["部件","contains","散热"]],"priority":23,"desc":"","egg":null},{"id":"PCBUILD-09","name":"主板 VRM 规格不足","cf":0.87,"level":"标准方案","diag":"主板 VRM 供电规格不足","advice":"TDP 250W 以上的高端 CPU 装在供电相数少、无散热片的外观级主板上，高负载会因 VRM 过热限频重启：选择供电规格扎实、带 VRM 散热马甲的主板，避免「高端 CPU + 入门主板」的错配。","conds":[["现象","contains","高负载重启"],["CPU TDP",">=",250]],"priority":22,"desc":"","egg":null},{"id":"PCBUILD-10","name":"机箱风道不良","cf":0.85,"level":"标准方案","diag":"机箱散热风道不良","advice":"整机温度高但散热器规格够，问题多在机箱：前进后出、下进上出的风道要形成，理线避免挡风，必要时加装进 / 出风扇；闷罐机箱会抵消高端散热器的效果。","conds":[["现象","contains","温度过高"],["部件","contains","机箱"]],"priority":21,"desc":"","egg":null},{"id":"PCBUILD-11","name":"显卡供电转接线松动","cf":0.88,"level":"进阶方案","diag":"显卡 12VHPWR 转接线接触不良","advice":"功耗 400W 以上显卡常用 12VHPWR / 12V-2x6 接口，转接线未插到底或弯折过急会接触不良甚至发热烧毁：插到底听到卡扣到位、走线留出 3–4cm 直段再弯折，首次运行后检查接头温度。","conds":[["现象","contains","开机无显示"],["显卡功耗",">=",400]],"priority":20,"desc":"","egg":null},{"id":"PCBUILD-12","name":"M.2 与 SATA 通道冲突","cf":0.84,"level":"标准方案","diag":"M.2 与 SATA 通道冲突","advice":"装了某块 M.2 固态后 SATA 口失效或系统盘识别不到，多是共享通道被占用：查阅主板说明书的 M.2/SATA 复用规则，把固态换到不冲突的插槽，或调整 BIOS 中的通道分配。","conds":[["现象","contains","无法进系统"],["部件","contains","存储"]],"priority":19,"desc":"","egg":null},{"id":"PCBUILD-13","name":"启动引导未配置","cf":0.86,"level":"标准方案","diag":"系统启动引导未配置","advice":"首次点亮后无法进系统、提示无启动设备：确认系统已写入目标盘、BIOS 启动顺序指向该盘，并注意 UEFI/Legacy 模式与 GPT/MBR 分区表要匹配；模式不一致是装完系统进不去的常见原因。","conds":[["现象","contains","无法进系统"],["装机阶段","==","首次点亮"]],"priority":18,"desc":"","egg":null},{"id":"PCBUILD-14","name":"显卡长度不兼容","cf":0.84,"level":"快速建议","diag":"显卡长度与机箱不兼容","advice":"选型配单阶段就要核对显卡限长：功耗 250W 以上的中高端显卡普遍 300mm 上下，机箱标称限长要留余量并考虑供电线弯折空间；买前量好机箱内部可用长度，避免到货装不进。","conds":[["部件","contains","机箱"],["装机阶段","==","选型配单"],["显卡功耗",">=",250]],"priority":17,"desc":"","egg":null},{"id":"PCBUILD-15","name":"散热器高度超限","cf":0.83,"level":"快速建议","diag":"散热器高度与机箱不兼容","advice":"选风冷散热器必须对照机箱「CPU 散热器限高」：塔式风冷常在 155–170mm，ITX 小箱往往只容 130mm 以下；下单前核对散热器高度参数，超限会导致侧板无法合上。","conds":[["部件","contains","散热"],["装机阶段","==","选型配单"]],"priority":16,"desc":"","egg":null},{"id":"PCBUILD-16","name":"主板板型不匹配","cf":0.82,"level":"快速建议","diag":"主板板型与机箱不匹配","advice":"Mini-ITX / Micro-ATX / ATX 主板要与机箱支撑板型对应：小机箱装不下大板，大机箱兼容小板但孔位要对；选型时先定板型再配机箱，避免孔位对不上无法固定。","conds":[["部件","contains","机箱"],["装机阶段","==","选型配单"],["平台","==","Intel"]],"priority":15,"desc":"","egg":null},{"id":"PCBUILD-17","name":"电源虚标","cf":0.85,"level":"标准方案","diag":"电源额定功率虚标","advice":"频繁重启且电源标称 400W 以下，警惕杂牌虚标：额定功率不等于峰值，劣质电源在高负载下电压跌落触发保护；认准 80Plus 认证与靠谱品牌，按实际额定功率选购。","conds":[["现象","contains","频繁重启"],["电源功率","<=",400]],"priority":14,"desc":"","egg":null},{"id":"PCBUILD-18","name":"内存混插降频","cf":0.86,"level":"标准方案","diag":"内存混插导致降频或不稳定","advice":"不同容量 / 频率 / 时序的内存混插会统一降到最差一条的参数，甚至不稳定蓝屏：尽量买同型号成套内存插在同色插槽；混插后可在 BIOS 手动降频、放宽时序换取稳定。","conds":[["现象","contains","死机蓝屏"],["部件","contains","内存"]],"priority":13,"desc":"","egg":null},{"id":"PCBUILD-19","name":"升级带电操作","cf":0.81,"level":"快速建议","diag":"带电升级导致短路","advice":"升级改造后点不亮，回想是否未断电就插拔硬件：务必关机断电、按电源键放残余电、手摸金属释放静电再操作；带电插拔内存 / 显卡极易造成永久损坏。","conds":[["装机阶段","==","升级改造"],["现象","contains","点不亮"]],"priority":12,"desc":"","egg":null},{"id":"PCBUILD-20","name":"风扇积灰或轴承老化","cf":0.8,"level":"快速建议","diag":"风扇积灰或轴承老化","advice":"噪音大且涉及散热部件，先清灰并检查风扇轴承：积灰会让动平衡失衡产生嗡嗡声，轴承老化会有规律咔哒声；断电后用软毛刷清理，异响风扇及时更换。","conds":[["现象","contains","噪音大"],["部件","contains","散热"]],"priority":11,"desc":"","egg":null},{"id":"PCBUILD-21","name":"硬件搭配瓶颈","cf":0.86,"level":"标准方案","diag":"硬件搭配不均衡形成瓶颈","advice":"性能不达标且显卡功耗 300W 以上却配小电源 / 低端 CPU，多为搭配失衡：RTX 级别显卡要有够强 CPU 与足额电源才跑得满；装机讲究均衡，短板部件会拖累整体表现。","conds":[["现象","contains","性能不达标"],["显卡功耗",">=",300]],"priority":10,"desc":"","egg":null},{"id":"PCBUILD-22","name":"DDR5高频XMP/EXPO超频不稳蓝屏","cf":0.89,"level":"标准方案","diag":"DDR5高频四插槽或内存时序过紧蓝屏","advice":"DDR5 插满四条或开启过高 XMP/EXPO 极易引起 IMC 控制器不稳并死机蓝屏：优先插在 2/4 槽位，降一档频率（如 6400→6000MT/s）并适当加 0.05V VDDQ 或更新主板最新 AGESA/BIOS。","conds":[["内存类型","==","DDR5"],["现象","contains","死机蓝屏"]],"priority":25,"desc":"","egg":null},{"id":"PCBUILD-23","name":"高TDP散热压不住高温降频","cf":0.9,"level":"标准方案","diag":"散热器解热功耗低于CPU满载TDP","advice":"CPU TDP 达 170W 以上时普通单塔四热管无法压制瞬间积热：确认水冷/散热器底座保护膜已撕除、硅脂涂抹均匀，升级双塔风冷或 280/360 一体水冷并检查机箱风道。","conds":[["CPU TDP",">=",170],["现象","contains","温度过高"]],"priority":26,"desc":"","egg":null},{"id":"PCBUILD-24","name":"系统盘引导模式或NVMe缺失进不了系统","cf":0.88,"level":"标准方案","diag":"UEFI/CSM引导不匹配或M.2通道冲突","advice":"开机能进 BIOS 却无法进系统：核对硬盘分区格式（GPT 对应关闭 CSM 纯 UEFI 模式），检查 M.2 SSD 是否装在主板标注与 SATA 冲突的通道上。","conds":[["部件","contains","存储"],["现象","contains","无法进系统"]],"priority":24,"desc":"","egg":null},{"id":"PCBUILD-25","name":"电源不足叠加高功耗显卡瞬时断电","cf":0.95,"level":"进阶方案","diag":"高功耗显卡瞬时峰值脉冲触发小电源OCP保护","advice":"【二阶推导】电源额定功率本就偏低（≤450W）再搭配 ≥250W 独立显卡，游戏瞬时峰值功耗极易触发电源过流保护直接黑屏重启：必须更换 ATX 3.0/3.1 规范足额 750W–850W 金牌电源，严禁使用转接线。","conds":[["诊断:电源额定功率不足","==","电源额定功率不足"],["显卡功耗",">=",250]],"priority":33,"desc":"二阶推理","egg":null},{"id":"PCBUILD-26","name":"首次点不亮叠加内存报警自检定位","cf":0.93,"level":"进阶方案","diag":"新机首次装机自检卡DRAM报错排查流程","advice":"【三阶推导】首次点亮遇开机报警且内存接触不良时，新平台（尤其 AM5/DDR5）首次内存自检训练可能长达 1–2 分钟：断电仅插单根内存到 A2 槽、橡皮擦拭金手指后耐心等待自检灯转绿。","conds":[["诊断:内存接触不良或未插到位","==","内存接触不良或未插到位"],["装机阶段","==","首次点亮"]],"priority":34,"desc":"三阶推理","egg":null},{"id":"PCBUILD-EGG","name":"SOLCAT 装机大师（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT装机大师（传说级）","advice":"恭喜解锁隐藏工坊：SOLCAT 装机心法 —— 点亮是起点，稳定才是终点；先看供电，再看兼容，最后谈性能。","conds":[["关键词","contains","solcat装机大师"]],"priority":999,"desc":"","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 装机大师 —— 每一台点亮的主机，都是理性与耐心的结晶。"}]'''

_FACTS_JSON = r'''{"multi":[{"key":"部件","label":"问题部件（可多选）","options":["CPU","主板","内存","显卡","电源","散热","存储","机箱"]},{"key":"现象","label":"故障现象（可多选）","options":["点不亮","开机无显示","高负载重启","死机蓝屏","开机报警","温度过高","噪音大","性能不达标","无法进系统"]}],"single":[{"key":"装机阶段","label":"当前阶段","options":["选型配单","首次点亮","日常使用","升级改造"]},{"key":"平台","label":"CPU 平台","options":["Intel","AMD"]},{"key":"内存类型","label":"内存代际","options":["DDR4","DDR5"]}],"number":[{"key":"电源功率","label":"电源额定功率（W）","min":300,"max":1600},{"key":"CPU TDP","label":"CPU TDP（W）","min":35,"max":350},{"key":"显卡功耗","label":"显卡功耗（W）","min":50,"max":600}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"部件":["电源"],"现象":["高负载重启"],"装机阶段":"日常使用","平台":"Intel","内存类型":"DDR4","电源功率":400,"CPU TDP":65,"显卡功耗":150}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("电脑装机兼容性诊断专家系统", "基于 MYCIN 置信度的装机兼容性研判 · 22 条产生式规则")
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
    """facts: dict 形式的事实，如 {"现象": ["鱼浮头"], "水温": 26}"""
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
        print("🖥️ 电脑装机兼容性诊断专家系统 v2.1")
        print("=" * 62)
        print("输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【诊断结论】")
        if egg:
            print("  ★ " + egg.value)
        elif primary:
            print("  • %s  置信度 %.1f%%" % (primary.value, primary.cf * 100))
        else:
            print("  (证据不足，未得到结论)")
        if level:
            print("  ◆ 结论等级: %s" % level.value)
        if len(cands) > 1:
            print("\n【候选结论】")
            for name, cf in cands:
                print("  - %-24s %6.1f%%  %s" % (name, cf * 100, "#" * int(cf * 30)))
        print("\n【装机建议】")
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
        kb_json["egg"] = "SOLCAT-PCBUILD-2K26"
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        kb_json.pop("meta", None)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose(FACT_CONFIG["demo"])
