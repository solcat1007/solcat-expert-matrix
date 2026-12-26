# -*- coding: UTF-8 -*-
"""护肤与皮肤问题诊断专家系统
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

_RULES_JSON = r'''[{"id":"SKIN-01","name":"油性肌肤过度清洁","cf":0.93,"level":"进阶方案","diag":"油性肌肤过度清洁致屏障受损","advice":"油性皮肤一天用洁面产品洗脸 3 次以上，会洗去过多皮脂、破坏皮肤屏障，反而刺激出更多油脂（反射性出油）：改为早晚各一次温和氨基酸洁面，并用 32–34℃ 的温水，洗后及时补水保湿；油皮的核心是控油+补水，不是把脸洗到『咯吱响』。","conds":[["肤质","contains","油性"],["清洁频次",">=",3]],"priority":30,"desc":"","egg":null},{"id":"SKIN-02","name":"干性肌肤屏障受损","cf":0.91,"level":"进阶方案","diag":"干性肌肤屏障受损致干燥脱皮","advice":"干性皮肤出现干燥脱皮、紧绷起屑，多是皮脂分泌不足又清洁过度，角质层屏障受损使经皮水分流失（TEWL）升高：减少洁面频次、用含神经酰胺/角鲨烷的修复型面霜，避免含酒精与强表活产品；先修屏障，再谈美白抗老。","conds":[["肤质","contains","干性"],["现象","contains","干燥脱皮"]],"priority":29,"desc":"","egg":null},{"id":"SKIN-03","name":"敏感肌刺激性泛红","cf":0.92,"level":"进阶方案","diag":"敏感肌受刺激泛红刺痛","advice":"敏感性皮肤泛红、刺痛、灼热，常因选用了含酒精、香精或高浓度功效成分的产品：立即停用刺激源，改用成分精简的舒缓产品（含积雪草、泛醇、马齿苋），以硬防晒代替刺激性防晒霜；敏感肌护理做减法，少即是多。","conds":[["肤质","contains","敏感性"],["现象","contains","泛红刺痛"]],"priority":28,"desc":"","egg":null},{"id":"SKIN-04","name":"混合肌分区护理缺失","cf":0.85,"level":"标准方案","diag":"混合肌未按 T 区/两颊分区护理","advice":"T 区油、两颊干的混合肌若全脸用同一种产品，容易 T 区更油、两颊更干：采用分区护理——T 区用清爽控油产品、两颊用保湿型，面膜也分开敷；混合肌没有『一瓶搞定』，分区才是正解。","conds":[["肤质","contains","混合性"],["现象","contains","油腻光亮"]],"priority":27,"desc":"","egg":null},{"id":"SKIN-05","name":"过度去角质致屏障脆弱","cf":0.9,"level":"进阶方案","diag":"过度去角质致角质层变薄泛红","advice":"频繁去角质（磨砂/高浓度酸）会让角质层变薄、出现泛红刺痛和红血丝：健康皮肤角质代谢周期约 28 天，去角质 1–2 周一次即可，敏感肌与屏障受损期应完全停用；角质不是敌人，别把脸当砂纸打磨。","conds":[["护理步骤","==","去角质"],["现象","contains","泛红刺痛"]],"priority":26,"desc":"","egg":null},{"id":"SKIN-06","name":"补水不足致干燥细纹","cf":0.88,"level":"标准方案","diag":"补水不足致干燥细纹粗糙","advice":"皮肤缺水时角质层瘪塌，会显现干纹和粗糙：洁面后 3 分钟内趁皮肤微湿涂保湿产品锁水，搭配透明质酸等保湿剂与面霜封层；干纹是缺水信号，补水与锁水要同步进行，只拍水不锁水等于白补。","conds":[["现象","contains","干燥脱皮"],["补水频次","<=",2]],"priority":25,"desc":"","egg":null},{"id":"SKIN-07","name":"水油失衡致油光","cf":0.86,"level":"标准方案","diag":"只控油不补水致水油失衡","advice":"油皮如果只控油不补水，皮肤会因缺水代偿性分泌更多油脂：补水同样重要，用清爽的保湿水/凝露补充水分再配合控油产品；水油平衡是油皮护理的底层逻辑，越控越油往往是因为越缺越出。","conds":[["肤质","contains","油性"],["补水频次","<=",2]],"priority":24,"desc":"","egg":null},{"id":"SKIN-08","name":"补水过度致角质层过水合","cf":0.83,"level":"标准方案","diag":"频繁湿敷/面膜致角质层过度水合","advice":"补水频次过高（一天多次湿敷、面膜叠加）会让角质层过度水合、变得脆弱易敏：面膜每周 2–3 次、每次 15 分钟即可，不要天天湿敷；皮肤屏障怕『泡』，补水也要有度，适度才是养护。","conds":[["补水频次",">=",8],["现象","contains","泛红刺痛"]],"priority":23,"desc":"","egg":null},{"id":"SKIN-09","name":"熬夜致肤色暗沉","cf":0.84,"level":"标准方案","diag":"长期熬夜致肤色暗沉不均","advice":"长期睡眠不足会降低皮肤微循环与夜间修复能力，表现为暗沉、肤色不均：尽量保证 7–8 小时睡眠，夜间使用含烟酰胺/维 C 衍生物的修护精华；再贵的精华也补不回熬夜欠下的睡眠债。","conds":[["睡眠时长","<=",5],["现象","contains","暗沉色斑"]],"priority":22,"desc":"","egg":null},{"id":"SKIN-10","name":"防晒不足致光老化","cf":0.9,"level":"进阶方案","diag":"防晒不足累积致光老化细纹松弛","advice":"UVA/UVB 是皮肤光老化的首要外因，SPF15 以下防护不足，长期积累会导致皱纹和松弛：日常用 SPF30+ PA+++ 防晒霜，户外每 2 小时补涂一次；防晒是性价比最高的抗老手段，胜过多数昂贵精华。","conds":[["防晒指数","<=",15],["现象","contains","细纹松弛"]],"priority":21,"desc":"","egg":null},{"id":"SKIN-11","name":"紫外线致晒斑色沉","cf":0.89,"level":"进阶方案","diag":"紫外线刺激致晒斑与炎症色沉","advice":"紫外线刺激黑色素生成，防晒不足会加重色斑和痘印色沉：坚持防晒的同时搭配烟酰胺、维 C、传明酸等成分抑制黑色素转运；想淡斑先防晒，不防晒的美白等于徒劳。","conds":[["防晒指数","<=",20],["现象","contains","暗沉色斑"]],"priority":20,"desc":"","egg":null},{"id":"SKIN-12","name":"夏季防晒疏漏","cf":0.82,"level":"标准方案","diag":"夏季 SPF 过低防晒疏漏","advice":"夏季紫外线强烈，SPF15 以下难以应对，容易晒伤晒黑：选择 SPF50+ PA++++ 防晒霜，配合遮阳帽、太阳镜、防晒衣做硬防晒，避开 10:00–16:00 强光时段；夏天防晒要软硬兼施。","conds":[["季节","==","夏季"],["防晒指数","<=",15]],"priority":19,"desc":"","egg":null},{"id":"SKIN-13","name":"晒后修复不足","cf":0.81,"level":"标准方案","diag":"晒后泛红刺痛修复不足","advice":"晒后皮肤泛红刺痛，说明已有轻度晒伤，需及时镇静修复：用含芦荟、泛醇的舒缓产品冷敷降温，避免热水洗脸和去角质，待泛红消退再恢复功效护肤；晒后 72 小时是修复黄金期。","conds":[["季节","==","夏季"],["现象","contains","泛红刺痛"]],"priority":18,"desc":"","egg":null},{"id":"SKIN-14","name":"痤疮痘痘频发","cf":0.92,"level":"进阶方案","diag":"油性肌肤痘痘痤疮频发","advice":"油性皮肤痘痘频发，多与毛囊皮脂角化异常、痤疮丙酸杆菌繁殖有关：温和清洁＋清爽保湿，点涂含过氧化苯甲酰/水杨酸的产品，严重时就医开具处方药；别用手挤，也别相信一夜祛痘的神话。","conds":[["现象","contains","痘痘频发"],["肤质","contains","油性"]],"priority":17,"desc":"","egg":null},{"id":"SKIN-15","name":"毛孔粗大","cf":0.84,"level":"标准方案","diag":"皮脂旺盛致毛孔粗大","advice":"油性皮肤毛孔粗大，多是皮脂分泌旺盛撑大毛囊口：做好清洁和控油，搭配含视黄醇/水杨酸的产品改善角化，配合防晒防止毛孔周围胶原流失；毛孔虽不能真正缩小，但能看起来更细致。","conds":[["现象","contains","毛孔粗大"],["肤质","contains","油性"]],"priority":16,"desc":"","egg":null},{"id":"SKIN-16","name":"黑头粉刺","cf":0.83,"level":"标准方案","diag":"鼻部黑头开放粉刺","advice":"鼻部黑头是开放粉刺，皮脂氧化后变黑，并不是脏东西：用含水杨酸的产品软化角栓、配合温和清洁，定期使用清洁面膜；挤和撕拉只会让毛孔更大，科学去黑头靠溶不靠挤。","conds":[["现象","contains","毛孔粗大"],["护理步骤","==","清洁"]],"priority":15,"desc":"","egg":null},{"id":"SKIN-17","name":"色斑痘印淡化","cf":0.86,"level":"标准方案","diag":"暗沉色斑与痘印需长期护理","advice":"暗沉色斑和炎症后色沉需要长期护理：白天严格防晒，晚上使用烟酰胺、维 C、壬二酸等成分，搭配保湿修护；痘印淡化通常以月为单位，急不得，坚持与防晒是关键。","conds":[["现象","contains","暗沉色斑"],["护理步骤","==","功效精华"]],"priority":14,"desc":"","egg":null},{"id":"SKIN-18","name":"抗衰紧致护理","cf":0.85,"level":"标准方案","diag":"细纹松弛需抗衰紧致护理","advice":"细纹松弛是胶原流失的表现：坚持防晒，夜间使用视黄醇（先建立耐受）与胜肽类产品刺激胶原生成，配合保湿；抗老是一场长跑，早防晒＋早用视黄醇的长期收益最大。","conds":[["现象","contains","细纹松弛"],["护理步骤","==","功效精华"]],"priority":13,"desc":"","egg":null},{"id":"SKIN-19","name":"冬季敏感泛红","cf":0.87,"level":"标准方案","diag":"冬季温差致敏感肌泛红刺痛","advice":"冬季低温干燥加上室内外温差大，敏感肌易泛红刺痛：加强保湿修复屏障，用面霜厚敷、减少清洁和功效成分叠加，外出戴口罩防风；冬天敏感肌要保暖＋修护，精简护肤。","conds":[["现象","contains","泛红刺痛"],["季节","==","冬季"]],"priority":12,"desc":"","egg":null},{"id":"SKIN-20","name":"冬季干燥脱皮","cf":0.82,"level":"标准方案","diag":"冬季干燥致皮肤脱皮紧绷","advice":"冬季空气湿度低、皮脂分泌减少，干性皮肤更容易干燥脱皮：换成滋润型面霜，减少洗脸次数与清洁频次，使用加湿器；冬季保湿要加厚，从爽肤水升级到面霜＋护肤油。","conds":[["季节","==","冬季"],["现象","contains","干燥脱皮"]],"priority":11,"desc":"","egg":null},{"id":"SKIN-21","name":"夜间修护缺失","cf":0.8,"level":"快速建议","diag":"重晨间轻夜间致修护缺失","advice":"只做晨间护理、忽视夜间修护，会让皮肤错过夜间修复黄金期（23:00–凌晨 2:00 生长激素分泌旺盛）：晚间认真清洁后使用修护精华与面霜，并尽量早睡；白天防护、晚上修护，缺一不可。","conds":[["时段","==","晨间"],["睡眠时长","<=",6]],"priority":10,"desc":"","egg":null},{"id":"SKIN-22","name":"防晒指数不足光老化预警","cf":0.89,"level":"标准方案","diag":"日间防晒指数偏低致光老化与色斑加重","advice":"通勤及户外活动防晒指数低于 SPF30 时难以阻断 UVA/UVB：每日晨间足量涂抹一元硬币大小 SPF30+ PA+++ 防晒，配硬防晒（遮阳伞/防晒帽）预防暗沉色斑加深。","conds":[["时段","==","晨间"],["现象","contains","暗沉色斑"],["防晒指数","<=",20]],"priority":26,"desc":"","egg":null},{"id":"SKIN-23","name":"夏季油痘肌控油精简策略","cf":0.88,"level":"标准方案","diag":"夏季湿热皮脂分泌亢进致毛孔堵塞","advice":"夏季高温潮湿导致皮脂氧化加快：精简护肤至「温和洁面 + 清爽控油乳 + 轻薄防晒」，局部点涂低浓度水杨酸或壬二酸，严禁手挤炎性痘痘。","conds":[["季节","==","夏季"],["现象","contains","痘痘频发"]],"priority":25,"desc":"","egg":null},{"id":"SKIN-24","name":"干敏期补水频次过高致水合皮炎","cf":0.87,"level":"进阶方案","diag":"高频敷贴致过度水合削弱角质屏障","advice":"每天多次喷雾或密集敷面膜会使角质细胞过度水合膨胀、屏障间隙变大：减少敷面膜至每周 1–2 次，改用含神经酰胺/角鲨烷的封闭型保湿霜锁水。","conds":[["补水频次",">=",6],["现象","contains","泛红刺痛"]],"priority":27,"desc":"","egg":null},{"id":"SKIN-25","name":"敏感肌叠用去角质屏障双重告急","cf":0.94,"level":"进阶方案","diag":"敏感泛红期严禁去角质与猛药叠加警报","advice":"【二阶推导】敏感肌泛红刺痛期皮肤屏障已处于受损态，再叠加物理磨砂或酸类去角质会触发持续性炎症：立即停用一切功效精华与去角质产品，执行 28 天清水/氨基酸极简维稳修复。","conds":[["诊断:敏感肌受刺激泛红刺痛","==","敏感肌受刺激泛红刺痛"],["护理步骤","==","去角质"]],"priority":33,"desc":"二阶推理","egg":null},{"id":"SKIN-26","name":"油肌过洗损伤叠加短睡修护失效","cf":0.91,"level":"进阶方案","diag":"屏障受损遇睡眠不足夜间修护双重延迟","advice":"【三阶推导】过度清洁导致的油皮屏障受损本就依赖夜间皮肤细胞分裂修复，若睡眠时长长期不足 6 小时则出油与脱皮交替恶化：降至早晚各洗 1 次并力争 23 点前入睡。","conds":[["诊断:油性肌肤过度清洁致屏障受损","==","油性肌肤过度清洁致屏障受损"],["睡眠时长","<=",6]],"priority":34,"desc":"三阶推理","egg":null},{"id":"SKIN-EGG","name":"SOLCAT 护肤台master（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT护肤（传说级）","advice":"恭喜解锁隐藏护肤台：SOLCAT 护肤心法 —— 清洁温和、保湿锁水、防晒不间断；成分循序渐进，屏障永远优先。","conds":[["关键词","contains","solcat护肤"]],"priority":999,"desc":"","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 护肤台master —— 清洁温和、保湿锁水、防晒不间断。"}]'''

_FACTS_JSON = r'''{"multi":[{"key":"肤质","label":"肤质类型（可多选）","options":["油性","干性","混合性","敏感性","中性"]},{"key":"现象","label":"皮肤现象（可多选）","options":["泛红刺痛","干燥脱皮","油腻光亮","痘痘频发","暗沉色斑","细纹松弛","毛孔粗大","瘙痒"]}],"single":[{"key":"护理步骤","label":"当前护理步骤","options":["清洁","补水保湿","防晒","功效精华","去角质"]},{"key":"时段","label":"护理时段","options":["晨间","夜间"]},{"key":"季节","label":"当前季节","options":["春季","夏季","秋季","冬季"]}],"number":[{"key":"清洁频次","label":"每日洁面次数（次）","min":0,"max":5},{"key":"防晒指数","label":"日常防晒 SPF 值","min":0,"max":50},{"key":"补水频次","label":"每周补水/面膜次数（次）","min":0,"max":10},{"key":"睡眠时长","label":"每日睡眠时长（小时）","min":3,"max":12}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"肤质":["油性"],"现象":["油腻光亮"],"护理步骤":"清洁","时段":"晨间","季节":"夏季","清洁频次":4,"防晒指数":30,"补水频次":5,"睡眠时长":7}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("护肤与皮肤问题诊断专家系统", "基于 MYCIN 置信度的皮肤问题研判 · 22 条产生式规则")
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
    """facts: dict 形式的事实，如 {"现象": ["泛红刺痛"], "清洁频次": 26}"""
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
        print("🧴 护肤与皮肤问题诊断专家系统 v2.1")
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
        print("\n【护理建议】")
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
        kb_json["egg"] = "SOLCAT-SKINCARE-2K26"
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        kb_json.pop("meta", None)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose(FACT_CONFIG["demo"])
