# -*- coding: UTF-8 -*-
"""精酿啤酒品鉴诊断专家系统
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

_RULES_JSON = r'''[{"id":"BE-01","name":"IPA酒花苦香","cf":0.93,"level":"进阶方案","diag":"美式IPA（酒花主导）","advice":"苦度 IBU 40–70、酒精度 5.5–7.5% 是美式 IPA 的典型区间；优先选柑橘/松针/热带水果香气明显的批次，标注酒花品种（Citra/Mosaic/Simcoe）更有保障。开罐即饮、10–13℃ 品鉴，突出酒花新鲜度。","conds":[["风格","contains","IPA"],["风味偏好","contains","酒花苦香"]],"priority":30,"desc":"","egg":null},{"id":"BE-02","name":"世涛烘焙醇厚","cf":0.93,"level":"进阶方案","diag":"世涛/波特（烘焙醇厚）","advice":"世涛与波特以烘焙大麦带来咖啡、可可、焦糖层次，酒精度 4–9% 不等；担心厚重可选 4–5% 的干世涛（Dry Stout）或牛奶世涛（Sweet Stout）。12–14℃ 稍暖品鉴更能展开风味。","conds":[["风格","contains","世涛"],["风味偏好","contains","烘焙醇厚"]],"priority":29,"desc":"","egg":null},{"id":"BE-03","name":"拉格清爽易饮","cf":0.91,"level":"标准方案","diag":"拉格（清爽易饮）","advice":"拉格追求干净清爽、麦芽与酒花平衡，IBU 18–30、酒精度 4–5% 最常见；冰镇 6–8℃ 饮用最解渴，适合佐餐与日常。想要更浓风味可选维也纳拉格或深色拉格。","conds":[["风格","contains","拉格"],["风味偏好","contains","清爽易饮"]],"priority":28,"desc":"","egg":null},{"id":"BE-04","name":"比利时 Abbey 果香酵母","cf":0.92,"level":"进阶方案","diag":"比利时修道院（果香酵母）","advice":"比利时风格重在酵母酯香（香蕉、梨、丁香）与瓶中二次发酵，酒精度 6–10% 跨度大；用郁金香杯、12–16℃ 慢饮，避免冰镇压住香气。修道院认证（Authentic Trappist）是品质参考。","conds":[["风格","contains","比利时"],["风味偏好","contains","果香酵母"]],"priority":27,"desc":"","egg":null},{"id":"BE-05","name":"酸啤酸甜开胃","cf":0.9,"level":"进阶方案","diag":"酸啤/兰比克（酸甜开胃）","advice":"酸啤（Lambic/Gose/柏林酸小麦）以乳酸菌或野生酵母发酵出明亮酸度，酸爽开胃、适合佐餐；初次尝试可从酸度温和的 Gose 入手。注意酸啤与变质酸败不同，须正规渠道购买。","conds":[["风格","contains","酸啤"],["风味偏好","contains","酸甜开胃"]],"priority":26,"desc":"","egg":null},{"id":"BE-06","name":"小麦啤浑浊柔和","cf":0.89,"level":"标准方案","diag":"小麦啤（浑浊柔和）","advice":"德式小麦（Hefeweizen）以香蕉丁香酵母香与浑浊酒体著称，苦度低（IBU 8–15）、口感柔和；先倒 2/3 摇匀酵母再补满，泡沫绵密是新鲜标志。8–10℃ 饮用最佳。","conds":[["风格","contains","小麦"],["风味偏好","contains","柔和麦香"]],"priority":25,"desc":"","egg":null},{"id":"BE-07","name":"高度烈性慢饮","cf":0.91,"level":"进阶方案","diag":"烈性精酿（高ABV）","advice":"酒精度 8% 以上的帝国世涛、双料 IPA、四料等风味浓烈、后劲强；建议小口慢饮、搭配丰盛菜肴，切勿空腹或豪饮。含酒精饮品请适量，未成年人请勿饮酒，酒后勿驾车。","conds":[["酒精度档","==","烈性"],["风味偏好","contains","烘焙醇厚"]],"priority":24,"desc":"","egg":null},{"id":"BE-08","name":"低度清爽入门","cf":0.88,"level":"快速建议","diag":"低度清爽（低ABV）","advice":"酒精度 4% 以下适合入门与畅饮，优选淡拉格、小麦或 Session IPA；清爽不寡淡，冰镇后佐餐解渴。想控酒可选无醇/低醇版本，但同样注意适量。","conds":[["酒精度档","==","低度"],["风味偏好","contains","清爽易饮"]],"priority":23,"desc":"","egg":null},{"id":"BE-09","name":"高IBU重苦","cf":0.9,"level":"进阶方案","diag":"高苦度（高IBU）","advice":"IBU 60 以上属重苦区间，务必选有香气支撑的酒花苦而非单纯苦涩；双料 IPA、西海岸 IPA 是代表。可从 50 IBU 逐步适应，避免苦度与酒精度双高造成负担。","conds":[["苦度档","==","高"],["风格","contains","IPA"]],"priority":22,"desc":"","egg":null},{"id":"BE-10","name":"低IBU不苦","cf":0.87,"level":"快速建议","diag":"低苦度（低IBU）","advice":"IBU 20 以下几乎尝不到苦味，酸甜与麦香主导，适合怕苦人群；小麦啤、比利时白啤、牛奶世涛、酸啤都在此列。配餐兼容性好，是聚会与佐餐的安全选择。","conds":[["苦度档","==","低"],["风味偏好","contains","柔和麦香"]],"priority":21,"desc":"","egg":null},{"id":"BE-11","name":"BBQ烧烤配世涛","cf":0.86,"level":"标准方案","diag":"烧烤配餐（世涛/波特）","advice":"烧烤重油重烟熏时，烘焙风味的世涛/波特能与焦香呼应、又靠碳酸解腻；避免选过甜的帝国世涛以免腻上加腻。酒精度适中（4–6%）更耐喝。","conds":[["配餐场景","contains","烧烤"],["风格","contains","世涛"]],"priority":20,"desc":"","egg":null},{"id":"BE-12","name":"海鲜配拉格/小麦","cf":0.86,"level":"标准方案","diag":"海鲜配餐（拉格/小麦）","advice":"海鲜刺身与清蒸鱼宜配清爽低苦的拉格或小麦啤，避免重烘焙与高苦压住鲜味；冰镇 6–8℃、低 IBU 的德式拉格或白啤能提鲜解腥，柠檬风味小麦亦佳。","conds":[["配餐场景","contains","海鲜"],["风格","contains","拉格"]],"priority":19,"desc":"","egg":null},{"id":"BE-13","name":"火锅配拉格解辣","cf":0.85,"level":"标准方案","diag":"火锅配餐（拉格解辣）","advice":"麻辣火锅配冰镇拉格更解辣解腻：清爽口感与气泡能冲刷辣感，避免高 IBU 与高酒精叠加灼烧感；少量多次、注意酒精摄入，切勿空腹大量饮用。","conds":[["配餐场景","contains","火锅"],["风格","contains","拉格"]],"priority":18,"desc":"","egg":null},{"id":"BE-14","name":"甜点配帝国世涛","cf":0.88,"level":"进阶方案","diag":"甜点配餐（帝国世涛）","advice":"巧克力甜点与帝国世涛、波本桶陈世涛是经典搭配：烘焙与桶香呼应甜品的可可/焦糖风味，酒体厚重可平衡甜腻。控制饮用量，甜味与酒精度都高，宜小口分享。","conds":[["配餐场景","contains","甜点"],["风格","contains","世涛"]],"priority":17,"desc":"","egg":null},{"id":"BE-15","name":"冷链新鲜储存","cf":0.9,"level":"标准方案","diag":"储存误区（需冷链避光）","advice":"精酿尤其 IPA 怕光、怕热、怕氧化：全程冷链、避光（棕色瓶或听装更佳）、直立存放，开罐即饮；常温久放会产生纸板味与酒花香气流失。购买时看生产日期，越新鲜越好。","conds":[["储存方式","contains","常温久放"],["风格","contains","IPA"]],"priority":16,"desc":"","egg":null},{"id":"BE-16","name":" Haus 自酿仿比利时","cf":0.84,"level":"快速建议","diag":"自酿入门（仿比利时/DIY）","advice":"自酿入门建议从提取式（extract）配方做起，先做比利时白啤或淡艾：控温发酵（18–22℃）、注意卫生消毒、留足瓶内二次发酵时间；记录批次参数便于复盘改良。","conds":[["饮用场景","contains","自酿"],["风格","contains","比利时"]],"priority":15,"desc":"","egg":null},{"id":"BE-17","name":"桶陈风味搭配","cf":0.87,"level":"进阶方案","diag":"桶陈精酿（木质/酒桶香）","advice":"波本桶、红酒桶陈酿带来香草、 coconut 与单宁层次，风味复杂、酒精度偏高；用小口品鉴杯（tulip/snifter）、16–18℃ 慢饮，搭配黑巧克力或坚果。STORAGE 平放可让酒液浸润桶壁取香。","conds":[["风味偏好","contains","桶陈木香"],["风格","contains","世涛"]],"priority":14,"desc":"","egg":null},{"id":"BE-18","name":"酒花干投香气","cf":0.86,"level":"进阶方案","diag":"干投酒花（Dry-hop）","advice":"干投（Dry-hop）在发酵后加入酒花，最大化热带水果与柑橘香气而非苦味；闻香浓郁、苦度适中的 New England IPA 是代表。追求香气选标注干投工艺与酒花量的批次，冷藏并尽早饮用。","conds":[["风味偏好","contains","酒花苦香"],["苦度档","==","中"]],"priority":13,"desc":"","egg":null},{"id":"BE-19","name":"烟熏啤酒入门","cf":0.83,"level":"快速建议","diag":"烟熏啤酒（Rauchbier）","advice":"德国烟熏啤酒（Rauchbier）用烟熏麦芽带来培根/篝火气息，风味独特；初次尝可从烟熏味较柔和的班贝克风格入手，搭配烧烤或熏肉效果更佳。属于小众风格，建议先试小样。","conds":[["风味偏好","contains","烟熏风味"],["风格","contains","拉格"]],"priority":12,"desc":"","egg":null},{"id":"BE-20","name":"低醇控酒选择","cf":0.85,"level":"快速建议","diag":"低醇/无醇（控酒）","advice":"需控酒可选低醇（<3.5%）或无醇啤酒，风味接近但酒精更低；注意无醇并非完全无酒精，仍需适量。开车、服药、孕期及未成年人请以安全为先，避免饮酒。","conds":[["酒精度档","==","无醇"],["饮用场景","contains","控酒"]],"priority":11,"desc":"","egg":null},{"id":"BE-21","name":"黑啤轻盈平衡","cf":0.84,"level":"标准方案","diag":"深色拉格/黑啤（平衡）","advice":"深色拉格（Schwarzbier）与慕尼黑黑啤颜色深但口感清爽，烘焙味克制、苦度适中；别被颜色误导以为厚重，冰镇 8–10℃ 饮用，适合日常佐餐与想要深色风味又怕腻的人。","conds":[["风格","contains","黑啤"],["风味偏好","contains","烘焙醇厚"]],"priority":10,"desc":"","egg":null},{"id":"BE-22","name":"奶酪拼盘配比利时修道院","cf":0.89,"level":"标准方案","diag":"奶酪配餐（比利时修道院/赛松）","advice":"高酯香与微碳酸杀口感的比利时修道院/赛松能瞬间切开陈年硬质奶酪与蓝纹奶酪的厚重油脂，推荐 8–10℃ 郁金香杯品饮。","conds":[["配餐场景","contains","奶酪"],["风格","contains","比利时"]],"priority":24,"desc":"","egg":null},{"id":"BE-23","name":"酸啤解腻聚会开胃","cf":0.88,"level":"快速建议","diag":"聚会开胃果味酸啤（Gose/柏林酸小麦）","advice":"酸啤低苦高爽脆酸度极适合聚会开场与油炸小食解腻：推荐百香果/树莓 Gose 或轻酒精度柏林酸小麦，冰镇至 6℃ 饮用。","conds":[["风格","contains","酸啤"],["饮用场景","contains","聚会"]],"priority":23,"desc":"","egg":null},{"id":"BE-24","name":"高预算陈年囤货桶陈优选","cf":0.9,"level":"进阶方案","diag":"高预算囤货陈年（过桶世涛/大麦酒）","advice":"高酒精度深色过桶精酿适合阴凉避光（12–15℃）直立陈放 1–3 年，酒精刺激感随时间柔化并演化出雪莉/波本与黑巧余韵。","conds":[["储存方式","contains","囤货陈放"],["预算",">=",80]],"priority":25,"desc":"","egg":null},{"id":"BE-25","name":"高IBU美式IPA冷链保鲜联动","cf":0.94,"level":"进阶方案","diag":"高苦干投IPA常温氧化失香高危预警","advice":"【二阶推导】美式高苦度 IPA 极依赖酒花挥发性萜烯香气，一旦常温久放就会迅速丧失热带水果香只留粗糙苦味：购买时务必看灌装日期（3 个月内最佳）并全程 4℃ 冷藏。","conds":[["诊断:高苦度（高IBU）","==","高苦度（高IBU）"],["储存方式","contains","常温久放"]],"priority":31,"desc":"二阶推理","egg":null},{"id":"BE-26","name":"陈年桶陈世涛配甜点升华","cf":0.92,"level":"进阶方案","diag":"桶陈帝国世涛佐黑巧甜点巅峰搭配","advice":"【三阶推导】桶陈精酿木质香草感与甜点微苦黑巧/焦糖布丁形成风味共振，饮前从冰箱取出回温 15 分钟至 12℃ 再入郁金香杯体验最佳。","conds":[["诊断:桶陈精酿（木质/酒桶香）","==","桶陈精酿（木质/酒桶香）"],["配餐场景","contains","甜点"]],"priority":32,"desc":"三阶推理","egg":null},{"id":"BE-EGG","name":"SOLCAT 酿酒师（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT酿酒师（传说级）","advice":"恭喜解锁隐藏酒窖：SOLCAT 酿造心法 —— 麦芽为骨，酒花为魂，酵母为灵，水质为基；选酒先辨风格，配餐先分苦甜，好酒不在烈，适口最相宜。🍺 理性饮酒，快乐分享。","conds":[["关键词","contains","solcat酿酒师"]],"priority":999,"desc":"","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 酿酒师 —— 每一杯精酿，都是麦芽、酒花与时间的协奏曲。"}]'''

_FACTS_JSON = r'''{"multi":[{"key":"风格","label":"偏好风格（可多选）","options":["IPA","世涛","波特","拉格","比利时","酸啤","小麦","黑啤"]},{"key":"风味偏好","label":"风味偏好（可多选）","options":["酒花苦香","烘焙醇厚","清爽易饮","果香酵母","酸甜开胃","柔和麦香","桶陈木香","烟熏风味"]},{"key":"配餐场景","label":"配餐场景（可多选）","options":["烧烤","海鲜","火锅","甜点","奶酪","独饮"]},{"key":"储存方式","label":"储存 / 购买习惯（可多选）","options":["冷链避光","常温久放","开罐即饮","囤货陈放"]},{"key":"饮用场景","label":"饮用场景（可多选）","options":["自酿","控酒","聚会","日常佐餐"]}],"single":[{"key":"苦度档","label":"期望苦度（IBU）","options":["低","中","高"]},{"key":"酒精度档","label":"期望酒精度（ABV）","options":["无醇","低度","中度","高度","烈性"]}],"number":[{"key":"预算","label":"单瓶预算（元）","min":5,"max":300}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"风格":["IPA"],"风味偏好":["酒花苦香"],"配餐场景":["烧烤"],"储存方式":["冷链避光"],"苦度档":"中","酒精度档":"中度","预算":40}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("精酿啤酒品鉴诊断专家系统", "基于 MYCIN 置信度的风格与风味研判 · 22 条产生式规则")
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
        print("🍺 精酿啤酒品鉴诊断专家系统 v2.1")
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
        print("\n【品鉴建议】")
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
        kb_json["egg"] = "SOLCAT-BEER-2K26"
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        kb_json.pop("meta", None)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose(FACT_CONFIG["demo"])
