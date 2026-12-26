# -*- coding: UTF-8 -*-
"""葡萄酒品鉴与侍酒诊断专家系统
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

_RULES_JSON = r'''[{"id":"WINE-01","name":"单宁未柔化酸涩","cf":0.92,"level":"进阶方案","diag":"单宁未柔化（需醒酒）","advice":"红葡萄酒入口酸涩刺口、单宁如砂纸，多是年轻酒单宁尚未聚合：开瓶后醒酒 30–60 分钟让单宁与空气结合柔化，或搭配高蛋白/高脂食物缓冲；若醒后仍尖锐，说明酒体骨架尚未到适饮期。","conds":[["类型","contains","红葡萄酒"],["现象","contains","酸涩刺口"],["醒酒","==","未醒酒"]],"priority":30,"desc":"","egg":null},{"id":"WINE-02","name":"醋酸菌污染","cf":0.96,"level":"进阶方案","diag":"醋酸菌污染（酒已变质）","advice":"明显醋味、挥发酸刺鼻甚至带指甲油味，是醋酸菌在有氧环境大量繁殖的标志：酒已变质，不建议继续饮用；检查瓶塞是否松动、是否长期直立存放或开瓶放置过久。","conds":[["现象","contains","有醋味"]],"priority":29,"desc":"","egg":null},{"id":"WINE-03","name":"过度氧化","cf":0.93,"level":"进阶方案","diag":"酒液过度氧化","advice":"酒色褐变、果香尽失并出现坚果/酱油般的氧化味，多因高温暴晒或瓶塞失效长期渗入氧气：这类酒已过巅峰，尽快饮用不宜再存；日常务必避光、恒温（12–15℃）、卧放保存。","conds":[["现象","contains","氧化味"],["储存","==","暴晒"]],"priority":28,"desc":"","egg":null},{"id":"WINE-04","name":"还原态硫化物","cf":0.87,"level":"标准方案","diag":"还原态硫化物（二氧化硫过量）","advice":"杯中出现硫磺、臭鸡蛋或火柴味，多为还原态硫化物或游离二氧化硫偏高：醒酒 20–30 分钟或充分摇杯让其挥发即可明显改善；若刺鼻不散则是酿造缺陷，属批次问题可向酒商反馈。","conds":[["现象","contains","硫磺味"]],"priority":27,"desc":"","egg":null},{"id":"WINE-05","name":"侍酒温度过低","cf":0.9,"level":"标准方案","diag":"侍酒温度过低（香气被封闭）","advice":"白葡萄酒冰过头（低于 8℃）会把香气分子锁住，喝起来寡淡如水：从冰箱取出后回温 10–15 分钟，白葡萄酒适饮温度约 8–12℃，过度冰镇是家庭侍酒最常见的扣分点。","conds":[["类型","contains","白葡萄酒"],["现象","contains","香气寡淡"],["温度","<=",8]],"priority":26,"desc":"","egg":null},{"id":"WINE-06","name":"侍酒温度过高","cf":0.89,"level":"标准方案","diag":"侍酒温度过高（酒精盖香）","advice":"红葡萄酒室温超过 22℃ 时酒精会挥发盖过果香，显得松散刺喉：短暂冰镇 15 分钟降至 15–18℃ 再饮，酒体越轻盈越要偏冷，侍酒温度对表现的影响常被低估。","conds":[["类型","contains","红葡萄酒"],["现象","contains","香气寡淡"],["温度",">=",22]],"priority":25,"desc":"","egg":null},{"id":"WINE-07","name":"起泡酒走气","cf":0.88,"level":"标准方案","diag":"起泡酒二氧化碳流失","advice":"起泡酒气泡稀疏、口感扁平，多因开瓶前剧烈晃动、存放直立或开瓶太久：充分冰镇至 6–8℃ 后缓慢开瓶，开瓶后尽快饮用；气泡是起泡酒的灵魂，走气的酒风骨尽失。","conds":[["类型","contains","起泡酒"],["现象","contains","气泡不足"]],"priority":24,"desc":"","egg":null},{"id":"WINE-08","name":"高酒精挂杯","cf":0.81,"level":"快速建议","diag":"高酒精高甘油（挂杯正常）","advice":"摇杯后杯壁酒泪明显，通常意味着酒精度或甘油含量较高（本例酒精度偏高），是酒体饱满的表征而非品质高低：挂杯好看不等于好喝，判断优劣仍要综合香气、酸度与余味。","conds":[["现象","contains","挂杯明显"],["酒精度",">=",14]],"priority":23,"desc":"","egg":null},{"id":"WINE-09","name":"年轻酒体寡淡","cf":0.82,"level":"快速建议","diag":"年轻酒体或品种特性","advice":"酒龄两三年内口感寡淡、层次单薄，多是尚未发展出陈年香气或本身就是清淡品种：不必慌，选对杯型、控制温度即可；若追求复杂度可选择更有陈年潜力的产区与年份。","conds":[["现象","contains","酒体寡淡"],["酒龄","<=",2]],"priority":22,"desc":"","egg":null},{"id":"WINE-10","name":"酚类苦味","cf":0.84,"level":"标准方案","diag":"单宁酚类苦味","advice":"红葡萄酒尾段苦味突出，多来自葡萄皮/籽的单宁与酚类过度萃取：选轻柔萃取的酒款或搭配食物缓解，避免空腹与高温侍酒；苦味若伴随粗糙涩感，常是萃取过度的信号。","conds":[["类型","contains","红葡萄酒"],["现象","contains","苦味突出"]],"priority":21,"desc":"","egg":null},{"id":"WINE-11","name":"软木塞污染TCA","cf":0.94,"level":"进阶方案","diag":"软木塞污染（TCA）","advice":"湿纸板、霉味或潮湿地下室气味，是 2,4,6-三氯苯甲醚（TCA）污染的典型特征：果香被彻底压制，属不可修复的瓶塞缺陷；可向购买渠道凭瓶塞反馈换货，换一瓶通常就能解决。","conds":[["现象","contains","软木塞霉味"]],"priority":20,"desc":"","egg":null},{"id":"WINE-12","name":"过了适饮期","cf":0.86,"level":"标准方案","diag":"过了适饮期的老酒","advice":"酒龄二十年以上的酒即便保存得当也已越过巅峰，果香衰退、结构与风味趋于平淡：这类老酒重在风味体验而非品质评判，开瓶即饮、无需再醒，且不宜继续长期存放。","conds":[["酒龄",">=",20]],"priority":19,"desc":"","egg":null},{"id":"WINE-13","name":"冰箱串味低温","cf":0.83,"level":"快速建议","diag":"冰箱异味污染或温度过低","advice":"长期放冰箱的酒香气寡淡还可能带上串味：冰箱温度通常低于 5℃ 且气味混杂、压缩机震动伤酒，短期冰镇可以，长期存放请改用恒温酒柜或阴凉避光处卧放。","conds":[["储存","==","冰箱"],["现象","contains","香气寡淡"]],"priority":18,"desc":"","egg":null},{"id":"WINE-14","name":"甜酒配餐失衡","cf":0.8,"level":"快速建议","diag":"甜度与配餐失衡","advice":"甜酒当作日常佐餐酒越喝越腻、甜度盖过菜肴：甜酒更适合搭配甜点、蓝纹奶酪或作为餐后酒，且酒要比甜点更甜才平衡；佐餐请选干型高酸酒款。","conds":[["类型","contains","甜酒"],["场合","==","日常佐餐"]],"priority":17,"desc":"","egg":null},{"id":"WINE-15","name":"收藏环境不达标","cf":0.87,"level":"标准方案","diag":"收藏环境不达标","advice":"以常温室内环境收藏陈年酒风险很高：理想条件是恒温 12–15℃、湿度约 70%、避光避震、卧放保持瓶塞湿润；温度波动与直立存放是毁掉收藏潜力的两大元凶。","conds":[["场合","==","收藏"],["储存","==","常温室内"]],"priority":16,"desc":"","egg":null},{"id":"WINE-16","name":"过度醒酒","cf":0.85,"level":"标准方案","diag":"过度醒酒导致香气消散","advice":"醒酒数小时后香气反而消散、口感松散，是过度氧化的开始：多数酒醒 30–90 分钟足够，老酒更要缩短醒酒时间、开瓶即饮；拿不准时宁可少醒，现开现喝往往最稳妥。","conds":[["醒酒","==","过度醒酒"]],"priority":15,"desc":"","egg":null},{"id":"WINE-17","name":"加强酒高度数","cf":0.8,"level":"快速建议","diag":"加强酒高酒精需小口慢饮","advice":"加强酒酒精度常在 18% 以上，入口甜美却后劲强：用小杯小口品饮、搭配坚果或奶酪，避免当作普通佐餐酒豪饮；其高酒精来自发酵中途加白兰地，属工艺特性而非缺陷。","conds":[["类型","contains","加强酒"],["酒精度",">=",18]],"priority":14,"desc":"","egg":null},{"id":"WINE-18","name":"桃红酒侍酒温度偏高","cf":0.8,"level":"快速建议","diag":"桃红酒侍酒温度偏高","advice":"桃红酒在 16℃ 以上会失去清新果香、显得温吞：冰镇至 8–12℃ 最能凸显其草莓与柑橘气息；桃红酒讲究清爽易饮，温度是它最容易忽视的加分项。","conds":[["类型","contains","桃红"],["温度",">=",16]],"priority":13,"desc":"","egg":null},{"id":"WINE-19","name":"老酒需轻柔醒酒","cf":0.78,"level":"快速建议","diag":"老酒需缓慢轻柔醒酒","advice":"十年以上的红葡萄酒香气脆弱，猛烈摇晃或长时间醒酒会加速香气流失：开瓶后静置 15–30 分钟、缓慢品饮即可，先用小杯试饮确认状态，好酒经不起粗暴对待。","conds":[["酒龄",">=",10],["类型","contains","红葡萄酒"]],"priority":12,"desc":"","egg":null},{"id":"WINE-20","name":"聚会起泡酒温度不足","cf":0.78,"level":"快速建议","diag":"聚会起泡酒冰镇不足","advice":"聚会场合起泡酒若未充分冰镇，气泡躁动、口感粗糙：提前在冰桶中冰镇至 6–8℃ 再开瓶，人多时备足数量、随开随喝；冰透的起泡酒是烘托气氛最省心的选择。","conds":[["场合","==","聚会"],["类型","contains","起泡酒"]],"priority":11,"desc":"","egg":null},{"id":"WINE-21","name":"白葡萄酒酸度过高","cf":0.83,"level":"标准方案","diag":"酸度过高（未到平衡）","advice":"白葡萄酒酸涩刺口、难以入口，常见于寒冷产区年轻酒或温度过低放大酸感：先回温到 10–12℃ 再试，搭配油脂丰富的菜肴平衡酸度；尖锐酸若始终不化，说明酒尚未到适饮窗口。","conds":[["现象","contains","酸涩刺口"],["类型","contains","白葡萄酒"]],"priority":10,"desc":"","egg":null},{"id":"WINE-22","name":"高酸白葡配海鲜提鲜","cf":0.87,"level":"快速建议","diag":"高酸白葡萄酒佐海鲜柠檬效应搭配","advice":"年轻干白（如长相思、夏布利）的清爽高酸能完美替代柠檬汁去除贝类鱼鲜腥味，冰镇至 8–10℃ 佐生蚝或清蒸海鲜极佳。","conds":[["类型","contains","白葡萄酒"],["场合","==","日常佐餐"],["温度","<=",12]],"priority":23,"desc":"","egg":null},{"id":"WINE-23","name":"暴晒储存加速衰败警告","cf":0.94,"level":"进阶方案","diag":"紫外线与高温暴晒致酒液早衰变质","advice":"阳光紫外线与超过 25℃ 高温会在数周内破坏酒中花青素与果香，使瓶塞热胀冷缩渗漏氧化：立即转移至阴凉避光处，开瓶试饮确认无醋/煮熟果干味再饮用。","conds":[["储存","==","暴晒"],["酒龄","<=",10]],"priority":28,"desc":"","egg":null},{"id":"WINE-24","name":"宴请红酒标准侍酒温度","cf":0.88,"level":"标准方案","diag":"正式宴请红葡萄酒适饮温区控制","advice":"正式宴请饱满红葡萄酒最佳侍酒温度在 16–18℃（略低于中国室内常温）：开瓶前入冰桶微冰 10 分钟即可让单宁紧致、果香立体。","conds":[["类型","contains","红葡萄酒"],["场合","==","宴请"],["温度",">=",20]],"priority":25,"desc":"","egg":null},{"id":"WINE-25","name":"老酒醒酒过长香气溃散","cf":0.93,"level":"进阶方案","diag":"陈年老酒过度醒酒致三类香气挥发殆尽","advice":"【二阶推导】10 年以上老酒单宁已随陈年自然柔化、脆弱的三类陈年香气（松露/雪松/皮革）经不起大宽口醒酒器久放：立即回瓶加塞延缓氧化，杯中轻摇现喝。","conds":[["诊断:老酒需缓慢轻柔醒酒","==","老酒需缓慢轻柔醒酒"],["诊断:过度醒酒导致香气消散","==","过度醒酒导致香气消散"]],"priority":31,"desc":"二阶推理","egg":null},{"id":"WINE-26","name":"高酒龄未妥善收藏衰败复核","cf":0.92,"level":"进阶方案","diag":"高龄老酒常温储存加速适饮期结束警报","advice":"【三阶推导】20 年以上高酒龄酒款若在非恒温酒柜环境下长期存放，极可能已跨越适饮期峰值进入衰败阶段：开瓶前准备老酒开瓶器（Ah-So）防止脆木塞断裂，倒杯先闻辨氧化度。","conds":[["诊断:过了适饮期的老酒","==","过了适饮期的老酒"],["储存","==","常温室内"]],"priority":32,"desc":"三阶推理","egg":null},{"id":"WINE-EGG","name":"SOLCAT 酒窖master（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT酒窖（传说级）","advice":"恭喜解锁隐藏酒窖：SOLCAT 品酒心法 —— 一杯见风土，一口识年份；好酒不贪杯，懂酒更懂人。","conds":[["关键词","contains","solcat酒窖"]],"priority":999,"desc":"","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 酒窖master —— 一杯见风土，一口识年份。"}]'''

_FACTS_JSON = r'''{"multi":[{"key":"类型","label":"酒款类型（可多选）","options":["红葡萄酒","白葡萄酒","起泡酒","桃红","甜酒","加强酒"]},{"key":"现象","label":"品鉴现象（可多选）","options":["酸涩刺口","香气寡淡","有醋味","氧化味","硫磺味","气泡不足","挂杯明显","酒体寡淡","苦味突出","软木塞霉味"]}],"single":[{"key":"醒酒","label":"醒酒状态","options":["未醒酒","已醒酒","过度醒酒","无需醒酒"]},{"key":"储存","label":"储存方式","options":["恒温酒柜","常温室内","冰箱","暴晒"]},{"key":"场合","label":"饮用场合","options":["日常佐餐","宴请","收藏","聚会"]}],"number":[{"key":"酒精度","label":"酒精度（%vol）","min":5,"max":22},{"key":"温度","label":"侍酒温度（℃）","min":0,"max":30},{"key":"酒龄","label":"酒龄（年）","min":0,"max":50}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"类型":["红葡萄酒"],"现象":["酸涩刺口"],"醒酒":"未醒酒","储存":"恒温酒柜","场合":"日常佐餐","酒精度":13,"温度":16,"酒龄":3}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("葡萄酒品鉴与侍酒诊断专家系统", "基于 MYCIN 置信度的葡萄酒品鉴研判 · 22 条产生式规则")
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
        print("🍷 葡萄酒品鉴与侍酒诊断专家系统 v2.1")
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
        print("\n【品鉴建议】")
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
        kb_json["egg"] = "SOLCAT-WINE-2K26"
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        kb_json.pop("meta", None)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose(FACT_CONFIG["demo"])
