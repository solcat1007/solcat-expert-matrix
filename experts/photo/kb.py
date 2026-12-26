# -*- coding: UTF-8 -*-
"""
摄影参数诊断专家系统
==================================================
复用 SOLCAT 专家系统内核（engine/core.py）构建的领域知识库。
共 32 条产生式规则（31 条领域规则 + 1 条隐藏彩蛋规则）。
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

_RULES_JSON = r'''[{"id":"PH-01","name":"大光圈人像虚化","cf":0.93,"level":"标准方案","diag":"大光圈人像","advice":"使用 f/1.4–f/2.8 大光圈，焦距 50mm 以上，对焦眼睛，可获得浅景深背景虚化。","conds":[["场景","contains","人像"],["焦距",">=",50],["相机","==","全画幅"]],"priority":22,"desc":"","egg":null},{"id":"PH-02","name":"逆光人像补光","cf":0.94,"level":"进阶方案","diag":"逆光人像","advice":"逆光下用点测光对准面部，增加 +0.7~+1.3EV 曝光补偿，或用反光板/闪光灯给面部补光。","conds":[["场景","contains","人像"],["光线","contains","逆光"]],"priority":30,"desc":"","egg":null},{"id":"PH-03","name":"室内弱光人像","cf":0.88,"level":"标准方案","diag":"室内人像","advice":"开大光圈至 f/2 以下，适当提高 ISO 至 1600–3200，使用镜头防抖，快门不低于 1/60s。","conds":[["场景","contains","人像"],["光线","contains","室内灯光"]],"priority":20,"desc":"","egg":null},{"id":"PH-04","name":"风光全景深","cf":0.95,"level":"进阶方案","diag":"风光全景深","advice":"使用 f/8–f/11 小光圈、低 ISO、三脚架配合，必要时用景深合成保证前后景清晰。","conds":[["场景","contains","风光"],["三脚架","==","是"]],"priority":32,"desc":"","egg":null},{"id":"PH-05","name":"广角风光","cf":0.9,"level":"标准方案","diag":"广角风光","advice":"焦距 24mm 以下，光圈 f/8–f/11，水平校正避免建筑倾斜，前景加入参照物增强纵深。","conds":[["场景","contains","风光"],["焦距","<=",24]],"priority":24,"desc":"","egg":null},{"id":"PH-06","name":"偏振镜压天空","cf":0.86,"level":"快速建议","diag":"偏振镜风光","advice":"强光下使用 CPL 偏振镜旋转至天空最暗，压暗蓝天、消除水面反光，注意会损失约 1–2 档光。","conds":[["场景","contains","风光"],["光线","contains","强光"]],"priority":18,"desc":"","egg":null},{"id":"PH-07","name":"长曝光夜景","cf":0.96,"level":"进阶方案","diag":"长曝光夜景","advice":"上三脚架，ISO 100、f/8–f/11、快门 10–30s，使用快门线或延时拍摄，电动车流光轨。","conds":[["场景","contains","夜景"],["三脚架","==","是"]],"priority":33,"desc":"","egg":null},{"id":"PH-08","name":"手持夜景","cf":0.85,"level":"快速建议","diag":"手持夜景","advice":"无三脚架时开最大光圈、ISO 3200–6400、开启机身/镜头防抖，快门不低于安全快门（1/焦距）。","conds":[["场景","contains","夜景"],["三脚架","==","否"]],"priority":21,"desc":"","egg":null},{"id":"PH-09","name":"银河星野","cf":0.97,"level":"进阶方案","diag":"银河星野摄影","advice":"焦距 24mm 以下大光圈 f/2.8，ISO 3200–6400，单张曝光 15–20s（500 法则），远离光污染，手指按住取景。","conds":[["场景","contains","星空"],["三脚架","==","是"],["焦距","<=",24]],"priority":35,"desc":"","egg":null},{"id":"PH-10","name":"运动冻结","cf":0.92,"level":"标准方案","diag":"运动抓拍","advice":"光线充足时用 1/1000s 以上高速快门冻结动作，开启连拍与连续自动对焦，提前预留构图空间。","conds":[["场景","contains","运动"],["环境亮度EV",">=",8]],"priority":27,"desc":"","egg":null},{"id":"PH-11","name":"运动追焦","cf":0.87,"level":"进阶方案","diag":"追焦摄影","advice":"弱光下用 1/60–1/250s 慢速快门配合追焦，沿主体运动方向平稳摇镜，背景拉丝突出速度感。","conds":[["场景","contains","运动"],["光线","contains","弱光"]],"priority":25,"desc":"","egg":null},{"id":"PH-12","name":"微距景深","cf":0.9,"level":"标准方案","diag":"微距摄影","advice":"微距下景深极浅，用 f/8–f/16 为保证清晰可多张景深合成；对焦主体最关键的平面（如昆虫眼睛）。","conds":[["场景","contains","微距"],["焦距",">=",60]],"priority":26,"desc":"","egg":null},{"id":"PH-13","name":"街拍扫街","cf":0.85,"level":"快速建议","diag":"街拍","advice":"焦距 28–35mm 小广角，光圈 f/5.6、快门 1/250s，预设对焦距离，守株待兔抓拍决定性瞬间。","conds":[["场景","contains","街拍"],["焦距","<=",35]],"priority":19,"desc":"","egg":null},{"id":"PH-14","name":"建筑透视","cf":0.88,"level":"标准方案","diag":"建筑摄影","advice":"24mm 以下广角需注意透视畸变，保持相机水平或使用移轴镜头，后期做垂直校正。","conds":[["场景","contains","建筑"],["焦距","<=",24]],"priority":23,"desc":"","egg":null},{"id":"PH-15","name":"美食俯拍","cf":0.84,"level":"快速建议","diag":"美食摄影","advice":"顺光或侧光下 45°/90° 俯拍，光圈 f/4–f/5.6，注意摆盘与留白，避免顶部直射硬光。","conds":[["场景","contains","美食"],["光线","contains","顺光"]],"priority":17,"desc":"","egg":null},{"id":"PH-16","name":"宠物抓拍","cf":0.86,"level":"标准方案","diag":"宠物摄影","advice":"快门 1/500s 以上，对焦眼部，用食物或玩具吸引注意力，蹲下与宠物平视拍摄。","conds":[["场景","contains","宠物"]],"priority":22,"desc":"","egg":null},{"id":"PH-17","name":"手机人像模式","cf":0.83,"level":"快速建议","diag":"手机人像","advice":"使用手机人像模式，注意距离主体 1–2 米，避开杂乱背景，点击屏幕对焦后轻按快门。","conds":[["场景","contains","人像"],["相机","==","手机"]],"priority":16,"desc":"","egg":null},{"id":"PH-18","name":"RAW 后期空间","cf":0.89,"level":"进阶方案","diag":"RAW 拍摄","advice":"逆光等大光比场景务必拍 RAW，可后期找回高光与阴影细节，白平衡也可无损调整。","conds":[["拍RAW","==","是"],["光线","contains","逆光"]],"priority":24,"desc":"","egg":null},{"id":"PH-19","name":"阴天柔光人像","cf":0.85,"level":"快速建议","diag":"阴天柔光人像","advice":"阴天是天然柔光箱，适合人像；适度增加 +0.3EV 补偿提亮面色，注意保持眼神光。","conds":[["场景","contains","人像"],["光线","contains","阴天"]],"priority":18,"desc":"","egg":null},{"id":"PH-20","name":"长焦远摄","cf":0.88,"level":"标准方案","diag":"长焦远摄","advice":"焦距 200mm 以上适合赛事/生态，快门不低于 1/500s，开启防抖，注意呼吸与松动，可用三脚架。","conds":[["焦距",">=",200],["场景","contains","运动"]],"priority":23,"desc":"","egg":null},{"id":"PH-21","name":"极暗手持极限","cf":0.86,"level":"进阶方案","diag":"极暗手持","advice":"EV≤3 的极暗环境手持，用最大光圈 + 高 ISO + 防抖，快门贴近安全快门，靠墙或屏住呼吸稳定机身。","conds":[["环境亮度EV","<=",3],["三脚架","==","否"]],"priority":22,"desc":"","egg":null},{"id":"PH-22","name":"强光建筑HDR","cf":0.88,"level":"进阶方案","diag":"强光建筑高反差","advice":"正午强光下建筑明暗反差极大，单张易死白或死黑：用三脚架拍 3-5 张不同曝光的包围照片后期合成 HDR，或装渐变灰滤镜压暗天空；也可等侧光时段让立面立体感更强。","conds":[["场景","contains","建筑"],["光线","contains","强光"]],"priority":26,"desc":"","egg":null},{"id":"PH-23","name":"弱光宠物抓拍","cf":0.86,"level":"标准方案","diag":"弱光宠物抓拍","advice":"室内弱光拍好动的宠物，开最大光圈并把 ISO 提到 1600-3200，快门保持 1/500s 以上冻结动作；用窗边自然光、与宠物视线平视，对焦眼部连拍。","conds":[["场景","contains","宠物"],["光线","contains","弱光"]],"priority":24,"desc":"","egg":null},{"id":"PH-24","name":"APS-C人像虚化","cf":0.85,"level":"标准方案","diag":"APS-C 人像虚化","advice":"APS-C 画幅有约 1.5 倍等效系数，用 50mm 定焦（等效 75mm）配合 f/1.8 大光圈、靠近主体并拉开背景距离，可获得接近全画幅的浅景深；对焦眼睛、注意合焦平面。","conds":[["场景","contains","人像"],["相机","==","APS-C"]],"priority":21,"desc":"","egg":null},{"id":"PH-25","name":"M43远摄生态","cf":0.87,"level":"进阶方案","diag":"M43 长焦生态","advice":"M43 系统 2 倍等效系数让 200mm 镜头等效 400mm，打鸟/赛事远摄轻便又够长：快门 1/1000s 以上、开启防抖与连拍，对焦动物眼部，构图预留飞掠空间。","conds":[["场景","contains","运动"],["相机","==","M43"]],"priority":25,"desc":"","egg":null},{"id":"PH-26","name":"手机夜景堆栈","cf":0.84,"level":"快速建议","diag":"手机夜景","advice":"手机拍夜景用夜景模式多帧堆栈，固定手机等待 2-5 秒曝光，轻点画面锁定对焦并适当降低曝光避免灯光过曝；借助栏杆或迷你三脚架稳定，避开直射光源眩光。","conds":[["场景","contains","夜景"],["相机","==","手机"]],"priority":20,"desc":"","egg":null},{"id":"PH-27","name":"逆光人像RAW宽容度精修与高光压制","cf":0.95,"level":"进阶方案","diag":"逆光人像RAW精修","advice":"【二阶推导】逆光人像且已拍 RAW 时：测光优先保高光不过曝（宁欠勿过 -0.3~-0.7EV），后期拉高阴影与黑色色阶恢复肤色通透度，保持轮廓发丝光不过曝。","conds":[["诊断:逆光人像","==","逆光人像"],["拍RAW","==","是"]],"priority":34,"desc":"二阶推理","egg":null},{"id":"PH-28","name":"长曝光夜景RAW降噪与星芒锐度优化","cf":0.95,"level":"进阶方案","diag":"夜景长曝RAW后期","advice":"【二阶推导】长曝光夜景搭配 RAW 格式时：开启机身暗电流长曝降噪或双曝合成（高光建筑一张、车流光轨一张），RAW 内做色温校准避免路灯偏黄。","conds":[["诊断:长曝光夜景","==","长曝光夜景"],["拍RAW","==","是"]],"priority":35,"desc":"二阶推理","egg":null},{"id":"PH-29","name":"顺光美食RAW精拍与景深控制","cf":0.88,"level":"标准方案","diag":"美食RAW精拍","advice":"拍 RAW 的美食场景使用 35mm 以上微距或标头，f/4–f/5.6 保证菜品主盘全清晰、桌边自然虚化；后期用 RAW 局部提亮油润高光并精准校准白平衡避免偏绿。","conds":[["场景","contains","美食"],["拍RAW","==","是"],["焦距",">=",35]],"priority":26,"desc":"","egg":null},{"id":"PH-30","name":"全画幅室内低光高速抓拍","cf":0.9,"level":"进阶方案","diag":"全画幅室内低光","advice":"全画幅在室内低光（EV≤6）可放心开启自动 ISO 上限至 6400，保证快门 1/125s 以上防止微动糊片，避开频闪 LED 灯带来的水平条纹。","conds":[["相机","==","全画幅"],["光线","contains","室内灯光"],["环境亮度EV","<=",6]],"priority":28,"desc":"","egg":null},{"id":"PH-31","name":"街拍阴天人文影调与盲拍预估","cf":0.87,"level":"标准方案","diag":"阴天人文街拍","advice":"阴天 35mm 以下街拍采用光圈 f/8 超焦距（约 2–5 米全清晰）配合快门 1/250s 盲拍，可转高对比黑白影调消除灰平天色并突出人物剪影。","conds":[["场景","contains","街拍"],["光线","contains","阴天"],["焦距","<=",35]],"priority":24,"desc":"","egg":null},{"id":"PH-EGG","name":"SOLCAT 光影法则（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT光影（传说级）","advice":"恭喜解锁隐藏法则：最好的相机是你此刻带着的那台，最好的光线是你能等到的那一束。继续拍！","conds":[["关键词","contains","solcat光影"]],"priority":999,"desc":"隐藏彩蛋：输入 solcat光影 触发","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 光影法则 —— 光线是摄影的画笔，耐心是摄影的底片。"}]'''
_FACTS_JSON = r'''{"multi":[{"key":"场景","label":"拍摄场景（可多选）","options":["人像","风光","夜景","运动","微距","街拍","星空","建筑","美食","宠物"]},{"key":"光线","label":"光线条件（可多选）","options":["强光","弱光","逆光","顺光","阴天","室内灯光"]}],"single":[{"key":"三脚架","label":"是否使用三脚架","options":["是","否"]},{"key":"相机","label":"相机类型","options":["全画幅","APS-C","M43","手机"]},{"key":"拍RAW","label":"是否拍摄 RAW","options":["是","否"]}],"number":[{"key":"焦距","label":"焦距（mm）","min":8,"max":600},{"key":"环境亮度EV","label":"环境亮度EV（1暗-15亮）","min":1,"max":15}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"场景":["人像","逆光"],"光线":["逆光"],"三脚架":"否","相机":"全画幅","拍RAW":"是","焦距":85,"环境亮度EV":8}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("摄影参数诊断专家系统", "基于 MYCIN 置信度的拍摄参数推理 · 32 条产生式规则")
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
        print("📷 摄影参数诊断专家系统 v2.2")
        print("=" * 62)
        print("输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【推荐参数】")
        if egg:
            print("  ★ " + egg.value)
        elif primary:
            print("  • %s  置信度 %.1f%%" % (primary.value, primary.cf * 100))
        else:
            print("  (证据不足，未得到结论)")
        if level:
            print("  ◆ 拍摄等级: %s" % level.value)
        if len(cands) > 1:
            print("\n【候选结论】")
            for name, cf in cands:
                print("  - %-24s %6.1f%%  %s" % (name, cf * 100, "#" * int(cf * 30)))
        print("\n【拍摄建议】")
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
        diagnose({'场景': ['人像', '逆光'], '光线': ['逆光'], '三脚架': '否', '相机': '全画幅', '拍RAW': '是', '焦距': 85, '环境亮度EV': 8})
