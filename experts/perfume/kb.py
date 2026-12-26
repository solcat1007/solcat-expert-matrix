# -*- coding: UTF-8 -*-
"""香水选香与香调诊断专家系统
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

_RULES_JSON = r'''[{"id":"PF-01","name":"柑橘清新夏日","cf":0.9,"level":"快速建议","diag":"柑橘清新调","advice":"柑橘调（柠檬/佛手柑/橙）前调明快、挥发快，适合夏季与通勤：喷于手腕、耳后等脉搏点，2–3 小时补喷一次即可；别指望它留香一整天。","conds":[["香气感受","contains","清新"],["季节","==","夏"]],"priority":30,"desc":"","egg":null},{"id":"PF-02","name":"木质沉稳秋冬","cf":0.93,"level":"进阶方案","diag":"木质沉稳调","advice":"木质调（雪松/檀香/广藿香）沉稳贴肤、留香持久，秋冬与正式场合更相宜：低温扩散收敛，建议少量点涂 pulse 点，让香气随体温缓缓释放。","conds":[["香气感受","contains","木质感"],["季节","==","冬"]],"priority":29,"desc":"","egg":null},{"id":"PF-03","name":"东方浓香正式","cf":0.94,"level":"进阶方案","diag":"东方琥珀浓香","advice":"东方/琥珀调（香草/树脂/安息香）浓郁甜暖、气场强，适合晚宴与正式场合：扩散范围大，控制在 1–2 喷，会议室、电梯等密闭空间慎用以免扰人。","conds":[["香气感受","contains","浓郁"],["使用场合","contains","正式场合"]],"priority":28,"desc":"","egg":null},{"id":"PF-04","name":"美食甜腻调","cf":0.88,"level":"标准方案","diag":"美食甜香调","advice":"美食调（焦糖/香草/巧克力/杏仁）甜美治愈但辨识度高，秋冬与休闲场合更讨喜：怕腻可选甜度收敛、带木质基底的版本，夏季高温下甜香易发闷。","conds":[["香气感受","contains","甜腻"],["香调族","==","美食"]],"priority":27,"desc":"","egg":null},{"id":"PF-05","name":"水生清爽运动","cf":0.89,"level":"标准方案","diag":"水生清爽调","advice":"水生/海洋调清冽干净，适合运动后与夏季日常：这类香往往留香偏短，可随身补喷；运动前大量喷洒与汗味混合反而易产生怪味，建议运动后清洁再补香。","conds":[["香气感受","contains","水生感"],["使用场合","contains","运动"]],"priority":26,"desc":"","egg":null},{"id":"PF-06","name":"花香约会","cf":0.91,"level":"进阶方案","diag":"花香浪漫调","advice":"花香调（玫瑰/茉莉/橙花）柔和浪漫，是约会与聚会的稳妥选择：白花浓郁宜少量，小花清掩可 layered 叠喷；先上皮试香，避免与对方香水在近距离打架。","conds":[["香调族","==","花香"],["使用场合","contains","约会"]],"priority":25,"desc":"","egg":null},{"id":"PF-07","name":"馥奇经典通勤","cf":0.87,"level":"标准方案","diag":"馥奇经典调","advice":"馥奇调（薰衣草+橡木苔+香豆素）是经典男香骨架，干净稳重、接受度高，适合日常通勤与初次见面：不挑季节，2 喷于胸口与颈侧即可。","conds":[["香调族","==","馥奇"],["使用场合","contains","日常通勤"]],"priority":24,"desc":"","egg":null},{"id":"PF-08","name":"皮革成熟正式","cf":0.9,"level":"进阶方案","diag":"皮革成熟调","advice":"皮革调（皮革/烟草/威士忌气息）成熟有质感、辨识度强，适合正式场合与秋冬夜间：气场偏 heavy，建议 1 喷点到为止，年轻或休闲场景可先试小样。","conds":[["香气感受","contains","皮革感"],["使用场合","contains","正式场合"]],"priority":23,"desc":"","egg":null},{"id":"PF-09","name":"绿叶春日","cf":0.85,"level":"快速建议","diag":"绿叶清新调","advice":"绿叶调（无花果叶/紫罗兰叶/割草感）自带春日自然气息，清爽不甜腻，适合白天与户外：留香一般较短，属'愉快但短暂'的类型，可随时补喷。","conds":[["香调族","==","绿叶"],["季节","==","春"]],"priority":22,"desc":"","egg":null},{"id":"PF-10","name":"干皮留香短","cf":0.92,"level":"进阶方案","diag":"干皮致留香偏短","advice":"干性皮肤油脂少，香分子附着差、留香明显变短：喷香前先涂无香身体乳打底，或把香喷在衣物/围巾上；优先选 EDP/香精等高浓度版本改善持久度。","conds":[["肤质","==","干皮"],["留香时长","<=",3]],"priority":21,"desc":"","egg":null},{"id":"PF-11","name":"油皮放大甜腻","cf":0.89,"level":"标准方案","diag":"油皮放大甜腻感","advice":"油性皮肤分泌旺盛会放大香水的甜腻与扩散，美食/东方调在油皮上易过甜发闷：可改用清新柑橘、绿叶或水生调，并减少喷量、避免胸口大面积喷洒。","conds":[["肤质","==","油皮"],["香气感受","contains","甜腻"]],"priority":20,"desc":"","egg":null},{"id":"PF-12","name":"喷洒过量晕香","cf":0.93,"level":"进阶方案","diag":"喷洒过量致晕香","advice":"一次喷 8 下以上属于明显过量，浓香在密闭空间会刺鼻、自己也易'闻麻'产生嗅觉疲劳：常规 2–4 喷足够，遵循'少量多次、脉搏点为主'原则。","conds":[["喷洒次数",">=",8]],"priority":19,"desc":"","egg":null},{"id":"PF-13","name":"睡前浓香扰眠","cf":0.9,"level":"进阶方案","diag":"睡前浓香扰眠","advice":"睡前使用浓郁香水可能刺激嗅觉、影响入睡，也易弄脏枕巾：睡前宜选极淡的薰衣草/木质柔香或干脆不喷；助眠靠香薰灯的低浓度扩香更合适。","conds":[["使用场合","contains","睡前"],["香气感受","contains","浓郁"]],"priority":18,"desc":"","egg":null},{"id":"PF-14","name":"高温浓香闷热","cf":0.86,"level":"标准方案","diag":"高温浓香闷热","advice":"气温 30℃ 以上时浓香随汗液挥发、甜腻感被放大，容易闷热刺鼻：高温天改用清淡柑橘/水生调，减少喷量并喷在衣物而非皮肤，避免正午前后使用。","conds":[["气温",">=",30],["香气感受","contains","浓郁"]],"priority":17,"desc":"","egg":null},{"id":"PF-15","name":"前调误判","cf":0.87,"level":"标准方案","diag":"仅凭前调误判","advice":"前调只维持 5–15 分钟，仅凭刚喷的清新感判断整支香极易误判：应等待中调（30 分钟）与后调（2 小时以上）再决策，试香纸闻完还可上手腕验证。","conds":[["香气感受","contains","清新"],["留香时长","<=",2]],"priority":16,"desc":"","egg":null},{"id":"PF-16","name":"EDT正式偏淡","cf":0.84,"level":"快速建议","diag":"浓度偏淡不耐久","advice":"EDT 淡香水香精浓度约 5%–15%，在正式长场合（晚宴/会议）留香与气场都偏弱：可提前补喷或选 EDP/香精版本；不必靠狂喷弥补，选对浓度更体面。","conds":[["浓度等级","==","EDT淡香水"],["使用场合","contains","正式场合"]],"priority":15,"desc":"","egg":null},{"id":"PF-17","name":"粉感上皮试香","cf":0.85,"level":"标准方案","diag":"粉感需上皮试香","advice":"粉感（鸢尾/紫罗兰/爽身粉感）在试香纸与皮肤上表现差异大，干皮上的天使粉可能显干显闷：务必上手腕试香并等中后调，确认与体温、肤质是否合拍再入手。","conds":[["香气感受","contains","粉感"],["肤质","==","干皮"]],"priority":14,"desc":"","egg":null},{"id":"PF-18","name":"辛辣东方秋冬","cf":0.88,"level":"标准方案","diag":"辛香东方调","advice":"辛香调（肉桂/豆蔻/胡椒/丁香）温暖有层次，秋季与节庆氛围尤其契合：这类香有'节日感'，喷量宜克制，办公室等中性场合可用更低浓度版本。","conds":[["香气感受","contains","辛辣"],["季节","==","秋"]],"priority":13,"desc":"","egg":null},{"id":"PF-19","name":"果香聚会","cf":0.83,"level":"快速建议","diag":"果香愉悦调","advice":"果香调（桃/梨/莓果/苹果）甜润讨喜、亲和力强，适合聚会与休闲：留香通常不长，可开心补喷；想显成熟可在果香后叠加一点木质基底中和甜度。","conds":[["香调族","==","果香"],["使用场合","contains","聚会"]],"priority":12,"desc":"","egg":null},{"id":"PF-20","name":"古龙水需补喷","cf":0.86,"level":"标准方案","diag":"古龙水留香短需补喷","advice":"EDC 古龙水香精浓度仅 2%–5%，清爽但留香常常不足 2 小时，通勤途中就没味了：随身带小样补喷，或把它当作'清新仪式'而非主力香。","conds":[["浓度等级","==","EDC古龙水"],["使用场合","contains","日常通勤"]],"priority":11,"desc":"","egg":null},{"id":"PF-21","name":"皮革夏日偏闷","cf":0.84,"level":"快速建议","diag":"皮革调夏日偏闷","advice":"皮革/烟草等厚重香调在高温下扩散过猛、易显闷热油腻：夏天更适合把它收进衣柜，改用柑橘、绿叶、水生等清爽调；若偏爱皮革感可选轻版皮革+柑橘的夏日款。","conds":[["香调族","==","皮革"],["季节","==","夏"]],"priority":10,"desc":"","egg":null},{"id":"PF-22","name":"四季通用中性皮微喷","cf":0.85,"level":"快速建议","diag":"中性皮标准脉冲点穿香方案","advice":"中性皮肤持香适中，日常通勤 2–3 喷于耳后与手腕内侧即可（勿揉搓手腕以免破坏前调挥发分子结构）。","conds":[["肤质","==","中性皮"],["喷洒次数","<=",4]],"priority":22,"desc":"","egg":null},{"id":"PF-23","name":"香精Parfum高浓度减喷","cf":0.89,"level":"标准方案","diag":"Parfum高浓度点涂控制扩散半径","advice":"香精（Parfum）香精浓度达 20–30%，留香极长且前中调浓厚：单次仅需 1–2 喷于锁骨或衣领内侧，密闭办公环境严防扩散过度。","conds":[["浓度等级","==","Parfum香精"],["使用场合","contains","日常通勤"]],"priority":25,"desc":"","egg":null},{"id":"PF-24","name":"花香调春风轻盈穿香","cf":0.87,"level":"快速建议","diag":"春日白花/玫瑰水雾感穿香法","advice":"春季微风中花香分子扩散自然：可采用「香雾雨」法向空中喷 2 下走入，让花香均匀附着发梢与外衣形成温柔伪体香。","conds":[["香调族","==","花香"],["季节","==","春"]],"priority":23,"desc":"","egg":null},{"id":"PF-25","name":"干皮配古龙水双重留香短板","cf":0.91,"level":"进阶方案","diag":"干皮穿EDC留香不足护体叠香方案","advice":"【二阶推导】干皮油脂膜薄叠加 EDC 古龙水低浓度，香气往往 1 小时内散尽：先在手腕与颈侧涂抹无香保湿乳霜锁香，再配合同香调体乳或分装瓶补喷。","conds":[["诊断:古龙水留香短需补喷","==","古龙水留香短需补喷"],["肤质","==","干皮"]],"priority":31,"desc":"二阶推理","egg":null},{"id":"PF-26","name":"高温油皮叠喷致晕香预警","cf":0.94,"level":"进阶方案","diag":"高温甜腻浓香叠加过量喷洒强晕香警报","advice":"【三阶推导】高温环境下浓香扩散速度倍增且油皮会显著放大甜脂感，若此时再高频喷洒极易引发周围人晕香不适：立即用湿纸巾轻拭多余香水，夏季请换柑橘或水生淡香。","conds":[["诊断:高温浓香闷热","==","高温浓香闷热"],["喷洒次数",">=",8]],"priority":32,"desc":"三阶推理","egg":null},{"id":"PF-EGG","name":"SOLCAT 调香师（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT调香师（传说级）","advice":"恭喜解锁隐藏工坊：SOLCAT 调香心法 —— 前调抓人，中调定魂，后调留痕；试香不急，上皮为凭，少量为美。","conds":[["关键词","contains","solcat调香师"]],"priority":999,"desc":"","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 调香师 —— 每一瓶香，都是写在皮肤上的情绪日记。"}]'''

_FACTS_JSON = r'''{"multi":[{"key":"香气感受","label":"香气感受（可多选）","options":["清新","甜腻","浓郁","辛辣","木质感","粉感","水生感","皮革感"]},{"key":"使用场合","label":"使用场合（可多选）","options":["日常通勤","约会","正式场合","运动","睡前","聚会"]}],"single":[{"key":"季节","label":"当前季节","options":["春","夏","秋","冬"]},{"key":"肤质","label":"皮肤类型","options":["干皮","油皮","中性皮"]},{"key":"香调族","label":"偏好香调族","options":["花香","果香","木质","东方琥珀","柑橘","馥奇","绿叶","美食","水生","皮革"]},{"key":"浓度等级","label":"香水浓度","options":["EDC古龙水","EDT淡香水","EDP浓香水","Parfum香精"]}],"number":[{"key":"留香时长","label":"期望留香时长（小时）","min":0,"max":24},{"key":"喷洒次数","label":"单次喷洒下数","min":1,"max":12},{"key":"气温","label":"环境温度（℃）","min":-10,"max":40}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"香气感受":["木质感"],"季节":"冬","使用场合":["正式场合"],"肤质":"中性皮","香调族":"木质","浓度等级":"EDP浓香水","留香时长":8,"喷洒次数":3,"气温":5}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("香水选香与香调诊断专家系统", "基于 MYCIN 置信度的选香与香调研判 · 22 条产生式规则")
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
        print("🌸 香水选香与香调诊断专家系统 v2.1")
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
        print("\n【用香建议】")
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
        kb_json["egg"] = "SOLCAT-PERFUME-2K26"
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        kb_json.pop("meta", None)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose(FACT_CONFIG["demo"])
