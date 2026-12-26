# -*- coding: UTF-8 -*-
"""
植物病虫害诊断专家系统
==================================================
复用 SOLCAT 专家系统内核（engine/core.py）构建的领域知识库。
共 26 条产生式规则，含 1 条隐藏彩蛋规则。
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

_RULES_JSON = r'''[{"id":"PL-01","name":"白粉病","cf":0.92,"level":"物理防治","diag":"白粉病","advice":"增强通风透光、降低湿度；剪除病叶；可用小苏打溶液或硫磺制剂早期防治。","conds":[["叶片症状","contains","白粉",true,false],["部位","==","叶片",true,false]],"priority":20,"desc":"","egg":null},{"id":"PL-02","name":"霜霉病","cf":0.91,"level":"农药防治","diag":"霜霉病","advice":"及时摘除病叶、避免叶面结露；发病初期用甲霜灵/霜脲氰等药剂，注意轮换用药。","conds":[["叶片症状","contains","斑点",true,false],["湿度","==","潮湿",true,false],["季节","==","春",true,false]],"priority":24,"desc":"","egg":null},{"id":"PL-03","name":"蚜虫","cf":0.94,"level":"生物防治","diag":"蚜虫危害","advice":"先用清水冲叶背；释放瓢虫/草蛉等天敌；严重时喷施吡虫啉，注意安全间隔期。","conds":[["叶片症状","contains","虫体",true,false],["叶片症状","contains","粘液",true,false],["部位","==","嫩梢",true,false]],"priority":30,"desc":"","egg":null},{"id":"PL-04","name":"红蜘蛛（叶螨）","cf":0.95,"level":"物理防治","diag":"红蜘蛛（叶螨）","advice":"提高空气湿度、冲洗叶背；释放捕食螨；可用阿维菌素喷施，重点喷叶背。","conds":[["叶片症状","contains","蛛网",true,false],["叶片症状","contains","银白纹",true,false],["湿度","==","干燥",true,false]],"priority":32,"desc":"","egg":null},{"id":"PL-05","name":"介壳虫","cf":0.9,"level":"物理防治","diag":"介壳虫危害","advice":"用酒精棉签擦除虫体、修剪重灾枝；若虫期喷施毒死蜱，成虫蜡层厚药效差。","conds":[["叶片症状","contains","虫体",true,false],["叶片症状","contains","粘液",true,false],["部位","==","叶片",true,false]],"priority":22,"desc":"","egg":null},{"id":"PL-06","name":"根腐病","cf":0.96,"level":"紧急处理","diag":"根腐病","advice":"立刻控水、脱盆修根并消毒；更换透气基质；严重株建议隔离避免传染。","conds":[["叶片症状","contains","根部腐烂",true,false],["部位","==","根部",true,false],["湿度","==","潮湿",true,false]],"priority":60,"desc":"","egg":null},{"id":"PL-07","name":"茎基腐病","cf":0.93,"level":"紧急处理","diag":"茎基腐病","advice":"刮除病斑、保持茎基干燥；撒草木灰或多菌灵，避免积水与密植。","conds":[["叶片症状","contains","茎基部腐烂",true,false],["部位","==","茎基部",true,false]],"priority":56,"desc":"","egg":null},{"id":"PL-08","name":"叶斑病","cf":0.88,"level":"农药防治","diag":"叶斑病","advice":"摘除病叶并销毁、改善通风；发病初期喷多菌灵或甲基托布津，7-10 天一次。","conds":[["叶片症状","contains","斑点",true,false],["部位","==","叶片",true,false],["湿度","==","潮湿",true,false]],"priority":18,"desc":"","egg":null},{"id":"PL-09","name":"灰霉病","cf":0.9,"level":"农药防治","diag":"灰霉病","advice":"降低棚室湿度、及时清除病残体；可用腐霉利/异菌脲，注意不要在花期高浓度喷施。","conds":[["叶片症状","contains","黑色霉层",true,false],["湿度","==","潮湿",true,false],["季节","==","春",true,false]],"priority":26,"desc":"","egg":null},{"id":"PL-10","name":"缺氮","cf":0.85,"level":"物理防治","diag":"缺氮","advice":"老叶均匀黄化是典型缺氮；追施氮肥或腐熟有机肥，薄肥勤施。","conds":[["叶片症状","contains","黄叶",true,false],["叶片症状","contains","叶脉发黄",true,false],["植物类型","==","蔬菜",true,false]],"priority":16,"desc":"","egg":null},{"id":"PL-11","name":"缺铁黄化","cf":0.9,"level":"物理防治","diag":"缺铁性黄化","advice":"新叶发黄而叶脉仍绿多为缺铁；调节土壤酸碱度并喷施螯合铁。","conds":[["叶片症状","contains","黄叶",true,false],["叶片症状","contains","叶脉发黄",true,false],["植物类型","==","花卉",true,false]],"priority":21,"desc":"","egg":null},{"id":"PL-12","name":"缺水萎蔫","cf":0.88,"level":"物理防治","diag":"缺水萎蔫","advice":"浇透水并置于阴凉处缓苗；检查盆土是否板结导致浇不透。","conds":[["叶片症状","contains","萎蔫",true,false],["湿度","==","干燥",true,false]],"priority":14,"desc":"","egg":null},{"id":"PL-13","name":"涝害/积水","cf":0.9,"level":"紧急处理","diag":"涝害（积水烂根）","advice":"立即停止浇水、疏通排水孔、松土透气；必要时脱盆晾根。","conds":[["叶片症状","contains","萎蔫",true,false],["湿度","==","潮湿",true,false],["部位","==","根部",true,false]],"priority":58,"desc":"","egg":null},{"id":"PL-14","name":"蓟马危害","cf":0.88,"level":"生物防治","diag":"蓟马危害","advice":"悬挂蓝色粘板诱杀；释放小花蝽；喷施艾绿士等，重点处理花器与嫩叶。","conds":[["叶片症状","contains","银白纹",true,false],["部位","==","花器",true,false]],"priority":19,"desc":"","egg":null},{"id":"PL-15","name":"白粉虱","cf":0.89,"level":"生物防治","diag":"白粉虱危害","advice":"黄板诱杀成虫；释放丽蚜小蜂；喷施噻虫嗪，注意轮换作用机制。","conds":[["叶片症状","contains","虫体",true,false],["叶片症状","contains","卷曲",true,false],["部位","==","叶片",true,false]],"priority":17,"desc":"","egg":null},{"id":"PL-16","name":"病毒病（花叶）","cf":0.91,"level":"紧急处理","diag":"病毒病（花叶）","advice":"无药可治，立即拔除病株并销毁；防蚜虫传播，工具消毒。","conds":[["叶片症状","contains","花叶",true,false],["叶片症状","contains","畸形",true,false],["季节","==","夏",true,false]],"priority":62,"desc":"","egg":null},{"id":"PL-17","name":"炭疽病","cf":0.9,"level":"农药防治","diag":"炭疽病","advice":"清除病果、加强通风；幼果期喷施咪鲜胺或苯醚甲环唑，避免高湿郁闭。","conds":[["叶片症状","contains","斑点",true,false],["部位","==","果实",true,false],["季节","==","夏",true,false]],"priority":28,"desc":"","egg":null},{"id":"PL-18","name":"疫病","cf":0.92,"level":"农药防治","diag":"疫病（晚疫/绵疫）","advice":"控制湿度、及时摘除病果；用瑞毒霉锰锌或烯酰吗啉，注意保护性喷施。","conds":[["叶片症状","contains","斑点",true,false],["部位","==","果实",true,false],["湿度","==","潮湿",true,false]],"priority":34,"desc":"","egg":null},{"id":"PL-19","name":"锈病","cf":0.86,"level":"农药防治","diag":"锈病","advice":"清除转主寄主与病叶；发病初期喷戊唑醇或粉锈宁，注意安全间隔期。","conds":[["叶片症状","contains","斑点",true,false],["部位","==","叶片",true,false],["季节","==","秋",true,false]],"priority":13,"desc":"","egg":null},{"id":"PL-20","name":"药害/肥害","cf":0.8,"level":"物理防治","diag":"药害/肥害","advice":"清水喷淋叶面稀释残留、停肥停药；剪除严重焦边叶片，待新叶恢复。","conds":[["叶片症状","contains","畸形",true,false],["叶片症状","contains","斑点",true,false],["植物类型","==","花卉",true,false]],"priority":10,"desc":"","egg":null},{"id":"PL-21","name":"冻害","cf":0.88,"level":"物理防治","diag":"冻害","advice":"逐步升温勿骤暖、剪除枯死部分；覆盖保温，来年春季再评估恢复情况。","conds":[["叶片症状","contains","萎蔫",true,false],["季节","==","冬",true,false]],"priority":12,"desc":"","egg":null},{"id":"PL-22","name":"多肉黑腐病","cf":0.94,"level":"紧急处理","diag":"多肉黑腐病","advice":"立即砍头/叶片扦插保种，丢弃原土；严格控水并加强通风。","conds":[["植物类型","==","多肉",true,false],["叶片症状","contains","茎基部腐烂",true,false],["湿度","==","潮湿",true,false]],"priority":64,"desc":"","egg":null},{"id":"PL-23","name":"室内绿植红蜘蛛","cf":0.94,"level":"物理防治","diag":"室内绿植红蜘蛛","advice":"经常喷雾增湿、擦洗叶背；隔离受害植株，避免蔓延到其他绿植。","conds":[["植物类型","==","室内绿植",true,false],["叶片症状","contains","蛛网",true,false],["湿度","==","干燥",true,false]],"priority":36,"desc":"","egg":null},{"id":"PL-24","name":"根结线虫","cf":0.82,"level":"生物防治","diag":"根结线虫","advice":"轮作水旱作物、太阳能闷棚；可用淡紫拟青霉等线虫生防菌。","conds":[["叶片症状","contains","根部腐烂",true,false],["植物类型","==","蔬菜",true,false],["季节","==","夏",true,false]],"priority":15,"desc":"","egg":null},{"id":"PL-25","name":"生理性落叶","cf":0.78,"level":"物理防治","diag":"季节性生理落叶","advice":"秋季老叶脱落属正常现象，无需用药；保持水肥均衡即可。","conds":[["叶片症状","contains","落叶",true,false],["季节","==","秋",true,false],["植物类型","==","果树",true,false]],"priority":6,"desc":"","egg":null},{"id":"PL-26","name":"花期灰霉病通风控湿","cf":0.91,"level":"农药防治","diag":"花器灰霉病侵染腐烂","advice":"春季潮湿环境下花瓣极易受灰霉菌侵染并伴灰色绒毛：立即摘除病花残瓣装袋销毁，严禁向花朵喷水，必要时轮换嘧霉胺或啶酰菌胺。","conds":[["部位","==","花器"],["湿度","==","潮湿"],["叶片症状","contains","黑色霉层"]],"priority":26,"desc":"","egg":null},{"id":"PL-27","name":"蔬菜缺钙脐腐或卷叶预警","cf":0.87,"level":"物理防治","diag":"干湿剧变致生理性卷叶与钙吸收受阻","advice":"干燥或浇水忽干忽湿会阻断蒸腾拉力并引发新叶卷曲与果脐干腐：保持土壤见干见湿均匀供水，叶面补喷螯合钙或磷酸二氢钾缓冲。","conds":[["植物类型","==","蔬菜"],["叶片症状","contains","卷曲"],["湿度","==","干燥"]],"priority":24,"desc":"","egg":null},{"id":"PL-28","name":"多肉积水烂根转黑腐预警","cf":0.94,"level":"紧急处理","diag":"多肉黑腐兼根腐高危急救","advice":"【二阶推导】多肉在潮湿环境中已现黑腐迹象并叠加根部腐烂时，腐生菌沿维管束向上蔓延极快：立即脱盆在健康组织上方 1cm 处平切，涂抹多菌灵晾干一周后再干土发根。","conds":[["诊断:多肉黑腐病","==","多肉黑腐病"],["叶片症状","contains","根部腐烂"]],"priority":33,"desc":"二阶推理","egg":null},{"id":"PL-29","name":"涝害继发真核根腐联合处置","cf":0.93,"level":"紧急处理","diag":"积水窒息诱发根腐病联合抢救","advice":"【二阶推导】积水涝害会破坏根毛呼吸并迅速转化为真菌性根腐病：切勿直接浇肥或追药水，应先垫高盆底强力控水松土透气，待基质半干后再灌根恶霉灵+枯草芽孢杆菌。","conds":[["诊断:涝害（积水烂根）","==","涝害（积水烂根）"],["叶片症状","contains","根部腐烂"]],"priority":34,"desc":"二阶推理","egg":null},{"id":"PL-30","name":"根系损毁伴随黄化禁肥警告","cf":0.95,"level":"紧急处理","diag":"根腐断供引发假性缺素禁肥警报","advice":"【三阶推导】根腐抢救期若见黄叶误当缺素大水追肥，高渗透压会瞬间烧死残存毛细根：严格断肥两周，仅通过剪除 1/3 老叶减蒸腾并喷施极低浓度磷酸二氢钾叶面缓冲。","conds":[["诊断:积水窒息诱发根腐病联合抢救","==","积水窒息诱发根腐病联合抢救"],["叶片症状","contains","黄叶"]],"priority":35,"desc":"三阶推理","egg":null},{"id":"PL-EGG","name":"SOLCAT草（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT草（传说级观赏植物）","advice":"恭喜！你培育出了 SOLCAT草：据说只在深夜对着控制台输入 Konami 秘籍才会开花。本条为幽默彩蛋。","conds":[["关键词","contains","solcat草",true,false]],"priority":999,"desc":"隐藏彩蛋规则：输入 solcat草 触发","egg":"🌱 隐藏彩蛋已解锁：SOLCAT草 —— 一年开一次花，每次只开给会写规则的人看。"}]'''
_FACTS_JSON = r'''{"multi": [{"key": "叶片症状", "label": "观察到的症状", "options": ["黄叶", "斑点", "卷曲", "白粉", "虫体", "蛛网", "粘液", "叶片穿孔", "萎蔫", "畸形", "银白纹", "黑色霉层", "叶脉发黄", "花叶", "落叶", "茎基部腐烂", "根部腐烂", "有异味"]}], "single": [{"key": "部位", "label": "主要发生部位", "options": ["叶片", "嫩梢", "茎基部", "根部", "花器", "果实"]}, {"key": "季节", "label": "当前季节", "options": ["春", "夏", "秋", "冬"]}, {"key": "植物类型", "label": "植物类型", "options": ["蔬菜", "花卉", "果树", "多肉", "大田作物", "室内绿植"]}, {"key": "湿度", "label": "环境湿度", "options": ["干燥", "适中", "潮湿"]}], "number": [], "text": [{"key": "关键词", "label": "神秘关键词（可选）", "placeholder": "有线索就填…"}], "demo": {"叶片症状": ["白粉", "斑点", "蛛网", "银白纹"], "部位": "叶片", "季节": "春", "植物类型": "花卉", "湿度": "干燥"}}'''
LEVEL_CF = {'紧急处理': 1.0, '农药防治': 0.9, '生物防治': 0.85, '物理防治': 0.8, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("植物病虫害诊断专家系统", "病虫害 / 营养缺乏鉴别诊断 · 物理 / 生物 / 农药三级防治")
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
        print("❀ 植物病虫害诊断专家系统 v2.1")
        print("=" * 62)
        print("输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【诊断结果】")
        if egg:
            print("  ★ " + egg.value)
        elif primary:
            print("  • %s  置信度 %.1f%%" % (primary.value, primary.cf * 100))
        else:
            print("  (证据不足，未得到结论)")
        if level:
            print("  ◆ 防治建议等级: %s" % level.value)
        if len(cands) > 1:
            print("\n【候选结论】")
            for name, cf in cands:
                print("  - %-24s %6.1f%%  %s" % (name, cf * 100, "#" * int(cf * 30)))
        print("\n【防治建议】")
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
        diagnose({'叶片症状': ['白粉', '斑点', '蛛网', '银白纹'], '部位': '叶片', '季节': '春', '植物类型': '花卉', '湿度': '干燥'})
