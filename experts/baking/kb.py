# -*- coding: UTF-8 -*-
"""烘焙翻车诊断专家系统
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

_RULES_JSON = r'''[{"id":"BAK-01","name":"蛋白消泡塌陷","cf":0.92,"level":"进阶方案","diag":"蛋白霜消泡致塌陷","advice":"蛋白霜打到中性偏干即停，翻拌 30 次内混匀、忌画圈搅拌；入炉前轻震排大气泡，消泡塌陷无法回天，只能下次改进手法。","conds":[["烘焙品类","contains","戚风蛋糕"],["翻车现象","contains","塌陷回缩"],["烤制阶段","contains","搅拌"]],"priority":30,"desc":"","egg":null},{"id":"BAK-02","name":"出炉未倒扣回缩","cf":0.91,"level":"标准方案","diag":"出炉未震模倒扣致回缩","advice":"出炉后先轻震两下排热气，随即倒扣至完全凉透再脱模；热气闷在中心会把组织压塌，戚风不倒扣必回缩。","conds":[["烘焙品类","contains","戚风蛋糕"],["翻车现象","contains","塌陷回缩"],["烤制阶段","contains","出炉后"]],"priority":29,"desc":"","egg":null},{"id":"BAK-03","name":"炉温过高外焦内湿","cf":0.89,"level":"标准方案","diag":"炉温偏高表面结壳锁湿","advice":"降温 10–20℃ 延长烘烤时间，牙签插入抽出无湿面糊才算烤透；表面已上色就盖锡纸继续烤，别急着出炉。","conds":[["翻车现象","contains","底部湿心"],["烤箱温度",">=",190]],"priority":28,"desc":"","egg":null},{"id":"BAK-04","name":"炉温不足不上色","cf":0.87,"level":"快速建议","diag":"炉温不够美拉德反应弱","advice":"上色靠 150℃ 以上的美拉德反应：温度不够烤再久也只是烤干不烤色，先校准烤箱实际温度，再调高 10–15℃。","conds":[["翻车现象","contains","不上色"],["烤箱温度","<=",150]],"priority":27,"desc":"","egg":null},{"id":"BAK-05","name":"搅拌起筋组织粗糙","cf":0.9,"level":"标准方案","diag":"面糊起筋组织变粗","advice":"蛋糕类用低筋粉切拌/翻拌，避免画圈久搅；起筋的成品又硬又粗无法补救，记住「拌到无干粉即停」。","conds":[["烤制阶段","contains","搅拌"],["翻车现象","contains","组织粗糙"]],"priority":26,"desc":"","egg":null},{"id":"BAK-06","name":"酵母失活不膨发","cf":0.93,"level":"进阶方案","diag":"酵母失活面团不膨发","advice":"酵母先用 35℃ 左右温水加糖活化 10 分钟，冒泡才能用；水温超 40℃ 会烫死酵母，过期或烫死的直接换新重发。","conds":[["烘焙品类","contains","面包"],["烤制阶段","contains","发酵"],["翻车现象","contains","变形"]],"priority":25,"desc":"","egg":null},{"id":"BAK-07","name":"发酵不足组织密","cf":0.9,"level":"标准方案","diag":"发酵不足组织紧实","advice":"一发发到两倍大（戳洞不回缩）、二发到 1.5–2 倍再入炉；组织密实像馒头多半是没发到位，宁可多等 20 分钟。","conds":[["烘焙品类","contains","面包"],["翻车现象","contains","组织粗糙"]],"priority":24,"desc":"","egg":null},{"id":"BAK-08","name":"发酵过度酸塌","cf":0.88,"level":"标准方案","diag":"发酵过度酸味塌陷","advice":"面团发酸、按压不回弹就是发过了：减酵母或缩短一发时间；塌陷的过度面团救不回来，掺新面重揉是唯一出路。","conds":[["烘焙品类","contains","面包"],["翻车现象","contains","塌陷回缩"]],"priority":23,"desc":"","egg":null},{"id":"BAK-09","name":"黄油过硬乳化失败","cf":0.89,"level":"快速建议","diag":"黄油未软化打不进空气","advice":"黄油回软到手指轻按即陷（约 20℃）再打发；过硬打不进空气成品发硬，应急可微波 5 秒软化边角，但别化成液体。","conds":[["黄油状态","contains","过硬结块"],["烤制阶段","contains","搅拌"]],"priority":22,"desc":"","egg":null},{"id":"BAK-10","name":"饼干摊平保形","cf":0.87,"level":"快速建议","diag":"黄油过软面团摊开","advice":"饼干摊平三查：黄油是否过软出油、糖粉是否受潮、烤盘是否带余温；黄油回硬、面团冷藏 30 分钟再烤即可保形。","conds":[["烘焙品类","contains","饼干"],["翻车现象","contains","变形"]],"priority":21,"desc":"","egg":null},{"id":"BAK-11","name":"马卡龙空心","cf":0.86,"level":"进阶方案","diag":"蛋白霜过打晾皮不足致空心","advice":"蛋白霜打到硬性即停别打过，压拌到位呈缎带状，晾皮到表面不粘手结薄壳，150℃ 烤 14–16 分钟；空心多是壳太厚或炉温波动。","conds":[["烘焙品类","contains","马卡龙"],["翻车现象","contains","空心"]],"priority":20,"desc":"","egg":null},{"id":"BAK-12","name":"马卡龙无裙边","cf":0.88,"level":"标准方案","diag":"蛋白霜不足或炉温低裙边失败","advice":"无裙边查三点：蛋白霜是否硬性发泡、晾皮是否到位、炉温是否偏低（建议 150–160℃）；三者齐备裙边自然出现。","conds":[["烘焙品类","contains","马卡龙"],["翻车现象","contains","表面开裂"]],"priority":19,"desc":"","egg":null},{"id":"BAK-13","name":"泡芙出炉塌陷","cf":0.9,"level":"标准方案","diag":"泡芙未烤透出炉塌陷","advice":"泡芙烤到表面深金再出炉，中途严禁开炉门；出炉立刻戳小孔回炉焖 5 分钟排汽，壳薄壁软必塌。","conds":[["烘焙品类","contains","泡芙"],["翻车现象","contains","塌陷回缩"]],"priority":18,"desc":"","egg":null},{"id":"BAK-14","name":"泡芙面糊偏稀","cf":0.89,"level":"标准方案","diag":"烫面糊含水偏多撑不起蒸汽","advice":"鸡蛋分次加到「倒三角」状态即停；糊太稀撑不起蒸汽必然摊平，烫面步骤要让面粉完全糊化再下一步。","conds":[["烘焙品类","contains","泡芙"],["翻车现象","contains","变形"]],"priority":17,"desc":"","egg":null},{"id":"BAK-15","name":"底部沉积层","cf":0.85,"level":"快速建议","diag":"重质面糊消泡底部沉积","advice":"「布丁层」是重料下沉：拌合时间压到最短，模具轻震排汽后立即进炉，别让面糊在台面上等待消泡。","conds":[["翻车现象","contains","底部湿心"],["烤制阶段","contains","搅拌"]],"priority":16,"desc":"","egg":null},{"id":"BAK-16","name":"高温表面爆裂","cf":0.84,"level":"快速建议","diag":"初期炉温过高表面爆裂","advice":"爆裂口多是前 10 分钟炉温过高：降 10℃ 或改放中下层；面包割包深度一致让裂口可控，磅蛋糕顶裂属正常现象。","conds":[["翻车现象","contains","表面开裂"],["烤箱温度",">=",180]],"priority":15,"desc":"","egg":null},{"id":"BAK-17","name":"面包热脱模缩腰","cf":0.88,"level":"标准方案","diag":"面包闷模冷却腰部回缩","advice":"面包出炉立即脱模侧躺晾凉，闷在模具里水汽回软、腰部必缩；吐司凉透再切，热切会压烂组织。","conds":[["烘焙品类","contains","面包"],["翻车现象","contains","塌陷回缩"],["烤制阶段","contains","出炉后"]],"priority":14,"desc":"","egg":null},{"id":"BAK-18","name":"磅蛋糕油水分离","cf":0.83,"level":"快速建议","diag":"黄油乳化不足油脂沉底","advice":"黄油分 3–4 次加入糖蛋、每次打匀再加下一轮；冷藏蛋液易油水分离，可分次掺少量面粉稳定乳化，失败的成品油脂会渗出结块。","conds":[["烘焙品类","contains","磅蛋糕"],["翻车现象","contains","组织粗糙"]],"priority":13,"desc":"","egg":null},{"id":"BAK-19","name":"挞皮入炉回缩","cf":0.87,"level":"标准方案","diag":"松弛不足挞皮入炉回缩","advice":"挞皮整型只按压不拉伸，冷藏松弛 30–60 分钟再盲烤，压重石防鼓起；回缩源于面筋被拉伸后的回弹，松弛到位就服帖。","conds":[["烘焙品类","contains","挞皮"],["翻车现象","contains","变形"]],"priority":12,"desc":"","egg":null},{"id":"BAK-20","name":"高温长烤过色","cf":0.85,"level":"快速建议","diag":"高温长烤外层过深","advice":"烤程 45 分钟以上别用 200℃：降 170–180℃ 慢烤、靠时间熟化，上色满意后及时盖锡纸防焦化。","conds":[["烤箱温度",">=",200],["烘烤时长",">=",45]],"priority":11,"desc":"","egg":null},{"id":"BAK-21","name":"小炉高温过冲","cf":0.86,"level":"进阶方案","diag":"小型烤箱高温段过冲","advice":"小型台式炉 210℃ 以上热惯性大、实际炉温常冲高 15–25℃：预热到位后回落调温，前 10 分钟盯炉，过色即盖锡纸。","conds":[["烤箱温度",">=",210],["烤制阶段","contains","烘烤中"]],"priority":10,"desc":"","egg":null},{"id":"BAK-22","name":"戚风湿度与火候平衡","cf":0.88,"level":"标准方案","diag":"戚风表皮过干或内部偏湿","advice":"戚风烤至 25 分钟后表面上色已足时及时加盖锡纸，并调至 150℃ 延长 15 分钟彻底烤透芯部，出炉轻震一次立即倒扣晾凉。","conds":[["烘焙品类","contains","戚风蛋糕"],["烤制阶段","==","烘烤中"]],"priority":22,"desc":"","egg":null},{"id":"BAK-23","name":"饼干烤温低摊薄补救","cf":0.86,"level":"快速建议","diag":"低温慢烤致曲奇融油摊平","advice":"曲奇入炉后未迅速定型会摊成薄脆片：挤好面糊先冷藏 20 分钟固化黄油，烤箱充分预热至 175–180℃ 中层快烤定型。","conds":[["烘焙品类","contains","饼干"],["烤箱温度","<=",155]],"priority":23,"desc":"","egg":null},{"id":"BAK-24","name":"面包二次醒发过温渗油","cf":0.89,"level":"标准方案","diag":"醒发温度过高黄油融出致变形","advice":"含高糖高黄油的甜面包二发温度切勿超过 38℃：控制在 33–35℃、湿度 75% 慢发至 1.8 倍大，手指轻按缓慢回弹即可入炉。","conds":[["烘焙品类","contains","面包"],["烤制阶段","==","发酵"],["黄油状态","==","过软出油"]],"priority":24,"desc":"","egg":null},{"id":"BAK-25","name":"蛋白消泡兼底部湿心复盘","cf":0.93,"level":"进阶方案","diag":"消泡水蛋液沉底布丁层形成","advice":"【二阶推导】打发搅拌消泡后游离蛋白液在重力和烘烤初期下沉，必定在蛋糕底形成紧实布丁层：下批需控蛋清无水无油、分三次加糖打至硬性小弯钩，并以切拌取代画圈。","conds":[["诊断:蛋白霜消泡致塌陷","==","蛋白霜消泡致塌陷"],["翻车现象","contains","底部湿心"]],"priority":31,"desc":"二阶推理","egg":null},{"id":"BAK-26","name":"布丁层叠加小炉过冲救场","cf":0.91,"level":"进阶方案","diag":"面糊消泡遇小炉高温外焦内生复合翻车","advice":"【三阶推导】消泡沉底遇上小型烤箱上火过冲时，外皮迅速焦化而内部湿心永远烤不熟：立即用温度计校准实际炉温（常低设 20℃），改放最下层并全程水浴法慢烤。","conds":[["诊断:消泡水蛋液沉底布丁层形成","==","消泡水蛋液沉底布丁层形成"],["烤箱温度",">=",190]],"priority":32,"desc":"三阶推理","egg":null},{"id":"BAK-EGG","name":"SOLCAT 甜点大师（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT面包房（传说级）","advice":"恭喜解锁隐藏配方：SOLCAT 烘焙心法 —— 发酵交给时间，火候交给耐心；翻车不是失败，是下一炉的预习。","conds":[["关键词","contains","solcat面包房"]],"priority":999,"desc":"","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 甜点大师 —— 翻车皆预习，出炉皆修行。"}]'''

_FACTS_JSON = r'''{"multi":[{"key":"烘焙品类","label":"烘焙品类（可多选）","options":["戚风蛋糕","面包","饼干","马卡龙","泡芙","挞皮","磅蛋糕"]},{"key":"翻车现象","label":"翻车现象（可多选）","options":["塌陷回缩","组织粗糙","表面开裂","不上色","底部湿心","空心","变形"]}],"single":[{"key":"烤制阶段","label":"翻车阶段","options":["打发","搅拌","发酵","烘烤中","出炉后"]},{"key":"黄油状态","label":"黄油状态","options":["过硬结块","软化适中","过软出油"]}],"number":[{"key":"烤箱温度","label":"烤箱设定温度（℃）","min":100,"max":250},{"key":"烘烤时长","label":"烘烤时长（分钟）","min":5,"max":120}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"烘焙品类":["戚风蛋糕"],"翻车现象":["塌陷回缩"],"烤制阶段":"出炉后","黄油状态":"软化适中","烤箱温度":170,"烘烤时长":40}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("烘焙翻车诊断专家系统", "基于 MYCIN 置信度的烘焙翻车归因推理 · 22 条产生式规则")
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
        print("🐠 烘焙翻车诊断专家系统 v2.1")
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
        kb_json["egg"] = "SOLCAT-BAKING-2K26"
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        kb_json.pop("meta", None)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose(FACT_CONFIG["demo"])
