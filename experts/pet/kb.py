# -*- coding: UTF-8 -*-
"""
宠物健康问诊专家系统 —— 领域知识库（猫 / 狗）
================================================
复用 /workspace/newrepos/expert-system/engine/core.py 的推理内核：
KnowledgeBase / Rule / Condition / Action / Operator / Fact / InferenceEngine。

规则覆盖：泌尿、肠胃、呕吐、腹泻、发热、咳嗽、皮肤病、耳螨、寄生虫、
猫鼻支、犬瘟、猫瘟、中毒、呼吸困难、抽搐、骨科、应激等 25+ 分支。

⚠ 免责声明：本知识库仅用于科普与娱乐，不能替代执业兽医的诊断和治疗。
宠物病情变化快，任何持续或加重的不适都应及时就医。
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "engine"))
from core import (KnowledgeBase, Rule, Condition, Action, Operator, Fact,
                  InferenceEngine, CFAlgebra)  # noqa: E402


EGG_SECRET = "solcat喵"
EGG_DEV = "开发者模式"


def build_pet_kb() -> KnowledgeBase:
    kb = KnowledgeBase(
        "宠物健康问诊专家系统（猫狗）",
        "基于 CF 不确定性推理的猫狗常见疾病鉴别与护理分级 —— 仅供科普，不替代兽医诊断",
    )
    kb.version = "2.1"
    kb.author = "SOLCAT Expert Systems Lab"
    kb.meta = {
        "disclaimer": "仅供科普与娱乐，不构成医疗建议，不能替代执业兽医诊断。",
        "egg": EGG_SECRET,
        "species": ["猫", "狗"],
    }

    C = KnowledgeBase.condition
    A = KnowledgeBase.action
    O = Operator

    def r(rule_id, name, conds, acts, cf=0.9, priority=0, desc=""):
        kb.add(Rule(rule_id, name, conds, acts, cf=cf, priority=priority,
                    description=desc, tags={"宠物健康", "鉴别诊断"}))

    def conclusion(name):
        return A("结论:" + name, name, 1.0, "assert")

    def level(name):
        return A("分级:" + name, name, 1.0, "assert")

    def advice(rule_id, text):
        # 唯一 key：避免 Python 内核中不同建议因同 key 覆盖
        return A("建议·" + rule_id, text, 1.0, "recommend")

    # ========== 猫科 ==========
    r("PET-01", "猫下泌尿道疾病(FLUTD)疑似", [
        C("物种", O.EQ, "猫"),
        C("症状", O.CONTAINS, "泌尿问题"),
        C("精神状态", O.IN, ["萎靡", "极度沉郁"]),
    ], [
        conclusion("猫下泌尿道疾病(FLUTD)疑似"),
        level("紧急就医"),
        advice("PET-01", "公猫尿闭可在 24 小时内危及生命；记录排尿次数与尿量，立即送医。"),
    ], cf=0.93, priority=16, desc="猫 + 泌尿症状 + 精神差")

    r("PET-02", "猫毛球症", [
        C("物种", O.EQ, "猫"),
        C("症状", O.CONTAINS, "呕吐"),
        C("食欲", O.EQ, "正常"),
        C("精神状态", O.EQ, "活泼"),
        C("持续时长", O.EQ, "少于1天"),
    ], [
        conclusion("毛球症"),
        level("观察"),
        advice("PET-02", "检查呕吐物是否含毛团；每日梳毛、喂食化毛膏，24 小时内再次呕吐请就医。"),
    ], cf=0.82, priority=6, desc="偶发呕吐但精神食欲良好")

    r("PET-03", "猫急性肠胃炎", [
        C("物种", O.EQ, "猫"),
        C("症状", O.CONTAINS, "呕吐"),
        C("症状", O.CONTAINS, "腹泻"),
        C("持续时长", O.EQ, "1-3天"),
    ], [
        conclusion("急性肠胃炎"),
        level("就医"),
        advice("PET-03", "短暂禁食 4-6 小时但不断水，之后少量多餐；出现便血或沉郁立即就医。"),
    ], cf=0.86, priority=10)

    r("PET-09", "猫鼻支(疱疹病毒)疑似", [
        C("物种", O.EQ, "猫"),
        C("症状", O.CONTAINS, "打喷嚏"),
        C("症状", O.CONTAINS, "眼睛分泌物"),
        C("症状", O.CONTAINS, "发热"),
    ], [
        conclusion("猫鼻支(疱疹病毒)疑似"),
        level("就医"),
        advice("PET-09", "常见上呼吸道感染；注意保温保湿、眼部清洁，与其他猫隔离并就医评估抗病毒方案。"),
    ], cf=0.88, priority=11)

    r("PET-15", "猫慢性肾病疑似", [
        C("物种", O.EQ, "猫"),
        C("食欲", O.EQ, "下降"),
        C("持续时长", O.EQ, "超过3天"),
        C("精神状态", O.EQ, "萎靡"),
    ], [
        conclusion("猫慢性肾病疑似"),
        level("就医"),
        advice("PET-15", "老年猫高发；建议做血常规、生化与尿检，日常控制磷摄入并保证饮水。"),
    ], cf=0.79, priority=8)

    r("PET-18", "猫瘟(泛白细胞减少症)疑似", [
        C("物种", O.EQ, "猫"),
        C("症状", O.CONTAINS, "呕吐"),
        C("症状", O.CONTAINS, "腹泻"),
        C("症状", O.CONTAINS, "发热"),
    ], [
        conclusion("猫瘟(泛白细胞减少症)疑似"),
        level("紧急就医"),
        advice("PET-18", "高度传染且致死率高；立即隔离、消毒环境，送医做白细胞计数与抗原检测。"),
    ], cf=0.93, priority=15)

    r("PET-21", "猫便秘/巨结肠倾向", [
        C("物种", O.EQ, "猫"),
        C("症状", O.CONTAINS, "排便困难"),
        C("症状", O.CONTAINS, "呕吐"),
    ], [
        conclusion("便秘/巨结肠倾向"),
        level("就医"),
        advice("PET-21", "增加饮水与膳食纤维，观察排便频率；超过 48 小时未排便需就医灌肠评估。"),
    ], cf=0.80, priority=9)

    # ========== 犬科 ==========
    r("PET-04", "犬细小病毒疑似", [
        C("物种", O.EQ, "狗"),
        C("症状", O.CONTAINS, "呕吐"),
        C("症状", O.CONTAINS, "腹泻"),
        C("症状", O.CONTAINS, "便血"),
        C("精神状态", O.EQ, "萎靡"),
    ], [
        conclusion("犬细小病毒疑似"),
        level("紧急就医"),
        advice("PET-04", "细小致死率高；立即隔离、禁食禁水并送医做抗原检测与输液治疗。"),
    ], cf=0.95, priority=18, desc="幼犬高危，呕吐+腹泻+便血+沉郁")

    r("PET-05", "犬急性出血性肠胃炎", [
        C("物种", O.EQ, "狗"),
        C("症状", O.CONTAINS, "便血"),
        C("症状", O.CONTAINS, "呕吐"),
        C("持续时长", O.EQ, "少于1天"),
    ], [
        conclusion("急性出血性肠胃炎"),
        level("就医"),
        advice("PET-05", "禁食 4 小时并尽快就医，带上新鲜粪便样本以便化验。"),
    ], cf=0.85, priority=11)

    r("PET-06", "犬饮食不当/抢食性呕吐", [
        C("物种", O.EQ, "狗"),
        C("症状", O.CONTAINS, "呕吐"),
        C("持续时长", O.EQ, "少于1天"),
        C("精神状态", O.EQ, "活泼"),
    ], [
        conclusion("饮食不当/抢食性呕吐"),
        level("观察"),
        advice("PET-06", "暂停喂食 4 小时，之后少量清淡饮食；使用慢食碗，避免饭后剧烈运动。"),
    ], cf=0.78, priority=5)

    r("PET-10", "犬瘟热疑似", [
        C("物种", O.EQ, "狗"),
        C("症状", O.CONTAINS, "发热"),
        C("症状", O.CONTAINS, "咳嗽"),
        C("症状", O.CONTAINS, "眼睛分泌物"),
        C("精神状态", O.EQ, "萎靡"),
    ], [
        conclusion("犬瘟热疑似"),
        level("紧急就医"),
        advice("PET-10", "犬瘟致死率高；立即隔离并就医，检测犬瘟抗原、评估神经症状。"),
    ], cf=0.93, priority=16)

    r("PET-11", "犬窝咳(传染性支气管炎)", [
        C("物种", O.EQ, "狗"),
        C("症状", O.CONTAINS, "咳嗽"),
        C("精神状态", O.EQ, "活泼"),
        C("食欲", O.EQ, "正常"),
    ], [
        conclusion("犬窝咳(传染性支气管炎)"),
        level("就医"),
        advice("PET-11", "避免犬只聚集，佩戴胸背代替颈圈；就医评估是否需要抗感染与雾化。"),
    ], cf=0.84, priority=9)

    r("PET-22", "犬关节/骨科问题", [
        C("物种", O.EQ, "狗"),
        C("症状", O.CONTAINS, "跛行"),
    ], [
        conclusion("关节/骨科问题"),
        level("就医"),
        advice("PET-22", "限制运动并观察是否负重；建议 X 光检查，控制体重减轻关节负担。"),
    ], cf=0.76, priority=7)

    # ========== 通用 ==========
    r("PET-07", "长期食欲废绝", [
        C("食欲", O.EQ, "废绝"),
        C("持续时长", O.EQ, "超过3天"),
    ], [
        conclusion("长期食欲废绝"),
        level("就医"),
        advice("PET-07", "猫长期不食易诱发脂肪肝；请尽快就医排查口腔、肝肾与感染因素。"),
    ], cf=0.88, priority=12)

    r("PET-08", "严重感染/全身炎症风险", [
        C("症状", O.CONTAINS, "发热"),
        C("精神状态", O.EQ, "极度沉郁"),
    ], [
        conclusion("严重感染/全身炎症风险"),
        level("紧急就医"),
        advice("PET-08", "高热合并精神极度沉郁提示重症；测量肛温并立即送医，切勿自行喂退烧药。"),
    ], cf=0.95, priority=18)

    r("PET-12", "真菌/螨虫性皮肤病", [
        C("症状", O.CONTAINS, "皮肤病"),
        C("持续时长", O.EQ, "1-3天"),
    ], [
        conclusion("真菌/螨虫性皮肤病"),
        level("就医"),
        advice("PET-12", "做伍德氏灯与皮肤刮片检查；环境消毒，避免自行使用人用激素药膏。"),
    ], cf=0.80, priority=8)

    r("PET-13", "耳螨感染", [
        C("症状", O.CONTAINS, "耳螨"),
    ], [
        conclusion("耳螨感染"),
        level("就医"),
        advice("PET-13", "耳道镜检确认后使用宠物专用滴耳液；不要用棉签深入耳道，多宠家庭需同步治疗。"),
    ], cf=0.90, priority=10)

    r("PET-14", "肠道寄生虫", [
        C("症状", O.CONTAINS, "寄生虫"),
        C("食欲", O.EQ, "下降"),
    ], [
        conclusion("肠道寄生虫"),
        level("就医"),
        advice("PET-14", "采集粪便做虫卵检查，按体重规范驱虫；之后每月定期预防。"),
    ], cf=0.86, priority=9)

    r("PET-16", "呼吸困难(急症)", [
        C("症状", O.CONTAINS, "呼吸困难"),
    ], [
        conclusion("呼吸困难(急症)"),
        level("紧急就医"),
        advice("PET-16", "立即送医！途中保持安静通风、减少搬动，切勿强行灌药或捂住口鼻。"),
    ], cf=0.97, priority=22, desc="任何物种的呼吸窘迫都属于急症")

    r("PET-17", "抽搐/癫痫发作", [
        C("症状", O.CONTAINS, "抽搐"),
    ], [
        conclusion("抽搐/癫痫发作"),
        level("紧急就医"),
        advice("PET-17", "移开周围硬物防摔伤，记录发作持续时间与表现，立即就医排查中毒/低血糖/癫痫。"),
    ], cf=0.95, priority=20)

    r("PET-19", "饮食性软便", [
        C("症状", O.CONTAINS, "腹泻"),
        C("持续时长", O.EQ, "少于1天"),
        C("精神状态", O.EQ, "活泼"),
        C("食欲", O.EQ, "正常"),
    ], [
        conclusion("饮食性软便"),
        level("观察"),
        advice("PET-19", "暂停零食与换粮，给予易消化的处方粮；观察 24 小时，持续腹泻请就医。"),
    ], cf=0.77, priority=5)

    r("PET-20", "过敏性/异物性皮炎", [
        C("症状", O.CONTAINS, "皮肤病"),
        C("症状", O.CONTAINS, "瘙痒"),
    ], [
        conclusion("过敏性/异物性皮炎"),
        level("就医"),
        advice("PET-20", "排查新食物、洗涤剂与草花粉；保持皮肤干燥，就医明确过敏原再用药。"),
    ], cf=0.78, priority=7)

    r("PET-23", "短期应激反应", [
        C("精神状态", O.EQ, "萎靡"),
        C("食欲", O.EQ, "下降"),
        C("持续时长", O.EQ, "少于1天"),
    ], [
        conclusion("短期应激反应"),
        level("观察"),
        advice("PET-23", "提供安静隐蔽的环境、减少打扰；48 小时未恢复或加重请就医。"),
    ], cf=0.70, priority=4)

    r("PET-24", "误食异物/中毒疑似", [
        C("症状", O.CONTAINS, "流口水"),
        C("症状", O.CONTAINS, "呕吐"),
    ], [
        conclusion("误食异物/中毒疑似"),
        level("紧急就医"),
        advice("PET-24", "保留呕吐物或可疑物样本，记录误食时间；催吐须遵医嘱，立即送医。"),
    ], cf=0.90, priority=17)

    r("PET-25", "犬急性胃肠出血风险", [
        C("物种", O.EQ, "狗"),
        C("症状", O.CONTAINS, "便血"),
        C("症状", O.CONTAINS, "呕吐"),
    ], [
        conclusion("犬细小病毒/急性出血性胃肠炎疑似"),
        level("紧急就医"),
        advice("PET-25", "立即隔离并带去医院做细小病毒试纸与血常规排查；禁食禁水防脱水休克，全程注意环境消毒。"),
    ], cf=0.94, priority=19)

    r("PET-26", "犬骨关节炎/运动损伤疑似", [
        C("物种", O.EQ, "狗"),
        C("症状", O.CONTAINS, "跛行"),
        C("持续时长", O.EQ, "超过3天"),
    ], [
        conclusion("犬关节/韧带慢性损伤疑似"),
        level("就医"),
        advice("PET-26", "限制剧烈跑跳与上下楼梯，及时拍片排查髋关节发育不良或前十字韧带撕裂，切勿喂食人用止痛药。"),
    ], cf=0.86, priority=11)

    r("PET-27", "猫感冒/上呼吸道感染观察", [
        C("物种", O.EQ, "猫"),
        C("症状", O.CONTAINS, "打喷嚏"),
        C("精神状态", O.EQ, "活泼"),
    ], [
        conclusion("猫轻度上呼吸道刺激"),
        level("观察"),
        advice("PET-27", "保持环境温暖少粉尘并观察鼻眼分泌物变化；若转为脓涕、食欲废绝或发热则按猫鼻支流程就医。"),
    ], cf=0.79, priority=6)

    r("PET-28", "猫肾衰危象伴持续呕吐升级", [
        C("结论:猫慢性肾病疑似", O.EQ, "猫慢性肾病疑似"),
        C("症状", O.CONTAINS, "呕吐"),
    ], [
        conclusion("猫慢性肾病急性失代偿期警报"),
        level("紧急就医"),
        advice("PET-28", "【二阶推导】疑似慢性肾病猫咪伴随反复呕吐，提示尿毒症毒素蓄积或严重脱水/代谢紊乱：需立即住院静脉输液纠正电解质与肾灌注。"),
    ], cf=0.95, priority=21, desc="二阶推理")

    r("PET-29", "肠胃炎迁延重度脱水预警", [
        C("结论:急性肠胃炎", O.EQ, "急性肠胃炎"),
        C("精神状态", O.EQ, "极度沉郁"),
    ], [
        conclusion("急性肠胃炎并发脱水休克高危"),
        level("紧急就医"),
        advice("PET-29", "【三阶推导】急性肠胃炎伴随极度沉郁，提示低血容量性休克或电解质严重紊乱：切勿继续居家强行喂水，立即就近医院皮下/静脉补液。"),
    ], cf=0.96, priority=22, desc="三阶推理")

    # ========== 彩蛋（隐藏规则）==========
    r("PET-EGG-01", "【隐藏】SOLCAT 星际喵星人", [
        C("彩蛋关键词", O.EQ, EGG_SECRET),
    ], [
        conclusion("SOLCAT 星际喵星人"),
        level("娱乐"),
        advice("PET-EGG-01", "隐藏结论已解锁：喵星能量核心稳定，建议投罐头三枚、顺毛七次。"),
    ], cf=0.99, priority=99, desc="输入暗号 solcat喵 解锁")

    r("PET-EGG-02", "【隐藏】开发者模式", [
        C(EGG_DEV, O.TRUE, True),
    ], [
        conclusion("SOLCAT 开发者模式"),
        level("娱乐"),
        advice("PET-EGG-02", "Konami 秘籍生效：全部规则与推理轨迹已展开。推理，是一件很酷的事。"),
    ], cf=0.99, priority=98, desc="Konami ↑↑↓↓←→←→BA 解锁")

    return kb


CARE_ORDER = ["紧急就医", "就医", "观察", "娱乐"]


def diagnose(symptoms: dict, verbose: bool = True) -> dict:
    """给定事实字典，运行专家系统并返回诊断结论。"""
    kb = build_pet_kb()
    eng = InferenceEngine(kb)
    facts = [Fact(k, v) for k, v in symptoms.items()]
    wm = eng.forward(facts)

    conclusions = [
        {"name": f.value, "cf": round(f.cf, 3), "source": f.source}
        for k, f in wm.items() if k.startswith("结论:") and f.cf > 0
    ]
    conclusions.sort(key=lambda x: -x["cf"])

    levels = [(k.split(":", 1)[1], f.cf) for k, f in wm.items() if k.startswith("分级:")]
    care = None
    for wanted in CARE_ORDER:
        matched = [cf for name, cf in levels if name == wanted]
        if matched:
            care = {"name": wanted, "cf": round(max(matched), 3)}
            break

    advices = [
        {"text": f.value, "cf": round(f.cf, 3)}
        for k, f in wm.items() if k.startswith("建议·") and f.cf > 0
    ]
    advices.sort(key=lambda x: -x["cf"])

    if verbose:
        print("=" * 62)
        print("🐾  宠物健康问诊专家系统（猫狗）  v2.1")
        print("=" * 62)
        print("输入事实:", symptoms)
        print("\n【可能的问题】")
        for c in conclusions:
            print(f"  • {c['name']}  置信度 {c['cf']:.1%}  ({c['source']})")
        print("\n【护理分级】", care or "未判定")
        print("\n【护理建议】")
        for a in advices:
            print(f"  → {a['text']}  置信度 {a['cf']:.1%}")
        print("\n【推理轨迹】")
        for line in eng.get_explanation().timeline():
            print("  " + line)
        print("\n⚠ 免责声明：仅供科普与娱乐，不替代执业兽医诊断。")

    return {
        "conclusions": conclusions,
        "care": care,
        "advice": advices,
        "trace": eng.get_explanation().to_dict(),
        "kb_size": len(kb),
    }


def export_kb(path=None):
    kb = build_pet_kb()
    path = path or os.path.join(os.path.dirname(os.path.abspath(__file__)), "kb.json")
    kb.save(path)
    return path


if __name__ == "__main__":
    export_kb()
    print("已导出 kb.json，规则数:", len(build_pet_kb()))
    diagnose({
        "物种": "猫",
        "症状": ["泌尿问题", "呕吐"],
        "持续时长": "1-3天",
        "精神状态": "萎靡",
        "食欲": "下降",
    })
