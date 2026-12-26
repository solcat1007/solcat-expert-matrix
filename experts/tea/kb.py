# -*- coding: UTF-8 -*-
"""
茶叶冲泡诊断专家系统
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

_RULES_JSON = r'''[{"id":"TE-01","name":"绿茶玻璃杯","cf":0.94,"level":"标准方案","diag":"绿茶冲泡","advice":"绿茶用 80–85℃ 水温、玻璃杯 1:50 茶水比，先注水后投茶（上投法）或先投茶，浸泡 30 秒，保留嫩香与鲜爽。","conds":[["茶类","contains","绿茶"],["器具","contains","玻璃杯"]],"priority":26,"desc":"","egg":null},{"id":"TE-02","name":"嫩芽低温","cf":0.92,"level":"进阶方案","diag":"嫩芽茶冲泡","advice":"龙井/碧螺春等嫩芽茶用 80℃ 以下水温，避免烫熟产生熟汤味，用玻璃杯观赏芽叶舒展。","conds":[["茶类","contains","绿茶"],["水温档","==","80℃以下"]],"priority":25,"desc":"","egg":null},{"id":"TE-03","name":"乌龙茶盖碗","cf":0.95,"level":"进阶方案","diag":"乌龙茶冲泡","advice":"乌龙茶用沸水 100℃、盖碗 1:20 茶水比，快速出汤（5–10 秒），闻香品韵，可冲泡 7–10 次。","conds":[["茶类","contains","乌龙茶"],["器具","contains","盖碗"]],"priority":30,"desc":"","egg":null},{"id":"TE-04","name":"普洱紫砂壶","cf":0.94,"level":"进阶方案","diag":"普洱冲泡","advice":"普洱/黑茶用沸水、紫砂壶 1:20 茶水比，先洗茶醒茶，逐泡延长出汤时间，品陈香与回甘。","conds":[["茶类","contains","黑茶/普洱"],["器具","contains","紫砂壶"]],"priority":29,"desc":"","egg":null},{"id":"TE-05","name":"红茶冲泡","cf":0.91,"level":"标准方案","diag":"红茶冲泡","advice":"红茶用 90–95℃ 水温、盖碗或壶 1:30 茶水比，浸泡 20–30 秒，可加奶加糖调饮，暖胃香甜。","conds":[["茶类","contains","红茶"]],"priority":24,"desc":"","egg":null},{"id":"TE-06","name":"白茶冲泡","cf":0.89,"level":"标准方案","diag":"白茶冲泡","advice":"白茶新茶用 85–90℃、老白茶可煮饮，盖碗 1:30，浸泡 30 秒起，品味毫香与清甜。","conds":[["茶类","contains","白茶"]],"priority":22,"desc":"","egg":null},{"id":"TE-07","name":"花茶冲泡","cf":0.87,"level":"快速建议","diag":"花茶冲泡","advice":"花茶用 85–90℃ 水温、玻璃杯 1:50，加盖闷 3–5 分钟让花香释放，欣赏花朵绽放。","conds":[["茶类","contains","花茶"]],"priority":19,"desc":"","egg":null},{"id":"TE-08","name":"黄茶冲泡","cf":0.88,"level":"标准方案","diag":"黄茶冲泡","advice":"黄茶（君山银针）用 85℃、玻璃杯冲泡，闷黄工艺带来甜醇，注意控制时间避免闷熟。","conds":[["茶类","contains","黄茶"]],"priority":21,"desc":"","egg":null},{"id":"TE-09","name":"清淡鲜爽","cf":0.88,"level":"快速建议","diag":"清淡口","advice":"偏好清淡鲜爽选绿茶/白茶，水温稍低、茶水比偏淡（1:50）、浸泡时间短，突出清甜与鲜爽感。","conds":[["口味","contains","清淡鲜爽"]],"priority":20,"desc":"","egg":null},{"id":"TE-10","name":"醇厚回甘","cf":0.9,"level":"标准方案","diag":"醇厚口","advice":"偏好醇厚回甘选乌龙/普洱，沸水高温、茶水比偏浓（1:20）、多次冲泡，品味层次与喉韵。","conds":[["口味","contains","醇厚回甘"]],"priority":23,"desc":"","egg":null},{"id":"TE-11","name":"浓强刺激","cf":0.87,"level":"标准方案","diag":"浓强口","advice":"偏好浓强选普洱生茶/浓红茶，提高茶水比（1:20）、延长浸泡、沸水冲泡，注意适量饮用。","conds":[["口味","contains","浓强刺激"]],"priority":21,"desc":"","egg":null},{"id":"TE-12","name":"花香果香","cf":0.86,"level":"快速建议","diag":"花果香","advice":"偏好花果香选乌龙茶（如铁观音/大红袍）或花茶，高温激发香气，盖碗闻香，快速出汤。","conds":[["口味","contains","花香果香"]],"priority":19,"desc":"","egg":null},{"id":"TE-13","name":"水温过高修正","cf":0.91,"level":"进阶方案","diag":"水温修正","advice":"茶汤苦涩发黄多因水温过高或浸泡过久，绿茶应降温至 80℃、缩短浸泡时间。","conds":[["茶类","contains","绿茶"],["水温档","==","沸水100℃"]],"priority":27,"desc":"","egg":null},{"id":"TE-14","name":"多次冲泡","cf":0.88,"level":"标准方案","diag":"多泡技巧","advice":"优质茶叶可多次冲泡，每泡逐次延长 5–10 秒出汤时间，让滋味均匀释放，乌龙普洱可达 7–10 泡。","conds":[["冲泡次数",">=",5]],"priority":22,"desc":"","egg":null},{"id":"TE-15","name":"紫砂壶养壶","cf":0.85,"level":"快速建议","diag":"紫砂壶使用","advice":"紫砂壶适合乌龙/普洱，一壶事一茶，用后清洗晾干，长期养壶形成包浆，忌用洗洁精。","conds":[["器具","contains","紫砂壶"]],"priority":18,"desc":"","egg":null},{"id":"TE-16","name":"盖碗出汤","cf":0.87,"level":"标准方案","diag":"盖碗技巧","advice":"盖碗冲泡讲究快出汤，注水后 5–10 秒即出，用拇指中指持碗、食指压盖，避免烫手。","conds":[["器具","contains","盖碗"]],"priority":20,"desc":"","egg":null},{"id":"TE-17","name":"煮茶壶","cf":0.86,"level":"标准方案","diag":"煮茶","advice":"老白茶/黑茶适合煮饮，煮茶壶先煮水后投茶，沸腾后转小火煮 1–3 分钟，茶汤醇厚。","conds":[["器具","contains","煮茶壶"]],"priority":20,"desc":"","egg":null},{"id":"TE-18","name":"浸泡时间","cf":0.85,"level":"快速建议","diag":"浸泡控制","advice":"浸泡时间是关键：绿茶 30 秒、红茶 30 秒、乌龙 5–10 秒快出、普洱逐泡延长，久泡易苦涩。","conds":[["浸泡时间",">=",60]],"priority":18,"desc":"","egg":null},{"id":"TE-19","name":"茶水比","cf":0.84,"level":"快速建议","diag":"茶水比调整","advice":"茶水比 1:50 清淡、1:30 适中、1:20 浓郁，按口味与茶类调整，新手从中等浓度起步。","conds":[["茶水比","==","1:20"]],"priority":17,"desc":"","egg":null},{"id":"TE-20","name":"醒茶","cf":0.86,"level":"快速建议","diag":"醒茶洗茶","advice":"乌龙/普洱第一泡快速润茶（洗茶）唤醒茶叶、洗去浮尘，弃去不饮，从第二泡开始品饮。","conds":[["茶类","contains","乌龙茶"]],"priority":19,"desc":"","egg":null},{"id":"TE-21","name":"飘逸杯快出","cf":0.86,"level":"标准方案","diag":"飘逸杯便捷冲泡","advice":"办公室用飘逸杯最省心：投茶后注水，按下滤键即快速出汤，茶水分离避免久泡苦涩；按茶类调水温（绿茶 80-85℃、乌龙红茶沸水），一杯多用、随泡随饮。","conds":[["器具","contains","飘逸杯"]],"priority":23,"desc":"","egg":null},{"id":"TE-22","name":"绿茶中比润泡","cf":0.9,"level":"进阶方案","diag":"绿茶适中茶水比冲泡","advice":"绿茶除 1:50 清淡外，用 1:30 适中茶水比更能泡出饱满鲜爽：85℃ 水温、玻璃杯浸泡 30-40 秒，芽叶舒展观赏性强；比 1:20 更不易苦涩，兼顾浓度与清甜。","conds":[["茶类","contains","绿茶"],["茶水比","==","1:30"]],"priority":26,"desc":"","egg":null},{"id":"TE-23","name":"老白茶煮饮","cf":0.91,"level":"进阶方案","diag":"老白茶煮饮","advice":"三年以上的老白茶（寿眉/贡眉）最适合煮饮：先泡后煮，煮茶壶水沸投茶转小火 1-3 分钟，煮出枣香药香、汤感醇厚；新白茶偏鲜爽不宜久煮，煮茶忌反复续水过度稀释。","conds":[["茶类","contains","白茶"],["器具","contains","煮茶壶"]],"priority":27,"desc":"","egg":null},{"id":"TE-24","name":"红茶浓强调饮","cf":0.87,"level":"标准方案","diag":"红茶浓强/调饮","advice":"偏好浓强口感可用 1:20 茶水比、95-100℃ 冲泡红茶，出汤后加奶加糖调饮不失茶骨；清饮则回到 1:30、90-95℃ 显甜醇。浓泡久浸易涩，出汤要快、杯底留余香。","conds":[["茶类","contains","红茶"],["口味","contains","浓强刺激"]],"priority":24,"desc":"","egg":null},{"id":"TE-25","name":"普洱耐泡醒茶","cf":0.88,"level":"进阶方案","diag":"普洱/黑茶多次冲泡","advice":"普洱、黑茶耐泡可冲 7-10 道：沸水醒茶两遍去仓味，前几泡 5-10 秒快出，第五泡起逐次延长 5-10 秒；熟普醇滑、生普回甘，尾水转甜说明内含物释放充分。","conds":[["茶类","contains","黑茶/普洱"],["冲泡次数",">=",5]],"priority":25,"desc":"","egg":null},{"id":"TE-26","name":"白茶冷泡清甜不涩","cf":0.87,"level":"快速建议","diag":"白茶冷泡低咖啡因甘甜茶汤","advice":"夏季或怕失眠时可将白毫银针/白牡丹按 1:80 投入冷水壶冷藏 4–6 小时，冷泡几乎不浸出苦涩茶多酚，氨基酸鲜甜感突出。","conds":[["茶类","contains","白茶"],["口味","contains","清淡鲜爽"]],"priority":24,"desc":"","egg":null},{"id":"TE-27","name":"花茶闷泡失鲜防苦","cf":0.86,"level":"快速建议","diag":"茉莉花茶防高温久闷熟汤味","advice":"茉莉花茶本质以绿茶为茶坯，沸水加盖久闷容易出现「熟汤味」：用 85–90℃ 水、开放式玻璃杯或盖碗不盖闷，30 秒内出汤留鲜花香。","conds":[["茶类","contains","花茶"],["浸泡时间",">=",60]],"priority":24,"desc":"","egg":null},{"id":"TE-28","name":"乌龙浓比高冲激香","cf":0.9,"level":"标准方案","diag":"乌龙茶1:20高投茶快出汤功夫泡","advice":"1:20 高投茶量配合 95–100℃ 沸水高冲入盖碗，前 3 泡 5–10 秒快出汤不留根，可充分激发岩茶岩韵与铁观音高扬兰花香。","conds":[["茶类","contains","乌龙茶"],["茶水比","==","1:20"]],"priority":26,"desc":"","egg":null},{"id":"TE-29","name":"乌龙盖碗功夫标准链路","cf":0.92,"level":"进阶方案","diag":"乌龙茶醒茶-盖碗快出汤全链路流程","advice":"【二阶推导】乌龙茶盖碗冲泡应先用沸水快速润茶醒茶 3 秒倒掉（不饮），待条索微舒展后再按首泡 8 秒、二泡 5 秒节奏快出汤。","conds":[["诊断:乌龙茶冲泡","==","乌龙茶冲泡"],["诊断:盖碗技巧","==","盖碗技巧"]],"priority":31,"desc":"二阶推理","egg":null},{"id":"TE-30","name":"绿茶沸水叠加久闷双修正","cf":0.93,"level":"进阶方案","diag":"绿茶高温久闷苦涩烫熟双重挽救方案","advice":"【三阶推导】绿茶既用了 100℃ 沸水又浸泡过长，茶多酚与咖啡碱过量析出必定极苦涩：立即全部沥出茶汤，改用冷凉山泉水兑淡降涩，下泡待水温降至 80–85℃ 后低斟快出。","conds":[["诊断:水温修正","==","水温修正"],["诊断:浸泡控制","==","浸泡控制"]],"priority":32,"desc":"三阶推理","egg":null},{"id":"TE-EGG","name":"SOLCAT 茶道（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT茶道（传说级）","advice":"恭喜解锁隐藏茶道：SOLCAT 一味 —— 茶不外求，心静则甘；一杯清茶，足以慰风尘。","conds":[["关键词","contains","solcat茶道"]],"priority":999,"desc":"隐藏彩蛋：输入 solcat茶道 触发","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 茶道 —— 喝茶是给忙碌生活按下的暂停键。"}]'''
_FACTS_JSON = r'''{"multi":[{"key":"茶类","label":"茶叶类别（可多选）","options":["绿茶","白茶","黄茶","乌龙茶","红茶","黑茶/普洱","花茶"]},{"key":"器具","label":"冲泡器具（可多选）","options":["玻璃杯","盖碗","紫砂壶","飘逸杯","煮茶壶"]},{"key":"口味","label":"口味偏好（可多选）","options":["清淡鲜爽","醇厚回甘","浓强刺激","花香果香"]}],"single":[{"key":"水温档","label":"水温","options":["80℃以下","80-85℃","90-95℃","沸水100℃"]},{"key":"茶水比","label":"茶水比","options":["1:50","1:30","1:20"]}],"number":[{"key":"冲泡次数","label":"计划冲泡次数","min":1,"max":10},{"key":"浸泡时间","label":"浸泡时间（秒）","min":5,"max":120}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"茶类":["绿茶"],"器具":["玻璃杯"],"口味":["清淡鲜爽"],"水温档":"80-85℃","茶水比":"1:50","冲泡次数":3,"浸泡时间":30}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("茶叶冲泡诊断专家系统", "基于 MYCIN 置信度的冲泡参数推理 · 26 条产生式规则")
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
        print("🍵 茶叶冲泡诊断专家系统 v2.2")
        print("=" * 62)
        print("输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【冲泡方案】")
        if egg:
            print("  ★ " + egg.value)
        elif primary:
            print("  • %s  置信度 %.1f%%" % (primary.value, primary.cf * 100))
        else:
            print("  (证据不足，未得到结论)")
        if level:
            print("  ◆ 冲泡等级: %s" % level.value)
        if len(cands) > 1:
            print("\n【候选结论】")
            for name, cf in cands:
                print("  - %-24s %6.1f%%  %s" % (name, cf * 100, "#" * int(cf * 30)))
        print("\n【冲泡建议】")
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
        diagnose({'茶类': ['绿茶'], '器具': ['玻璃杯'], '口味': ['清淡鲜爽'], '水温档': '80-85℃', '茶水比': '1:50', '冲泡次数': 3, '浸泡时间': 30})
