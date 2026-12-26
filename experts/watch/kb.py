# -*- coding: UTF-8 -*-
"""腕表选购与养护诊断专家系统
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

_RULES_JSON = r'''[{"id":"WT-01","name":"潜水通勤防水","cf":0.92,"level":"进阶方案","diag":"潜水级防水腕表","advice":"日常通勤又常接触水，建议选 100m 以上防水、螺旋表冠的潜水表：200m 防水可游泳浮潜，但热水澡、桑拿的高温会加速防水胶圈老化，务必避开；每年做一次防水测试更稳妥。","conds":[["佩戴场景","contains","通勤"],["防水需求","==","高"]],"priority":30,"desc":"","egg":null},{"id":"WT-02","name":"正装简约机械","cf":0.93,"level":"进阶方案","diag":"正装简约机械表","advice":"正式场合宜选表径 36–39mm、厚度薄、无外露日历放大窗的简约机械表，配皮质表带更显克制：三针自动或手动上链都体面，避免运动感强的陶瓷圈与夜光堆料。","conds":[["佩戴场景","contains","正装"],["表盘风格","==","简约"]],"priority":29,"desc":"","egg":null},{"id":"WT-03","name":"运动耐造石英","cf":0.9,"level":"标准方案","diag":"运动耐造石英表","advice":"高强度运动场景下 quartz 石英机芯抗震、免上链、走时稳定，比机械表更省心：选树脂/橡胶表带 + 矿物玻璃，磕碰不心疼；夜光指针方便夜间读数。","conds":[["佩戴场景","contains","运动"],["机芯类型","==","石英"]],"priority":28,"desc":"","egg":null},{"id":"WT-04","name":"商务自动机械","cf":0.91,"level":"进阶方案","diag":"商务自动机械表","advice":"日常商务佩戴优先自动机械机芯：通勤佩戴量足够维持动力储存，免电池、有机械美感；选 40mm 左右、精钢链带、带日历窗的款式兼顾专业与百搭。","conds":[["佩戴场景","contains","商务"],["机芯类型","==","自动机械"]],"priority":27,"desc":"","egg":null},{"id":"WT-05","name":"入门预算石英","cf":0.88,"level":"快速建议","diag":"入门高性价比石英表","advice":"预算有限时石英表是理性选择：同价位走时比机械表更准、维护成本低，精钢壳带耐用；把钱花在表带质感与保修服务上，比追求'机械'噱头更实际。","conds":[["预算档位","==","入门"],["机芯类型","==","石英"]],"priority":26,"desc":"","egg":null},{"id":"WT-06","name":"高端机械收藏","cf":0.9,"level":"进阶方案","diag":"高端机械收藏表","advice":"高预算追求工艺与保值时，优先选品牌主力复杂款或经典设计：关注机芯打磨、贵金属材质与限量编号，保留全套附件（保卡/表盒）对二手保值至关重要。","conds":[["预算档位","==","高端"],["机芯类型","==","机械"]],"priority":25,"desc":"","egg":null},{"id":"WT-07","name":"小腕细表径","cf":0.89,"level":"标准方案","diag":"小表径适配款","advice":"腕围偏细（16cm 以下）建议表径控制在 36–38mm，表耳不宜过长，避免表盘'压手'外溢；薄款皮带表视觉更贴合，试戴时确认表壳不超出腕骨两侧。","conds":[["表径","<=",38],["腕围","<=",16]],"priority":24,"desc":"","egg":null},{"id":"WT-08","name":"大腕大表径","cf":0.88,"level":"标准方案","diag":"大表径运动款","advice":"手腕较粗（18cm 以上）可选 42mm 及以上表径，气场更足：运动潜水表、计时码表的大表盘比例协调；但需确认表耳长度与腕宽匹配，避免头重脚轻。","conds":[["表径",">=",42],["佩戴场景","contains","运动"]],"priority":23,"desc":"","egg":null},{"id":"WT-09","name":"潜水表防水","cf":0.94,"level":"进阶方案","diag":"潜水表（高防水）","advice":"防水 200 米以上、带旋转表圈与夜光刻度才算真潜水表：选表时认准旋入式表冠；潜水后及时用淡水冲洗盐分，每 1–2 年做一次防水测试，切勿戴表洗热水澡或蒸桑拿。","conds":[["防水需求","==","高"],["佩戴场景","contains","潜水"]],"priority":22,"desc":"","egg":null},{"id":"WT-10","name":"日常通勤百搭","cf":0.9,"level":"快速建议","diag":"通勤百搭机械表","advice":"日常通勤首选 38–40mm、精钢链带、简约三针的自动机械表：防水 50 米应付洗手雨淋足够，耐用不挑穿搭；备一条替换钢带或皮带可按场合快速切换。","conds":[["佩戴场景","contains","通勤"],["表带材质","==","精钢"]],"priority":21,"desc":"","egg":null},{"id":"WT-11","name":"正装薄表","cf":0.89,"level":"标准方案","diag":"正装超薄表","advice":"正装场合宜选厚度 10mm 以内、表径 36–38mm、皮质表带的简约腕表：能轻松收进衬衫袖口，太厚或运动感强的表会破坏正装线条；颜色以黑/棕皮带配银白盘最稳妥。","conds":[["佩戴场景","contains","正装"],["表带材质","==","皮革"]],"priority":20,"desc":"","egg":null},{"id":"WT-12","name":"机械日差偏快","cf":0.91,"level":"进阶方案","diag":"机械表走时偏快（受磁/位置误差）","advice":"机械表日快 30 秒以上多为受磁或位置误差：先用消磁器消磁，再检查是否长期单一姿势放置（可配摇表器）；仍偏快则送检调校摆轮，日常远离音箱、磁扣包等磁场源。","conds":[["机芯类型","==","机械"],["日误差秒",">=",30]],"priority":19,"desc":"","egg":null},{"id":"WT-13","name":"机械日差偏慢","cf":0.9,"level":"进阶方案","diag":"机械表走时偏慢（动力不足/需保养）","advice":"机械表日慢超过 30 秒常见于动力储存不足或机芯缺油：自动表先保证每天佩戴 8 小时以上或手动上满链观察；若仍偏慢，多半需要 3–5 年一次的清洗保养。","conds":[["机芯类型","==","机械"],["日误差秒","<=",-30]],"priority":18,"desc":"","egg":null},{"id":"WT-14","name":"石英省心智选","cf":0.88,"level":"快速建议","diag":"石英表（精准免维护）","advice":"追求精准省心首选石英表：日差通常在 ±1 秒内，几年换一次电池即可；注意电量耗尽要及时取出电池，避免漏液腐蚀机芯，长期不戴建议取出电池存放。","conds":[["机芯类型","==","石英"],["佩戴场景","contains","通勤"]],"priority":17,"desc":"","egg":null},{"id":"WT-15","name":"预算入门钢带","cf":0.85,"level":"快速建议","diag":"入门耐用石英/机械表","advice":"入门预算优先选精钢链带、矿物玻璃的石英或基础机械表：耐用、维修便宜、二手也好出手；把预算花在机芯稳定与做工上，而非花哨功能或镀金层。","conds":[["预算档位","==","入门"],["表带材质","==","精钢"]],"priority":16,"desc":"","egg":null},{"id":"WT-16","name":"高端保值收藏","cf":0.86,"level":"进阶方案","diag":"高端保值收藏表","advice":"高端预算若考虑保值，优先选经典款、热门品牌与公认机芯，保留全套包装保卡：限量与复杂功能未必保值，相对而言精钢款、无障碍经典设计二手流通性更好；购表认准正规渠道。","conds":[["预算档位","==","高端"],["购买目的","contains","收藏保值"]],"priority":15,"desc":"","egg":null},{"id":"WT-17","name":"皮带怕水","cf":0.87,"level":"标准方案","diag":"皮质表带遇水易损","advice":"皮质表带怕汗怕水，长期接触会发硬、发臭、开线：夏季或运动出汗多时换钢带/橡胶带，皮带沾水后及时阴干并涂皮革护理油，避免暴晒与浸泡。","conds":[["表带材质","==","皮革"],["佩戴场景","contains","运动"]],"priority":14,"desc":"","egg":null},{"id":"WT-18","name":"防水切勿热水","cf":0.92,"level":"进阶方案","diag":"热水澡/桑拿致进水起雾","advice":"防水表也怕热：热水澡、桑拿、温泉的高温会使防水胶圈老化、表内空气膨胀后冷却形成负压进水起雾；一旦镜面起雾尽快送修烘干并检测防水，别用吹风机猛烤。","conds":[["防水需求","==","高"],["保养误区","contains","戴表洗热水澡"]],"priority":13,"desc":"","egg":null},{"id":"WT-19","name":"旋入表冠防水","cf":0.86,"level":"快速建议","diag":"防水失效（表冠未旋紧）","advice":"很多'进水'其实是表冠没旋紧或未旋入：调完时间后务必把旋入式表冠顺时针压紧；防水深度是静态实验室值，动态游泳、潜水都要求定期保养胶圈。","conds":[["保养误区","contains","表冠未旋紧"]],"priority":12,"desc":"","egg":null},{"id":"WT-20","name":"自动表停走","cf":0.88,"level":"标准方案","diag":"自动机械表停走（上链不足）","advice":"自动表放着不动 1–2 天停走属正常：靠手臂摆动上链，久坐或佩戴时间不足会动力枯竭；补戴 8 小时或用摇表器即可恢复，长期不戴建议每月手动上链一次。","conds":[["机芯类型","==","机械"],["佩戴场景","contains","久坐办公"]],"priority":11,"desc":"","egg":null},{"id":"WT-21","name":"夜光潜水读数","cf":0.85,"level":"标准方案","diag":"夜光潜水表（低光可读）","advice":"潜水与夜间读时依赖夜光涂层与陶瓷旋转表圈：选表确认指针与刻度夜光均匀、表圈单向旋转防滑转；夜光会随时间衰减，长期强光照射反而加速老化。","conds":[["佩戴场景","contains","潜水"],["购买目的","contains","夜间读时"]],"priority":10,"desc":"","egg":null},{"id":"WT-22","name":"高端收藏机械表防潮防磁养护","cf":0.9,"level":"进阶方案","diag":"高端机械收藏腕表恒湿防磁与定期洗油方案","advice":"高端收藏向机械表切忌长期置入高湿或强磁环境：独立存放于干燥防磁表盒，每 4–5 年送官方或资深独立制表师保养洗油一次以防表油干涸磨损轮系。","conds":[["机芯类型","==","机械"],["购买目的","contains","收藏保值"],["预算档位","==","高端"]],"priority":26,"desc":"","egg":null},{"id":"WT-23","name":"大表径匹配细腕围佩戴警告","cf":0.85,"level":"快速建议","diag":"表径超过44mm易出现表耳悬空不贴合","advice":"44mm 以上大表径腕表在常规亚洲腕围上极易出现表耳越出腕骨边缘导致佩戴晃动：选表重点关注「表耳到表耳长度（Lug-to-Lug ≤ 48mm）」而不仅看表径。","conds":[["表径",">=",44],["佩戴场景","contains","正装"]],"priority":23,"desc":"","egg":null},{"id":"WT-24","name":"光动能腕表长期遮光亏电停走","cf":0.88,"level":"快速建议","diag":"光动能/太阳能表长期暗处存放致电容亏电","advice":"光动能石英表并非永久免维护：若长期放入抽屉无光照射会进入低电偷停（秒针每 2 秒跳一次）：置于窗口散射自然光下充电 1–2 天即可恢复，切忌高温暴晒直烤表盘。","conds":[["机芯类型","==","光动能"],["保养误区","contains","长期不戴不上链"]],"priority":24,"desc":"","egg":null},{"id":"WT-25","name":"机械表受磁走快与停走误区叠查","cf":0.92,"level":"进阶方案","diag":"机械表游丝受磁粘连致日差大幅偏快预警","advice":"【二阶推导】机械表经常接触手机/平板磁吸/笔记本电脑音响极易导致游丝受磁粘连，表现为日误差突然暴增 +20 秒以上：先远离强磁源并用手机指南针测磁化，送修使用专业消磁仪 10 秒即可恢复。","conds":[["保养误区","contains","经常接触磁场"],["日误差秒",">=",20]],"priority":31,"desc":"二阶推理","egg":null},{"id":"WT-26","name":"高端潜水表表冠未旋紧涉水进水急救","cf":0.96,"level":"进阶方案","diag":"未旋紧把头下水致表壳进水起雾紧急止损","advice":"【三阶推导】潜水级腕表虽标称高防水，但一旦表冠未旋紧状态下下水或洗热水澡极易因水压/水蒸气渗入导致盘面起雾锈蚀机芯：切勿用吹风机热风直吹（会烧坏防水圈），立即送售后开盖烘干除湿防生锈。","conds":[["诊断:潜水级防水腕表","==","潜水级防水腕表"],["保养误区","contains","表冠未旋紧"]],"priority":34,"desc":"三阶推理","egg":null},{"id":"WT-EGG","name":"SOLCAT 制表师（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT制表师（传说级）","advice":"恭喜解锁隐藏工坊：SOLCAT 制表心法 —— 机芯为魂，防水为骨，表径合腕为度；戴表先看场合，养表先避水磁，好表不在贵，合拍最相宜。","conds":[["关键词","contains","solcat钟表匠"]],"priority":999,"desc":"","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 制表师 —— 每一枚腕表，都是戴在手腕上的时间哲学。"}]'''

_FACTS_JSON = r'''{"multi":[{"key":"佩戴场景","label":"佩戴场景（可多选）","options":["通勤","正装","运动","潜水","久坐办公"]},{"key":"购买目的","label":"购买目的（可多选）","options":["收藏保值","日常百搭","夜间读时","送礼"]},{"key":"保养误区","label":"保养习惯 / 误区（可多选）","options":["戴表洗热水澡","表冠未旋紧","长期不戴不上链","经常接触磁场"]}],"single":[{"key":"机芯类型","label":"机芯类型","options":["机械","石英","光动能"]},{"key":"防水需求","label":"防水需求","options":["高","日常","低"]},{"key":"表带材质","label":"表带材质","options":["精钢","皮革","橡胶","钛金属"]},{"key":"预算档位","label":"预算档位","options":["入门","中端","高端"]}],"number":[{"key":"表径","label":"期望表径（mm）","min":30,"max":48},{"key":"日误差秒","label":"实测日误差（秒/天，负数偏慢）","min":-120,"max":120}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"佩戴场景":["潜水"],"购买目的":["夜间读时"],"机芯类型":"机械","防水需求":"高","表带材质":"橡胶","预算档位":"中端","表径":42,"日误差秒":5}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("腕表选购与养护诊断专家系统", "基于 MYCIN 置信度的选表与养护研判 · 22 条产生式规则")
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
        print("⌚ 腕表选购与养护诊断专家系统 v2.1")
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
        print("\n【选表养护建议】")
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
        kb_json["egg"] = "SOLCAT-WATCH-2K26"
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        kb_json.pop("meta", None)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose(FACT_CONFIG["demo"])
