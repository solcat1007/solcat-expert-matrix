# -*- coding: UTF-8 -*-
"""
心理调适专家系统 —— 领域知识库
================================
复用 /workspace/newrepos/expert-system/engine/core.py 的推理内核。
事实：困扰类型(多选) + 持续时间 + 严重程度 + 生活事件(多选) + 支持系统。
结论：可能状态 + 置信度 + 调适建议 + 何时寻求专业心理咨询。
27 条产生式规则（25 常规 + 2 隐藏）。

⚠️ 强免责声明：仅供心理健康科普，不替代心理咨询/治疗，严重情况请寻求专业帮助。
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "engine"))
from core import KnowledgeBase, Rule, Condition, Action, Operator, Fact, InferenceEngine  # noqa: E402


EGG_SECRET = "solcat心晴"
EGG_DEV = "开发者模式"
DISCLAIMER = (
    "⚠️ 强免责声明：本系统仅供心理健康科普与自我调适参考，不构成心理咨询、诊断或治疗。"
    "若症状持续、加重或明显影响生活工作，请及时寻求专业心理咨询师或精神科医生帮助；"
    "如出现自伤念头，请立即联系紧急求助热线或前往急诊。"
)


def build_psychology_kb() -> KnowledgeBase:
    kb = KnowledgeBase(
        "心理调适专家系统",
        "基于困扰类型、持续时间、严重程度、生活事件与支持系统，推理可能状态与调适建议 —— 仅供科普，不替代专业帮助",
    )
    kb.version = "2.1"
    kb.author = "SOLCAT Expert Systems Lab"
    kb.meta = {"disclaimer": DISCLAIMER, "egg": EGG_SECRET}

    C = KnowledgeBase.condition
    A = KnowledgeBase.action
    O = Operator

    def r(rule_id, name, conds, acts, cf=0.9, priority=0, desc=""):
        kb.add(Rule(rule_id, name, conds, acts, cf=cf, priority=priority,
                    description=desc, tags={"心理调适", "科普"}))

    def trouble(name):
        return C("困扰类型", O.CONTAINS, name)

    def duration(*names):
        return C("持续时间", O.IN, list(names))

    def severity(name):
        return C("严重程度", O.EQ, name)

    def event(*names):
        return C("生活事件", O.IN, list(names))

    def support(*names):
        return C("支持系统", O.IN, list(names))

    def state(name):
        return A("状态:" + name, name, 1.0, "assert")

    def advice(rule_id, text):
        return A("建议·" + rule_id, text, 1.0, "recommend")

    # ========== 压力 ==========
    r("PS-01", "急性压力反应", [
        trouble("压力过大"), duration("少于2周"),
    ], [
        state("急性压力反应"),
        advice("PS-01", "执行计划：先用 4-7-8 呼吸法快速平复；把压力源写成清单，圈出可控项并只处理今天能做的一件；保证一顿好好吃饭和一次散步。"),
    ], cf=0.87, priority=10)

    r("PS-02", "慢性压力", [
        trouble("压力过大"), duration("1至6个月", "超过6个月"),
    ], [
        state("慢性压力累积"),
        advice("PS-02", "执行计划：重新划分工作与休息边界（如睡前 1 小时不处理工作）；每周安排 2 次 30 分钟有氧运动；用精力日志找出耗电点并做减法；必要时与上级或家人协商减负。"),
    ], cf=0.89, priority=12)

    r("PS-03", "严重压力需专业评估", [
        trouble("压力过大"), severity("严重"),
    ], [
        state("建议寻求专业心理咨询"),
        advice("PS-03", "当压力已严重到影响睡眠、躯体或日常功能，建议尽快预约心理咨询师或就医评估；在等待期间保持规律作息、减少重大决定，并告知可信赖的人。⚠️ 本系统不替代专业帮助。"),
    ], cf=0.93, priority=16)

    # ========== 睡眠 ==========
    r("PS-04", "短期睡眠紊乱", [
        trouble("睡眠问题"), duration("少于2周"),
    ], [
        state("短期睡眠节律紊乱"),
        advice("PS-04", "执行计划：固定起床时间（包括周末）；睡前一小时远离屏幕与咖啡因；卧室只用于睡觉；若 20 分钟睡不着就起床做安静活动，困了再回床。"),
    ], cf=0.88, priority=11)

    r("PS-05", "应激性失眠", [
        trouble("睡眠问题"), event("考试压力", "工作变动"),
    ], [
        state("应激相关睡眠问题"),
        advice("PS-05", "执行计划：睡前把担忧写进「烦恼清单」并约定明天处理时间；尝试渐进式肌肉放松；白天保证日照与运动，避免白天补觉超过 20 分钟。"),
    ], cf=0.86, priority=11)

    r("PS-06", "长期严重睡眠问题", [
        trouble("睡眠问题"), severity("严重"), duration("超过6个月"),
    ], [
        state("建议寻求专业心理咨询"),
        advice("PS-06", "长期严重失眠可能与睡眠障碍或情绪问题相关，建议到睡眠门诊或心理科评估；不要自行长期服用助眠药；记录 2 周睡眠日记供医生参考。⚠️ 本系统不替代诊疗。"),
    ], cf=0.94, priority=17)

    # ========== 情绪低落 ==========
    r("PS-07", "短暂低落情绪", [
        trouble("情绪低落"), duration("少于2周"),
    ], [
        state("短暂低落情绪"),
        advice("PS-07", "执行计划：用行为激活打破低落循环——每天做一件有掌控感的小事（整理桌面、散步 15 分钟）；与一个人说说话；允许情绪存在，不苛责自己。"),
    ], cf=0.86, priority=10)

    r("PS-08", "持续抑郁情绪倾向", [
        trouble("情绪低落"), duration("1至6个月"),
    ], [
        state("持续抑郁情绪倾向"),
        advice("PS-08", "执行计划：保持规律作息与每周 3 次 30 分钟运动；把大目标拆成极小步骤，完成后打勾；主动维持 1–2 段社会连接；建议做一次专业心理评估以明确程度。"),
    ], cf=0.91, priority=14)

    r("PS-09", "严重低落情绪", [
        trouble("情绪低落"), severity("严重"),
    ], [
        state("建议寻求专业心理咨询"),
        advice("PS-09", "若持续低落并伴随无望感、兴趣丧失或自伤念头，请尽快联系心理咨询师/精神科或当地紧急求助热线，不要独自承受；把求助看作勇敢的一步。⚠️ 本系统不替代专业干预。"),
    ], cf=0.96, priority=19)

    # ========== 焦虑 ==========
    r("PS-10", "急性焦虑反应", [
        trouble("焦虑不安"), duration("少于2周"),
    ], [
        state("急性焦虑反应"),
        advice("PS-10", "执行计划：焦虑发作时用 5-4-3-2-1 着陆法（看清 5 样、触摸 4 样、听 3 种、闻 2 种、尝 1 种）；放慢呼吸并延长呼气；把注意力拉回当下任务的一小步。"),
    ], cf=0.87, priority=10)

    r("PS-11", "情境性焦虑", [
        trouble("焦虑不安"), event("考试压力", "工作变动"),
    ], [
        state("情境性焦虑"),
        advice("PS-11", "执行计划：把担忧具体化并区分「能准备的」和「控制不了的」；对可控项制定准备清单，对不可控项练习接纳；用渐进式暴露从低压力场景开始练习。"),
    ], cf=0.85, priority=11)

    r("PS-12", "严重焦虑", [
        trouble("焦虑不安"), severity("严重"),
    ], [
        state("建议寻求专业心理咨询"),
        advice("PS-12", "频繁惊恐发作或严重焦虑影响生活时，建议寻求认知行为治疗（CBT）等专业帮助；避免用酒精或药物自我处理；记录发作时间与诱因供专业人士参考。⚠️ 本系统不替代诊疗。"),
    ], cf=0.93, priority=16)

    # ========== 人际冲突 ==========
    r("PS-13", "人际适应困扰", [
        trouble("人际冲突"), support("家人朋友", "同事同学"),
    ], [
        state("人际适应困扰"),
        advice("PS-13", "执行计划：用非暴力沟通表达——说观察、说感受、说需要、提具体请求；先复述对方观点再表达自己；把「谁对谁错」转成「下次怎么做不同」。"),
    ], cf=0.84, priority=10)

    r("PS-14", "关系变故适应", [
        trouble("人际冲突"), event("关系变故"),
    ], [
        state("关系变故适应困扰"),
        advice("PS-14", "执行计划：允许自己经历失落与愤怒；把注意力放回可照顾自己的日常；减少反复回想；必要时通过写信（不寄出）完成情绪表达，逐步建立新的生活节奏。"),
    ], cf=0.86, priority=11)

    r("PS-15", "社会支持不足", [
        trouble("人际冲突"), support("独处"),
    ], [
        state("社会支持不足"),
        advice("PS-15", "执行计划：每周主动联系一位朋友或参加一次集体活动；加入兴趣社群建立弱连接；练习适度自我表露。持续孤立与低落并存时，建议寻求专业支持。"),
    ], cf=0.85, priority=10)

    # ========== 职业倦怠 ==========
    r("PS-16", "职业倦怠", [
        trouble("职业倦怠"), event("工作变动"),
    ], [
        state("职业倦怠"),
        advice("PS-16", "执行计划：设定下班后的「断连仪式」；每天安排一件与工作无关的恢复性活动；把耗竭感来源分类（工作量/控制感/价值感），优先改善可控的一项。"),
    ], cf=0.87, priority=11)

    r("PS-17", "长期职业倦怠", [
        trouble("职业倦怠"), duration("超过6个月"),
    ], [
        state("长期职业倦怠"),
        advice("PS-17", "执行计划：做一次价值澄清——列出最看重的工作要素并对照现状；规划一个 3 个月的调整实验（换岗、减负或学习新方向）；必要时找职业规划师或心理咨询师一起梳理。"),
    ], cf=0.88, priority=12)

    r("PS-18", "严重职业倦怠", [
        trouble("职业倦怠"), severity("严重"),
    ], [
        state("建议寻求专业心理咨询"),
        advice("PS-18", "长期严重倦怠常伴随抑郁或焦虑，建议进行专业心理评估；同时请医生排查躯体疾病（如甲状腺、贫血）所致的疲乏。⚠️ 本系统不替代医疗诊断。"),
    ], cf=0.92, priority=15)

    # ========== 自信心 ==========
    r("PS-19", "自我效能感偏低", [
        trouble("自信心不足"), event("考试压力", "工作变动"),
    ], [
        state("自我效能感偏低"),
        advice("PS-19", "执行计划：用「小目标累积法」，每天完成一个可验证的小任务并打勾；记录三条「今天做得不错的事」；减少与他人的上行比较，改和昨天的自己比。"),
    ], cf=0.84, priority=10)

    r("PS-20", "自我评价固化", [
        trouble("自信心不足"), duration("1至6个月", "超过6个月"),
    ], [
        state("负性自我评价固化"),
        advice("PS-20", "执行计划：写下常对自己说的负面标签，逐条找反例证据；用「我暂时还不会」替代「我不行」；每周尝试一件稍有挑战的事，用行动结果更新自我认知。"),
    ], cf=0.86, priority=11)

    # ========== 专注力 ==========
    r("PS-21", "注意力耗竭", [
        trouble("专注力差"),
    ], [
        state("注意力耗竭"),
        advice("PS-21", "执行计划：一次只做一件事并用 25 分钟番茄钟；关闭非必要通知；把最难任务放在精力最好的时段；每 90 分钟起身活动 5 分钟，保证睡眠是专注的基础。"),
    ], cf=0.82, priority=8)

    r("PS-22", "焦虑相关注意分散", [
        trouble("专注力差"), trouble("焦虑不安"),
    ], [
        state("焦虑相关注意分散"),
        advice("PS-22", "执行计划：每天设定 15 分钟「担忧时间」把杂念集中处理；其余时间出现担忧时记为关键词并延后处理；配合正念呼吸练习，逐步把注意力拉回当下。"),
    ], cf=0.87, priority=12)

    # ========== 综合画像 ==========
    r("PS-23", "严重且缺乏支持", [
        severity("严重"), support("独处"),
    ], [
        state("建议寻求专业心理咨询"),
        advice("PS-23", "严重困扰又缺少可倾诉的人时，请主动求助：联系心理咨询师、学校心理中心或医院心理科；也可先拨打公益心理援助热线。求助是照顾自己的有效方式。⚠️ 本系统不替代专业帮助。"),
    ], cf=0.95, priority=18)

    r("PS-24", "长期中度困扰", [
        duration("超过6个月"), severity("中等"),
    ], [
        state("建议寻求专业心理咨询"),
        advice("PS-24", "困扰持续超过半年且已达中等程度，建议做一次系统评估以明确是否需要专业介入；同时坚持规律作息、运动与社会连接作为基础支持。"),
    ], cf=0.90, priority=15)

    r("PS-25", "哀伤反应", [
        event("亲人变故"), trouble("情绪低落"),
    ], [
        state("哀伤反应"),
        advice("PS-25", "执行计划：接纳哀伤的起伏，不必强求「快点好起来」；保留与逝者相关的纪念方式；向可信赖的人倾诉；若长期无法恢复日常功能，考虑哀伤辅导或专业帮助。"),
    ], cf=0.88, priority=13)

    r("PS-26", "职场倦怠与专注下降", [
        trouble("职业倦怠"), trouble("专注力差"),
    ], [
        state("慢性耗竭型职业倦怠"),
        advice("PS-26", "执行计划：识别高耗能工作节点，设置明确的下班边界；每天留出 30 分钟无屏幕恢复时段；拆解微目标恢复掌控感。"),
    ], cf=0.87, priority=12)

    r("PS-27", "考试焦虑伴自信不足", [
        event("考试压力"), trouble("自信心不足"),
    ], [
        state("评价焦虑与自我效能偏低"),
        advice("PS-27", "执行计划：用「过程可控清单」替代对最终分数的灾难化想象；完成小模块真题后立即正向反馈；避免深夜刷成绩焦虑帖。"),
    ], cf=0.85, priority=11)

    r("PS-28", "人际冲突触发焦虑", [
        trouble("人际冲突"), trouble("焦虑不安"),
    ], [
        state("关系应激性焦虑"),
        advice("PS-28", "执行计划：先用「事实-感受-需求」非暴力沟通句式梳理边界，暂停在情绪高峰期做决定；必要时与安全第三方讨论。"),
    ], cf=0.84, priority=10)

    r("PS-29", "慢性压力兼专业求助联动", [
        C("状态:慢性压力累积", O.EQ, "慢性压力累积"), severity("严重"),
    ], [
        state("长期慢性耗竭转专业干预评估"),
        advice("PS-29", "【二阶推导】慢性压力持续累积已达严重影响日常功能级别，单靠自我调节往往事倍功半：强烈建议预约临床心理科或心理咨询师进行系统评估，同时告知信任亲友协助减负。⚠️ 不替代专业诊疗。"),
    ], cf=0.95, priority=19, desc="二阶推理")

    r("PS-30", "耗竭伴独处孤立危机提示", [
        C("状态:长期慢性耗竭转专业干预评估", O.EQ, "长期慢性耗竭转专业干预评估"), support("独处"),
    ], [
        state("高危心理耗竭与社会支持断联预警"),
        advice("PS-30", "【三阶推导】长期重度耗竭且长期独处无外部支持缓冲时，极易滑向身心彻底倦怠或危机状态：今日即联系一位亲友或拨打各地 24 小时心理援助热线，迈出建立支持连接的第一步。"),
    ], cf=0.96, priority=20, desc="三阶推理")

    # ========== 彩蛋（隐藏规则）==========
    r("PS-EGG-01", "【隐藏】SOLCAT 心晴守护者", [
        C("彩蛋关键词", O.EQ, EGG_SECRET),
    ], [
        state("SOLCAT 心晴守护者"),
        advice("PS-EGG-01", "隐藏身份解锁：你已点亮心晴守护者的技能树。秘籍——照顾情绪先照顾身体：睡够、吃好、动起来、连上人。愿你有觉察，也有被接住的时刻。⚠️ 科普内容不替代专业帮助。"),
    ], cf=0.98, priority=99, desc="输入暗号 solcat心晴 解锁")

    r("PS-EGG-02", "【隐藏】开发者模式", [
        C(EGG_DEV, O.TRUE, True),
    ], [
        state("SOLCAT 心理实验室首席"),
        advice("PS-EGG-02", "Konami 秘籍生效：全部规则已展开。愿你既能看见自己的模式，也能温柔地对待自己。推理，是一件很酷的事。"),
    ], cf=0.98, priority=98, desc="Konami ↑↑↓↓←→←→BA 解锁")

    return kb


def plan(profile: dict, verbose: bool = True) -> dict:
    """给定心理状态画像事实字典，运行调适推理。"""
    kb = build_psychology_kb()
    eng = InferenceEngine(kb)
    facts = [Fact(k, v) for k, v in profile.items()]
    wm = eng.forward(facts)

    states = [
        {"name": f.value, "cf": round(f.cf, 3), "source": f.source}
        for k, f in wm.items() if k.startswith("状态:") and f.cf > 0
    ]
    states.sort(key=lambda x: -x["cf"])
    advices = [
        {"text": f.value, "cf": round(f.cf, 3)}
        for k, f in wm.items() if k.startswith("建议·") and f.cf > 0
    ]
    advices.sort(key=lambda x: -x["cf"])

    if verbose:
        print("=" * 62)
        print("🌱  心理调适专家系统  v2.1")
        print("=" * 62)
        print(DISCLAIMER)
        print("=" * 62)
        print("输入画像:", profile)
        print("\n【可能状态】")
        for d in states:
            print(f"  • {d['name']}  置信度 {d['cf']:.1%}  ({d['source']})")
        print("\n【调适建议 / 何时寻求专业帮助】")
        for a in advices:
            print(f"  → {a['text']}  ({a['cf']:.0%})")
        print("\n【推理轨迹】")
        for line in eng.get_explanation().timeline():
            print("  " + line)
        print("\n" + DISCLAIMER)

    return {
        "states": states,
        "advice": advices,
        "trace": eng.get_explanation().to_dict(),
        "kb_size": len(kb),
    }


def export_kb(path=None):
    kb = build_psychology_kb()
    path = path or os.path.join(os.path.dirname(os.path.abspath(__file__)), "kb.json")
    kb.save(path)
    return path


if __name__ == "__main__":
    export_kb()
    print("已导出 kb.json，规则数:", len(build_psychology_kb()))
    plan({
        "困扰类型": ["睡眠问题", "焦虑不安", "压力过大"],
        "持续时间": "2周至1个月",
        "严重程度": "中等",
        "生活事件": "工作变动",
        "支持系统": "家人朋友",
    })
