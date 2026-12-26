# -*- coding: UTF-8 -*-
"""睡眠质量诊断专家系统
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

_RULES_JSON = r'''[{"id":"SL-01","name":"屏幕蓝光抑制褪黑素","cf":0.94,"level":"进阶方案","diag":"睡前刷屏致褪黑素分泌受抑","advice":"睡前刷手机/平板的短波蓝光会抑制松果体分泌褪黑素，推迟入睡时间：建议睡前 60–90 分钟停用电子屏，或开启夜间模式并降低亮度，改用纸质书、轻音乐等放松方式过渡。","conds":[["睡眠问题","contains","入睡困难"],["生活习惯","contains","睡前刷手机"]],"priority":30,"desc":"","egg":null},{"id":"SL-02","name":"咖啡因摄入过晚","cf":0.93,"level":"进阶方案","diag":"咖啡因半衰期致入睡延迟","advice":"咖啡因半衰期约 5–6 小时，下午或傍晚饮用会显著影响夜间入睡：把咖啡、浓茶、能量饮料控制在上午，敏感人群午后即停；同时留意巧克力、部分止痛药中的隐性咖啡因。","conds":[["睡眠问题","contains","入睡困难"],["生活习惯","contains","咖啡因"]],"priority":29,"desc":"","egg":null},{"id":"SL-03","name":"心理生理性失眠","cf":0.92,"level":"进阶方案","diag":"高压力相关入睡困难（心理生理性失眠）","advice":"高压力状态下交感神经持续兴奋，躺下后反复思虑形成‘越想睡越睡不着’的条件反射：可尝试认知行为疗法 CBT-I 的刺激控制（床只用于睡觉）、渐进式肌肉放松与呼吸训练，必要时求助专业心理/睡眠门诊。","conds":[["睡眠问题","contains","入睡困难"],["压力水平","==","高"]],"priority":28,"desc":"","egg":null},{"id":"SL-04","name":"酒精致睡眠片段化","cf":0.91,"level":"进阶方案","diag":"睡前饮酒致后半夜睡眠片段化","advice":"酒精虽能缩短入睡潜伏期，但会破坏后半夜深睡与快速眼动睡眠、增加夜醒和打鼾：建议睡前 3–4 小时避免饮酒，用温牛奶、草本茶替代；若夜醒频繁且伴晨起口干头昏，尤其要排查酒精因素。","conds":[["睡眠问题","contains","频繁夜醒"],["生活习惯","contains","睡前饮酒"]],"priority":27,"desc":"","egg":null},{"id":"SL-05","name":"睡眠呼吸暂停风险","cf":0.96,"level":"进阶方案","diag":"打鼾憋醒伴日间嗜睡（OSA 风险）","advice":"响亮打鼾、夜间憋醒合并白天嗜睡是阻塞性睡眠呼吸暂停（OSA）的典型警示信号，长期可升高血压与心血管风险：建议尽快到睡眠医学中心做多导睡眠监测（PSG），减重、侧卧、戒酒可作为辅助，切勿仅依赖市面上‘止鼾神器’自行处理。","conds":[["睡眠问题","contains","打鼾憋醒"],["日间状态","contains","日间嗜睡"]],"priority":26,"desc":"","egg":null},{"id":"SL-06","name":"抑郁相关早醒","cf":0.9,"level":"进阶方案","diag":"早醒伴情绪低落（需关注心理健康）","advice":"比平时提前 2 小时以上醒来且难以再入睡，若同时伴情绪低落、兴趣减退、乏力，是抑郁状态的常见早期信号：建议记录两周睡眠与情绪日记，尽快到心理科/精神科评估，早醒往往是情绪问题的重要线索而非单纯‘睡不好’。","conds":[["睡眠问题","contains","早醒"],["压力水平","==","高"]],"priority":25,"desc":"","egg":null},{"id":"SL-07","name":"昼夜节律失调","cf":0.89,"level":"标准方案","diag":"作息不规律致昼夜节律失调","advice":"作息忽早忽晚会让生物钟失去稳定锚点，表现为该睡时清醒、白天困倦：固定起床时间（含周末）比固定入睡时间更关键，晨起后立刻晒 15–30 分钟自然光、晚间调暗灯光，帮助重置节律。","conds":[["生活习惯","contains","作息不规律"],["日间状态","contains","日间嗜睡"]],"priority":24,"desc":"","egg":null},{"id":"SL-08","name":"轮班与时差性睡眠障碍","cf":0.88,"level":"标准方案","diag":"轮班/时差相关睡眠障碍","advice":"跨时区旅行或倒班使内在节律与外界时间错位：出行前数天逐步调整作息、飞行中按目的地时间安排进食与睡眠、抵达后白天光照促进相位转移；倒班族尽量保持班次稳定，下夜班回家途中佩戴墨镜避免日光‘重启’生物钟。","conds":[["生活习惯","contains","作息不规律"],["睡眠时长档","==","不足6h"]],"priority":23,"desc":"","egg":null},{"id":"SL-09","name":"午睡过久削弱睡眠驱动力","cf":0.87,"level":"标准方案","diag":"午睡过长致夜间入睡困难","advice":"白天补觉过久会‘预支’夜间睡眠驱动力：把午睡控制在 20–30 分钟的‘能量小睡’，且不晚于下午 3 点；若夜间失眠明显，先暂停午睡 1–2 周帮助重建夜间睡眠压力，再按需恢复短时午休。","conds":[["生活习惯","contains","午睡过长"],["睡眠问题","contains","入睡困难"]],"priority":22,"desc":"","egg":null},{"id":"SL-10","name":"环境光照过亮","cf":0.88,"level":"标准方案","diag":"卧室光照过强抑制入睡","advice":"卧室光线过亮会持续向大脑传递‘白天’信号：安装遮光窗帘、关闭待机指示灯，使用暖色低亮度夜灯；晨起则相反，尽快接触明亮自然光以强化昼夜对比，‘夜暗昼明’是睡眠卫生的核心。","conds":[["环境因素","contains","光线过亮"],["睡眠问题","contains","入睡困难"]],"priority":21,"desc":"","egg":null},{"id":"SL-11","name":"噪音干扰致睡眠中断","cf":0.88,"level":"标准方案","diag":"环境噪音致频繁夜醒","advice":"突发噪音（车流、邻居、鼾声）是常见夜醒诱因：可用白噪音机或耳塞稳定声环境、关闭临街窗，室内摆放吸音织物；若伴侣打鼾是主因，应共同排查其是否需做睡眠呼吸监测。","conds":[["环境因素","contains","噪音干扰"],["睡眠问题","contains","频繁夜醒"]],"priority":20,"desc":"","egg":null},{"id":"SL-12","name":"睡眠温度不当","cf":0.86,"level":"标准方案","diag":"环境温度不适影响深睡","advice":"核心体温下降是入睡的必要条件，卧室过热或过冷都会减少深睡：多数人适宜室温约 18–22℃、被褥透气，睡前热水澡（提前 1–1.5 小时）通过体表散热反而有助入睡；手脚冰凉者可穿宽松袜改善末梢循环。","conds":[["环境因素","contains","温度不适"],["睡眠问题","contains","频繁夜醒"]],"priority":19,"desc":"","egg":null},{"id":"SL-13","name":"寝具不适","cf":0.85,"level":"快速建议","diag":"床垫枕头不适致睡眠中断","advice":"床垫过软/过硬或枕头高度不合会让身体整夜微调试探、增加翻身与夜醒：床垫以躺下后脊柱保持自然曲线为宜，枕头高度约等于竖起的拳头；床垫使用 7–10 年出现明显塌陷时应考虑更换。","conds":[["环境因素","contains","床垫不适"],["睡眠问题","contains","频繁夜醒"]],"priority":18,"desc":"","egg":null},{"id":"SL-14","name":"睡前运动过度兴奋","cf":0.86,"level":"快速建议","diag":"睡前剧烈运动致兴奋难眠","advice":"睡前 1–2 小时剧烈运动会升高心率、体温与儿茶酚胺水平，使人难以平静入睡：把高强度训练安排在睡前 3 小时以上，临睡前改为拉伸、瑜伽或慢走等低强度放松活动。","conds":[["生活习惯","contains","睡前剧烈运动"],["睡眠问题","contains","入睡困难"]],"priority":17,"desc":"","egg":null},{"id":"SL-15","name":"应激性多梦","cf":0.87,"level":"标准方案","diag":"高压力相关多梦与浅睡","advice":"压力大时快速眼动睡眠比例与梦境生动度上升，常自觉‘整夜做梦、睡得不实’：睡前写‘待办清单’把思虑外置、做 5–10 分钟正念呼吸，降低睡前情绪唤醒度；醒后不必纠结梦境内容，重点看日间精力。","conds":[["睡眠问题","contains","多梦"],["压力水平","==","高"]],"priority":16,"desc":"","egg":null},{"id":"SL-16","name":"异态睡眠（梦游夜惊）","cf":0.9,"level":"进阶方案","diag":"梦游/夜惊等异态睡眠现象","advice":"梦游、夜惊多发生在深睡期，儿童较常见且多随年龄缓解：务必清除地面障碍、锁好门窗与危险物品以保护安全，避免随意唤醒；成人新发或频繁发作、伴白天嗜睡者建议就医排查药物、睡眠呼吸暂停等因素。","conds":[["睡眠问题","contains","梦游夜惊"]],"priority":15,"desc":"","egg":null},{"id":"SL-17","name":"睡眠时长不足","cf":0.91,"level":"标准方案","diag":"睡眠时长不足致日间嗜睡","advice":"成年人通常需 7–9 小时睡眠，长期少于 6 小时会累积‘睡眠债’、损害注意力与情绪：先固定起床时间并提前上床 15–30 分钟逐步补足，避免靠周末一次性补觉；若因加班被迫压缩，优先保证睡眠而非牺牲。","conds":[["睡眠时长档","==","不足6h"],["日间状态","contains","日间嗜睡"]],"priority":14,"desc":"","egg":null},{"id":"SL-18","name":"睡不醒与睡眠质量差","cf":0.85,"level":"快速建议","diag":"睡眠时长偏长但质量差（睡不醒）","advice":"睡够 8 小时仍觉疲惫，问题多在‘质量’而非‘时长’：打鼾憋醒、频繁夜醒、起床头昏都提示需要排查睡眠呼吸暂停或睡眠碎片化；记录一周睡眠日志、减少睡前酒精与镇静类药物，必要时做睡眠监测。","conds":[["睡眠时长档","==","超过8h"],["日间状态","contains","睡不醒"]],"priority":13,"desc":"","egg":null},{"id":"SL-19","name":"CBT-I 结构化改善","cf":0.88,"level":"标准方案","diag":"失眠认知行为疗法（CBT-I）适配","advice":"CBT-I 是慢性失眠的一线非药物方案：包含刺激控制（有困意才上床、床只用于睡眠）、睡眠限制（压缩卧床时间匹配真实睡眠时长）、认知重构与放松训练；坚持 4–8 周常有稳固疗效，优于长期依赖安眠药，建议在专业指导下进行。","conds":[["睡眠问题","contains","入睡困难"],["压力水平","==","中"]],"priority":12,"desc":"","egg":null},{"id":"SL-20","name":"褪黑素使用建议","cf":0.84,"level":"快速建议","diag":"褪黑素辅助调节节律的适用边界","advice":"褪黑素主要对昼夜节律紊乱（时差、晚睡型）有一定帮助，对普通慢性失眠效果有限：小剂量（0.5–3mg）、睡前 1–2 小时服用、短期使用为宜；它是保健品而非万能安眠药，长期依赖需谨慎，孕期、儿童及服药人群请先咨询医生。","conds":[["生活习惯","contains","作息不规律"],["环境因素","contains","光线过亮"]],"priority":11,"desc":"","egg":null},{"id":"SL-21","name":"综合睡眠卫生建议","cf":0.83,"level":"快速建议","diag":"原因不明夜醒的睡眠卫生综合建议","advice":"若夜醒原因不明显，先从睡眠卫生四要素入手：规律作息（固定起床时间）、优化环境（暗、静、凉）、睡前 1 小时‘缓冲区’（停屏、放松、避免酒精咖啡因）、晨间光照与适度运动；连续记录两周睡眠日记，若在改善后仍有影响，建议就医评估。","conds":[["睡眠问题","contains","频繁夜醒"],["压力水平","==","低"]],"priority":10,"desc":"","egg":null},{"id":"SL-22","name":"多梦伴随睡眠环境噪音干扰","cf":0.87,"level":"标准方案","diag":"环境噪音微觉醒致多梦浅睡","advice":"夜间持续间歇噪音不会每次让人完全醒来，但会不断打断深睡眠、使人停留在 REM 多梦期：尝试降噪耳塞或 40dB 稳定粉红噪音掩蔽突发性声响。","conds":[["睡眠问题","contains","多梦"],["环境因素","contains","噪音干扰"]],"priority":24,"desc":"","egg":null},{"id":"SL-23","name":"卧床过久低睡眠效率校正","cf":0.89,"level":"进阶方案","diag":"过度卧床稀释睡眠驱动力（CBT-I刺激控制）","advice":"卧床超过 9 小时但依然醒来疲惫或夜醒，反而破坏床与快速入睡的条件反射：采用认知行为疗法（CBT-I）固定起床时间，躺下超过 20 分钟睡不着即离床去微光区看书。","conds":[["卧床时长",">=",9],["睡眠问题","contains","频繁夜醒"]],"priority":26,"desc":"","egg":null},{"id":"SL-24","name":"高压早醒抑郁情绪筛查提醒","cf":0.91,"level":"进阶方案","diag":"持续压力伴凌晨早醒情绪状态评估","advice":"高压力下反复较平时提前 2 小时以上早醒且难再入睡，提示皮质醇节律前移或伴情绪耗竭：记录 2 周睡眠与情绪日记，若伴持续兴趣减退建议心理/睡眠门诊评估。","conds":[["睡眠问题","contains","早醒"],["压力水平","==","高"]],"priority":27,"desc":"","egg":null},{"id":"SL-25","name":"高剂量咖啡因叠加刷屏双重延迟","cf":0.94,"level":"进阶方案","diag":"蓝光抑褪黑素叠加高咖啡因双通道失眠","advice":"【二阶推导】睡前刷屏抑制褪黑素分泌同时又摄入多杯咖啡因拮抗腺苷睡意，两条独立睡眠开关同时被卡死：实行「14:00 后零咖啡因 + 22:30 手机放客厅充电」双戒断两周。","conds":[["诊断:睡前刷屏致褪黑素分泌受抑","==","睡前刷屏致褪黑素分泌受抑"],["咖啡杯数",">=",3]],"priority":31,"desc":"二阶推理","egg":null},{"id":"SL-26","name":"疑似OSA打鼾伴晨起头痛专病就诊","cf":0.95,"level":"进阶方案","diag":"阻塞性睡眠呼吸暂停(OSA)伴高碳酸血症预警","advice":"【三阶推导】在已高度疑似打鼾憋醒型睡眠呼吸暂停（OSA）基础上再出现晨起头痛，强烈提示夜间反复低通气导致二氧化碳潴留与缺氧：切勿仅靠安眠药或调整枕头拖延，尽快至医院睡眠医学中心行多导睡眠监测（PSG）。","conds":[["诊断:打鼾憋醒伴日间嗜睡（OSA 风险）","==","打鼾憋醒伴日间嗜睡（OSA 风险）"],["日间状态","contains","晨起头痛"]],"priority":35,"desc":"三阶推理","egg":null},{"id":"SL-EGG","name":"SOLCAT 梦境守夜人（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT好梦（传说级）","advice":"恭喜解锁隐藏梦境：SOLCAT 睡眠心法 —— 夜暗则褪黑素生，晨光则生物钟立；睡前放下屏幕，床头留一卷书，心静则梦甜。🌙 好梦，愿你醒来神清气爽。","conds":[["关键词","contains","solcat好梦"]],"priority":999,"desc":"","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 梦境守夜人 —— 每一夜安眠，都是身体与生物钟的一次温柔和解。"}]'''

_FACTS_JSON = r'''{"multi":[{"key":"睡眠问题","label":"睡眠困扰（可多选）","options":["入睡困难","频繁夜醒","早醒","多梦","打鼾憋醒","梦游夜惊"]},{"key":"日间状态","label":"日间状态（可多选）","options":["日间嗜睡","睡不醒","晨起头痛","精力正常"]},{"key":"生活习惯","label":"生活习惯（可多选）","options":["睡前刷手机","咖啡因","睡前饮酒","睡前剧烈运动","午睡过长","作息不规律"]},{"key":"环境因素","label":"睡眠环境（可多选）","options":["光线过亮","噪音干扰","温度不适","床垫不适"]}],"single":[{"key":"压力水平","label":"近期压力水平","options":["低","中","高"]},{"key":"睡眠时长档","label":"平均睡眠时长","options":["不足6h","6-8h","超过8h"]}],"number":[{"key":"卧床时长","label":"每晚卧床时长（小时）","min":3,"max":14},{"key":"咖啡杯数","label":"每日咖啡/浓茶杯数","min":0,"max":10}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"睡眠问题":["入睡困难"],"日间状态":["日间嗜睡"],"生活习惯":["睡前刷手机"],"环境因素":[],"压力水平":"中","睡眠时长档":"不足6h","卧床时长":7,"咖啡杯数":1}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("睡眠质量诊断专家系统", "基于 MYCIN 置信度的睡眠问题研判 · 22 条产生式规则")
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
        print("🌙 睡眠质量诊断专家系统 v2.1")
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
        print("\n【改善建议】")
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
        kb_json["egg"] = "SOLCAT-SLEEP-2K26"
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        kb_json.pop("meta", None)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose(FACT_CONFIG["demo"])
