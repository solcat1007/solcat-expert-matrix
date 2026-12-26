# -*- coding: UTF-8 -*-
"""水族箱生态诊断专家系统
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

_RULES_JSON = r'''[{"id":"AQ-01","name":"新缸综合征","cf":0.94,"level":"进阶方案","diag":"新缸硝化系统未建立","advice":"新开缸硝化系统尚未建立，氨/亚硝酸盐极易超标导致鱼只暴毙：立即停食、加强曝气，每天换水 1/3 并添加硝化细菌，养水 2–4 周确认水质后再逐步进鱼。","conds":[["缸龄","==","1周内"],["现象","contains","死鱼"]],"priority":30,"desc":"","egg":null},{"id":"AQ-02","name":"白点病","cf":0.95,"level":"进阶方案","diag":"小瓜虫寄生（白点病）","advice":"体表白点是典型小瓜虫寄生：淡水缸缓升温至 28–30℃、下盐 0.3%–0.5%，配合加强过滤连续观察一周；海水缸以铜制剂规范处理，避免一次性大幅升温。","conds":[["现象","contains","体表白点"]],"priority":29,"desc":"","egg":null},{"id":"AQ-03","name":"烂鳍病","cf":0.92,"level":"标准方案","diag":"细菌性烂鳍","advice":"烂鳍多由水质恶化或外伤后细菌感染引起：先换水 1/3 改善水质并停食观察，破损严重时隔离药浴（黄粉类杀菌剂），同时排查混养打架与尖利造景。","conds":[["现象","contains","烂鳍烂尾"]],"priority":27,"desc":"","egg":null},{"id":"AQ-04","name":"氨中毒","cf":0.93,"level":"进阶方案","diag":"氨/亚硝酸盐超标","advice":"长期不换水叠加浮头是氨中毒典型组合：立即换水 1/2（困水同温）、停食 2–3 天，用测试剂确认氨/亚硝酸盐浓度，并检查喂食量与过滤是否失效。","conds":[["现象","contains","鱼浮头"],["换水频率","==","很少换水"]],"priority":28,"desc":"","egg":null},{"id":"AQ-05","name":"高温缺氧","cf":0.9,"level":"标准方案","diag":"高温缺氧浮头","advice":"水温 28℃ 以上溶氧显著下降，傍晚最易浮头：加大气泵或抬高出水口增氧，物理降温至 26℃ 左右，减少密度并避开正午高温时段喂食。","conds":[["现象","contains","鱼浮头"],["水温",">=",28]],"priority":26,"desc":"","egg":null},{"id":"AQ-06","name":"蹭缸寄生虫","cf":0.9,"level":"标准方案","diag":"体表寄生虫刺激","advice":"蹭缸多为指环虫/三代虫等体表寄生虫或水质刺激：先换水减压观察频率，若持续蹭缸可用甲苯咪唑类驱虫药按说明处理，药浴期间加强打氧。","conds":[["现象","contains","鱼蹭缸"]],"priority":25,"desc":"","egg":null},{"id":"AQ-07","name":"细菌性浑浊","cf":0.89,"level":"标准方案","diag":"开缸期细菌性浑浊","advice":"开缸一个月内的雾状浑浊多为硝化系统未成熟的爆发性细菌浑浊：减少光照、少量停食、加强过滤循环，切勿大量换水或清洗滤材，一般一周内自行澄清。","conds":[["现象","contains","水浑浊"],["缸龄","==","1个月内"]],"priority":24,"desc":"","egg":null},{"id":"AQ-08","name":"褐藻（硅藻）","cf":0.88,"level":"快速建议","diag":"硅藻褐膜","advice":"新缸褐色藻膜是常见硅藻：光照不足与硅酸盐偏高所致，手动擦除后引入黑壳虾/小精灵等工具生物，系统稳定后多自然消退，无需过度用药。","conds":[["现象","contains","藻类爆发"],["缸龄","==","1个月内"]],"priority":23,"desc":"","egg":null},{"id":"AQ-09","name":"绿藻爆发","cf":0.87,"level":"标准方案","diag":"草缸绿藻爆发","advice":"草缸绿藻爆发多因光照过长或 CO2/肥料失衡：光照压缩到每天 6–8 小时并定时，稳定 CO2 供给，每周换水 1/4，引入工具虾螺辅助控制。","conds":[["现象","contains","藻类爆发"],["缸类型","contains","草缸"]],"priority":22,"desc":"","egg":null},{"id":"AQ-10","name":"黑毛藻","cf":0.85,"level":"进阶方案","diag":"黑毛藻治理","advice":"长期少换水导致的富营养化是黑毛藻温床：手动清除配合戊二醛局部点射，控制喂食量，改善造景水流死角，断根要从「减少输入」开始。","conds":[["现象","contains","藻类爆发"],["换水频率","==","很少换水"]],"priority":21,"desc":"","egg":null},{"id":"AQ-11","name":"喂食过量","cf":0.86,"level":"快速建议","diag":"喂食过量坏水","advice":"规律换水仍反复浑浊，先查喂食：每天 1–2 次、以 3 分钟内吃完为度，残饵及时捞出，可每周停食一天让系统自我恢复。","conds":[["现象","contains","水浑浊"],["换水频率","==","每周"]],"priority":20,"desc":"","egg":null},{"id":"AQ-12","name":"密度过高","cf":0.89,"level":"标准方案","diag":"饲养密度过高","advice":"小型鱼参考「每升水 1 厘米鱼」的粗略上限：密度过高时过滤与溶氧都跟不上生物负载，表现为反复浮头与水质波动，减鱼或升级过滤是根本解。","conds":[["鱼数量",">=",15],["缸类型","contains","淡水缸"]],"priority":23,"desc":"","egg":null},{"id":"AQ-13","name":"低温应激","cf":0.88,"level":"标准方案","diag":"低温应激","advice":"水温 18℃ 以下热带鱼进入应激区：加热棒恒定 24–26℃，换水温差控制在 2℃ 以内，升温要缓慢（每小时不超过 1℃），骤温反而易诱发白点。","conds":[["水温","<=",18]],"priority":24,"desc":"","egg":null},{"id":"AQ-14","name":"换水震荡","cf":0.84,"level":"快速建议","diag":"换水方式不当","advice":"每天大量换水反而造成水质震荡与氯残留刺激：调整为每周换 1/4–1/3，困水/除氯处理，新水与缸水温一致，稳定压倒一切。","conds":[["换水频率","==","每天"],["现象","contains","鱼蹭缸"]],"priority":19,"desc":"","egg":null},{"id":"AQ-15","name":"草缸碳失衡","cf":0.87,"level":"进阶方案","diag":"草缸 CO2/光照失衡","advice":"水草黄化溶叶多与 CO2 不足或光照过强的失衡有关：CO2 以每秒 1–2 泡起步，光照与 CO2 同步定时，补充铁肥并修剪老叶，逐步逼近平衡。","conds":[["缸类型","contains","草缸"],["现象","contains","水草黄化"]],"priority":22,"desc":"","egg":null},{"id":"AQ-16","name":"金鱼缸维护","cf":0.86,"level":"标准方案","diag":"金鱼缸高负载养护","advice":"金鱼高耗氧、高排泄：大水体+强过滤是底线，每周换水 1/3，建议裸缸方便打理，水温控制在 28℃ 以下，喂食宁少勿多。","conds":[["对象","contains","金鱼"]],"priority":21,"desc":"","egg":null},{"id":"AQ-17","name":"虾缸水质","cf":0.85,"level":"进阶方案","diag":"观赏虾水质敏感","advice":"观赏虾对水质波动极其敏感：换水改为每次 1/10 的少量多次，困水除氯彻底，缸内禁用含铜药物与杀虫剂，参数稳定比「调优」更重要。","conds":[["对象","contains","观赏虾"],["换水频率","==","每周"]],"priority":20,"desc":"","egg":null},{"id":"AQ-18","name":"成熟期维护","cf":0.85,"level":"快速建议","diag":"稳定期例行维护","advice":"开缸三个月以上系统进入稳定期：每周换水 1/4、每月用缸内水轻洗滤棉（保菌）、定期擦缸与测水，维护节奏比药物更能保长久稳定。","conds":[["缸龄","==","3个月以上"]],"priority":18,"desc":"","egg":null},{"id":"AQ-19","name":"海水缸养护","cf":0.87,"level":"标准方案","diag":"海水缸核心参数","advice":"海水缸重点盯三件事：盐度（比重 1.020–1.025）、温度稳定与蛋分运行：每周换水 10% 补充微量元素，定期清洁蛋分与检查造流，避免温度剧烈波动。","conds":[["缸类型","contains","海水缸"]],"priority":23,"desc":"","egg":null},{"id":"AQ-20","name":"灯光管理","cf":0.85,"level":"快速建议","diag":"光照失控","advice":"淡水缸藻类爆发的第一嫌疑是光照失控：每天定时 6–8 小时、避免阳光直射、用定时器固化开关灯，光照稳定后藻类压力会明显下降。","conds":[["现象","contains","藻类爆发"],["缸类型","contains","淡水缸"]],"priority":19,"desc":"","egg":null},{"id":"AQ-21","name":"南美缸造景","cf":0.84,"level":"快速建议","diag":"南美缸水质管理","advice":"南美缸的琥珀色水体是沉木/榄仁叶释放腐殖酸的正常现象：黑水与落叶营造原生感并缓降 pH，注意保持过滤水流，pH 缓变比数值本身更重要。","conds":[["缸类型","contains","南美缸"]],"priority":17,"desc":"","egg":null},{"id":"AQ-22","name":"裸缸初期生物膜薄弱","cf":0.86,"level":"标准方案","diag":"裸缸初期微生物附着不足","advice":"裸缸缺少底砂供硝化细菌附着，开缸首月氨/亚硝酸盐极易波动：过滤槽内应足量配置高比表面积陶瓷环或细菌屋，减少一次进鱼量并密切测水。","conds":[["缸类型","contains","裸缸"],["缸龄","==","1个月内"]],"priority":22,"desc":"","egg":null},{"id":"AQ-23","name":"原生缸水流与溶氧需求","cf":0.85,"level":"标准方案","diag":"原生鱼应激与溶氧水流不足","advice":"溪流原生鱼对高溶氧和单向水流高度敏感：增加造浪泵形成缓流冲刷区，配合沉木石块隐蔽处，保持水温凉爽偏低（20–24℃）可显著减少蹭缸应激。","conds":[["缸类型","contains","原生缸"],["现象","contains","鱼蹭缸"]],"priority":21,"desc":"","egg":null},{"id":"AQ-24","name":"低温应激继发白点风险","cf":0.91,"level":"进阶方案","diag":"低温应激继发白点高风险预警","advice":"【二阶推导】热带鱼在低温应激下免疫力骤降，极易在 48 小时内暴发小瓜虫白点：在缓步升温至 26–28℃ 同时，提前检疫隔离新鱼并密切观察鱼鳍是否出现针尖白点。","conds":[["诊断:低温应激","==","低温应激"],["对象","contains","热带鱼"]],"priority":25,"desc":"二阶推理","egg":null},{"id":"AQ-25","name":"新缸高密度复合危机","cf":0.95,"level":"进阶方案","diag":"新缸高密度氨爆表复合危机","advice":"【二阶推导】新缸硝化系统未成熟叠加高密度放鱼，会导致氨与亚硝酸盐指数级飙升：立即分缸减密或紧急转移半数鱼只，每日换水 1/2 配合强曝气与硝化菌救急。","conds":[["诊断:新缸硝化系统未建立","==","新缸硝化系统未建立"],["鱼数量",">=",10]],"priority":31,"desc":"二阶推理","egg":null},{"id":"AQ-26","name":"冷应激伴坏水三联警报","cf":0.93,"level":"进阶方案","diag":"冷应激-白点-水质恶化三联风险","advice":"【三阶推导】低温应激叠加长期不换水将同时诱发白点与细菌感染：先以每小时不超过 1℃ 稳定升温，再分两次小量换水降氨，并备好隔离缸与增氧设备。","conds":[["诊断:低温应激继发白点高风险预警","==","低温应激继发白点高风险预警"],["换水频率","==","很少换水"]],"priority":32,"desc":"三阶推理","egg":null},{"id":"AQ-EGG","name":"SOLCAT 水族馆（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT水族馆（传说级）","advice":"恭喜解锁隐藏水族馆：SOLCAT 一缸 —— 水清鱼自现，心静生态安；养鱼先养水，养水先养心。","conds":[["关键词","contains","solcat水族馆"]],"priority":999,"desc":"","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 水族馆 —— 每一口鱼缸都是一座会呼吸的星球。"}]'''

_FACTS_JSON = r'''{"multi":[{"key":"缸类型","label":"缸体类型（可多选）","options":["淡水缸","海水缸","草缸","裸缸","南美缸","原生缸"]},{"key":"现象","label":"问题现象（可多选）","options":["鱼浮头","鱼蹭缸","体表白点","烂鳍烂尾","水浑浊","藻类爆发","水草黄化","死鱼"]},{"key":"对象","label":"饲养对象（可多选）","options":["热带鱼","金鱼","观赏虾","水草","海水鱼"]}],"single":[{"key":"缸龄","label":"开缸时长","options":["1周内","1个月内","1-3个月","3个月以上"]},{"key":"换水频率","label":"换水频率","options":["每天","每周","两周一次","很少换水"]}],"number":[{"key":"鱼数量","label":"鱼只数量（条）","min":1,"max":50},{"key":"水温","label":"当前水温（℃）","min":14,"max":34}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"缸类型":["淡水缸"],"现象":["鱼浮头","死鱼"],"对象":["热带鱼"],"缸龄":"1周内","换水频率":"很少换水","鱼数量":12,"水温":26}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("水族箱生态诊断专家系统", "基于 MYCIN 置信度的水族生态推理 · 22 条产生式规则")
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
        print("🐠 水族箱生态诊断专家系统 v2.1")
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
        kb_json["egg"] = "SOLCAT-AQUA-2K26"
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        kb_json.pop("meta", None)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose(FACT_CONFIG["demo"])
