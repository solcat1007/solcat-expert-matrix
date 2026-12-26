# -*- coding: UTF-8 -*-
"""
音乐学习诊断专家系统
==================================================
复用 SOLCAT 专家系统内核（engine/core.py）构建的领域知识库。
共 31 条产生式规则（30 条领域规则 + 1 条隐藏彩蛋规则）。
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

_RULES_JSON = r'''[{"id":"MU-01","name":"成人零基础吉他入门","cf":0.92,"level":"标准方案","diag":"吉他入门路径","advice":"成人零基础建议从民谣吉他入手：先练和弦转换（C/G/Em/Am），每天 15 分钟爬格子 + 一首简单弹唱，2 周内完成第一首歌。","conds":[["乐器","contains","吉他"],["基础","==","零基础"]],"priority":22,"desc":"","egg":null},{"id":"MU-02","name":"儿童钢琴启蒙","cf":0.94,"level":"进阶方案","diag":"儿童钢琴启蒙","advice":"6 岁前以兴趣与手型为主，用拜厄/汤普森启蒙，单次练习 15–20 分钟，重视识谱与节奏感，避免过早追求考级。","conds":[["乐器","contains","钢琴"],["年龄","<=",10]],"priority":30,"desc":"","egg":null},{"id":"MU-03","name":"成人钢琴速成","cf":0.88,"level":"标准方案","diag":"成人钢琴学习","advice":"成人理解力强但手型定型，建议从599/拜厄起步，重点练 Bach 小前奏曲等短曲，每天 30 分钟分手慢练。","conds":[["乐器","contains","钢琴"],["基础","==","零基础"]],"priority":24,"desc":"","egg":null},{"id":"MU-04","name":"声乐气息训练","cf":0.9,"level":"进阶方案","diag":"声乐气息","advice":"先练腹式呼吸与气息支撑（吹蜡烛/数拍练习），再练唇颤音打 bases，避免用喉咙喊唱，每天 10 分钟热身。","conds":[["目标","contains","唱歌"],["基础","==","零基础"]],"priority":26,"desc":"","egg":null},{"id":"MU-05","name":"乐理薄弱补齐","cf":0.93,"level":"进阶方案","diag":"乐理系统学习","advice":"建议按音程→音阶→和弦→调式→曲式顺序补乐理，配合听觉训练，用《基本乐理》类教材每周 2 次。","conds":[["目标","contains","乐理进阶"]],"priority":28,"desc":"","egg":null},{"id":"MU-06","name":"爵士即兴入门","cf":0.91,"level":"进阶方案","diag":"爵士即兴","advice":"先掌握 12 小节布鲁斯和 II-V-I 进行，背熟音阶与和弦音，从模仿大师乐句开始即兴，重视 Swing 节奏感。","conds":[["风格","contains","爵士"],["基础","==","中级"]],"priority":27,"desc":"","egg":null},{"id":"MU-07","name":"作曲编曲入门","cf":0.89,"level":"标准方案","diag":"作曲编曲","advice":"先学旋律写作与四部和声基础，用 DAW（如 GarageBand）做小样，从 8 小节动机发展练起，多听多拆解喜欢的作品。","conds":[["目标","contains","作曲编曲"]],"priority":25,"desc":"","egg":null},{"id":"MU-08","name":"乐队配合","cf":0.86,"level":"快速建议","diag":"乐队排练","advice":"先各自练熟声部再合排，用节拍器统一速度，鼓手稳定节奏是核心，排练录音回放找问题，学会 listening 与让位。","conds":[["目标","contains","组乐队"]],"priority":20,"desc":"","egg":null},{"id":"MU-09","name":"古典进阶练习","cf":0.92,"level":"进阶方案","diag":"古典进阶","advice":"中级以上建议针对性练练习曲（车尔尼/莫什科夫斯基）+ 复调（巴赫）+ 奏鸣曲，慢练分手、分段攻克难点。","conds":[["风格","contains","古典"],["练习年限",">=",3]],"priority":29,"desc":"","egg":null},{"id":"MU-10","name":"每日时间不足","cf":0.85,"level":"快速建议","diag":"碎片化练习","advice":"时间少时优先保证高频有效的短练习：每天 15 分钟专注攻克一个难点，比周末突击 2 小时更有效。","conds":[["每日时长","==","少于30分钟"]],"priority":19,"desc":"","egg":null},{"id":"MU-11","name":"小提琴入门","cf":0.88,"level":"标准方案","diag":"小提琴学习","advice":"小提琴入门重在持琴姿势与运弓，建议找老师纠正手型，从《开塞》练习曲起步，每天空弦运弓 5 分钟打基础。","conds":[["乐器","contains","小提琴"],["基础","==","零基础"]],"priority":23,"desc":"","egg":null},{"id":"MU-12","name":"架子鼓节奏","cf":0.87,"level":"标准方案","diag":"架子鼓学习","advice":"从基本功（单跳/双跳/复合跳）与节拍器慢练开始，先掌握 Rock 与 Funk 基本节奏型，重视四肢协调与稳定。","conds":[["乐器","contains","架子鼓"]],"priority":22,"desc":"","egg":null},{"id":"MU-13","name":"古筝入门","cf":0.86,"level":"标准方案","diag":"古筝学习","advice":"先练右手托抹挑勾的基本指法与左手按滑揉，从《渔舟唱晚》等传统曲入手，注意坐姿与义甲佩戴。","conds":[["乐器","contains","古筝"]],"priority":21,"desc":"","egg":null},{"id":"MU-14","name":"摇滚吉他","cf":0.88,"level":"标准方案","diag":"摇滚吉他","advice":"先掌握强力和弦（Power Chord）与五声音阶，练 distortion 下的闷音与推弦，多扒带练习经典 riff。","conds":[["乐器","contains","吉他"],["风格","contains","摇滚"]],"priority":24,"desc":"","egg":null},{"id":"MU-15","name":"民谣弹唱","cf":0.9,"level":"标准方案","diag":"民谣弹唱","advice":"掌握 C/G/Am/Em/F 等常用和弦的分解与扫弦节奏，先练 4 和弦循环歌曲，注意右手节奏型与左手转换同步。","conds":[["乐器","contains","吉他"],["风格","contains","民谣"]],"priority":25,"desc":"","egg":null},{"id":"MU-16","name":"音乐欣赏训练","cf":0.84,"level":"快速建议","diag":"音乐欣赏","advice":"主动聆听：关注旋律/和声/节奏/音色四个层次，每首曲子听 3 遍（整体→配器→细节），做听感笔记。","conds":[["目标","contains","音乐欣赏"]],"priority":18,"desc":"","egg":null},{"id":"MU-17","name":"视奏能力","cf":0.87,"level":"进阶方案","diag":"视奏训练","advice":"每天用新谱视奏 10 分钟，眼睛提前看一小节，先在脑中预演音高节奏，宁可慢也不要停顿。","conds":[["基础","==","中级"]],"priority":22,"desc":"","egg":null},{"id":"MU-18","name":"练耳听力","cf":0.88,"level":"进阶方案","diag":"练耳训练","advice":"用手机 App 做音程/和弦听辨，每天 10 分钟，先辨单音再辨和弦性质，坚持 3 个月会有明显提升。","conds":[["目标","contains","乐理进阶"],["每日时长","==","30-60分钟"]],"priority":23,"desc":"","egg":null},{"id":"MU-19","name":"电子音乐制作","cf":0.86,"level":"标准方案","diag":"电子音乐制作","advice":"从 DAW 基础操作、音色设计（合成器 ADSR）与鼓组编排入手，先做 4 小节 loop，逐步学混音与自动化。","conds":[["风格","contains","电子"],["目标","contains","作曲编曲"]],"priority":22,"desc":"","egg":null},{"id":"MU-20","name":"长期坚持策略","cf":0.85,"level":"快速建议","diag":"练习习惯养成","advice":"固定每天同一时段练习，用打卡记录，设定 2 周小目标，选自己真正喜欢的曲子保持动力。","conds":[["每日时长","==","30-60分钟"]],"priority":18,"desc":"","egg":null},{"id":"MU-21","name":"钢琴手腕疼痛与姿势纠正","cf":0.91,"level":"进阶方案","diag":"手腕姿势与放松调整","advice":"手腕或前臂持续酸痛多因琴凳偏高、手腕塌陷或长时间高强度练习：调整坐姿使前臂与键盘平行、手腕保持自然平直，每练 20–30 分钟起身活动；疼痛持续应暂停并咨询老师或康复科，避免带伤硬练。","conds":[["乐器","contains","钢琴"],["关键词","contains","手腕疼"]],"priority":31,"desc":"","egg":null},{"id":"MU-22","name":"节奏不稳与节拍器训练","cf":0.87,"level":"标准方案","diag":"节奏稳定训练","advice":"节奏忽快忽慢时，用节拍器从慢速（♩=60）起步：先拍手数拍再上乐器，重点练附点、切分与弱起，录音回听比对是否抢拍或拖拍，稳定后再逐步提速。","conds":[["基础","==","初级"],["每日时长","==","30-60分钟"]],"priority":24,"desc":"","egg":null},{"id":"MU-23","name":"声乐换声区与高音突破","cf":0.9,"level":"进阶方案","diag":"换声区与高音训练","advice":"高音上不去常是喉位过高、气息断层：用「哼鸣→唇颤音→母音过渡」练混声，保持气息连续与共鸣位置统一，避免硬喊；每天 10 分钟轻声练习并录音复盘。","conds":[["目标","contains","唱歌"],["基础","==","中级"]],"priority":29,"desc":"","egg":null},{"id":"MU-24","name":"钢琴双手协调与识谱","cf":0.89,"level":"标准方案","diag":"双手协调与识谱训练","advice":"先左右手分开练熟再合手：从 2 小节慢速对位开始，边弹边唱谱巩固音高，遵循「先慢后快、先分后合」，切忌一上来就整首快速弹奏。","conds":[["乐器","contains","钢琴"],["基础","==","初级"]],"priority":26,"desc":"","egg":null},{"id":"MU-25","name":"舞台表演与演出焦虑","cf":0.86,"level":"快速建议","diag":"舞台表现与心理调适","advice":"演出前做 3 轮完整模拟跑台与深呼吸放松，把注意力放在音乐表达而非技巧失误，准备 1–2 处容错衔接点；适度紧张是正常唤醒，演后复盘只聚焦可改进项。","conds":[["基础","==","高级"]],"priority":20,"desc":"","egg":null},{"id":"MU-26","name":"高频民谣弹唱节奏与换弦巩固","cf":0.91,"level":"进阶方案","diag":"民谣弹唱强化训练","advice":"【二阶推导】具备每天 1 小时以上充裕练习时长且专注民谣弹唱时：加入切音、拍弦与转位和弦进阶伴奏型，逐小节跟鼓机录干声纠偏时值。","conds":[["诊断:民谣弹唱","==","民谣弹唱"],["每日时长","==","1小时以上"]],"priority":32,"desc":"二阶推理","egg":null},{"id":"MU-27","name":"古典钢琴多声部与音乐表现力深化","cf":0.93,"level":"进阶方案","diag":"古典钢琴复调精修","advice":"【二阶推导】已有 3 年以上古典基础主攻钢琴时：对巴赫复调采用分声部独立背谱与音量分层，重点训练踏板层次、渐强张力与乐句呼吸感。","conds":[["诊断:古典进阶","==","古典进阶"],["乐器","contains","钢琴"]],"priority":33,"desc":"二阶推理","egg":null},{"id":"MU-28","name":"架子鼓律动与节拍器时值微调","cf":0.89,"level":"标准方案","diag":"架子鼓律动强化","advice":"中等时长练习架子鼓时，每组练前 10 分钟专注重音移位与踩镲开合控制，用节拍器静音小节（Gap Click）检验内在稳定度。","conds":[["乐器","contains","架子鼓"],["每日时长","==","30-60分钟"]],"priority":26,"desc":"","egg":null},{"id":"MU-29","name":"流行吉他音阶与指弹过渡","cf":0.88,"level":"标准方案","diag":"流行吉他指弹过渡","advice":"从基础扫弦向流行指弹过渡：集中攻克大横按耐力、右手轮指拨弦与旋律线突出（拇指低音稳拍+无名指高音点缀）。","conds":[["乐器","contains","吉他"],["风格","contains","流行"],["基础","==","初级"]],"priority":25,"desc":"","egg":null},{"id":"MU-30","name":"熟龄成人零基础兴趣启蒙","cf":0.87,"level":"快速建议","diag":"熟龄成人音乐启蒙","advice":"40 岁以上零基础学习不必苛求机械手速，以音准、简单旋律悦耳感与关节适度舒展为先，选经典怀旧曲目简化版保持长期愉悦感。","conds":[["基础","==","零基础"],["年龄",">=",40]],"priority":24,"desc":"","egg":null},{"id":"MU-EGG","name":"SOLCAT 旋律（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT旋律（传说级）","advice":"恭喜解锁隐藏旋律：生活不止眼前的练习曲，还有诗和远方的即兴。愿你永远为音乐心动。","conds":[["关键词","contains","solcat旋律"]],"priority":999,"desc":"隐藏彩蛋：输入 solcat旋律 触发","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 旋律 —— 音乐是时间的艺术，练习是给未来的自己写的信。"}]'''
_FACTS_JSON = r'''{"multi":[{"key":"目标","label":"学习目标（可多选）","options":["学乐器","乐理进阶","作曲编曲","音乐欣赏","唱歌","组乐队"]},{"key":"乐器","label":"感兴趣乐器（可多选）","options":["钢琴","吉他","小提琴","架子鼓","声乐","古筝"]},{"key":"风格","label":"偏好风格（可多选）","options":["古典","流行","爵士","摇滚","民谣","电子"]}],"single":[{"key":"基础","label":"当前基础","options":["零基础","初级","中级","高级"]},{"key":"每日时长","label":"每日可练习时长","options":["少于30分钟","30-60分钟","1小时以上"]}],"number":[{"key":"年龄","label":"年龄（岁）","min":5,"max":80},{"key":"练习年限","label":"已有练习年限","min":0,"max":30}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"目标":["学乐器","音乐欣赏"],"乐器":["吉他"],"风格":["民谣"],"基础":"零基础","每日时长":"30-60分钟","年龄":22,"练习年限":0}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("音乐学习诊断专家系统", "基于 MYCIN 置信度的音乐学习路径推理 · 31 条产生式规则")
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
        print("🎵 音乐学习诊断专家系统 v2.2")
        print("=" * 62)
        print("输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【学习方案】")
        if egg:
            print("  ★ " + egg.value)
        elif primary:
            print("  • %s  置信度 %.1f%%" % (primary.value, primary.cf * 100))
        else:
            print("  (证据不足，未得到结论)")
        if level:
            print("  ◆ 练习等级: %s" % level.value)
        if len(cands) > 1:
            print("\n【候选结论】")
            for name, cf in cands:
                print("  - %-24s %6.1f%%  %s" % (name, cf * 100, "#" * int(cf * 30)))
        print("\n【练习建议】")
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
        diagnose({'目标': ['学乐器', '音乐欣赏'], '乐器': ['吉他'], '风格': ['民谣'], '基础': '零基础', '每日时长': '30-60分钟', '年龄': 22, '练习年限': 0})
