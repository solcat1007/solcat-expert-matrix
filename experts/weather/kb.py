# -*- coding: UTF-8 -*-
"""
天气现象研判专家系统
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

_RULES_JSON = r'''[{"id":"WE-01","name":"雷暴安全","cf":0.97,"level":"进阶方案","diag":"雷暴天气","advice":"乌云密布伴雷电时避免在空旷地/大树下停留，远离金属物与水体，尽快进入室内或车内，拔掉电器插头。","conds":[["现象","contains","雷暴"],["天空","==","乌云密布"]],"priority":40,"desc":"","egg":null},{"id":"WE-02","name":"高温中暑防范","cf":0.95,"level":"进阶方案","diag":"高温天气","advice":"气温≥35℃ 减少户外活动，避开正午，多补水与电解质，穿透气衣物，老人儿童重点防护。","conds":[["现象","contains","高温"],["气温",">=",35]],"priority":35,"desc":"","egg":null},{"id":"WE-03","name":"寒潮保暖","cf":0.92,"level":"标准方案","diag":"寒潮天气","advice":"寒潮来临注意添衣保暖，重点保护头颈手脚，裸露水管做好防冻，减少老人儿童外出，注意取暖安全防一氧化碳中毒。","conds":[["现象","contains","寒潮"],["气温","<=",5]],"priority":30,"desc":"","egg":null},{"id":"WE-04","name":"大雾出行","cf":0.93,"level":"进阶方案","diag":"大雾天气","advice":"大雾能见度低，行车开雾灯与近光灯、减速慢行保持车距，行人穿反光衣物，机场高速可能封闭。","conds":[["现象","contains","雾"],["湿度",">=",90]],"priority":32,"desc":"","egg":null},{"id":"WE-05","name":"大风防范","cf":0.9,"level":"标准方案","diag":"大风天气","advice":"7 级以上大风减少外出，远离广告牌/脚手架/大树，加固门窗与晾晒物，骑行注意侧风。","conds":[["风力","==","7级以上"]],"priority":28,"desc":"","egg":null},{"id":"WE-06","name":"冰雹避险","cf":0.96,"level":"进阶方案","diag":"冰雹天气","advice":"冰雹来袭迅速进入室内或坚固遮挡物下，远离窗户，车辆停入车库或盖保护毯，勿在空旷地逗留。","conds":[["现象","contains","冰雹"]],"priority":38,"desc":"","egg":null},{"id":"WE-07","name":"雾霾防护","cf":0.92,"level":"标准方案","diag":"雾霾天气","advice":"灰蒙蒙且雾霾时减少户外剧烈运动，外出戴防 PM2.5 口罩，关闭门窗，室内可用空气净化器。","conds":[["现象","contains","雾霾"]],"priority":29,"desc":"","egg":null},{"id":"WE-08","name":"积雨云识别","cf":0.89,"level":"标准方案","diag":"积雨云","advice":"天空出现高大浓积云（花椰菜状）且迅速发展，预示雷阵雨，注意收衣物的同时做好防雨防雷准备。","conds":[["天空","==","乌云密布"],["现象","contains","降雨"]],"priority":25,"desc":"","egg":null},{"id":"WE-09","name":"彩虹成因","cf":0.85,"level":"快速建议","diag":"彩虹观测","advice":"彩虹出现在太阳对面、雨后有阳光时，背对太阳约 42° 方向可见主虹（内紫外红），偶见副虹。","conds":[["现象","contains","彩虹"],["季节","contains","夏"]],"priority":18,"desc":"","egg":null},{"id":"WE-10","name":"春雨特点","cf":0.82,"level":"快速建议","diag":"春季降雨","advice":"春季多连绵细雨，气温回升慢，注意防潮保暖，雨后花粉浓度高，过敏人群减少外出。","conds":[["现象","contains","降雨"],["季节","contains","春"]],"priority":16,"desc":"","egg":null},{"id":"WE-11","name":"夏季暴雨","cf":0.91,"level":"进阶方案","diag":"夏季暴雨","advice":"夏季短时强降水易致城市内涝，避免涉水行走与驾车穿越积水路段，远离下穿隧道与河道。","conds":[["现象","contains","降雨"],["季节","contains","夏"]],"priority":30,"desc":"","egg":null},{"id":"WE-12","name":"冬季降雪","cf":0.88,"level":"标准方案","diag":"降雪天气","advice":"降雪时路面湿滑，行车减速慢行、加大车距，步行注意防滑，及时清理屋顶积雪防坠冰。","conds":[["现象","contains","降雪"],["季节","contains","冬"]],"priority":26,"desc":"","egg":null},{"id":"WE-13","name":"霜冻农业","cf":0.86,"level":"标准方案","diag":"霜冻天气","advice":"秋季霜冻对农作物有利有弊，需覆盖保温或熏烟防霜，园艺植物移入室内。","conds":[["气温","<=",2],["季节","contains","秋"]],"priority":22,"desc":"","egg":null},{"id":"WE-14","name":"秋高气爽","cf":0.82,"level":"快速建议","diag":"秋季晴朗","advice":"秋季晴朗干燥、能见度高，适合户外活动与晾晒，但昼夜温差大注意增减衣物。","conds":[["天空","==","晴朗"],["季节","contains","秋"]],"priority":16,"desc":"","egg":null},{"id":"WE-15","name":"台风外围","cf":0.94,"level":"进阶方案","diag":"台风影响","advice":"夏秋台风外围会带来大风与强降雨，关注官方路径预警，提前储备物资、加固门窗，避免前往海边山区。","conds":[["风力","==","7级以上"],["季节","contains","夏"]],"priority":36,"desc":"","egg":null},{"id":"WE-16","name":"干燥防火","cf":0.87,"level":"标准方案","diag":"干燥天气","advice":"湿度低、长期无雨时森林火险等级高，禁止野外用火，注意室内加湿与静电防护。","conds":[["湿度","<=",30],["天空","==","晴朗"]],"priority":24,"desc":"","egg":null},{"id":"WE-17","name":"回南天防潮","cf":0.88,"level":"标准方案","diag":"回南天","advice":"春季气温回升遇冷物体表面易结露（回南天），关闭南向门窗、用除湿机，地面铺报纸防滑。","conds":[["湿度",">=",90],["季节","contains","春"]],"priority":26,"desc":"","egg":null},{"id":"WE-18","name":"沙尘暴","cf":0.9,"level":"进阶方案","diag":"沙尘天气","advice":"沙尘暴时减少外出，外出戴口罩护目镜，关闭门窗，驾车减速开雾灯，注意呼吸道防护。","conds":[["天空","==","灰蒙蒙"],["风力","==","4-6级"]],"priority":28,"desc":"","egg":null},{"id":"WE-19","name":"能见度判断","cf":0.84,"level":"快速建议","diag":"低能见度","advice":"灰蒙蒙且湿度高时警惕低能见度，开车开启雾灯、控制车速，骑行步行注意观察来车。","conds":[["天空","==","灰蒙蒙"]],"priority":18,"desc":"","egg":null},{"id":"WE-20","name":"雨后彩虹概率","cf":0.83,"level":"快速建议","diag":"雨后天气","advice":"夏季雷阵雨后若太阳出来，背对太阳方向留意彩虹，空气洁净时色彩更鲜艳。","conds":[["现象","contains","降雨"],["现象","contains","彩虹"]],"priority":17,"desc":"","egg":null},{"id":"WE-21","name":"道路结冰/霜冻","cf":0.92,"level":"进阶方案","diag":"道路结冰/霜冻","advice":"气温降到 0℃ 以下且湿度较高时，路面易结薄冰、桥梁与背阴处最先结冰：出行减速慢行、加大车距，行人穿防滑鞋；农业留意霜冻冻害，可提前覆盖或灌溉防冻。","conds":[["气温","<=",0],["湿度",">=",80]],"priority":27,"desc":"","egg":null},{"id":"WE-22","name":"强对流雷暴大风","cf":0.93,"level":"进阶方案","diag":"强对流天气（雷暴大风）","advice":"雷暴伴 7 级以上大风属强对流，可能出现下击暴流与冰雹：立即进入室内远离窗户，收好阳台杂物，停止水上与高空作业，驾车避开积水与临时搭建物。","conds":[["现象","contains","雷暴"],["风力","==","7级以上"]],"priority":34,"desc":"","egg":null},{"id":"WE-23","name":"高温闷热桑拿天","cf":0.9,"level":"进阶方案","diag":"高温闷热（桑拿天）","advice":"高温叠加高湿使汗液难以蒸发、体感闷热，中暑风险显著上升：减少户外剧烈活动，少量多次补水补盐，老人儿童与慢性病患者重点防护，空调设在 26℃ 左右。","conds":[["现象","contains","高温"],["湿度",">=",80]],"priority":31,"desc":"","egg":null},{"id":"WE-24","name":"静稳雾霾积聚","cf":0.87,"level":"标准方案","diag":"静稳天气雾霾积聚","advice":"雾霾遇上 0-3 级静风时大气扩散差、污染物易累积：敏感人群减少外出或戴 PM2.5 口罩，关闭门窗并开启净化器，待风力增大或降雨后再通风。","conds":[["现象","contains","雾霾"],["风力","==","0-3级"]],"priority":22,"desc":"","egg":null},{"id":"WE-25","name":"春季大风沙尘","cf":0.85,"level":"标准方案","diag":"春季大风沙尘","advice":"春季 7 级以上大风易卷起沙尘、能见度骤降：外出戴口罩护目，远离广告牌与临时搭建物，骑行注意侧风，驾车减速开雾灯，回室内后及时清洗面部与鼻腔。","conds":[["风力","==","7级以上"],["季节","contains","春"]],"priority":24,"desc":"","egg":null},{"id":"WE-26","name":"高湿湿冷体感降温防护","cf":0.88,"level":"标准方案","diag":"低温高湿湿冷刺骨体感预警","advice":"气温 5℃ 以下叠加相对湿度 ≥80% 时空气导热率倍增，体感远低于温度计读数：遵循外防风内排汗原则，避免纯棉内衣出汗受凉。","conds":[["气温","<=",5],["湿度",">=",80],["天空","==","多云"]],"priority":28,"desc":"","egg":null},{"id":"WE-27","name":"强干热风森林火险提示","cf":0.9,"level":"进阶方案","diag":"高温干燥强风高火险预警","advice":"7 级以上大风叠加湿度低于 30% 时户外明火蔓延速度极快：严禁林区用火与野外焚烧，检查露天电线与农业大棚拉绳。","conds":[["风力","==","7级以上"],["湿度","<=",30]],"priority":31,"desc":"","egg":null},{"id":"WE-28","name":"春季过敏花粉高发窗口","cf":0.85,"level":"快速建议","diag":"春季晴燥微风花粉飘散高发期","advice":"春季晴朗且风力适中时树木花粉与飞絮浓度激增：过敏人群外出佩戴口罩与护目镜，午后减少开窗，归家及时清洗鼻腔与更换外衣。","conds":[["季节","contains","春"],["天空","==","晴朗"],["湿度","<=",50]],"priority":22,"desc":"","egg":null},{"id":"WE-29","name":"寒潮兼路面暗冰复合交通警报","cf":0.95,"level":"进阶方案","diag":"寒潮叠加道路结冰双重出行高危警报","advice":"【二阶推导】已同步触发寒潮天气与道路结冰/霜冻条件，桥梁匝道与背阴坡道极易形成透明暗冰：行车务必加倍拉大车距、禁用急刹与急打方向，优先选用公共交通。","conds":[["诊断:寒潮天气","==","寒潮天气"],["诊断:道路结冰/霜冻","==","道路结冰/霜冻"]],"priority":41,"desc":"二阶推理","egg":null},{"id":"WE-30","name":"强对流叠加积雨云次生灾害预警","cf":0.96,"level":"进阶方案","diag":"强对流雷暴大风伴短时强降水内涝预警","advice":"【三阶推导】强对流雷暴大风与积雨云强降水同时成立，极易诱发城市低洼积水、广告牌坠落与雷击故障：立即停止户外高空与涉水作业，车辆勿停大树下与地下低洼车库。","conds":[["诊断:强对流天气（雷暴大风）","==","强对流天气（雷暴大风）"],["诊断:积雨云","==","积雨云"]],"priority":42,"desc":"三阶推理","egg":null},{"id":"WE-EGG","name":"SOLCAT 天象（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT天象（传说级）","advice":"恭喜解锁隐藏天象： SOLCAT 晴空 —— 无论风雨，保持心中的晴朗，就是最好的天气。","conds":[["关键词","contains","solcat天象"]],"priority":999,"desc":"隐藏彩蛋：输入 solcat天象 触发","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 天象 —— 天气无法控制，心情可以自己决定。"}]'''
_FACTS_JSON = r'''{"multi":[{"key":"现象","label":"观察到的现象（可多选）","options":["降雨","降雪","雷暴","大风","雾霾","高温","寒潮","冰雹","彩虹","雾"]},{"key":"季节","label":"当前季节","options":["春","夏","秋","冬"]}],"single":[{"key":"天空","label":"天空状况","options":["乌云密布","晴朗","多云","灰蒙蒙"]},{"key":"风力","label":"风力等级","options":["0-3级","4-6级","7级以上"]}],"number":[{"key":"气温","label":"气温（℃）","min":-30,"max":45},{"key":"湿度","label":"相对湿度（%）","min":0,"max":100}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"现象":["雷暴","降雨"],"季节":["夏"],"天空":"乌云密布","风力":"4-6级","气温":28,"湿度":88}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("天气现象研判专家系统", "基于 MYCIN 置信度的天气现象推理 · 26 条产生式规则")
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
        print("🌦️ 天气现象研判专家系统 v2.2")
        print("=" * 62)
        print("输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【研判结论】")
        if egg:
            print("  ★ " + egg.value)
        elif primary:
            print("  • %s  置信度 %.1f%%" % (primary.value, primary.cf * 100))
        else:
            print("  (证据不足，未得到结论)")
        if level:
            print("  ◆ 应对等级: %s" % level.value)
        if len(cands) > 1:
            print("\n【候选结论】")
            for name, cf in cands:
                print("  - %-24s %6.1f%%  %s" % (name, cf * 100, "#" * int(cf * 30)))
        print("\n【应对建议】")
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
        diagnose({'现象': ['雷暴', '降雨'], '季节': ['夏'], '天空': '乌云密布', '风力': '4-6级', '气温': 28, '湿度': 88})
