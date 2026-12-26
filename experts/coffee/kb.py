# -*- coding: UTF-8 -*-
"""
咖啡冲煮诊断专家系统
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

_RULES_JSON = r'''[{"id":"CF-01","name":"浅烘手冲","cf":0.93,"level":"标准方案","diag":"浅烘手冲方案","advice":"浅烘豆用 92–94℃ 水温、中细研磨、粉水比 1:15，分段注水萃取 2:00–2:30，突出花果香与明亮酸质。","conds":[["烘焙","contains","浅烘"],["器具","contains","手冲V60"]],"priority":26,"desc":"","egg":null},{"id":"CF-02","name":"深烘手冲","cf":0.91,"level":"标准方案","diag":"深烘手冲方案","advice":"深烘豆用 85–88℃ 低温、中粗研磨、粉水比 1:15–1:16，避免过萃发苦，突出醇厚与巧克力感。","conds":[["烘焙","contains","深烘"],["器具","contains","手冲V60"]],"priority":25,"desc":"","egg":null},{"id":"CF-03","name":"意式浓缩","cf":0.95,"level":"进阶方案","diag":"意式浓缩","advice":"意式用细研磨、92℃、粉水比 1:2，25–30 秒萃取 25–30ml，观察流速与油脂（Crema）调整研磨。","conds":[["器具","contains","意式机"]],"priority":32,"desc":"","egg":null},{"id":"CF-04","name":"法压壶","cf":0.9,"level":"标准方案","diag":"法压壶冲煮","advice":"法压用粗研磨、92℃、粉水比 1:15，浸泡 4 分钟后缓慢下压，避免搅拌过度和久泡产生苦涩。","conds":[["器具","contains","法压壶"]],"priority":24,"desc":"","egg":null},{"id":"CF-05","name":"冷萃","cf":0.92,"level":"标准方案","diag":"冷萃咖啡","advice":"冷萃用中粗研磨、粉水比 1:12–1:15，冷水浸泡 12–16 小时冷藏，口感顺滑低酸，饮用可兑水稀释。","conds":[["器具","contains","冷萃"]],"priority":26,"desc":"","egg":null},{"id":"CF-06","name":"摩卡壶","cf":0.88,"level":"标准方案","diag":"摩卡壶冲煮","advice":"摩卡壶用中细研磨、粉水比约 1:10，中小火加热至咖啡涌出即离火，避免大火烧焦产生焦苦味。","conds":[["器具","contains","摩卡壶"]],"priority":22,"desc":"","egg":null},{"id":"CF-07","name":"爱乐压","cf":0.87,"level":"标准方案","diag":"爱乐压冲煮","advice":"爱乐压用中细研磨、粉水比 1:14、85–92℃，浸泡 1–2 分钟后缓慢压滤，可玩转多种参数。","conds":[["器具","contains","爱乐压"]],"priority":21,"desc":"","egg":null},{"id":"CF-08","name":"花果香偏好","cf":0.89,"level":"标准方案","diag":"花果香风味","advice":"选择埃塞俄比亚等浅烘豆，用手冲、92℃ 水温、较快流速，突出花香与柑橘调，避免深烘掩盖风味。","conds":[["风味偏好","contains","花果香"],["烘焙","contains","浅烘"]],"priority":23,"desc":"","egg":null},{"id":"CF-09","name":"醇厚低酸","cf":0.9,"level":"标准方案","diag":"醇厚低酸风味","advice":"选深烘或中深烘豆，用法压或意式，降低水温至 88℃，粉水比略浓（1:14），突出Body与甜感。","conds":[["风味偏好","contains","醇厚低酸"]],"priority":24,"desc":"","egg":null},{"id":"CF-10","name":"果酸明亮","cf":0.88,"level":"标准方案","diag":"明亮果酸","advice":"选肯尼亚等浅烘高酸豆，水温 93–94℃、稍粗研磨缩短萃取，突出黑加仑/柑橘的明亮酸质。","conds":[["风味偏好","contains","果酸明亮"]],"priority":22,"desc":"","egg":null},{"id":"CF-11","name":"坚果巧克力","cf":0.87,"level":"标准方案","diag":"坚果巧克力风味","advice":"选巴西/哥伦比亚中深烘豆，用 88–90℃ 水温、粉水比 1:15，平衡萃取带出坚果与可可甜感。","conds":[["风味偏好","contains","坚果巧克力"]],"priority":21,"desc":"","egg":null},{"id":"CF-12","name":"研磨过细修正","cf":0.91,"level":"进阶方案","diag":"过萃修正","advice":"若咖啡苦涩、流速慢，说明研磨过细或水温过高导致过萃，应调粗研磨 1–2 格或降低水温 2℃。","conds":[["研磨","==","细"],["器具","contains","手冲V60"]],"priority":27,"desc":"","egg":null},{"id":"CF-13","name":"研磨过粗修正","cf":0.9,"level":"进阶方案","diag":"欠萃修正","advice":"若咖啡酸涩寡淡、流速快，说明研磨过粗或时间不足导致欠萃，应调细研磨或延长萃取时间。","conds":[["研磨","==","粗"],["萃取时间","<=",90]],"priority":26,"desc":"","egg":null},{"id":"CF-14","name":"干净平衡","cf":0.86,"level":"标准方案","diag":"干净平衡风味","advice":"用手冲 V60、中烘豆、1:15 粉水比、92℃ 水温，注意均匀注水与水路稳定，得到干净明亮的杯感。","conds":[["风味偏好","contains","干净平衡"]],"priority":20,"desc":"","egg":null},{"id":"CF-15","name":"水温选择","cf":0.88,"level":"快速建议","diag":"水温控制","advice":"浅烘用高温（93℃）激发风味，深烘用低温（88℃）抑制苦味，中烘居中 90–92℃。","conds":[["水温档","==","90-93℃"]],"priority":20,"desc":"","egg":null},{"id":"CF-16","name":"粉水比浓淡","cf":0.85,"level":"快速建议","diag":"粉水比调整","advice":"粉水比 1:15 为标准，1:12–1:14 偏浓（醇厚），1:16–1:18 偏淡（清爽），按口味微调。","conds":[["粉水比",">=",15]],"priority":18,"desc":"","egg":null},{"id":"CF-17","name":"中烘百搭","cf":0.84,"level":"快速建议","diag":"中烘通用","advice":"中烘豆风味平衡，手冲/法压/意式皆宜，水温 90–92℃、粉水比 1:15，适合日常与入门。","conds":[["烘焙","contains","中烘"]],"priority":17,"desc":"","egg":null},{"id":"CF-18","name":"萃取时间监控","cf":0.89,"level":"进阶方案","diag":"萃取时间","advice":"手冲控制 2:00–2:30，意式 25–30s，法压 4min，冷萃 12h+；时间是判断萃取是否合适的关键指标。","conds":[["萃取时间",">=",120]],"priority":23,"desc":"","egg":null},{"id":"CF-19","name":"新鲜度","cf":0.86,"level":"快速建议","diag":"咖啡豆新鲜度","advice":"咖啡豆建议烘焙后 7 天–2 个月内饮用，现磨现冲，研磨后 15 分钟内使用风味最佳。","conds":[["器具","contains","手冲V60"]],"priority":19,"desc":"","egg":null},{"id":"CF-20","name":"水质影响","cf":0.85,"level":"快速建议","diag":"冲煮水质","advice":"水质决定风味清晰度，用过滤水或矿泉水（TDS 50–150ppm），避免蒸馏水（过软）与硬水。","conds":[["器具","contains","手冲V60"]],"priority":18,"desc":"","egg":null},{"id":"CF-21","name":"意式流速过快","cf":0.9,"level":"进阶方案","diag":"意式萃取不足（流速过快）","advice":"意式以 25–30 秒出 25–30ml 为基准；若 20 秒内流完且味道尖酸稀薄，说明研磨过粗、粉量不足或存在通道效应：调细研磨 1–2 格、粉量提到 18g 并均匀布粉压平。","conds":[["器具","contains","意式机"],["萃取时间","<=",20]],"priority":31,"desc":"","egg":null},{"id":"CF-22","name":"意式流速过慢","cf":0.91,"level":"进阶方案","diag":"意式过萃（流速过慢）","advice":"意式超过 40 秒仍缓慢滴滤、口感焦苦干涩，是研磨过细或粉量过多导致过萃：调粗研磨、减少粉量或略降水温，把时间拉回 25–30 秒区间。","conds":[["器具","contains","意式机"],["萃取时间",">=",40]],"priority":31,"desc":"","egg":null},{"id":"CF-23","name":"深烘高温过萃","cf":0.89,"level":"进阶方案","diag":"深烘豆高温过萃","advice":"深烘豆本就易溶出，配 94–96℃ 高温容易发苦发涩、甜感尽失：把水温降到 85–88℃，用中粗研磨并缩短萃取，突出焦糖与可可的醇厚甜感。","conds":[["烘焙","contains","深烘"],["水温档","==","94-96℃"]],"priority":28,"desc":"","egg":null},{"id":"CF-24","name":"摩卡壶焦苦","cf":0.86,"level":"标准方案","diag":"摩卡壶焦苦","advice":"摩卡壶用细研磨易堵筛孔、受热不均产生焦苦味：改中细偏粗研磨、粉水比约 1:10，水开后转小火，咖啡涌出带金色泡沫即离火，必要时垫隔热垫防糊底。","conds":[["器具","contains","摩卡壶"],["研磨","==","细"]],"priority":24,"desc":"","egg":null},{"id":"CF-25","name":"粉水比过浓","cf":0.84,"level":"快速建议","diag":"浓度过高需稀释","advice":"粉水比 1:10–1:12 属于高浓度（接近意式 / 冰拿铁基底），直接饮用会厚重逼仄：可兑热水或加冰稀释到 1:14–1:16，或改作奶咖基底使用。","conds":[["粉水比","<=",12]],"priority":19,"desc":"","egg":null},{"id":"CF-26","name":"爱乐压便携细粉控时","cf":0.87,"level":"快速建议","diag":"爱乐压倒置浸泡参数推荐","advice":"爱乐压推荐粉水比 1:15、中细研磨、水温 90℃，采用倒置法注入热水搅拌 5 圈，1 分 30 秒后平稳下压 30 秒完成，兼具手冲干净度与醇厚度。","conds":[["器具","contains","爱乐压"],["研磨","==","中细"]],"priority":24,"desc":"","egg":null},{"id":"CF-27","name":"冷萃长浸泡粗研磨防木味","cf":0.89,"level":"标准方案","diag":"冷萃粗研磨防苦涩木质杂味","advice":"冷萃浸泡长达 10–14 小时，务必选用粗研磨（海盐粒大小）与 1:10–1:12 浓缩粉水比冷藏萃取，过滤后按口味加冰水或鲜奶稀释。","conds":[["器具","contains","冷萃"],["研磨","==","粗"]],"priority":25,"desc":"","egg":null},{"id":"CF-28","name":"深烘法压壶温和低苦参数","cf":0.88,"level":"标准方案","diag":"深烘法压低水温防过萃焦苦","advice":"深烘豆多孔易萃取，法压壶使用时水温降至 85–88℃、粗研磨、总浸泡 3 分 30 秒内平稳压下滤网并立即倒出全部咖啡液。","conds":[["器具","contains","法压壶"],["烘焙","contains","深烘"]],"priority":25,"desc":"","egg":null},{"id":"CF-29","name":"浅烘手冲花果香参数定型","cf":0.94,"level":"进阶方案","diag":"浅烘V60高甜花果香精细水粉方案","advice":"【二阶推导】浅烘 V60 追求花果香时，配合 92℃ 软水、1:15 粉水比与三段式注水（闷蒸 30s + 两段中心绕圈），总时长严格卡在 2:00–2:15 即可锁定明亮酸甜。","conds":[["诊断:浅烘手冲方案","==","浅烘手冲方案"],["诊断:花果香风味","==","花果香风味"]],"priority":31,"desc":"二阶推理","egg":null},{"id":"CF-30","name":"意式过萃叠加浓比调整","cf":0.92,"level":"进阶方案","diag":"意式堵粉过萃与粉液比校准","advice":"【三阶推导】意式萃取超过 40 秒且粉水比偏浓时容易出焦苦涩尾韵：调粗研磨 1 格、粉量减 0.5g 或统一 1:2 液重比（18g 粉出 36g 液，26–30 秒）。","conds":[["诊断:意式过萃（流速过慢）","==","意式过萃（流速过慢）"],["粉水比","<=",12]],"priority":32,"desc":"三阶推理","egg":null},{"id":"CF-EGG","name":"SOLCAT 咖啡（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT咖啡（传说级）","advice":"恭喜解锁隐藏配方：SOLCAT 特调 —— 一份好奇、两份耐心、三份分享，冲出传说级好心情。","conds":[["关键词","contains","solcat咖啡"]],"priority":999,"desc":"隐藏彩蛋：输入 solcat咖啡 触发","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 咖啡 —— 生活就像一杯手冲，值得慢慢品。"}]'''
_FACTS_JSON = r'''{"multi":[{"key":"器具","label":"冲煮器具（可多选）","options":["手冲V60","法压壶","意式机","摩卡壶","冷萃","爱乐压"]},{"key":"烘焙","label":"烘焙程度","options":["浅烘","中烘","深烘"]},{"key":"风味偏好","label":"风味偏好（可多选）","options":["花果香","坚果巧克力","果酸明亮","醇厚低酸","干净平衡"]}],"single":[{"key":"研磨","label":"研磨粗细","options":["细","中细","中","中粗","粗"]},{"key":"水温档","label":"水温","options":["85-88℃","90-93℃","94-96℃"]}],"number":[{"key":"粉水比","label":"粉水比（1:x）","min":10,"max":20},{"key":"萃取时间","label":"萃取时间（秒）","min":15,"max":600}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"器具":["手冲V60"],"烘焙":["浅烘"],"风味偏好":["花果香","果酸明亮"],"研磨":"中细","水温档":"90-93℃","粉水比":15,"萃取时间":150}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("咖啡冲煮诊断专家系统", "基于 MYCIN 置信度的冲煮参数推理 · 26 条产生式规则")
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
        print("☕ 咖啡冲煮诊断专家系统 v2.1")
        print("=" * 62)
        print("输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【冲煮方案】")
        if egg:
            print("  ★ " + egg.value)
        elif primary:
            print("  • %s  置信度 %.1f%%" % (primary.value, primary.cf * 100))
        else:
            print("  (证据不足，未得到结论)")
        if level:
            print("  ◆ 冲煮等级: %s" % level.value)
        if len(cands) > 1:
            print("\n【候选结论】")
            for name, cf in cands:
                print("  - %-24s %6.1f%%  %s" % (name, cf * 100, "#" * int(cf * 30)))
        print("\n【冲煮建议】")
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
        diagnose({'器具': ['手冲V60'], '烘焙': ['浅烘'], '风味偏好': ['花果香', '果酸明亮'], '研磨': '中细', '水温档': '90-93℃', '粉水比': 15, '萃取时间': 150})
