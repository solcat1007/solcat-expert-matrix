# -*- coding: UTF-8 -*-
"""
外语学习诊断专家系统
==================================================
复用 SOLCAT 专家系统内核（engine/core.py）构建的领域知识库。
共 21 条产生式规则，含 1 条隐藏彩蛋规则。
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

_RULES_JSON = r'''[{"id":"LA-01","name":"英语零基础起步","cf":0.92,"level":"标准方案","diag":"英语入门路径","advice":"零基础先掌握音标与自然拼读，用高频 1000 词 + 简单语法（时态/句型）打底，每天 20 分钟听力磨耳朵。","conds":[["目标语言","contains","英语"],["水平","==","零基础"]],"priority":22,"desc":"","egg":null},{"id":"LA-02","name":"日语五十音","cf":0.94,"level":"标准方案","diag":"日语入门","advice":"先攻克五十音图（平假名/片假名），配合《新编日语》或 App，注意发音与书写，再进入基础语法。","conds":[["目标语言","contains","日语"],["水平","==","零基础"]],"priority":24,"desc":"","egg":null},{"id":"LA-03","name":"应试考证","cf":0.93,"level":"进阶方案","diag":"考证备考","advice":"明确考试题型与词汇大纲，制定倒推计划，真题为主、模拟为辅，每周一次模考复盘错题。","conds":[["目的","contains","应试考证"]],"priority":28,"desc":"","egg":null},{"id":"LA-04","name":"职场英语","cf":0.91,"level":"进阶方案","diag":"职场英语","advice":"聚焦行业词汇与场景表达（邮件/会议/汇报），用影子跟读练口语流利度，准备 30 秒自我介绍。","conds":[["目的","contains","职场工作"],["目标语言","contains","英语"]],"priority":26,"desc":"","egg":null},{"id":"LA-05","name":"听力薄弱","cf":0.92,"level":"进阶方案","diag":"听力突破","advice":"采用精听（逐句听写）+ 泛听结合，从慢速材料起步，每天 15 分钟，注意连读弱读等语音现象。","conds":[["弱项","contains","听力"]],"priority":27,"desc":"","egg":null},{"id":"LA-06","name":"口语开口","cf":0.9,"level":"进阶方案","diag":"口语突破","advice":"用影子跟读 + 自言自语复述练口型，找语伴或语言交换 App 每周实战 2 次，不要怕犯错。","conds":[["弱项","contains","口语"]],"priority":25,"desc":"","egg":null},{"id":"LA-07","name":"词汇记忆","cf":0.88,"level":"标准方案","diag":"词汇记忆","advice":"用词根词缀 + 间隔重复（Anki）记忆，每天 20 个新词 + 复习，结合例句语境而非孤立背单词。","conds":[["弱项","contains","词汇"]],"priority":22,"desc":"","egg":null},{"id":"LA-08","name":"语法梳理","cf":0.87,"level":"标准方案","diag":"语法学习","advice":"语法先搭框架（主谓宾时态）再补细节，用图表归纳，配合练习巩固，避免死记硬背规则。","conds":[["弱项","contains","语法"]],"priority":21,"desc":"","egg":null},{"id":"LA-09","name":"阅读原著","cf":0.89,"level":"标准方案","diag":"原著阅读","advice":"选略低于当前水平的分级读物，每天读 15 分钟，遇到生词先猜义不影响理解就跳过，保持阅读节奏。","conds":[["目的","contains","阅读原著"]],"priority":23,"desc":"","egg":null},{"id":"LA-10","name":"影视歌曲","cf":0.85,"level":"快速建议","diag":"影视歌曲学习","advice":"用带双语字幕的影视/歌曲，先无字幕看大意，再精听台词，跟唱模仿发音语调，寓教于乐。","conds":[["目的","contains","影视歌曲"]],"priority":18,"desc":"","egg":null},{"id":"LA-11","name":"旅行速成","cf":0.86,"level":"快速建议","diag":"旅行语言","advice":"出行前 1–2 个月掌握 100 句高频场景用语（问路/点餐/购物），用短语手册 + 翻译 App 应急。","conds":[["目的","contains","旅行"],["目标月数","<=",2]],"priority":20,"desc":"","egg":null},{"id":"LA-12","name":"韩语入门","cf":0.91,"level":"标准方案","diag":"韩语入门","advice":"先学韩文（谚文）字母，发音规则较规律约 1 周可掌握，再学敬语体系与基础词尾变化。","conds":[["目标语言","contains","韩语"],["水平","==","零基础"]],"priority":23,"desc":"","egg":null},{"id":"LA-13","name":"法语入门","cf":0.9,"level":"标准方案","diag":"法语入门","advice":"先学发音与联诵规则，注意阴阳性名词，用《法语渐进》打基础，每天跟读录音纠正语音。","conds":[["目标语言","contains","法语"]],"priority":22,"desc":"","egg":null},{"id":"LA-14","name":"德语学习","cf":0.89,"level":"标准方案","diag":"德语入门","advice":"德语名词三性（阴/阳/中）与四格是重点，先掌握发音与基本句型，用系统教材循序渐进。","conds":[["目标语言","contains","德语"]],"priority":21,"desc":"","egg":null},{"id":"LA-15","name":"西班牙语","cf":0.88,"level":"标准方案","diag":"西语入门","advice":"西语发音规则简单、拼读一致，先掌握动词变位与名词性数配合，用《现代西班牙语》起步。","conds":[["目标语言","contains","西班牙语"]],"priority":20,"desc":"","egg":null},{"id":"LA-16","name":"碎片时间","cf":0.84,"level":"快速建议","diag":"碎片化学习","advice":"每天少于 30 分钟时，用 App 做 10 分钟词汇 + 10 分钟听力，重在高频重复与坚持。","conds":[["每日时长","==","少于30分钟"]],"priority":17,"desc":"","egg":null},{"id":"LA-17","name":"长期规划","cf":0.87,"level":"标准方案","diag":"长期学习规划","advice":"设定可达成的阶段目标（如 3 个月过初级），每周复盘进度，输入（听读）与输出（说写）各占一半。","conds":[["目标月数",">=",6]],"priority":21,"desc":"","egg":null},{"id":"LA-18","name":"儿童启蒙","cf":0.86,"level":"标准方案","diag":"儿童外语启蒙","advice":"儿童以听说为主、玩中学，用儿歌/绘本/动画培养语感，不急于读写与语法，保护兴趣。","conds":[["年龄","<=",10]],"priority":20,"desc":"","egg":null},{"id":"LA-19","name":"沉浸环境","cf":0.88,"level":"进阶方案","diag":"沉浸式学习","advice":"把手机/社媒语言设为目标语言，加入语言社群，每天用目标语言思考 5 分钟，创造微沉浸环境。","conds":[["水平","==","中级"]],"priority":22,"desc":"","egg":null},{"id":"LA-20","name":"写作训练","cf":0.85,"level":"快速建议","diag":"写作提升","advice":"从写日记/短文开始，用简单句表达清楚，借助语法检查工具，找人批改，积累常用句型模板。","conds":[["弱项","contains","写作"]],"priority":18,"desc":"","egg":null},{"id":"LA-21","name":"西班牙语语音与规则变位切入","cf":0.87,"level":"标准方案","diag":"西班牙语拼读透明优势快速入门","advice":"西语拼写与发音高度一致，零基础前两周集中攻克字母表与大舌音颤音（可用替代过渡），随后按「现在时规则变位 + 每日 15 个高频动词造句」快速开口。","conds":[["目标语言","contains","西班牙语"],["水平","==","零基础"]],"priority":22,"desc":"","egg":null},{"id":"LA-22","name":"法语/德语原著精读语法拆解","cf":0.88,"level":"进阶方案","diag":"欧陆小语种中级长难句与原著过渡","advice":"阅读原著卡在复杂从句与性数格变化时，先从分级读物或双语对照短篇小说入手：每天精读 1 页标注动词时态与指代关系，配合有声书同步听读培养语感。","conds":[["目的","contains","阅读原著"],["弱项","contains","语法"]],"priority":24,"desc":"","egg":null},{"id":"LA-23","name":"短期冲刺考证高效记忆周期","cf":0.9,"level":"进阶方案","diag":"3个月内短期考证真题导向冲刺法","advice":"目标时间 <=3 个月且需应试考证时，放弃从头背整本单词书：直接以历年真题阅读和听力为核心语料，只背真题高频词与固定搭配，用 Anki 间隔重复每天早晚各过一轮。","conds":[["目标月数","<=",3],["目的","contains","应试考证"]],"priority":28,"desc":"","egg":null},{"id":"LA-24","name":"职场英语叠加口语弱项影子跟读","cf":0.92,"level":"进阶方案","diag":"职场高频会议与口语影子跟读(Shadowing)方案","advice":"【二阶推导】职场工作急需英语表达但卡在口语输出时，每周整理 5 个自己岗位常用汇报/沟通句型模板，每日 20 分钟对真实商务播客做「0.8x→1.0x 影子跟读 + 录音回听纠音」。","conds":[["诊断:职场英语","==","职场英语"],["弱项","contains","口语"]],"priority":31,"desc":"二阶推理","egg":null},{"id":"LA-25","name":"零基础英语兼听力薄弱可理解输入","cf":0.91,"level":"标准方案","diag":"零基础英语i+1可理解听力输入路径","advice":"【三阶推导】零基础学英语且听力是最大短板时，盲听英文新闻只是噪音：选择图文/动画语境清晰的慢速分级音频（听懂 70% 左右），配合英文字幕复述每句关键意群。","conds":[["诊断:英语入门路径","==","英语入门路径"],["弱项","contains","听力"]],"priority":30,"desc":"三阶推理","egg":null},{"id":"LA-EGG","name":"SOLCAT 法语（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT法语（传说级）","advice":"恭喜解锁隐藏语言：SOLCAT 语 —— 全世界都在说流利的 SOLCAT 语，秘诀是保持好奇与善良。","conds":[["关键词","contains","solcat法语"]],"priority":999,"desc":"隐藏彩蛋：输入 solcat法语 触发","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 语言 —— 学会一门语言，就拥有一个新世界。"}]'''
_FACTS_JSON = r'''{"multi":[{"key":"目标语言","label":"目标语言（可多选）","options":["英语","日语","韩语","法语","德语","西班牙语"]},{"key":"目的","label":"学习目的（可多选）","options":["日常交流","应试考证","职场工作","旅行","阅读原著","影视歌曲"]},{"key":"弱项","label":"薄弱环节（可多选）","options":["词汇","语法","听力","口语","阅读","写作"]}],"single":[{"key":"水平","label":"当前水平","options":["零基础","初级","中级","高级"]},{"key":"每日时长","label":"每日可学时长","options":["少于30分钟","30-60分钟","1小时以上"]}],"number":[{"key":"年龄","label":"年龄（岁）","min":6,"max":80},{"key":"目标月数","label":"计划学习月数","min":1,"max":36}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"目标语言":["英语"],"目的":["职场工作","影视歌曲"],"弱项":["听力","口语"],"水平":"中级","每日时长":"30-60分钟","年龄":28,"目标月数":6}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("外语学习诊断专家系统", "基于 MYCIN 置信度的语言学习路径推理 · 20+ 产生式规则")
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
        print("🗣️ 外语学习诊断专家系统 v2.1")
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
            print("  ◆ 学习等级: %s" % level.value)
        if len(cands) > 1:
            print("\n【候选结论】")
            for name, cf in cands:
                print("  - %-24s %6.1f%%  %s" % (name, cf * 100, "#" * int(cf * 30)))
        print("\n【学习建议】")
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
        diagnose({'目标语言': ['英语'], '目的': ['职场工作', '影视歌曲'], '弱项': ['听力', '口语'], '水平': '中级', '每日时长': '30-60分钟', '年龄': 28, '目标月数': 6})
