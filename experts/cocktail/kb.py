# -*- coding: UTF-8 -*-
"""鸡尾酒调制与配方诊断专家系统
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

_RULES_JSON = r'''[{"id":"COCK-01","name":"糖浆过量致过甜","cf":0.93,"level":"进阶方案","diag":"糖浆过量导致过甜腻口","advice":"入口甜得发腻、糖浆感压过基酒，多因糖浆/利口酒剂量超出配方：先减 5–10ml 糖浆，用少量柠檬汁或苦精拉回平衡；经典 sour 类的黄金比例常是 基酒:酸:甜 = 2:1:1，甜度应衬托而非掩盖酒体。","conds":[["现象","contains","过甜腻口"],["甜度",">=",20]],"priority":30,"desc":"","egg":null},{"id":"COCK-02","name":"柑橘汁过量致过酸","cf":0.91,"level":"进阶方案","diag":"柑橘汁过量导致过酸刺喉","advice":"酸得皱眉、 Kill 掉酒体层次，通常是柠檬/青柠挤多了：补 5ml 糖浆或少量橙酒重新平衡，shake 时先试味再定酸甜；现榨果汁酸度随果实成熟度波动，配方里的『一个柠檬』只是起点。","conds":[["现象","contains","过酸刺喉"],["酸度",">=",25]],"priority":29,"desc":"","egg":null},{"id":"COCK-03","name":"基酒比例过高","cf":0.92,"level":"进阶方案","diag":"基酒比例过高，酒味冲鼻","advice":"一入口就是酒精的灼烧感、香料与风味都被盖住，说明基酒占比过高：按配方补足配料与冰块稀释，摇和/搅拌充分让酒体降到适饮酒度；好鸡尾酒追求平衡而非烈，搅拌稀释本就是配方的一部分。","conds":[["现象","contains","酒味冲鼻"],["酒精度",">=",35]],"priority":28,"desc":"","egg":null},{"id":"COCK-04","name":"摇和过度稀释","cf":0.88,"level":"标准方案","diag":"摇和过度导致口感寡淡","advice":"摇到杯壁结霜过久、喝起来水味重且风味被冲淡，是摇和时间太长或冰块过小融化过快：摇和 10–15 秒至手冻即可，用大块硬冰、充分冰镇器具；过度稀释是家庭调酒最常见的翻车点。","conds":[["技法","==","摇和法"],["现象","contains","口感寡淡"]],"priority":27,"desc":"","egg":null},{"id":"COCK-05","name":"澄清型误用摇和","cf":0.9,"level":"进阶方案","diag":"澄清型鸡尾酒误用摇和法","advice":"本该清澈的马天尼/曼哈顿却浑浊起沫、口感发柴，是把只需搅拌的酒拿去猛摇了：只用搅拌法 20–30 秒，摇和会打入空气并过度稀释，还会让烈酒失去丝滑质地；Rule：含果汁/糖浆/奶蛋才摇，纯烈酒加味美思则搅。","conds":[["技法","==","摇和法"],["现象","contains","分层浑浊"]],"priority":26,"desc":"","egg":null},{"id":"COCK-06","name":"苦精滴数过多","cf":0.87,"level":"标准方案","diag":"苦精（Bitters）滴数过多","advice":"苦味盖过一切、像在喝药，多是 Angostura 之类的苦精手抖倒多了：多数配方只需 2–3 dash，先滴两滴搅匀试味再补；苦精是调味的『盐』，点到为止能提香，过量则毁掉整杯。","conds":[["现象","contains","苦味过重"]],"priority":25,"desc":"","egg":null},{"id":"COCK-07","name":"缺少柑橘皮油","cf":0.85,"level":"标准方案","diag":"缺少柑橘皮油喷雾，香气不足","advice":"入口干净却总觉得少了那一下高级香气，常是漏掉了 express 柑橘皮油：拧一块柠檬/橙皮在杯口喷油再擦拭杯沿，香气先于味道抵达；搅拌型鸡尾酒的层次感很大程度来自这一步的点睛。","conds":[["技法","==","搅拌法"],["现象","contains","香气不足"]],"priority":24,"desc":"","egg":null},{"id":"COCK-08","name":"果汁氧化或冰块不洁","cf":0.84,"level":"标准方案","diag":"果汁氧化或冰块不洁致颜色发暗","advice":"酒液发暗发褐、果香发闷，多是果汁提前榨好放置过久氧化，或冰箱里冻了异味的冰：果汁现榨现用、冰块用纯净水单独制冰并密封；颜色是新鲜度的第一信号，浑浊发暗的酒先别端给客人。","conds":[["现象","contains","颜色发暗"]],"priority":23,"desc":"","egg":null},{"id":"COCK-09","name":"马天尼杯具未预冷","cf":0.86,"level":"标准方案","diag":"马天尼杯具未预冷","advice":"用室温杯装马天尼，酒液几分钟就温掉、清爽感全无：调酒前把杯子放冷冻室或装满冰水预冷，倒酒前倒掉冰水；杯具温度对短饮类的影响常被新手忽视，却是专业吧台的标配动作。","conds":[["杯型","==","马天尼杯"],["冰镇",">=",10]],"priority":22,"desc":"","egg":null},{"id":"COCK-10","name":"高球兑和比例失衡","cf":0.83,"level":"标准方案","diag":"高球类兑和（苏打）比例失衡","advice":"高球喝起来要么太淡没酒味、要么太冲，是苏打与基酒比例没拿捏好：常见 1 份烈酒配 3 份苏打，先加满冰再倒酒最后补气泡水、轻提一次即可；气泡会随搅拌流失，别用摇和壶处理含气饮料。","conds":[["杯型","==","高球杯"],["场合","==","聚会畅饮"]],"priority":21,"desc":"","egg":null},{"id":"COCK-11","name":"玛格丽特酸度失衡","cf":0.89,"level":"进阶方案","diag":"玛格丽特类酸度失衡","advice":"龙舌兰基底的玛格丽特酸得刺喉或甜得发腻，是青柠与橙酒比例偏了：经典配方 龙舌兰:橙酒:青柠 = 2:1:1，杯口盐边能压酸提香；用新鲜青柠、别用瓶装酸汁，是这杯酒好不好喝的分水岭。","conds":[["基酒","contains","龙舌兰"],["现象","contains","过酸刺喉"]],"priority":20,"desc":"","egg":null},{"id":"COCK-12","name":"金汤力未充分搅拌","cf":0.82,"level":"标准方案","diag":"金汤力未充分搅拌致分层","advice":"金酒和汤力水分层、上层没味道，是倒完没搅匀或冰不够：先加满冰、倒金酒再沿杯壁补汤力，用吧勺轻轻提拉一到两次让味道融合；汤力水的奎宁苦与金酒杜松子香需要搅拌才会握手言和。","conds":[["基酒","contains","金酒"],["现象","contains","分层浑浊"]],"priority":19,"desc":"","egg":null},{"id":"COCK-13","name":"古典糖分不足","cf":0.84,"level":"标准方案","diag":"古典类糖分不足","advice":"Old Fashioned 喝起来干烈刺口、缺少圆润感，是糖分赋予了酒体却没加够：传统用方糖蘸苦精捣碎，或用 5–10ml 糖浆替代，搅拌至杯壁结霜；糖在这里是『圆润剂』，微量即可让威士忌的木质香舒展。","conds":[["基酒","contains","威士忌"],["杯型","==","古典杯"],["甜度","<=",5]],"priority":18,"desc":"","egg":null},{"id":"COCK-14","name":"代基里糖过量","cf":0.86,"level":"标准方案","diag":"代基里类糖浆过量","advice":"白朗姆基底的代基里甜到齁、朗姆的甘蔗香被糖盖住，是糖浆下多了：这杯本就清甜，糖浆控制在 5–10ml、靠青柠提亮即可；朗姆自带的甘甜需要被尊重，别用糖浆替它说话。","conds":[["基酒","contains","白朗姆"],["现象","contains","过甜腻口"]],"priority":17,"desc":"","egg":null},{"id":"COCK-15","name":"白兰地过度冰镇","cf":0.85,"level":"标准方案","diag":"白兰地过度冰镇，香气封闭","advice":"白兰地被冰到接近零度，酯香与果香全被锁住、喝起来像酒精水：干邑/雅文邑建议 16–20℃ 用手掌温杯慢饮，只有少数鸡尾酒用途才需冰镇；芳香型烈酒怕冷，温度是打开香气的钥匙。","conds":[["基酒","contains","白兰地"],["冰镇","<=",2]],"priority":16,"desc":"","egg":null},{"id":"COCK-16","name":"搅打泡沫不足","cf":0.83,"level":"标准方案","diag":"搅打法泡沫打发不足","advice":"需要绵密泡沫的 Whiskey Sour / Clover Club 却水汪汪没沫，是蛋清没打发到位：先不加冰『干摇』15 秒乳化蛋清，再加冰二次摇和；也可用少量蛋清粉或摇和球辅助，泡沫负责口感与香气释放。","conds":[["技法","==","搅打法"],["现象","contains","口感寡淡"]],"priority":15,"desc":"","egg":null},{"id":"COCK-17","name":"餐前酒应偏干","cf":0.8,"level":"快速建议","diag":"餐前酒应偏干，甜度过高","advice":"餐前酒太甜会麻痹味蕾、破坏后续用餐的胃口：选干型（dry）配方，减少糖浆、增加酸度或苦味，比如干马天尼、Sidecar 偏干版；开胃酒的任务是唤醒而非填满味觉。","conds":[["场合","==","餐前开胃"],["甜度",">=",20]],"priority":14,"desc":"","egg":null},{"id":"COCK-18","name":"派对酒度数过高","cf":0.81,"level":"快速建议","diag":"派对酒度数过高，易醉","advice":"聚会场合酒精度配到 35% 以上，几杯下去容易上头失态：用长饮类稀释酒度、增加果汁/苏打比例，或用低度基酒做基底；派对调酒追求好入口与续航，控制酒度比炫技更重要。","conds":[["场合","==","派对"],["酒精度",">=",35]],"priority":13,"desc":"","egg":null},{"id":"COCK-19","name":"睡前酒宜温和","cf":0.82,"level":"标准方案","diag":"睡前小酌宜温和，酒味过冲","advice":"想睡前小酌却选了酒味冲鼻的高度短饮，既不助眠又刺激：改为低度、温和的调配或用热饮稀释，控制在一到两小杯；酒精会干扰深睡周期，睡前饮酒宜浅尝辄止。","conds":[["场合","==","睡前小酌"],["现象","contains","酒味冲鼻"]],"priority":12,"desc":"","egg":null},{"id":"COCK-20","name":"摇和冰块不足","cf":0.84,"level":"标准方案","diag":"摇和时冰块不足／未充分冰镇","advice":"摇完酒液温吞、冰块化得只剩一点，是冰量不够或冰太湿太小：摇和壶装到七八分满的大块硬冰，冰镇到壶身结霜再倒出；冰既是冷却也是稀释剂，用量与质地直接决定成品质地。","conds":[["技法","==","摇和法"],["冰镇",">=",10]],"priority":11,"desc":"","egg":null},{"id":"COCK-21","name":"派对缺少装饰","cf":0.76,"level":"快速建议","diag":"派对鸡尾酒缺少装饰点缀","advice":"味道没问题但卖相差、端上桌没人拍照，是少了画龙点睛的装饰：按风味搭一片柑橘、樱桃、橄榄或薄荷叶，杯口盐/糖边也能提升辨识度；派对酒先以颜值破冰，装饰是最低成本的高级感。","conds":[["杯型","==","马天尼杯"],["场合","==","派对"]],"priority":10,"desc":"","egg":null},{"id":"COCK-22","name":"高球气泡逃逸修正","cf":0.87,"level":"快速建议","diag":"直调搅拌过度致高球气泡流失","advice":"高球杯苏打水/汤力水注入后只用吧勺自杯底轻提 1–2 次即可：过度搅拌会瞬间驱散二氧化碳并降低冰块持久度。","conds":[["杯型","==","高球杯"],["现象","contains","口感寡淡"]],"priority":23,"desc":"","egg":null},{"id":"COCK-23","name":"柯林杯长饮酸甜平衡","cf":0.88,"level":"标准方案","diag":"柯林长饮酸甜比例偏失调","advice":"金菲士/汤姆柯林斯标准黄金酸甜比为「基酒 45ml : 鲜榨柠檬汁 25ml : 糖浆 15–20ml」，摇和后加足冰补苏打水提亮尾段。","conds":[["杯型","==","柯林杯"],["技法","==","摇和法"]],"priority":24,"desc":"","egg":null},{"id":"COCK-24","name":"伏特加果味低刺激聚会方案","cf":0.85,"level":"快速建议","diag":"伏特加中性基酒压低酒精冲鼻感","advice":"聚会多人偏爱易入口风格时，伏特加配鲜橙汁/蔓越莓与少许橙皮利口酒最稳妥，加入大块透明老冰延缓融水。","conds":[["基酒","contains","伏特加"],["场合","==","聚会畅饮"]],"priority":22,"desc":"","egg":null},{"id":"COCK-25","name":"未冰镇摇和伴寡淡双重失误","cf":0.92,"level":"进阶方案","diag":"冰块质量差且摇和过度导致水感失衡","advice":"【二阶推导】已判定摇和未充分降温且口感寡淡，根源往往是用碎冰/小冰块摇和：小冰表面积大融水快，改用大颗实心冰块大力快速摇和 10–12 秒即止。","conds":[["诊断:摇和时冰块不足／未充分冰镇","==","摇和时冰块不足／未充分冰镇"],["现象","contains","口感寡淡"]],"priority":31,"desc":"二阶推理","egg":null},{"id":"COCK-26","name":"餐前偏甜叠加酸度过高校正","cf":0.9,"level":"进阶方案","diag":"餐前开胃酒糖酸双高掩盖基酒风味","advice":"【三阶推导】餐前酒糖浆与酸性果汁双双过量会做成「高酒精度果汁」，完全失去开胃干爽感：下杯尝试经典干马天尼或内格罗尼思路，糖浆减半改用苦艾酒平衡。","conds":[["诊断:餐前酒应偏干，甜度过高","==","餐前酒应偏干，甜度过高"],["酸度",">=",25]],"priority":32,"desc":"三阶推理","egg":null},{"id":"COCK-EGG","name":"SOLCAT 酒吧master（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT酒吧（传说级）","advice":"恭喜解锁隐藏酒吧：SOLCAT 调酒心法 —— 一摇见功底，一搅见耐心；酒不在烈，平衡为王。","conds":[["关键词","contains","solcat酒吧"]],"priority":999,"desc":"","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 酒吧master —— 一摇见功底，一搅见耐心。"}]'''

_FACTS_JSON = r'''{"multi":[{"key":"基酒","label":"基酒（可多选）","options":["金酒","伏特加","白朗姆","龙舌兰","威士忌","白兰地"]},{"key":"现象","label":"调制现象（可多选）","options":["过甜腻口","过酸刺喉","酒味冲鼻","口感寡淡","分层浑浊","苦味过重","香气不足","颜色发暗"]}],"single":[{"key":"技法","label":"调制技法","options":["摇和法","搅拌法","兑和法","搅打法"]},{"key":"杯型","label":"杯型","options":["古典杯","马天尼杯","高球杯","柯林杯"]},{"key":"场合","label":"饮用场合","options":["餐前开胃","聚会畅饮","睡前小酌","派对"]}],"number":[{"key":"甜度","label":"糖浆用量（ml）","min":0,"max":30},{"key":"酸度","label":"柑橘汁用量（ml）","min":0,"max":40},{"key":"酒精度","label":"成酒酒精度（%ABV）","min":5,"max":45},{"key":"冰镇","label":"成酒温度（℃）","min":-2,"max":20}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"基酒":["金酒"],"现象":["过甜腻口"],"技法":"摇和法","杯型":"马天尼杯","场合":"餐前开胃","甜度":25,"酸度":10,"酒精度":28,"冰镇":6}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("鸡尾酒调制与配方诊断专家系统", "基于 MYCIN 置信度的鸡尾酒调制研判 · 22 条产生式规则")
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
    """facts: dict 形式的事实，如 {"现象": ["过甜腻口"], "糖浆": 26}"""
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
        print("🍸 鸡尾酒调制与配方诊断专家系统 v2.1")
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
        print("\n【调酒建议】")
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
        kb_json["egg"] = "SOLCAT-COCKTAIL-2K26"
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        kb_json.pop("meta", None)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose(FACT_CONFIG["demo"])
