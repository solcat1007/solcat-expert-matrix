# -*- coding: UTF-8 -*-
"""
常见症状问诊专家系统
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

_RULES_JSON = r'''[{"id":"MED-01","name":"普通感冒","cf":0.88,"level":"居家观察","diag":"普通感冒","advice":"多休息、多饮水；可对症使用退热/鼻塞药物；若症状超过 7 天或加重请就医。","conds":[["症状","contains","鼻塞",true,false],["症状","contains","流涕",true,false],["发热","==","否",true,false]],"priority":10,"desc":"","egg":null},{"id":"MED-02","name":"流行性感冒","cf":0.94,"level":"建议就诊","diag":"流行性感冒","advice":"建议尽快就诊做流感抗原检测，发病 48 小时内抗病毒治疗效果最佳；佩戴口罩、隔离休息。","conds":[["症状","contains","发烧",true,false],["症状","contains","肌肉酸痛",true,false],["体温",">=",38.5,true,false]],"priority":30,"desc":"","egg":null},{"id":"MED-03","name":"过敏性鼻炎","cf":0.9,"level":"居家观察","diag":"过敏性鼻炎","advice":"避免接触过敏原（尘螨/花粉/宠物毛）；生理盐水洗鼻；必要时在药师指导下使用抗组胺药。","conds":[["症状","contains","打喷嚏",true,false],["症状","contains","流涕",true,false],["基础病","contains","过敏史",true,false],["发热","==","否",true,false]],"priority":12,"desc":"","egg":null},{"id":"MED-04","name":"急性咽炎","cf":0.86,"level":"居家观察","diag":"急性咽炎","advice":"温盐水漱口、避免辛辣刺激与烟酒；多饮温水；咽痛持续超过 5 天建议耳鼻喉科就诊。","conds":[["症状","contains","咽痛",true,false],["症状","contains","喉咙痒",true,false]],"priority":8,"desc":"","egg":null},{"id":"MED-05","name":"急性扁桃体炎","cf":0.9,"level":"建议就诊","diag":"急性扁桃体炎","advice":"需医生判断细菌或病毒感染；如伴高热、扁桃体化脓不要自行滥用抗生素。","conds":[["症状","contains","咽痛",true,false],["症状","contains","发烧",true,false],["体温",">=",38,true,false]],"priority":28,"desc":"","egg":null},{"id":"MED-06","name":"急性肠胃炎","cf":0.91,"level":"建议就诊","diag":"急性肠胃炎","advice":"少量多次补充口服补液盐，清淡饮食；出现持续水样便或血便请及时就诊。","conds":[["症状","contains","腹泻",true,false],["症状","contains","腹痛",true,false],["持续时间","<=",7,true,false]],"priority":26,"desc":"","egg":null},{"id":"MED-07","name":"群体性食物中毒","cf":0.93,"level":"立即就医","diag":"疑似食物中毒","advice":"立即就医并保留可疑食物样本；通知同餐人员，必要时报告疾控部门。","conds":[["症状","contains","呕吐",true,false],["症状","contains","腹泻",true,false],["群体发病","==","是",true,false]],"priority":55,"desc":"","egg":null},{"id":"MED-08","name":"偏头痛","cf":0.89,"level":"建议就诊","diag":"偏头痛","advice":"记录头痛日记；安静避光休息；频繁发作请神经内科评估预防性治疗。","conds":[["症状","contains","头痛",true,false],["症状","contains","视物异常",true,false]],"priority":25,"desc":"","egg":null},{"id":"MED-09","name":"紧张型头痛","cf":0.82,"level":"居家观察","diag":"紧张型头痛","advice":"改善坐姿、热敷颈肩、规律睡眠；如反复发作或程度加重建议就诊。","conds":[["症状","contains","头痛",true,false],["症状","contains","颈肩僵硬",true,false],["体温","<",38,true,false]],"priority":9,"desc":"","egg":null},{"id":"MED-10","name":"急性结膜炎","cf":0.9,"level":"建议就诊","diag":"急性结膜炎（红眼病）","advice":"避免揉眼，毛巾脸盆单独使用；分泌物多可用生理盐水冲洗；眼科就诊明确病因。","conds":[["症状","contains","眼红",true,false],["症状","contains","眼痒",true,false],["症状","contains","流泪",true,false]],"priority":24,"desc":"","egg":null},{"id":"MED-11","name":"急性支气管炎","cf":0.87,"level":"建议就诊","diag":"急性支气管炎","advice":"多饮水、雾化祛痰；如咳黄脓痰、胸闷或发热不退，需拍胸片排除肺炎。","conds":[["症状","contains","咳嗽",true,false],["症状","contains","咳痰",true,false],["症状","contains","发烧",true,false]],"priority":22,"desc":"","egg":null},{"id":"MED-12","name":"支气管哮喘急性发作","cf":0.96,"level":"立即就医","diag":"支气管哮喘急性发作","advice":"立即使用医生处方的速效缓解吸入剂；若无缓解或说话困难，马上急诊。","conds":[["症状","contains","呼吸困难",true,false],["基础病","contains","哮喘",true,false]],"priority":58,"desc":"","egg":null},{"id":"MED-13","name":"肺炎警示","cf":0.97,"level":"立即就医","diag":"肺炎（高危警示）","advice":"高热伴咳嗽、气促需尽快拍胸片/CT 并查血常规，尽早就诊呼吸内科。","conds":[["症状","contains","咳嗽",true,false],["症状","contains","发烧",true,false],["体温",">=",39,true,false],["症状","contains","呼吸困难",true,false]],"priority":60,"desc":"","egg":null},{"id":"MED-14","name":"心绞痛警示","cf":0.97,"level":"立即就医","diag":"心绞痛/心血管急症（警示）","advice":"胸痛持续不缓解请立即拨打急救电话，切勿自行驾车；嚼服阿司匹林需遵医嘱。","conds":[["症状","contains","胸痛",true,false],["基础病","contains","心脏病",true,false],["年龄",">=",50,true,false]],"priority":61,"desc":"","egg":null},{"id":"MED-15","name":"脑卒中警示","cf":0.98,"level":"立即就医","diag":"脑卒中（FAST 警示）","advice":"突发面瘫/肢体无力/言语不清，立即拨打 120，记录发病时间，切勿喂水喂药。","conds":[["症状","contains","肢体无力",true,false],["症状","contains","言语不清",true,false],["症状","contains","头痛",true,false]],"priority":62,"desc":"","egg":null},{"id":"MED-16","name":"荨麻疹/过敏性皮疹","cf":0.88,"level":"建议就诊","diag":"荨麻疹（过敏性皮疹）","advice":"脱离可疑过敏原，冷敷止痒；若出现喉头紧缩、呼吸困难立即急诊。","conds":[["症状","contains","皮疹",true,false],["症状","contains","眼痒",true,false],["基础病","contains","过敏史",true,false]],"priority":27,"desc":"","egg":null},{"id":"MED-17","name":"病毒性皮疹","cf":0.85,"level":"建议就诊","diag":"病毒性皮疹（待查）","advice":"皮疹伴发热需医生鉴别（水痘/麻疹/风疹等）；注意隔离、避免抓挠。","conds":[["症状","contains","皮疹",true,false],["症状","contains","发烧",true,false],["持续时间",">=",3,true,false]],"priority":20,"desc":"","egg":null},{"id":"MED-18","name":"中暑","cf":0.95,"level":"立即就医","diag":"中暑（高热）","advice":"迅速转移至阴凉处、物理降温并补水；体温≥40℃ 属重症中暑，立即急诊。","conds":[["体温",">=",40,true,false],["症状","contains","头晕",true,false]],"priority":56,"desc":"","egg":null},{"id":"MED-19","name":"脱水","cf":0.9,"level":"建议就诊","diag":"脱水","advice":"持续腹泻伴口干、尿少提示脱水，需口服补液盐；严重者静脉补液。","conds":[["症状","contains","腹泻",true,false],["症状","contains","口干",true,false],["持续时间",">=",3,true,false]],"priority":32,"desc":"","egg":null},{"id":"MED-20","name":"感染后慢性咳嗽","cf":0.83,"level":"建议就诊","diag":"感染后慢性咳嗽","advice":"咳嗽超过 2 周需胸片与肺功能检查，排除咳嗽变异性哮喘、鼻后滴漏等。","conds":[["症状","contains","咳嗽",true,false],["持续时间",">=",14,true,false],["发热","==","否",true,false]],"priority":18,"desc":"","egg":null},{"id":"MED-21","name":"免疫低下合并感染","cf":0.95,"level":"立即就医","diag":"免疫低下者合并感染（高危）","advice":"免疫低下人群发热进展快，建议当天就诊并完善病原学检查。","conds":[["基础病","contains","免疫低下",true,false],["症状","contains","发烧",true,false],["持续时间",">=",3,true,false]],"priority":57,"desc":"","egg":null},{"id":"MED-22","name":"高龄发热警示","cf":0.94,"level":"立即就医","diag":"高龄发热（高危警示）","advice":"75 岁以上发热症状可能不典型，建议尽快就医评估，避免拖延。","conds":[["年龄",">=",75,true,false],["症状","contains","发烧",true,false]],"priority":54,"desc":"","egg":null},{"id":"MED-23","name":"婴幼儿发热警示","cf":0.95,"level":"立即就医","diag":"婴幼儿发热（高危警示）","advice":"1 岁以内婴儿发热请立即儿科就诊，勿自行服用退烧药，注意喂养与体温。","conds":[["年龄","<",1,true,false],["症状","contains","发烧",true,false]],"priority":59,"desc":"","egg":null},{"id":"MED-24","name":"急性鼻窦炎","cf":0.86,"level":"建议就诊","diag":"急性鼻窦炎","advice":"鼻塞伴头痛超过 10 天需耳鼻喉科评估；可生理盐水冲洗鼻腔。","conds":[["症状","contains","鼻塞",true,false],["症状","contains","头痛",true,false],["持续时间",">=",10,true,false]],"priority":21,"desc":"","egg":null},{"id":"MED-25","name":"疲劳/亚健康状态","cf":0.72,"level":"居家观察","diag":"疲劳/亚健康状态","advice":"规律作息、适度运动、均衡饮食；若持续疲劳建议体检排查贫血、甲状腺等问题。","conds":[["症状","contains","乏力",true,false],["持续时间",">=",14,true,false],["发热","==","否",true,false],["体温","<",38,true,false]],"priority":5,"desc":"","egg":null},{"id":"MED-26","name":"急性胃肠痉挛伴腹痛腹泻","cf":0.89,"level":"建议就诊","diag":"急性胃肠炎伴肠痉挛","advice":"腹痛伴水样泻多提示饮食不洁或病毒性肠胃炎：少量多次补充口服补液盐，暂停乳制品、油腻与辛辣食物；若出现剧烈绞痛、高热或血便须立即就医。","conds":[["症状","contains","腹痛"],["症状","contains","腹泻"]],"priority":26,"desc":"","egg":null},{"id":"MED-27","name":"过敏性结膜炎眼痒流泪","cf":0.88,"level":"居家观察","diag":"过敏性结膜炎","advice":"季节性眼痒伴流泪且无明显黄白色脓性分泌物，常见于花粉/尘螨所致过敏性结膜炎：避免揉眼加重充血，可用人工泪液冲洗或冷敷缓解，必要时眼科开具抗过敏滴眼液。","conds":[["症状","contains","眼痒"],["症状","contains","流泪"],["基础病","contains","过敏史"]],"priority":22,"desc":"","egg":null},{"id":"MED-28","name":"高血压伴头晕视物异常急诊","cf":0.96,"level":"立即就医","diag":"高血压危象/靶器官损伤警报","advice":"高血压患者突发头晕叠加视物异常，警惕血压急剧升高或眼底/脑血管事件：立即静坐测量血压，切勿自行加倍吞服短效降压药，持续异常请立即呼叫 120。","conds":[["基础病","contains","高血压"],["症状","contains","头晕"],["症状","contains","视物异常"]],"priority":36,"desc":"","egg":null},{"id":"MED-29","name":"流感叠加呼吸困难高危升级","cf":0.96,"level":"立即就医","diag":"重症流感并发下呼吸道受累预警","advice":"【二阶推导】在高度疑似流行性感冒基础上出现呼吸困难，提示可能向病毒性肺炎或呼吸窘迫进展：不要在家硬扛退烧，立即前往发热门诊/急诊行血氧监测与胸部影像评估。","conds":[["诊断:流行性感冒","==","流行性感冒"],["症状","contains","呼吸困难"]],"priority":38,"desc":"二阶推理","egg":null},{"id":"MED-30","name":"流感兼高血压退热用药提醒","cf":0.92,"level":"建议就诊","diag":"流感合并高血压安全用药警示","advice":"【三阶推导】高血压患者患流感时，须警惕部分复方感冒药中的伪麻黄碱会引起血压骤升：退热选单一对乙酰氨基酚并遵医嘱，勿叠加多种复方感冒药，保持监测血压。","conds":[["诊断:流行性感冒","==","流行性感冒"],["基础病","contains","高血压"]],"priority":34,"desc":"三阶推理","egg":null},{"id":"MED-EGG","name":"SOLCAT 综合征（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT综合征（传说级）","advice":"恭喜解锁隐藏诊断：你已被 SOLCAT 综合征附体，处方是——再问一个问题！本条为幽默彩蛋，无任何医学意义。","conds":[["关键词","contains","solcat综合征",true,false]],"priority":999,"desc":"隐藏彩蛋规则：输入 solcat综合征 触发","egg":"🏆 隐藏彩蛋已解锁：SOLCAT综合征 —— 一种只在专家系统实验室传播的传说级「病症」。"}]'''
_FACTS_JSON = r'''{"multi": [{"key": "症状", "label": "观察到的症状", "options": ["发烧", "咳嗽", "流涕", "鼻塞", "打喷嚏", "咽痛", "喉咙痒", "头痛", "肌肉酸痛", "乏力", "皮疹", "腹泻", "呕吐", "腹痛", "眼红", "眼痒", "流泪", "呼吸困难", "胸痛", "咳痰", "视物异常", "颈肩僵硬", "头晕", "口干", "肢体无力", "言语不清"]}, {"key": "基础病", "label": "既往史/基础病", "options": ["无", "过敏史", "哮喘", "心脏病", "糖尿病", "免疫低下", "高血压"]}], "single": [{"key": "发热", "label": "是否发热", "options": ["是", "否"]}, {"key": "群体发病", "label": "是否多人同时发病", "options": ["是", "否"]}, {"key": "持续时间", "label": "持续时间（天）", "options": ["1", "2", "3", "5", "7", "10", "14", "21"]}], "number": [{"key": "年龄", "label": "年龄（岁）", "min": 0, "max": 120}, {"key": "体温", "label": "体温（℃）", "min": 35, "max": 43}], "text": [{"key": "关键词", "label": "特殊关键词（可选）", "placeholder": "有线索就填…"}], "demo": {"症状": ["发烧", "咳嗽", "肌肉酸痛", "呼吸困难"], "发热": "是", "持续时间": "3", "年龄": 34, "体温": 39.5}}'''
LEVEL_CF = {'立即就医': 1.0, '建议就诊': 0.9, '居家观察': 0.8, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("常见症状问诊专家系统", "基于 MYCIN 置信度的症状鉴别推理 · 20+ 产生式规则")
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
        print("✚ 常见症状问诊专家系统 v2.1")
        print("=" * 62)
        print("输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【疾病诊断】")
        if egg:
            print("  ★ " + egg.value)
        elif primary:
            print("  • %s  置信度 %.1f%%" % (primary.value, primary.cf * 100))
        else:
            print("  (证据不足，未得到结论)")
        if level:
            print("  ◆ 就医建议等级: %s" % level.value)
        if len(cands) > 1:
            print("\n【候选结论】")
            for name, cf in cands:
                print("  - %-24s %6.1f%%  %s" % (name, cf * 100, "#" * int(cf * 30)))
        print("\n【就医建议】")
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
        diagnose({'症状': ['发烧', '咳嗽', '肌肉酸痛', '呼吸困难'], '发热': '是', '持续时间': '3', '年龄': 34, '体温': 39.5})
