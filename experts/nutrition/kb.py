# -*- coding: UTF-8 -*-
"""
营养膳食诊断专家系统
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

_RULES_JSON = r'''[{"id":"NU-01","name":"减脂热量缺口","cf":0.95,"level":"进阶方案","diag":"减脂膳食","advice":"减脂关键是制造每日 300–500kcal 温和热量缺口，保证蛋白质（每公斤体重 1.2–1.6g），多吃蔬菜与优质脂肪。","conds":[["目标","contains","减脂"]],"priority":30,"desc":"","egg":null},{"id":"NU-02","name":"增肌高蛋白","cf":0.94,"level":"进阶方案","diag":"增肌膳食","advice":"增肌需每日蛋白质 1.6–2.2g/kg，配合力量训练与适度热量盈余，碳水作为训练燃料，分配到各餐。","conds":[["目标","contains","增肌"],["运动","==","每周4次以上"]],"priority":29,"desc":"","egg":null},{"id":"NU-03","name":"控糖饮食","cf":0.94,"level":"进阶方案","diag":"控糖膳食","advice":"控糖应减少精制糖与高 GI 主食，选择全谷物、杂豆，多纤维，主食粗细搭配，进餐先菜后肉后主食。","conds":[["目标","contains","控糖"]],"priority":30,"desc":"","egg":null},{"id":"NU-04","name":"降压 DASH","cf":0.93,"level":"进阶方案","diag":"降压膳食","advice":"参考 DASH 饮食：高钾高镁高钙、低钠，多蔬果全谷低脂奶，限制加工食品与盐（每日<5g）。","conds":[["目标","contains","降压"]],"priority":28,"desc":"","egg":null},{"id":"NU-05","name":"均衡膳食","cf":0.92,"level":"标准方案","diag":"均衡膳食","advice":"遵循膳食宝塔：主食粗细搭配、每天蔬果 500g、优质蛋白（鱼禽蛋豆）、少油少盐、足量饮水。","conds":[["目标","contains","均衡营养"]],"priority":26,"desc":"","egg":null},{"id":"NU-06","name":"改善睡眠","cf":0.88,"level":"标准方案","diag":"助眠膳食","advice":"晚餐清淡不过饱，睡前避免咖啡因与酒精，可适量摄入含色氨酸食物（牛奶/香蕉/坚果），规律作息。","conds":[["目标","contains","改善睡眠"]],"priority":22,"desc":"","egg":null},{"id":"NU-07","name":"素食营养","cf":0.9,"level":"进阶方案","diag":"素食搭配","advice":"素食者注意补充优质蛋白（豆制品/藜麦），关注铁、锌、维生素 B12（可强化食品或补剂），搭配多样。","conds":[["饮食偏好","contains","素食"]],"priority":25,"desc":"","egg":null},{"id":"NU-08","name":"高蛋白饮食","cf":0.89,"level":"标准方案","diag":"高蛋白膳食","advice":"高蛋白饮食选鸡胸/鱼虾/蛋/豆制品，每餐一掌心优质蛋白，注意搭配蔬菜与充足饮水，肾功能异常者慎用。","conds":[["饮食偏好","contains","高蛋白"]],"priority":23,"desc":"","egg":null},{"id":"NU-09","name":"低碳水","cf":0.88,"level":"标准方案","diag":"低碳膳食","advice":"低碳水时减少精制碳水，用优质脂肪与蛋白替代，注意补充膳食纤维与电解质，长期执行需评估。","conds":[["饮食偏好","contains","低碳水"]],"priority":22,"desc":"","egg":null},{"id":"NU-10","name":"清淡少油","cf":0.86,"level":"快速建议","diag":"清淡膳食","advice":"清淡少油用蒸煮炖凉拌，每日烹调油 25–30g，多用天然香料提味，减少油炸与重酱料。","conds":[["饮食偏好","contains","清淡少油"]],"priority":19,"desc":"","egg":null},{"id":"NU-11","name":"乳糖不耐","cf":0.9,"level":"标准方案","diag":"乳糖不耐应对","advice":"乳糖不耐可选无乳糖牛奶/酸奶/奶酪，或植物奶替代，少量多次摄入，避免空腹饮奶。","conds":[["忌口","contains","乳糖不耐"]],"priority":24,"desc":"","egg":null},{"id":"NU-12","name":"麸质过敏","cf":0.91,"level":"进阶方案","diag":"无麸质饮食","advice":"麸质相关疾病需严格避开小麦/大麦/黑麦，选米/玉米/藜麦/荞麦等替代，注意交叉污染。","conds":[["忌口","contains","麸质"]],"priority":26,"desc":"","egg":null},{"id":"NU-13","name":"海鲜过敏","cf":0.92,"level":"进阶方案","diag":"海鲜回避","advice":"海鲜过敏严格回避虾蟹贝类，注意隐藏来源（调味料/汤底），外食主动告知，随身备抗过敏药。","conds":[["忌口","contains","海鲜"]],"priority":27,"desc":"","egg":null},{"id":"NU-14","name":"常吃夜宵","cf":0.87,"level":"快速建议","diag":"夜宵调整","advice":"常吃夜宵易致热量超标与消化不良，建议晚餐后不再进食，实在饥饿选少量温牛奶或无糖酸奶。","conds":[["餐次","==","常吃夜宵"]],"priority":20,"desc":"","egg":null},{"id":"NU-15","name":"两餐规律","cf":0.85,"level":"快速建议","diag":"两餐优化","advice":"两餐制者注意单餐营养密度，保证蛋白与蔬果，可加健康加餐（坚果/水果/酸奶）避免暴食。","conds":[["餐次","==","两餐"]],"priority":18,"desc":"","egg":null},{"id":"NU-16","name":"久坐少动","cf":0.86,"level":"快速建议","diag":"久坐人群","advice":"久坐者控制总热量、增加膳食纤维，每坐 1 小时起身活动 5 分钟，避免含糖饮料与久坐零食。","conds":[["运动","==","久坐少动"]],"priority":19,"desc":"","egg":null},{"id":"NU-17","name":"运动人群","cf":0.88,"level":"标准方案","diag":"运动营养","advice":"规律运动者保证碳水供能与蛋白修复，运动前后补水与电解质，训练后 30 分钟内补充蛋白+碳水。","conds":[["运动","==","每周4次以上"]],"priority":22,"desc":"","egg":null},{"id":"NU-18","name":"足量饮水","cf":0.84,"level":"快速建议","diag":"饮水建议","advice":"成人每日饮水 1500–2000ml，少量多次，运动与高温时增加，以尿液淡黄为参考，少喝含糖饮料。","conds":[["目标","contains","均衡营养"]],"priority":17,"desc":"","egg":null},{"id":"NU-19","name":"少食多餐","cf":0.85,"level":"快速建议","diag":"多餐策略","advice":"多餐少量有助于稳定血糖与控制饥饿，每餐七分饱，选择营养密度高的食物，避免频繁高热量零食。","conds":[["餐次","==","多餐少量"]],"priority":18,"desc":"","egg":null},{"id":"NU-20","name":"重口味调整","cf":0.85,"level":"快速建议","diag":"减盐减油","advice":"重口味者逐步减盐减油，用葱姜蒜/柠檬/香辛料提味，减少腌制品与加工食品，味蕾约 2–4 周可适应。","conds":[["饮食偏好","contains","重口味"]],"priority":18,"desc":"","egg":null},{"id":"NU-21","name":"坚果过敏回避","cf":0.92,"level":"进阶方案","diag":"坚果回避","advice":"坚果过敏须严格回避花生、腰果、核桃等坚果及其制品，留意酱料、烘焙品、沙拉里的隐藏配料，警惕交叉污染；外食主动告知，随身备好抗过敏药物，严重者遵医嘱。","conds":[["忌口","contains","坚果"]],"priority":27,"desc":"","egg":null},{"id":"NU-22","name":"辛辣刺激约束","cf":0.86,"level":"标准方案","diag":"低刺激饮食","advice":"胃食管反流、慢性胃炎或痔疮人群应减少辣椒、花椒与酒精刺激，改用葱姜蒜与柠檬等温和提味，避免空腹与睡前吃辣，症状明显时就医评估。","conds":[["忌口","contains","辛辣"]],"priority":21,"desc":"","egg":null},{"id":"NU-23","name":"高龄蛋白强化","cf":0.91,"level":"进阶方案","diag":"银发营养","advice":"65 岁以上老年人蛋白质需求约 1.0–1.2g/kg/天，优选鱼禽蛋奶豆等优质蛋白并均匀分配到三餐，关注钙、维生素 D 与维生素 B12，食物做软做细、少量多餐，防肌少症。","conds":[["年龄",">=",65]],"priority":28,"desc":"","egg":null},{"id":"NU-24","name":"控糖运动协同","cf":0.93,"level":"进阶方案","diag":"控糖运动协同方案","advice":"控糖饮食配合每周 4 次以上规律运动可显著提升胰岛素敏感性：主食粗细搭配、运动前后监测血糖，避免空腹剧烈运动，随身备糖以防低血糖，药物方案遵医嘱调整。","conds":[["目标","contains","控糖"],["运动","==","每周4次以上"]],"priority":31,"desc":"","egg":null},{"id":"NU-25","name":"增肌高蛋白协同","cf":0.94,"level":"进阶方案","diag":"增肌高蛋白协同方案","advice":"增肌期在每天 1.6–2.2g/kg 蛋白基础上需保证适度热量盈余与碳水供能，配合渐进抗阻训练与充足睡眠；高蛋白偏好者更要补足蔬菜、膳食纤维与饮水，肾功能异常者先咨询医生。","conds":[["目标","contains","增肌"],["饮食偏好","contains","高蛋白"]],"priority":30,"desc":"","egg":null},{"id":"NU-26","name":"夜间改善睡眠膳食策略","cf":0.87,"level":"标准方案","diag":"助眠营养与色氨酸节律膳食","advice":"改善睡眠建议晚餐清淡易消化（占全天 25%–30%），睡前 3 小时停止进食与咖啡因/浓茶；可搭配少量温牛奶、全谷物或富含镁的深绿叶菜稳定神经节律。","conds":[["目标","contains","改善睡眠"],["餐次","==","三餐规律"]],"priority":24,"desc":"","egg":null},{"id":"NU-27","name":"素食伴海鲜/坚果避敏搭配","cf":0.88,"level":"标准方案","diag":"纯素无坚果植物蛋白互补方案","advice":"素食且有坚果忌口时，通过「谷物+豆类」互补（杂粮饭配鹰嘴豆、豆腐、毛豆、藜麦）获取完全氨基酸，注意每日补充植物藻油 DHA 与维生素 B12。","conds":[["饮食偏好","contains","素食"],["忌口","contains","坚果"]],"priority":25,"desc":"","egg":null},{"id":"NU-28","name":"控糖伴乳糖不耐早餐替代","cf":0.86,"level":"快速建议","diag":"控糖无乳糖优质蛋白早餐","advice":"乳糖不耐人群控糖期可用无糖豆浆、水煮蛋与无糖酸奶（含乳糖酶）替代普通牛奶，主食选择燕麦麸皮、荞麦等低 GI 粗粮平稳餐后血糖。","conds":[["目标","contains","控糖"],["忌口","contains","乳糖不耐"]],"priority":24,"desc":"","egg":null},{"id":"NU-29","name":"减脂常吃夜宵行为冲突校正","cf":0.92,"level":"进阶方案","diag":"减脂热量缺口被夜宵抵消预警","advice":"【二阶推导】减脂方案依赖每日 300–500kcal 热量缺口，但常吃夜宵会瞬间填平甚至逆转缺口：把晚餐高纤维蔬菜与蛋白质吃到 7 分饱，若夜间极饿仅以 1 个蛋白或 150g 黄瓜垫腹。","conds":[["诊断:减脂膳食","==","减脂膳食"],["餐次","==","常吃夜宵"]],"priority":31,"desc":"二阶推理","egg":null},{"id":"NU-30","name":"高蛋白增肌叠加少动热量溢出","cf":0.9,"level":"进阶方案","diag":"久坐人群高蛋白高热量易囤脂校正","advice":"【三阶推导】已有增肌高蛋白协同倾向但当前仍处于久坐少动状态时，多余热量盈余会主要转化为内脏脂肪而非肌肉：在每周抗阻训练提升至 3 次以上前，先维持平热量高蛋白配置。","conds":[["诊断:增肌高蛋白协同方案","==","增肌高蛋白协同方案"],["运动","==","久坐少动"]],"priority":32,"desc":"三阶推理","egg":null},{"id":"NU-EGG","name":"SOLCAT 均衡（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT均衡（传说级）","advice":"恭喜解锁隐藏膳食：SOLCAT 均衡餐 —— 一份热爱、两份克制、三份分享，是营养学的最高奥义。","conds":[["关键词","contains","solcat均衡"]],"priority":999,"desc":"隐藏彩蛋：输入 solcat均衡 触发","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 均衡 —— 最好的膳食，是让身体舒服、让心情愉悦的那一餐。"}]'''
_FACTS_JSON = r'''{"multi":[{"key":"目标","label":"健康目标（可多选）","options":["减脂","增肌","控糖","降压","均衡营养","改善睡眠"]},{"key":"饮食偏好","label":"饮食偏好（可多选）","options":["素食","高蛋白","低碳水","清淡少油","重口味"]},{"key":"忌口","label":"忌口/过敏（可多选）","options":["无","乳糖不耐","麸质","海鲜","坚果","辛辣"]}],"single":[{"key":"餐次","label":"进餐习惯","options":["三餐规律","两餐","多餐少量","常吃夜宵"]},{"key":"运动","label":"运动频率","options":["久坐少动","每周1-3次","每周4次以上"]}],"number":[{"key":"年龄","label":"年龄（岁）","min":12,"max":90},{"key":"体重","label":"体重（kg）","min":30,"max":200}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"目标":["减脂","均衡营养"],"饮食偏好":["清淡少油"],"忌口":["无"],"餐次":"三餐规律","运动":"每周1-3次","年龄":30,"体重":68}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("营养膳食诊断专家系统", "基于 MYCIN 置信度的膳食搭配推理 · 26 条产生式规则")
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
        print("🥗 营养膳食诊断专家系统 v2.2")
        print("=" * 62)
        print("输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【膳食方案】")
        if egg:
            print("  ★ " + egg.value)
        elif primary:
            print("  • %s  置信度 %.1f%%" % (primary.value, primary.cf * 100))
        else:
            print("  (证据不足，未得到结论)")
        if level:
            print("  ◆ 膳食等级: %s" % level.value)
        if len(cands) > 1:
            print("\n【候选结论】")
            for name, cf in cands:
                print("  - %-24s %6.1f%%  %s" % (name, cf * 100, "#" * int(cf * 30)))
        print("\n【膳食建议】")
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
        diagnose({'目标': ['减脂', '均衡营养'], '饮食偏好': ['清淡少油'], '忌口': ['无'], '餐次': '三餐规律', '运动': '每周1-3次', '年龄': 30, '体重': 68})
