# -*- coding: UTF-8 -*-
"""露营装备与故障研判专家系统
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

_RULES_JSON = r'''[{"id":"CAMP-01","name":"缝线未压胶渗水","cf":0.9,"level":"标准方案","diag":"帐篷缝线未压胶致渗水","advice":"新帐篷先验水再进山：缝线压胶条脱落的用压胶条/防水胶补封，面料喷 DWR 防水剂；渗过一次的缝线雨夜必再渗，出发前处理是唯一解。","conds":[["装备类型","contains","帐篷"],["现象","contains","渗水"],["环节","==","搭建"]],"priority":30,"desc":"","egg":null},{"id":"CAMP-02","name":"通风不足结露","cf":0.89,"level":"标准方案","diag":"帐篷内外温差结露","advice":"结露不是漏雨：人呼出的水汽在低温外帐内壁凝结。留天窗、拉开两侧通风口形成对流，结露面用毛巾擦干，把湿源压到最低比换帐篷管用。","conds":[["装备类型","contains","帐篷"],["现象","contains","结露"],["环节","contains","使用中"]],"priority":29,"desc":"","egg":null},{"id":"CAMP-03","name":"睡袋温标不足","cf":0.92,"level":"进阶方案","diag":"睡袋舒适温标错配低温","advice":"看睡袋「舒适温标」而非极限温标：夜温低于舒适温标就该换袋或加内胆/穿羽绒衣物睡；极限温标是保命值不是舒适值，靠硬扛只能换来彻夜无眠。","conds":[["装备类型","contains","睡袋"],["现象","contains","不保暖"],["气温","<=",5]],"priority":28,"desc":"","egg":null},{"id":"CAMP-04","name":"地面寒气传导","cf":0.88,"level":"标准方案","diag":"防潮垫不足寒气上导","advice":"背下冷多半是垫子不是袋子：R 值不足的垫子在冷地面等同直睡地上，垫 R 值 3 以上的睡垫或垫子叠用，先隔断地面寒气再谈睡袋保暖。","conds":[["现象","contains","不保暖"],["地面状态","contains","低洼潮湿"]],"priority":27,"desc":"","egg":null},{"id":"CAMP-05","name":"气罐低温失效","cf":0.91,"level":"进阶方案","diag":"高山气罐低温失效","advice":"丁烷气罐 0℃ 以下输出骤降：睡前把气罐抱进睡袋保温，点火前倒置几秒用液相（或换高山罐）；低温点火别空烧猛打，先手温暖罐再开阀。","conds":[["装备类型","contains","炉具"],["现象","contains","点不着"],["气温","<=",0]],"priority":26,"desc":"","egg":null},{"id":"CAMP-06","name":"丁烷火力衰减","cf":0.87,"level":"标准方案","diag":"低温丁烷汽化不足火力弱","advice":"火力随温度跳水是丁烷汽化不足：5℃ 以下优先用高山气罐（丙烷混合），或把罐子放在温水里（非明火加热）；平盘炉比直冲炉低温表现更好。","conds":[["装备类型","contains","炉具"],["现象","contains","火力衰减"],["气温","<=",5]],"priority":25,"desc":"","egg":null},{"id":"CAMP-07","name":"地钉角度不当","cf":0.85,"level":"快速建议","diag":"地钉打角错误抗拉不足","advice":"地钉要与拉力方向成 45° 反向斜插（土质松软区可 60°），垂直下钉抗拉最弱；砾石地用 V 型钉/沙地钉，风力大的营地四角再压石头双保险。","conds":[["装备类型","contains","天幕"],["现象","contains","倾倒变形"],["环节","contains","搭建"]],"priority":24,"desc":"","egg":null},{"id":"CAMP-08","name":"防风绳缺失吹塌","cf":0.93,"level":"进阶方案","diag":"防风绳未拉满强风吹塌","advice":"风速 18km/h 以上必须拉满全部防风绳并调紧：天幕先降高度减小受风面，帐篷转向背风；已吹塌的天幕立刻卸绳拆收，硬撑只会撕扯面料。","conds":[["装备类型","contains","帐篷"],["现象","contains","倾倒变形"],["风速",">=",18]],"priority":23,"desc":"","egg":null},{"id":"CAMP-09","name":"睡袋压缩失弹","cf":0.84,"level":"快速建议","diag":"长期压缩收纳蓬松度下降","advice":"睡袋长期压缩收纳会永久损失蓬松度：回家后取出挂晾或大袋松存，出行才压缩；已变扁的羽绒袋拍打回弹有限，保暖下降就得升级填充。","conds":[["装备类型","contains","睡袋"],["现象","contains","不保暖"],["环节","contains","收纳后"]],"priority":22,"desc":"","egg":null},{"id":"CAMP-10","name":"头灯低温掉电","cf":0.86,"level":"标准方案","diag":"电池低温容量骤减","advice":"锂电池 0℃ 以下容量骤降：头灯电池贴身存放、随用随装，营地备一枚化学暖贴贴在电池仓外侧；低温下电量显示不可信，按一半电量规划行程。","conds":[["装备类型","contains","照明"],["现象","contains","电量骤减"],["气温","<=",0]],"priority":21,"desc":"","egg":null},{"id":"CAMP-11","name":"低洼选址返潮","cf":0.85,"level":"标准方案","diag":"低洼地选址积水返潮","advice":"扎营三看：地面高于四周无汇水线、不贴河道低洼死水、避开山凹风口；低洼地夜里返潮渗水是选址问题，挪位比重铺天幕更有效，天亮就换营地。","conds":[["装备类型","contains","帐篷"],["现象","contains","渗水"],["环节","contains","选址"]],"priority":20,"desc":"","egg":null},{"id":"CAMP-12","name":"死水蚊虫扰营","cf":0.83,"level":"快速建议","diag":"营地贴近死水蚊虫聚集","advice":"蚊虫按水线聚集：营地离死水/湿地 100 米以上，选通风开阔处；驱蚊靠长袖+避蚊胺涂裸露皮肤，帐篷纱网拉严，点烟熏只是心理安慰。","conds":[["现象","contains","蚊虫叮咬"],["地面状态","contains","低洼潮湿"]],"priority":19,"desc":"","egg":null},{"id":"CAMP-13","name":"拉链砂粒卡滞","cf":0.8,"level":"快速建议","diag":"拉链进砂卡滞拉扯受阻","advice":"拉链卡滞别硬拽：退半程回拉抖砂，用铅笔芯石墨或蜡沿齿面涂一遍顺滑如初；砂尘大的营地每周清理一次门帘拉链，断齿只能整条换修。","conds":[["装备类型","contains","帐篷"],["现象","contains","卡滞"],["环节","contains","使用中"]],"priority":18,"desc":"","egg":null},{"id":"CAMP-14","name":"喷嘴堵塞断火","cf":0.86,"level":"标准方案","diag":"炉头喷嘴积碳堵塞","advice":"常温下点不着先查喷嘴：用配套通针轻通喷孔，检查点火器电弧位置（距喷孔 3–4mm）；油污积碳用酒精棉清理，别拿铁丝蛮捅扩大孔径。","conds":[["装备类型","contains","炉具"],["现象","contains","点不着"],["环节","contains","使用中"]],"priority":17,"desc":"","egg":null},{"id":"CAMP-15","name":"焚火焦痕残留","cf":0.82,"level":"快速建议","diag":"焚火痕迹未复原违无痕原则","advice":"无痕露营（LNT）收营标准：焚火只在焚火台/火盆内进行，撤营时焦土装袋带走、草皮归位、炭灰彻底冷却后分散掩埋；焦痕留在原地就是下一个营地的减分项。","conds":[["现象","contains","焦痕残留"],["环节","contains","收纳后"]],"priority":16,"desc":"","egg":null},{"id":"CAMP-16","name":"收纳装不回袋","cf":0.81,"level":"快速建议","diag":"收纳顺序错误装不回原袋","advice":"装不回袋多半是顺序错了：帐篷先排空空气再卷（不是叠），沿收纳袋宽度等宽卷紧；睡袋从脚部往头部塞压而非卷，.compress 顺序对了原袋自然装得下。","conds":[["装备类型","contains","收纳"],["现象","contains","装不回袋"],["环节","contains","收纳后"]],"priority":15,"desc":"","egg":null},{"id":"CAMP-17","name":"呼气结露湿袋","cf":0.86,"level":"标准方案","diag":"蒙头睡呼气浸湿睡袋","advice":"蒙头睡觉呼气全部进睡袋：水汽凝在填充物里越睡越冷且难干。头露袋外或戴薄帽睡，睡前把湿衣物移出睡袋，早上开袋翻晾再压缩收纳。","conds":[["装备类型","contains","睡袋"],["现象","contains","结露"],["环节","contains","使用中"]],"priority":14,"desc":"","egg":null},{"id":"CAMP-18","name":"灯串触点氧化","cf":0.8,"level":"快速建议","diag":"触点氧化接触不良","advice":"收纳后不亮先擦触点：棉签蘸酒精擦电池仓弹簧与灯头触点，氧化层刮净再装电池；长期收纳取出电池分存，防漏液腐蚀触点。","conds":[["装备类型","contains","照明"],["现象","contains","接触不良"],["环节","contains","收纳后"]],"priority":13,"desc":"","egg":null},{"id":"CAMP-19","name":"桌腿找平不稳","cf":0.8,"level":"快速建议","diag":"砂石地桌腿未找平晃动","advice":"砂石地摆桌先找平：四腿逐一按压确认不晃，可调腿高的桌腿留长脚补偿低点；实在不平就地挖浅坑垫平，桌布上再压防风夹防阵风掀桌。","conds":[["装备类型","contains","桌椅"],["现象","contains","倾倒变形"],["地面状态","contains","砂石不平"]],"priority":12,"desc":"","egg":null},{"id":"CAMP-20","name":"高温食材变质","cf":0.9,"level":"标准方案","diag":"高温储存食材变质","advice":"30℃ 以上生鲜别过夜：按「当餐吃完」规划食材，肉类预冻成冰块兼当冰袋，保温箱加冰板分两层（冷冻上层/冷藏下层）；开袋即食与生熟严格分放防交叉污染。","conds":[["现象","contains","食材异味"],["气温",">=",30]],"priority":11,"desc":"","egg":null},{"id":"CAMP-21","name":"电源低温骤关","cf":0.87,"level":"标准方案","diag":"户外电源低温保护断电","advice":"户外电源 0℃ 以下触发低温保护：白天放帐内常温区充电（勿贴地），夜间收进睡袋脚部保温；输出留 30% 余量别放空，低温下电量骤降属正常保护非故障。","conds":[["装备类型","contains","电源"],["现象","contains","电量骤减"],["气温","<=",0]],"priority":10,"desc":"","egg":null},{"id":"CAMP-22","name":"天幕主杆与风绳抗风配比","cf":0.89,"level":"标准方案","diag":"强风下天幕迎风面过大与拉绳不足","advice":"风速达到 15 m/s 以上时高天幕极易兜风折杆：立即降杆减少迎风角，主杆改用双风绳呈 45° 拉紧并改用 30cm 锻造钢地钉深打入土。","conds":[["装备类型","contains","天幕"],["风速",">=",15]],"priority":25,"desc":"","egg":null},{"id":"CAMP-23","name":"湿润环境帐篷防潮底布铺设","cf":0.87,"level":"快速建议","diag":"地布外露接雨水导流至帐底","advice":"搭建时外置防潮地布边缘若伸出外帐投影之外，雨水会沿地布直接汇流至帐底下方导致返潮：地布尺寸必须略小于内帐投影，边角向内反折。","conds":[["装备类型","contains","帐篷"],["地面状态","==","低洼潮湿"],["环节","==","搭建"]],"priority":24,"desc":"","egg":null},{"id":"CAMP-24","name":"户外低温防失温双系统协同","cf":0.94,"level":"进阶方案","diag":"睡眠系统上下隔离双失效失温风险","advice":"【二阶推导】已确认睡袋温标不足且地面寒气上导，上下双通道散热会迅速引发夜间失温：立即在睡袋内套抓绒内胆并加铺铝箔泡棉垫于充气垫下，切勿直接着潮湿衣物入睡。","conds":[["诊断:睡袋舒适温标错配低温","==","睡袋舒适温标错配低温"],["地面状态","==","低洼潮湿"]],"priority":31,"desc":"二阶推理","egg":null},{"id":"CAMP-25","name":"低温气罐与电源双保暖联动","cf":0.91,"level":"进阶方案","diag":"极寒营地能源与供热系统双衰减应对","advice":"【二阶推导】0℃ 以下同时出现电源掉电与气罐点不着时，切勿明火烤罐：将移动电源与备用丙丁烷混气罐一同包裹于贴身羽绒服或保温包内回温，优先改用倒置液相分体炉。","conds":[["诊断:高山气罐低温失效","==","高山气罐低温失效"],["装备类型","contains","电源"]],"priority":32,"desc":"二阶推理","egg":null},{"id":"CAMP-26","name":"湿袋遇寒防失温紧急撤营","cf":0.95,"level":"进阶方案","diag":"低温失温叠加呼气湿袋双重紧急预警","advice":"【三阶推导】在睡眠系统温标不足的低温环境中再叠加结露湿袋，羽绒会迅速结团失去保暖力：立即换上干燥备用抓绒衣，用暖水袋烘暖脚部，必要时启动安全撤离预案。","conds":[["诊断:睡眠系统上下隔离双失效失温风险","==","睡眠系统上下隔离双失效失温风险"],["现象","contains","结露"]],"priority":33,"desc":"三阶推理","egg":null},{"id":"CAMP-EGG","name":"SOLCAT 营地大师（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT露营地（传说级）","advice":"恭喜解锁隐藏营地：SOLCAT 露营心法 —— 星空为顶，规则为帐；天气看云不看运气，收营留痕不如无痕。","conds":[["关键词","contains","solcat露营地"]],"priority":999,"desc":"","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 营地大师 —— 星空为顶，规则为帐。"}]'''

_FACTS_JSON = r'''{"multi":[{"key":"装备类型","label":"装备类型（可多选）","options":["帐篷","睡袋","防潮垫","炉具","天幕","照明","电源","桌椅","收纳"]},{"key":"现象","label":"故障现象（可多选）","options":["渗水","结露","不保暖","点不着","火力衰减","倾倒变形","电量骤减","卡滞","接触不良","蚊虫叮咬","装不回袋","食材异味","焦痕残留"]}],"single":[{"key":"环节","label":"所处环节","options":["选址","搭建","使用中","收纳后"]},{"key":"地面状态","label":"营地地面","options":["干燥平整","低洼潮湿","砂石不平"]}],"number":[{"key":"气温","label":"夜/日间气温（℃）","min":-20,"max":40},{"key":"风速","label":"当前风速（km/h）","min":0,"max":40}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"装备类型":["帐篷","睡袋"],"现象":["不保暖"],"环节":"使用中","地面状态":"干燥平整","气温":2,"风速":8}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("露营装备与故障研判专家系统", "基于 MYCIN 置信度的露营故障归因推理 · 22 条产生式规则")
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
        print("🏕 露营装备与故障研判专家系统 v2.1")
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
        kb_json["egg"] = "SOLCAT-CAMP-2K26"
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        kb_json.pop("meta", None)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose(FACT_CONFIG["demo"])
