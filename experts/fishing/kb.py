# -*- coding: UTF-8 -*-
"""钓鱼鱼情研判专家系统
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

_RULES_JSON = r'''[{"id":"FIS-01","name":"低压闷氧","cf":0.93,"level":"进阶方案","diag":"低气压鱼缺氧上浮不咬钩","advice":"气压 995hPa 以下鱼摄食欲望极低：首选活水入水口、下风口等富氧区，改钓半水或赶早晚出行，正午死守底窝多半空军。","conds":[["气压","<=",995],["天气","contains","晴天闷热"]],"priority":30,"desc":"","egg":null},{"id":"FIS-02","name":"雨后爆护窗口","cf":0.92,"level":"进阶方案","diag":"涨水浑水觅食窗口","advice":"雨后涨水带入食物且能见度低，鱼大胆靠边：短竿钓近钓浅，用浓腥浓香抢窗口期，浑水退清前都是好时机。","conds":[["天气","contains","雨后"],["水情","contains","涨水"]],"priority":29,"desc":"","egg":null},{"id":"FIS-03","name":"降温前狂口","cf":0.88,"level":"标准方案","diag":"降温前进食窗口","advice":"冷空气抵达前鱼感知降温疯狂备食：抓住傍晚窗口加重窝料快抽，降温当天鱼口会骤停，别恋战。","conds":[["天气","contains","大风降温"],["时段","contains","傍晚"]],"priority":28,"desc":"","egg":null},{"id":"FIS-04","name":"退水鱼后撤","cf":0.9,"level":"标准方案","diag":"退水鱼退守深水","advice":"退水时鱼随水位后撤且警惕性高：改钓深钓远，主攻老河道、深坑、坝下等结构区，退水末期往往比涨水更聚鱼。","conds":[["水情","contains","退水"]],"priority":27,"desc":"","egg":null},{"id":"FIS-05","name":"正午深水荫","cf":0.89,"level":"标准方案","diag":"高温时段鱼回深水遮光区","advice":"水温 26℃ 以上正午鱼离开浅滩：钓深、钓桥荫树荫，或干脆改钓浮打界面，夜钓才是高温季的主力窗口。","conds":[["时段","contains","白天正午"],["水温",">=",26]],"priority":26,"desc":"","egg":null},{"id":"FIS-06","name":"清晨黄金档","cf":0.85,"level":"快速建议","diag":"清晨浅滩觅食高峰","advice":"亮天前后溶氧回升鱼靠边觅食：抢在日出前后一小时下竿，钓近钓浅用清淡本味饵，早口往往又快又稳。","conds":[["时段","contains","清晨"]],"priority":25,"desc":"","egg":null},{"id":"FIS-07","name":"夜钓守大物","cf":0.89,"level":"进阶方案","diag":"夜间大鱼靠边觅食","advice":"大鱼昼伏夜出天黑后靠边：钓近钓浅、压低灯噪，用发酵玉米或大颗粒硬窝守钓，凌晨前后常有大顿口。","conds":[["时段","contains","夜钓"]],"priority":24,"desc":"","egg":null},{"id":"FIS-08","name":"低温守深逗钓","cf":0.92,"level":"进阶方案","diag":"低水温鱼聚深水活性低","advice":"水温 10℃ 以下鱼扎堆深水：浓腥饵、小钩细线、轻打窝，主攻深坎背风处，靠小幅逗钓激发开口，口轻要盯紧漂尾。","conds":[["水温","<=",10]],"priority":23,"desc":"","egg":null},{"id":"FIS-09","name":"小鱼闹窝","cf":0.91,"level":"标准方案","diag":"小杂鱼抢食闹窝","advice":"小鱼疯狂闹窝：换大颗粒硬饵（玉米/颗粒/皮筋颗粒），跑铅或加大铅坠快速沉底过滤杂口，窝料减腥降雾化，闹得凶就钓离底。","conds":[["窝口现象","contains","小鱼闹窝"]],"priority":22,"desc":"","egg":null},{"id":"FIS-10","name":"黑漂空竿","cf":0.87,"level":"快速建议","diag":"黑漂提竿无鱼","advice":"频繁黑漂却空竿：多为小杂鱼撞线或鱼蹭线，上推浮漂改钓钝、放口抓实口，饵料挂硬挂小，别见黑漂就发力。","conds":[["窝口现象","contains","浮漂黑漂"]],"priority":21,"desc":"","egg":null},{"id":"FIS-11","name":"顶漂鲫鱼口","cf":0.93,"level":"标准方案","diag":"经典鲫鱼顶漂吃口","advice":"缓慢顶漂后停住是鲫鱼正口：顶漂到位停顿瞬间提竿中鱼率最高，配合小幅逗钓更佳，子线放细到 0.4–0.8 号更隐蔽。","conds":[["窝口现象","contains","顶漂送漂"]],"priority":20,"desc":"","egg":null},{"id":"FIS-12","name":"调漂过灵修正","cf":0.86,"level":"进阶方案","diag":"调漂过灵信号失真","advice":"有口不中且漂相杂乱多为调得过灵：上推浮漂钓钝一两目重新找口，或修剪铅皮精确找底，让信号变成「稳顿口」再抓。","conds":[["窝口现象","contains","有口不中"],["窝口现象","contains","漂相杂乱"]],"priority":19,"desc":"","egg":null},{"id":"FIS-13","name":"切线升级线组","cf":0.88,"level":"标准方案","diag":"线组与目标鱼不匹配","advice":"连续切线说明线组偏细或子线过硬：子线加一号、钩号加大，检查钩门是否被拉开，博大物宁粗勿细，切线多是咬钩瞬间发力所致。","conds":[["窝口现象","contains","切线跑鱼"]],"priority":18,"desc":"","egg":null},{"id":"FIS-14","name":"走水跑铅","cf":0.9,"level":"进阶方案","diag":"走水流水的稳钓方案","advice":"轻微走水上推浮漂钓行程，走水急改跑铅/大跑铅让铅坠躺底，或绷尖钓看竿尖信号，窝料加黏防冲散，钓点选水流下游侧。","conds":[["水情","contains","走水"]],"priority":17,"desc":"","egg":null},{"id":"FIS-15","name":"浑水钓近","cf":0.89,"level":"快速建议","diag":"浑水鱼靠边短竿近战","advice":"浑水能见度低鱼警惕下降：3.6–4.5 米短竿钓近钓浅，饵料浓腥浓香加强穿透，水流下方与湾口是首选钓点。","conds":[["水情","contains","浑水"]],"priority":16,"desc":"","egg":null},{"id":"FIS-16","name":"清水钓远","cf":0.87,"level":"标准方案","diag":"清水鱼警惕长竿远攻","advice":"清水能见度高鱼不敢靠边：5.4 米以上长竿钓远钓深，线组放细、动作放轻、减少抬竿频率，阴天或浑水时段更易开口。","conds":[["水情","contains","清水"]],"priority":15,"desc":"","egg":null},{"id":"FIS-17","name":"鲢鳙浮钓","cf":0.88,"level":"标准方案","diag":"高温鲢鳙浮钓窗口","advice":"水温 25℃ 以上鲢鳙活跃：钓浮 1–1.5 米，酸香雾化饵匀速抽频率形成立体窝，抓有力下顿的碎口，避开小杂鱼抢食层。","conds":[["目标鱼种","contains","鲢鳙"],["水温",">=",25]],"priority":14,"desc":"","egg":null},{"id":"FIS-18","name":"草鱼半水发酵","cf":0.86,"level":"快速建议","diag":"草鱼半水发酵饵钓法","advice":"草鱼喜高温半水活动：用发酵玉米或芦苇嫩尖挂半水，重窝守钓，下风口草边与桦尖是好位，中鱼后先稳住再缓慢溜翻。","conds":[["目标鱼种","contains","草鱼"]],"priority":13,"desc":"","egg":null},{"id":"FIS-19","name":"罗非疯抢口","cf":0.84,"level":"快速建议","diag":"罗非凶猛抢食钓法","advice":"罗非抢食凶猛：冰鲜/肝味浓腥饵拉饵快抽，子线 0.6 号以上防咬断，口乱就抓第一口顿口，正午前后最狂口。","conds":[["目标鱼种","contains","罗非"]],"priority":12,"desc":"","egg":null},{"id":"FIS-20","name":"鲤鱼守钝","cf":0.89,"level":"标准方案","diag":"鲤鱼谨慎拱食守钝","advice":"鲤鱼拱底觅食警惕高：调钝守死口，谷麦/薯味饵重窝慢养窝，缓慢黑漂后顶起多是大鲤正口，中鱼后八字溜鱼防切线。","conds":[["目标鱼种","contains","鲤鱼"]],"priority":11,"desc":"","egg":null},{"id":"FIS-21","name":"野河选位","cf":0.85,"level":"进阶方案","diag":"野河结构选位七分靠位","advice":"野河钓位占七分：优先桦尖、洄水湾、水草区、深浅交界与入水口，活水口溶氧高聚鱼，同一窝子连打三天比到处换位更有效。","conds":[["钓场类型","contains","野河"]],"priority":10,"desc":"","egg":null},{"id":"FIS-22","name":"黑坑抢鱼微调与散炮诱鱼","cf":0.87,"level":"标准方案","diag":"黑坑高密度回锅鱼轻口滑口应对","advice":"黑坑放鱼中后期滑口鱼警惕性极高：缩短子线至 12–15cm、降细线号（0.8+0.4），用散炮干散雾化诱鱼而不喂死窝，抓微弱顿口果断刺鱼。","conds":[["钓场类型","==","黑坑"],["窝口现象","contains","有口不中"]],"priority":24,"desc":"","egg":null},{"id":"FIS-23","name":"溪流早晚急流石缝搜鱼","cf":0.86,"level":"快速建议","diag":"溪流冷水溶氧区障碍边缘作钓法","advice":"溪流鱼群喜顶流栖息在乱石回水湾与深潭交界：选用轻克重微物亮片或七星漂朝上流抛投顺流而下，避免在水面长时间反光惊鱼。","conds":[["钓场类型","==","溪流"],["水情","contains","清水"]],"priority":23,"desc":"","egg":null},{"id":"FIS-24","name":"水库翘嘴早晚水面窗口","cf":0.89,"level":"标准方案","diag":"水库翘嘴晨昏抢食水面窗口","advice":"清晨与傍晚翘嘴群常成群追击水面小鱼：切换米诺或铅笔拟饵匀收配合轻抽停顿，搜索离岸 20–40 米铧尖亮水区，中鱼后保持风线紧绷防洗鳃脱钩。","conds":[["钓场类型","==","水库"],["目标鱼种","contains","翘嘴"]],"priority":25,"desc":"","egg":null},{"id":"FIS-25","name":"雨后涨水浑水近岸双联动","cf":0.93,"level":"进阶方案","diag":"涨水浑水近岸桦尖双策略爆护方案","advice":"【二阶推导】雨后涨水且水色变浑，陆生昆虫与草籽被冲入岸边浅滩，大鱼集体靠边觅食：果断换 3.6–4.5 米短竿贴近水草淹没区作钓，改用红虫/蚯蚓或浓郁腥香搓饵。","conds":[["诊断:涨水浑水觅食窗口","==","涨水浑水觅食窗口"],["水情","contains","浑水"]],"priority":31,"desc":"二阶推理","egg":null},{"id":"FIS-26","name":"低气压闷热深水荫区保命策略","cf":0.91,"level":"进阶方案","diag":"低压闷热兼正午高温避暑钓离底方案","advice":"【三阶推导】低气压闷氧叠加正午水温偏高，底层鱼完全停口并向有风进水口或深水阴影层上浮：停止打重窝，改钓进水口下风位或打行程钓离底 30–50cm。","conds":[["诊断:低气压鱼缺氧上浮不咬钩","==","低气压鱼缺氧上浮不咬钩"],["时段","==","白天正午"]],"priority":32,"desc":"三阶推理","egg":null},{"id":"FIS-EGG","name":"SOLCAT 钓神（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT钓神（传说级）","advice":"恭喜解锁隐藏钓位：SOLCAT 一竿 —— 姜太公之意不在鱼，风里浪里皆修行；空军亦是钓，心平水自阔。","conds":[["关键词","contains","solcat钓神"]],"priority":999,"desc":"","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 钓神 —— 空军不空，钓的是心境。"}]'''

_FACTS_JSON = r'''{"multi":[{"key":"目标鱼种","label":"目标鱼种（可多选）","options":["鲫鱼","鲤鱼","草鱼","鲢鳙","翘嘴","罗非"]},{"key":"窝口现象","label":"窝口/漂相现象（可多选）","options":["有口不中","浮漂黑漂","顶漂送漂","漂相杂乱","小鱼闹窝","切线跑鱼"]},{"key":"水情","label":"水情（可多选）","options":["涨水","退水","浑水","清水","走水"]}],"single":[{"key":"钓场类型","label":"钓场类型","options":["野河","水库","黑坑","溪流"]},{"key":"时段","label":"出钓时段","options":["清晨","白天正午","傍晚","夜钓"]},{"key":"天气","label":"天气状况","options":["晴天闷热","阴天","雨后","大风降温"]}],"number":[{"key":"水温","label":"水温（℃）","min":4,"max":35},{"key":"气压","label":"气压（hPa）","min":950,"max":1050}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"目标鱼种":["鲫鱼"],"窝口现象":["顶漂送漂"],"水情":["涨水"],"钓场类型":"野河","时段":"清晨","天气":"雨后","水温":18,"气压":1008}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("钓鱼鱼情研判专家系统", "基于 MYCIN 置信度的鱼情研判推理 · 22 条产生式规则")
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
        print("🐠 钓鱼鱼情研判专家系统 v2.1")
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
        print("\n【养护建议】")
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
        kb_json["egg"] = "SOLCAT-FISHING-2K26"
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        kb_json.pop("meta", None)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose(FACT_CONFIG["demo"])
