# -*- coding: UTF-8 -*-
"""
天文观测诊断专家系统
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

_RULES_JSON = r'''[{"id":"AS-01","name":"满月观测","cf":0.93,"level":"标准方案","diag":"满月观测","advice":"满月时月面纹理反差低但环形山辐射纹清晰，用低倍目镜观全景，配合月面滤镜减轻刺眼。","conds":[["目标","contains","月亮"],["设备","contains","天文望远镜"]],"priority":21,"desc":"","egg":null},{"id":"AS-02","name":"新月深空窗口","cf":0.95,"level":"进阶方案","diag":"新月观星窗口","advice":"新月前后几天无月干扰，是观测星云/星系/银河的最佳时机，选择光污染低的野外地点。","conds":[["光污染","==","轻微"],["天气","==","晴朗"]],"priority":30,"desc":"","egg":null},{"id":"AS-03","name":"行星观测","cf":0.92,"level":"标准方案","diag":"行星观测","advice":"木星/土星适合用 100mm 以上望远镜配目镜观测，关注木星大红斑与土星光环，视宁度好时放大 150–200 倍。","conds":[["目标","contains","行星"],["口径",">=",100]],"priority":26,"desc":"","egg":null},{"id":"AS-04","name":"星云观测","cf":0.94,"level":"进阶方案","diag":"深空星云观测","advice":"用 150mm 以上望远镜 + 窄带滤镜（UHC/OIII）观测猎户座大星云等，需在暗夜适应 20 分钟后用余光扫视。","conds":[["目标","contains","星云"],["口径",">=",150]],"priority":28,"desc":"","egg":null},{"id":"AS-05","name":"银河 naked-eye","cf":0.9,"level":"标准方案","diag":"银河观测","advice":"夏季 7–8 月无月夜，远离城市到野外，肉眼即可见银河；用双筒望远镜扫视更震撼，让眼睛暗适应 20 分钟。","conds":[["目标","contains","银河"],["月份",">=",7],["月份","<=",8]],"priority":25,"desc":"","egg":null},{"id":"AS-06","name":"流星雨观测","cf":0.93,"level":"进阶方案","diag":"流星雨观测","advice":"流星雨极大期前后，躺卧观天让视野覆盖全天，肉眼观测优于望远镜，避开月光，注意保暖与防蚊。","conds":[["目标","contains","流星雨"]],"priority":27,"desc":"","egg":null},{"id":"AS-07","name":"太阳观测安全","cf":0.98,"level":"进阶方案","diag":"太阳观测（安全）","advice":"务必使用专业巴德膜或专用太阳望远镜，严禁用肉眼/普通望远镜直视太阳！可用针孔投影法安全观测日食。","conds":[["目标","contains","太阳"]],"priority":40,"desc":"","egg":null},{"id":"AS-08","name":"城市观星限制","cf":0.88,"level":"快速建议","diag":"城市观星","advice":"城市光污染严重，肉眼仅限亮星与月亮；建议使用双筒望远镜并前往楼顶等开阔处，或查询光污染地图选点。","conds":[["地点","contains","城市"],["光污染","==","严重"]],"priority":20,"desc":"","egg":null},{"id":"AS-09","name":"双筒入门","cf":0.85,"level":"快速建议","diag":"双筒望远镜入门","advice":"新手先用 7×50 或 10×50 双筒，视野大、易上手，适合看月面、昴星团、仙女座星系，携带方便。","conds":[["设备","contains","双筒望远镜"]],"priority":18,"desc":"","egg":null},{"id":"AS-10","name":"口径选择","cf":0.87,"level":"标准方案","diag":"望远镜口径","advice":"观测深空天体口径优先，80–150mm 适合入门，150mm 以上可看更多星系细节，但需注意便携与稳定。","conds":[["设备","contains","天文望远镜"]],"priority":22,"desc":"","egg":null},{"id":"AS-11","name":"月相判断","cf":0.86,"level":"快速建议","diag":"月相判断","advice":"农历初一看新月（不可见），十五满月；上弦月黄昏可见于南天，下弦月凌晨可见，依月相安排观测目标。","conds":[["目标","contains","月亮"]],"priority":19,"desc":"","egg":null},{"id":"AS-12","name":"季节星座","cf":0.84,"level":"快速建议","diag":"季节星座识别","advice":"春季大熊座/狮子座，夏季天琴/天鹅/天鹰（夏季大三角），秋季飞马座，冬季猎户座；用星图 App 辅助认星。","conds":[["天气","==","晴朗"],["设备","contains","肉眼"]],"priority":17,"desc":"","egg":null},{"id":"AS-13","name":"深空摄影","cf":0.93,"level":"进阶方案","diag":"深空摄影","advice":"需赤道仪跟踪 + 相机改机，多张曝光叠加（暗场/平场校准），单张 2–5 分钟，总时长数小时。","conds":[["设备","contains","相机"],["目标","contains","星云"]],"priority":29,"desc":"","egg":null},{"id":"AS-14","name":"目镜搭配","cf":0.86,"level":"标准方案","diag":"目镜选择","advice":"准备低倍（25mm 左右）找目标、中高倍（10mm 左右）看细节；放大倍数≈口径(mm)/目镜焦距，勿超过口径 2 倍。","conds":[["设备","contains","天文望远镜"]],"priority":21,"desc":"","egg":null},{"id":"AS-15","name":"对焦技巧","cf":0.85,"level":"快速建议","diag":"望远镜对焦","advice":"先用低倍对亮星对焦，加入哈气/巴洛夫镜辅助，白天可先对远处目标预对焦，夜间微调。","conds":[["设备","contains","天文望远镜"]],"priority":18,"desc":"","egg":null},{"id":"AS-16","name":"寻星方法","cf":0.84,"level":"快速建议","diag":"寻星技巧","advice":"先用肉眼定位亮星，用寻星镜对准，再转主镜；用星图 App 实时校准方向，从亮天体逐步跳到暗目标。","conds":[["设备","contains","天文望远镜"]],"priority":17,"desc":"","egg":null},{"id":"AS-17","name":"视宁度影响","cf":0.87,"level":"标准方案","diag":"视宁度判断","advice":"恒星抖动/行星边缘模糊说明视宁度差，此时不宜高倍；选择晴朗无风、地面散热稳定的夜晚观测。","conds":[["天气","==","晴朗"],["目标","contains","行星"]],"priority":22,"desc":"","egg":null},{"id":"AS-18","name":"暗适应","cf":0.83,"level":"快速建议","diag":"眼睛暗适应","advice":"到达观测点后关闭白光，用红光手电，让眼睛暗适应至少 20 分钟，杆状细胞灵敏度可提升数十倍。","conds":[["光污染","==","无"]],"priority":16,"desc":"","egg":null},{"id":"AS-19","name":"星团观测","cf":0.88,"level":"标准方案","diag":"星团观测","advice":"球状星团（如 M13）用中高倍看核心密集恒星，疏散星团（如昴星团）用低倍广角观赏，双筒也很出彩。","conds":[["目标","contains","星团"]],"priority":23,"desc":"","egg":null},{"id":"AS-20","name":"多云备选","cf":0.82,"level":"快速建议","diag":"多云观测备选","advice":"多云天气不宜深空观测，可改为月面/亮行星观测，或转为室内学习星图与天文知识，等待云开。","conds":[["天气","==","多云"]],"priority":15,"desc":"","egg":null},{"id":"AS-21","name":"光害下窄带滤镜","cf":0.89,"level":"标准方案","diag":"光污染下窄带滤镜观测","advice":"光污染严重区域观测星云时宽带滤镜几乎无效，改用 UHC/OIII 窄带滤镜压制钠灯与 LED 人造光、只放行星云发射线，可显著提升星云对比度；若仍不满意，应择暗夜地点观测。","conds":[["光污染","==","严重"],["目标","contains","星云"]],"priority":26,"desc":"","egg":null},{"id":"AS-22","name":"高海拔观测优势","cf":0.86,"level":"标准方案","diag":"高海拔观测条件","advice":"高山地区大气稀薄、水汽与光污染少、视宁度和透明度通常更佳，是深空与行星观测的优选地点；但需防风保暖、备足氧气并防范高原反应，安全第一。","conds":[["地点","contains","高山"],["天气","==","晴朗"]],"priority":24,"desc":"","egg":null},{"id":"AS-23","name":"行星幸运成像","cf":0.9,"level":"进阶方案","diag":"行星幸运成像（Lucky Imaging）","advice":"用相机高速连拍或录像（数十至上百帧每秒）拍摄木星、土星，后期挑选受视宁度扰动最小的清晰帧叠加，即幸运成像，可突破大气抖动限制、还原行星细节。","conds":[["设备","contains","相机"],["目标","contains","行星"]],"priority":28,"desc":"","egg":null},{"id":"AS-24","name":"月面晨昏线观测","cf":0.85,"level":"标准方案","diag":"月面明暗交界线观测","advice":"上弦 / 下弦前后，太阳斜射使月面明暗交界（晨昏线）附近环形山与山脉投下长影、立体感最强，是月面地形观测最佳时机；用中高倍目镜沿晨昏线逐段扫描。","conds":[["目标","contains","月亮"],["光污染","==","轻微"]],"priority":21,"desc":"","egg":null},{"id":"AS-25","name":"有雾天观测调整","cf":0.84,"level":"快速建议","diag":"有雾 / 薄云天观测调整","advice":"有雾或薄云时天空背景泛白、透明度差，深空天体几乎不可见；可改观测月亮与金星、木星等亮天体，或转向室内学习星图与设备保养，待雾散再继续。","conds":[["天气","==","有雾"]],"priority":16,"desc":"","egg":null},{"id":"AS-26","name":"冬季猎户与高悬行星窗口","cf":0.89,"level":"标准方案","diag":"冬季高对比度行星与猎户座观测季","advice":"12 月至次年 2 月大气通透度常优于夏季，猎户座 M42 大星云与高仰角木星/土星细节锐利：注意望远镜提前出室外热平衡 30 分钟，镜片防露水凝结。","conds":[["月份","<=",2],["天气","==","晴朗"]],"priority":24,"desc":"","egg":null},{"id":"AS-27","name":"夏季银心黄金观测窗","cf":0.92,"level":"标准方案","diag":"夏季人马座银心黄金观测窗","advice":"6–8 月夜间人马座银心升至南方高空，尘埃带与调色盘星云密集：避开满月前后 5 天，选南向无遮挡暗空地平线，广角与双筒均极震撼。","conds":[["月份",">=",6],["月份","<=",8],["目标","contains","银河"]],"priority":27,"desc":"","egg":null},{"id":"AS-28","name":"无光害固定三脚架星野","cf":0.91,"level":"标准方案","diag":"无光害广域固定三脚架星野方案","advice":"极暗环境下无需赤道仪也能拍出银河尘埃：24mm f/1.8 镜头搭配 500 法则（快门 15–20 秒）、ISO 3200 拍摄 15 张 RAW 堆栈，地面前景可用低流明柔光补亮。","conds":[["设备","contains","相机"],["目标","contains","银河"],["光污染","==","无"]],"priority":28,"desc":"","egg":null},{"id":"AS-29","name":"高山深空摄影协同增效","cf":0.94,"level":"进阶方案","diag":"高海拔低消光深空长曝方案","advice":"【二阶推导】高海拔晴朗夜空消光极低且大气水汽少，与赤道仪深空摄影形成最佳组合：可适当拉长单张曝光至 180–300 秒并优先挑战暗星云与低高度南天目标。","conds":[["诊断:高海拔观测条件","==","高海拔观测条件"],["设备","contains","相机"]],"priority":31,"desc":"二阶推理","egg":null},{"id":"AS-30","name":"高原低温防露与续航保障","cf":0.91,"level":"进阶方案","diag":"高原深空拍摄防露除霜与电源预案","advice":"【三阶推导】高原深空长时间曝光最易因夜间结露与锂电池掉电前功尽弃：务必给物镜加装 USB 除雾加热带，并将相机/赤道仪电源置于保温袋内。","conds":[["诊断:高海拔低消光深空长曝方案","==","高海拔低消光深空长曝方案"],["目标","contains","星云"]],"priority":32,"desc":"三阶推理","egg":null},{"id":"AS-EGG","name":"SOLCAT 星河（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT星河（传说级）","advice":"恭喜解锁隐藏星图：我们都是恒星的孩子，仰望星空时，宇宙也在回望你。","conds":[["关键词","contains","solcat星河"]],"priority":999,"desc":"隐藏彩蛋：输入 solcat星河 触发","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 星河 —— 宇宙很大，但好奇心比宇宙更大。"}]'''
_FACTS_JSON = r'''{"multi":[{"key":"目标","label":"观测目标（可多选）","options":["月亮","行星","星云","星团","银河","流星雨","太阳"]},{"key":"设备","label":"观测设备（可多选）","options":["肉眼","双筒望远镜","天文望远镜","相机"]},{"key":"地点","label":"观测地点（可多选）","options":["城市","郊区","野外","高山"]}],"single":[{"key":"光污染","label":"光污染程度","options":["严重","中等","轻微","无"]},{"key":"天气","label":"天气状况","options":["晴朗","多云","有雾"]}],"number":[{"key":"月份","label":"当前月份（1-12）","min":1,"max":12},{"key":"口径","label":"望远镜口径（mm）","min":50,"max":500}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"目标":["星云","星团"],"设备":["天文望远镜"],"地点":["郊区"],"光污染":"轻微","天气":"晴朗","月份":7,"口径":150}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("天文观测诊断专家系统", "基于 MYCIN 置信度的观测条件推理 · 26 条产生式规则")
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
        print("🔭 天文观测诊断专家系统 v2.1")
        print("=" * 62)
        print("输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【观测方案】")
        if egg:
            print("  ★ " + egg.value)
        elif primary:
            print("  • %s  置信度 %.1f%%" % (primary.value, primary.cf * 100))
        else:
            print("  (证据不足，未得到结论)")
        if level:
            print("  ◆ 观测等级: %s" % level.value)
        if len(cands) > 1:
            print("\n【候选结论】")
            for name, cf in cands:
                print("  - %-24s %6.1f%%  %s" % (name, cf * 100, "#" * int(cf * 30)))
        print("\n【观测建议】")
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
        diagnose({'目标': ['星云', '星团'], '设备': ['天文望远镜'], '地点': ['郊区'], '光污染': '轻微', '天气': '晴朗', '月份': 7, '口径': 150})
