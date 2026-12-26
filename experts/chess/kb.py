# -*- coding: UTF-8 -*-
"""
国际象棋局面诊断专家系统
==================================================
复用 SOLCAT 专家系统内核（engine/core.py）构建的领域知识库。
共 28 条产生式规则，含 1 条隐藏彩蛋规则。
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

_RULES_JSON = r'''[{"id":"CH-01","name":"开局控制中心","cf":0.93,"level":"标准方案","diag":"开局原则","advice":"开局前 10–12 步优先控制中心（e4/d4/e5/d5）、出轻子、易位王，避免过早出动重子或重复走同一子。","conds":[["局面","contains","开局"]],"priority":24,"desc":"","egg":null},{"id":"CH-02","name":"王车易位","cf":0.92,"level":"标准方案","diag":"王车易位","advice":"开局 7–10 步内完成王车易位，把王移到安全位置并激活车，易位前确保路径不受攻击。","conds":[["局面","contains","开局"],["王安全","contains","安全"]],"priority":25,"desc":"","egg":null},{"id":"CH-03","name":"被将军应对","cf":0.97,"level":"进阶方案","diag":"应将","advice":"被将军时必须应将：吃掉将军子、挡将或移王；优先选择消除威胁同时发展子力的应法。","conds":[["被将军","==","是"]],"priority":38,"desc":"","egg":null},{"id":"CH-04","name":"子力优势转化","cf":0.94,"level":"进阶方案","diag":"优势转化","advice":"子力优势时主动兑子简化局面，把优势转化为胜势；避免无谓复杂化，逼对方进入残局。","conds":[["局面","contains","中局"],["子力","contains","优势"]],"priority":30,"desc":"","egg":null},{"id":"CH-05","name":"劣势防守","cf":0.9,"level":"标准方案","diag":"劣势防守","advice":"子力劣势时避免兑子，制造复杂局面寻求反击机会，加固王翼、活跃剩余子力，等待对手犯错。","conds":[["子力","contains","劣势"]],"priority":27,"desc":"","egg":null},{"id":"CH-06","name":"残局王活动","cf":0.93,"level":"进阶方案","diag":"残局王","advice":"残局中王是进攻子力，应主动走向中心参与战斗，支持通路兵推进，但注意避免被将。","conds":[["局面","contains","残局"]],"priority":29,"desc":"","egg":null},{"id":"CH-07","name":"通路兵","cf":0.91,"level":"进阶方案","diag":"通路兵推进","advice":"识别并推进通路兵，用王和轻子护送升变；对方有对应兵时要先固定或换取。","conds":[["局面","contains","残局"],["子力差",">=",1]],"priority":28,"desc":"","egg":null},{"id":"CH-08","name":"王暴露进攻","cf":0.95,"level":"进阶方案","diag":"攻王","advice":"对方王暴露时集中子力攻击，打开线路（弃兵破防），引入 Q+R 重子，注意自身安全。","conds":[["王安全","contains","暴露"],["局面","contains","中局"]],"priority":33,"desc":"","egg":null},{"id":"CH-09","name":"叉击战术","cf":0.88,"level":"标准方案","diag":"叉击战术","advice":"用马或象同时攻击两个目标（如王后双将叉），迫使对方只能保其一，是常见得子手段。","conds":[["局面","contains","中局"]],"priority":23,"desc":"","egg":null},{"id":"CH-10","name":"牵制战术","cf":0.88,"level":"标准方案","diag":"牵制战术","advice":"用远程子（车/象/后）牵制对方子力，使其不能离开防线，配合其他子力攻击被牵制目标。","conds":[["局面","contains","中局"]],"priority":22,"desc":"","egg":null},{"id":"CH-11","name":"闪击战术","cf":0.89,"level":"进阶方案","diag":"闪击战术","advice":"移动挡在中间的子，让后面的远程子发动攻击，同时移动的子也制造威胁，双重打击。","conds":[["局面","contains","中局"],["子力","contains","均势"]],"priority":24,"desc":"","egg":null},{"id":"CH-12","name":"开局陷阱","cf":0.86,"level":"快速建议","diag":"开局陷阱","advice":"警惕快速将杀陷阱（如学者将杀），开局注意 f7/f2 弱点，出子同时兼顾王的安全。","conds":[["局面","contains","开局"],["回合","<=",10]],"priority":20,"desc":"","egg":null},{"id":"CH-13","name":"时间紧张","cf":0.85,"level":"快速建议","diag":"读秒策略","advice":"读秒阶段优先走安全、明显的着法，避免深算耗时，确保不被超时判负，简化局面。","conds":[["回合",">=",40]],"priority":18,"desc":"","egg":null},{"id":"CH-14","name":"子力均势","cf":0.84,"level":"快速建议","diag":"均势局面","advice":"均势时改善最弱子力、争夺关键点、创造Minority attack等小计划，耐心等待机会。","conds":[["子力","contains","均势"],["局面","contains","中局"]],"priority":18,"desc":"","egg":null},{"id":"CH-15","name":"兵结构","cf":0.87,"level":"标准方案","diag":"兵结构","advice":"注意兵的孤兵/叠兵/落后兵等弱点，避免无谓削弱王前兵屏障，中心兵（d/e）关系重大。","conds":[["局面","contains","中局"]],"priority":21,"desc":"","egg":null},{"id":"CH-16","name":"活跃车","cf":0.86,"level":"标准方案","diag":"车的位置","advice":"把车放到开放线或半开放线上，占领第七横线可攻击对方兵并限制敌王。","conds":[["局面","contains","中局"]],"priority":20,"desc":"","egg":null},{"id":"CH-17","name":"象的优劣","cf":0.85,"level":"快速建议","diag":"象的取舍","advice":"开放局面中双象占优，封闭局面中好象优于坏象；根据兵结构决定是否保留或兑换象。","conds":[["局面","contains","中局"]],"priority":19,"desc":"","egg":null},{"id":"CH-18","name":"升变威胁","cf":0.9,"level":"进阶方案","diag":"兵升变","advice":"残局中兵逼近底线时升变威胁巨大，需计算对方能否拦截或兑换，必要时弃子换取升变。","conds":[["局面","contains","残局"]],"priority":26,"desc":"","egg":null},{"id":"CH-19","name":"复盘习惯","cf":0.83,"level":"快速建议","diag":"复盘学习","advice":"每盘棋后用引擎复盘，标记关键失误，关注开局偏离与战术漏算，建立个人开局库。","conds":[["局面","contains","开局"]],"priority":16,"desc":"","egg":null},{"id":"CH-20","name":"弃子补偿","cf":0.87,"level":"进阶方案","diag":"弃子决策","advice":"弃子前明确补偿（攻势/主动权/兵structure），短期无补偿的弃子在高级别对局中通常不成立。","conds":[["子力差","<=",-1],["局面","contains","中局"]],"priority":23,"desc":"","egg":null},{"id":"CH-21","name":"对王技术","cf":0.92,"level":"进阶方案","diag":"对王技术","advice":"王兵残局的核心是对王（opposition）：谁掌握对王谁赢关键兵残局。逼近对方王时保持对王位置逼其让路，占住第 5/6 横线关键格后胜势已定。","conds":[["局面","contains","残局"],["子力","contains","均势"]],"priority":27,"desc":"","egg":null},{"id":"CH-22","name":"底线弱点","cf":0.85,"level":"快速建议","diag":"底线安全","advice":"王完成易位后第一横线仍是软肋，谨防底线杀；适时挺 h/g 兵开『气窗』，盯住对方后+车组合动向，易位后不要立即把王前屏障当攻击资源。","conds":[["局面","contains","中局"],["王安全","contains","安全"]],"priority":21,"desc":"","egg":null},{"id":"CH-23","name":"轻子取舍","cf":0.88,"level":"标准方案","diag":"轻子取舍","advice":"残局中马象各有所长：封闭兵链留马（跳跃灵活），开放局面留象（远程斜线）；同色格象是经典和棋资源，劣势时可主动兑成理论和棋。","conds":[["局面","contains","残局"],["子力差","<=",0]],"priority":25,"desc":"","egg":null},{"id":"CH-24","name":"求和策略","cf":0.91,"level":"进阶方案","diag":"求和策略","advice":"劣势残局的求和三资源：长将、同色格象或堡垒（fortress）、兑光重子进入理论和棋；防守时子力贴身护卫王前，尽量减少对方的进攻面。","conds":[["局面","contains","残局"],["子力","contains","劣势"]],"priority":26,"desc":"","egg":null},{"id":"CH-25","name":"后早出风险","cf":0.84,"level":"快速建议","diag":"后早出风险","advice":"开局过早出动后易被轻子追击浪费步数并暴露目标；对方后早出时正常出轻子顺带攻击其后即可赚得 tempo，不要贸然弃子强攻。","conds":[["局面","contains","开局"],["回合","<=",6]],"priority":21,"desc":"","egg":null},{"id":"CH-26","name":"兵突破","cf":0.83,"level":"快速建议","diag":"兵突破","advice":"僵持局面寻找兵突破（breakthrough）：挺进 d4-d5 或 f4-f5 撬动对方阵型，兑掉关键防守子后打开线路；突破前先算清对方是否握有反突破。","conds":[["局面","contains","中局"],["子力","contains","均势"]],"priority":19,"desc":"","egg":null},{"id":"CH-27","name":"杀王技术","cf":0.93,"level":"进阶方案","diag":"杀王技术","advice":"多子优势残局按『限制、逼近、收割』三步走：双车阶梯杀、后+车杀网都是必会套路；注意 50 步规则与逼和陷阱，一步缓着就可能丢掉胜局。","conds":[["局面","contains","残局"],["子力","contains","优势"]],"priority":30,"desc":"","egg":null},{"id":"CH-28","name":"残局王的活性与中心推进","cf":0.9,"level":"标准方案","diag":"残局激活己方王参与战斗","advice":"进入少子残局后王不再仅是被保护对象而是强力战斗子力：立即将王向棋盘中心 e4/d4/e5/d5 推进，协助兵群突破与抢占关键格。","conds":[["局面","contains","残局"],["回合",">=",35],["被将军","==","否"]],"priority":24,"desc":"","egg":null},{"id":"CH-29","name":"开局未易位王居中受攻警示","cf":0.91,"level":"进阶方案","diag":"开局王滞留中心线遭敞开线攻杀风险","advice":"中心线已开放而己方王仍暴露在初始格且未易位时极易遭车/后中路打击：暂停边缘捉兵，优先一步完成王车易位或挡住开放线。","conds":[["局面","contains","开局"],["王安全","contains","暴露"],["回合",">=",8]],"priority":28,"desc":"","egg":null},{"id":"CH-30","name":"大劣势子力差距谋求和棋牵制","cf":0.87,"level":"标准方案","diag":"子力严重落后寻求长将/无子可动逼和","advice":"子力差 <=-3 时常规交换等同加速失利：保留皇后或活跃轻子配合对方弱王制造长将威胁，或清理兵线构建封闭堡垒逼和。","conds":[["子力差","<=",-3],["子力","contains","劣势"]],"priority":25,"desc":"","egg":null},{"id":"CH-31","name":"中局优势转化兼王暴露先手防御","cf":0.93,"level":"进阶方案","diag":"优势局面王安全隐患先手兑子消解","advice":"【二阶推导】中局虽然子力占优但王翼暴露时，最忌贪吃边兵给对手反击机会：优先用多余子力主动兑掉对方最活跃的进攻大子（皇后/车），化繁为简转入胜势残局。","conds":[["诊断:优势转化","==","优势转化"],["王安全","contains","暴露"]],"priority":31,"desc":"二阶推理","egg":null},{"id":"CH-32","name":"残局优势叠加杀王推进闭环","cf":0.94,"level":"进阶方案","diag":"优势残局制造通路兵与双车/王协同将杀","advice":"【三阶推导】残局子力占优且己方王安全时，把优势兵转化为通路兵（Passed Pawn）逼迫对方子力看守，同时利用车与王协同压缩对手王活动格完成收官。","conds":[["诊断:杀王技术","==","杀王技术"],["子力差",">=",3]],"priority":32,"desc":"三阶推理","egg":null},{"id":"CH-EGG","name":"SOLCAT 将杀（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT将杀（传说级）","advice":"恭喜解锁隐藏将杀： SOLCAT 将军 —— 人生如棋，落子无悔；真正的对手，永远是昨天的自己。","conds":[["关键词","contains","solcat将杀"]],"priority":999,"desc":"隐藏彩蛋：输入 solcat将杀 触发","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 将杀 —— 棋局千变万化，唯一不变的是热爱思考的心。"}]'''
_FACTS_JSON = r'''{"multi":[{"key":"局面","label":"当前局面阶段","options":["开局","中局","残局"]},{"key":"子力","label":"子力对比","options":["优势","均势","劣势"]},{"key":"王安全","label":"王的安全","options":["安全","暴露"]}],"single":[{"key":"走子方","label":"当前走子方","options":["白方","黑方"]},{"key":"被将军","label":"是否被将军","options":["是","否"]}],"number":[{"key":"回合","label":"回合数","min":1,"max":80},{"key":"子力差","label":"子力差（正=我方多）","min":-9,"max":9}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"局面":["开局"],"子力":["均势"],"王安全":["安全"],"走子方":"白方","被将军":"否","回合":5,"子力差":0}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("国际象棋局面诊断专家系统", "基于 MYCIN 置信度的局面评估推理 · 28 条产生式规则")
    kb.version = "2.2"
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
    """facts: dict 形式的事实，如 {"症状": ["发烧", "咳嗽"], "体温": 39}"""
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
        print("♟️ 国际象棋局面诊断专家系统 v%s" % kb.version)
        print("=" * 62)
        print("输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【局面评估】")
        if egg:
            print("  ★ " + egg.value)
        elif primary:
            print("  • %s  置信度 %.1f%%" % (primary.value, primary.cf * 100))
        else:
            print("  (证据不足，未得到结论)")
        if level:
            print("  ◆ 行棋等级: %s" % level.value)
        if len(cands) > 1:
            print("\n【候选结论】")
            for name, cf in cands:
                print("  - %-24s %6.1f%%  %s" % (name, cf * 100, "#" * int(cf * 30)))
        print("\n【行棋建议】")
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
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose({'局面': ['开局'], '子力': ['均势'], '王安全': ['安全'], '走子方': '白方', '被将军': '否', '回合': 5, '子力差': 0})
