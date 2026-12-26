# -*- coding: UTF-8 -*-
"""
智能菜谱搭配专家系统 —— 领域知识库
====================================
复用 /workspace/newrepos/expert-system/engine/core.py 的推理内核。
事实：食材（多选）+ 口味 + 场景 + 忌口（多选）。
结论：推荐菜品 + 置信度 + 做法要点 + 搭配建议。
25+ 条产生式规则，轻松愉快的风格。

本知识库仅供参考，做饭有风险，下厨需谨慎（笑）。
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "engine"))
from core import KnowledgeBase, Rule, Condition, Action, Operator, Fact, InferenceEngine  # noqa: E402


EGG_SECRET = "solcat黑暗料理"
EGG_DEV = "开发者模式"


def build_chef_kb() -> KnowledgeBase:
    kb = KnowledgeBase(
        "智能菜谱搭配专家系统",
        "根据手头食材、口味、场景与忌口，用 CF 不确定性推理推荐菜谱 —— 仅供参考，祝你吃得开心",
    )
    kb.version = "2.1"
    kb.author = "SOLCAT Expert Systems Lab"
    kb.meta = {
        "disclaimer": "菜谱仅供参考，请根据实际食材与身体状况调整。",
        "egg": EGG_SECRET,
        "ingredients": ["鸡蛋", "番茄", "土豆", "鸡肉", "牛肉", "豆腐", "青椒", "洋葱",
                        "大蒜", "米饭", "面条", "虾", "青菜", "蘑菇", "胡萝卜", "牛奶",
                        "面粉", "香蕉", "柠檬"],
    }

    C = KnowledgeBase.condition
    A = KnowledgeBase.action
    O = Operator

    def r(rule_id, name, conds, acts, cf=0.9, priority=0, desc=""):
        kb.add(Rule(rule_id, name, conds, acts, cf=cf, priority=priority,
                    description=desc, tags={"菜谱推荐", "美食"}))

    def has(ing):
        return C("食材", O.CONTAINS, ing)

    def avoid(tag):
        return C("忌口", O.CONTAINS, tag, negate=True)

    def dish(name):
        return A("菜品:" + name, name, 1.0, "assert")

    def advice(rule_id, text):
        return A("建议·" + rule_id, text, 1.0, "recommend")

    # ========== 家常快手 ==========
    r("CHEF-01", "番茄炒蛋", [
        has("番茄"), has("鸡蛋"),
        C("场景", O.IN, ["快手", "早餐"]),
    ], [
        dish("番茄炒蛋"),
        advice("CHEF-01", "做法要点：蛋液加少许清水更嫩，先炒蛋盛出，番茄炒出汁后回锅翻匀。搭配：米饭或馒头，汤汁拌饭一绝。"),
    ], cf=0.92, priority=12, desc="国民家常菜，永远不会出错")

    r("CHEF-02", "青椒土豆丝", [
        has("土豆"), has("青椒"),
        C("口味", O.IN, ["辣", "酸辣", "咸鲜"]),
    ], [
        dish("青椒土豆丝"),
        advice("CHEF-02", "做法要点：土豆切丝后泡水去淀粉，大火快炒，出锅前沿锅边淋醋更脆。搭配：粥或米饭。"),
    ], cf=0.90, priority=10)

    r("CHEF-03", "酸辣土豆丝", [
        has("土豆"), C("口味", O.EQ, "酸辣"),
    ], [
        dish("酸辣土豆丝"),
        advice("CHEF-03", "做法要点：干辣椒炝锅，土豆丝大火翻炒，白醋分两次加入保持脆爽。搭配：小米粥解辣。"),
    ], cf=0.88, priority=10)

    r("CHEF-04", "蛋炒饭", [
        has("米饭"), has("鸡蛋"), C("场景", O.EQ, "快手"),
    ], [
        dish("蛋炒饭"),
        advice("CHEF-04", "做法要点：隔夜饭更佳，先炒蛋再下饭，粒粒分明靠大火快翻。搭配：紫菜汤或腌萝卜。"),
    ], cf=0.93, priority=13)

    r("CHEF-05", "蒜蓉炒青菜", [
        has("青菜"), has("大蒜"), C("场景", O.EQ, "快手"),
        C("口味", O.IN, ["清淡", "咸鲜"]),
    ], [
        dish("蒜蓉炒青菜"),
        advice("CHEF-05", "做法要点：大火热锅，蒜末爆香后下青菜，30 秒断生出锅保翠绿。搭配：任何主食。"),
    ], cf=0.88, priority=9)

    r("CHEF-06", "洋葱炒蛋", [
        has("洋葱"), has("鸡蛋"), C("场景", O.EQ, "快手"),
    ], [
        dish("洋葱炒蛋"),
        advice("CHEF-06", "做法要点：洋葱先炒至微透明出甜味，再倒入蛋液凝固后翻散。搭配：烙饼或米饭。"),
    ], cf=0.84, priority=8)

    # ========== 下饭 / 重口 ==========
    r("CHEF-07", "麻婆豆腐", [
        has("豆腐"), C("口味", O.EQ, "辣"),
    ], [
        dish("麻婆豆腐"),
        advice("CHEF-07", "做法要点：豆腐焯水去豆腥，豆瓣酱炒红油，勾芡分三次；起锅撒花椒粉。搭配：白米饭，堪称米饭杀手。"),
    ], cf=0.89, priority=11)

    r("CHEF-08", "宫保鸡丁", [
        has("鸡肉"), C("口味", O.IN, ["辣", "酸辣"]),
        C("场景", O.EQ, "宴客"),
    ], [
        dish("宫保鸡丁"),
        advice("CHEF-08", "做法要点：鸡丁上浆滑油，糖醋比例约 1:1，花生最后下保持酥脆。搭配：米饭与清爽汤品。"),
    ], cf=0.91, priority=12)

    r("CHEF-09", "青椒牛肉丝", [
        has("牛肉"), has("青椒"), C("口味", O.EQ, "咸鲜"),
        C("场景", O.EQ, "快手"),
    ], [
        dish("青椒牛肉丝"),
        advice("CHEF-09", "做法要点：牛肉逆纹切丝，用蛋清淀粉抓浆，大火快炒不过久。搭配：米饭或卷饼。"),
    ], cf=0.86, priority=9)

    # ========== 宴客硬菜 ==========
    r("CHEF-10", "番茄牛腩", [
        has("牛肉"), has("番茄"), C("场景", O.EQ, "宴客"),
    ], [
        dish("番茄牛腩"),
        advice("CHEF-10", "做法要点：牛腩冷水下锅焯水，番茄炒出沙后炖 1.5 小时，最后收汁。搭配：米饭或宽面，宴客倍有面子。"),
    ], cf=0.94, priority=14, desc="宴客首选，香气逼人")

    r("CHEF-11", "蒜香虾", [
        has("虾"), has("大蒜"), C("场景", O.EQ, "宴客"),
    ], [
        dish("蒜香虾"),
        advice("CHEF-11", "做法要点：虾开背去虾线，蒜蓉分两次放，一半炝锅一半最后撒。搭配：白葡萄酒或柠檬水。"),
    ], cf=0.90, priority=12)

    r("CHEF-12", "红烧牛肉", [
        has("牛肉"), C("场景", O.EQ, "宴客"), C("口味", O.EQ, "咸鲜"),
    ], [
        dish("红烧牛肉"),
        advice("CHEF-12", "做法要点：糖色炒至枣红，下牛肉翻炒上色，加香料小火慢炖。搭配：米饭或手工面。"),
    ], cf=0.92, priority=13)

    r("CHEF-13", "土豆炖牛肉", [
        has("土豆"), has("牛肉"), C("口味", O.EQ, "咸鲜"),
        C("场景", O.EQ, "宴客"),
    ], [
        dish("土豆炖牛肉"),
        advice("CHEF-13", "做法要点：牛肉先炖 40 分钟再下土豆，避免土豆烂成糊。搭配：米饭，汤汁拌饭香。"),
    ], cf=0.90, priority=12)

    # ========== 减脂 / 清淡 ==========
    r("CHEF-14", "减脂鸡胸沙拉", [
        has("鸡肉"), has("青菜"), C("场景", O.EQ, "减脂"),
    ], [
        dish("减脂鸡胸沙拉"),
        advice("CHEF-14", "做法要点：鸡胸用盐、黑胡椒、柠檬腌 15 分钟，煎至两面金黄切条；酱汁用酸奶+柠檬汁。搭配：全麦面包。"),
    ], cf=0.94, priority=14)

    r("CHEF-15", "蘑菇豆腐汤", [
        has("蘑菇"), has("豆腐"), C("口味", O.EQ, "清淡"),
        C("场景", O.EQ, "减脂"),
    ], [
        dish("蘑菇豆腐汤"),
        advice("CHEF-15", "做法要点：蘑菇先干煸出鲜味再加水，豆腐最后放，少许盐和白胡椒调味。搭配：杂粮饭。"),
    ], cf=0.90, priority=11)

    r("CHEF-16", "柠檬蜂蜜水", [
        has("柠檬"), C("场景", O.EQ, "减脂"),
        C("口味", O.IN, ["酸", "清淡"]),
    ], [
        dish("柠檬蜂蜜水"),
        advice("CHEF-16", "做法要点：柠檬用盐搓洗切片，温水（不超过 60℃）冲泡以免破坏风味。搭配：晨起或运动后饮用。"),
    ], cf=0.80, priority=7)

    r("CHEF-17", "虾仁豆腐羹", [
        has("虾"), has("豆腐"), C("口味", O.EQ, "清淡"),
    ], [
        dish("虾仁豆腐羹"),
        advice("CHEF-17", "做法要点：虾仁上浆滑熟，豆腐切丁，高汤煮开后薄芡，淋蛋液成蛋花。搭配：米饭或单独作汤。"),
    ], cf=0.89, priority=11)

    # ========== 早餐 / 甜品 ==========
    r("CHEF-18", "胡萝卜鸡蛋饼", [
        has("胡萝卜"), has("鸡蛋"), has("面粉"), C("场景", O.EQ, "早餐"),
        avoid("无麸质"),
    ], [
        dish("胡萝卜鸡蛋饼"),
        advice("CHEF-18", "做法要点：胡萝卜擦丝，面糊稠度以能挂勺为准，小火两面煎金黄。搭配：豆浆或牛奶。"),
    ], cf=0.90, priority=12)

    r("CHEF-19", "香蕉牛奶昔", [
        has("香蕉"), has("牛奶"), C("口味", O.EQ, "甜"),
        avoid("乳糖不耐"),
    ], [
        dish("香蕉牛奶昔"),
        advice("CHEF-19", "做法要点：香蕉切块冷冻 1 小时，与牛奶一起打 30 秒，可加少许蜂蜜。搭配：早餐或下午茶。"),
    ], cf=0.92, priority=12)

    r("CHEF-20", "牛奶炖蛋", [
        has("牛奶"), has("鸡蛋"), C("口味", O.EQ, "甜"),
        avoid("乳糖不耐"),
    ], [
        dish("牛奶炖蛋"),
        advice("CHEF-20", "做法要点：蛋奶液过筛两次，盖上保鲜膜扎孔，小火蒸 12 分钟关火焖 3 分钟。搭配：水果点缀。"),
    ], cf=0.88, priority=10)

    r("CHEF-21", "蒸蛋羹", [
        has("鸡蛋"), C("口味", O.EQ, "清淡"), avoid("无麸质"),
    ], [
        dish("蒸蛋羹"),
        advice("CHEF-21", "做法要点：蛋水比 1:1.5，温水搅匀过筛，盖保鲜膜中小火蒸 10 分钟。搭配：几滴香油与葱花。"),
    ], cf=0.90, priority=11)

    r("CHEF-22", "阳春面", [
        has("面条"), C("场景", O.IN, ["早餐", "快手"]), avoid("无麸质"),
    ], [
        dish("阳春面"),
        advice("CHEF-22", "做法要点：碗底放猪油、生抽、葱花，冲入滚烫高汤，面条另锅煮熟捞入。搭配：煎蛋或青菜。"),
    ], cf=0.86, priority=9)

    # ========== 忌口 / 特殊场景 ==========
    r("CHEF-23", "罗汉斋（纯素）", [
        C("忌口", O.CONTAINS, "素食"), has("蘑菇"), has("青菜"), has("豆腐"),
    ], [
        dish("罗汉斋（纯素）"),
        advice("CHEF-23", "做法要点：各类菌菇蔬菜分次下锅，豆腐煎香，蚝油换成香菇酱调味。搭配：米饭。"),
    ], cf=0.93, priority=14, desc="严格素食友好")

    r("CHEF-24", "夜宵泡面升级版", [
        has("面条"), has("鸡蛋"), C("场景", O.EQ, "夜宵"),
    ], [
        dish("夜宵泡面升级版"),
        advice("CHEF-24", "做法要点：泡面煮到七分熟加青菜和蛋，出锅前撒葱花；调料包放一半更健康。搭配：别吃太晚。"),
    ], cf=0.87, priority=10)

    r("CHEF-25", "凉拌胡萝卜丝", [
        has("胡萝卜"), C("口味", O.IN, ["酸", "酸辣"]), C("场景", O.EQ, "快手"),
    ], [
        dish("凉拌胡萝卜丝"),
        advice("CHEF-25", "做法要点：胡萝卜切细丝，盐腌 5 分钟后挤水，加醋、糖、香油拌匀。搭配：粥或作为开胃小菜。"),
    ], cf=0.80, priority=7)

    r("CHEF-26", "无麸质鸡肉蔬菜饭", [
        has("鸡肉"), has("米饭"), has("青菜"), C("忌口", O.CONTAINS, "无麸质"),
    ], [
        dish("无麸质鸡肉蔬菜饭"),
        advice("CHEF-26", "做法要点：只用米饭与天然食材，避免酱油（含小麦），用盐和柠檬汁调味。搭配：清汤。"),
    ], cf=0.91, priority=13)

    r("CHEF-27", "番茄菌菇牛腩汤", [
        has("番茄"), has("蘑菇"), has("牛肉"), C("口味", O.IN, ["清淡", "酸", "咸鲜"]),
    ], [
        dish("番茄菌菇牛腩汤"),
        advice("CHEF-27", "做法要点：牛腩焯水后加番茄沙司炖 50 分钟，最后 10 分钟下口蘑提鲜，少油高蛋白。搭配：杂粮饭。"),
    ], cf=0.90, priority=12)

    r("CHEF-28", "蒜香柠檬烤鸡腿", [
        has("鸡肉"), has("大蒜"), has("柠檬"), C("场景", O.IN, ["宴客", "减脂"]),
    ], [
        dish("蒜香柠檬烤鸡腿"),
        advice("CHEF-28", "做法要点：鸡肉划刀用蒜末、柠檬汁与黑胡椒腌制 20 分钟，空气炸锅 190℃ 烤 22 分钟。搭配：烤时蔬。"),
    ], cf=0.89, priority=11)

    r("CHEF-29", "家常快手两菜套餐", [
        C("菜品:番茄炒蛋", O.EQ, "番茄炒蛋"), C("菜品:蒜蓉炒青菜", O.EQ, "蒜蓉炒青菜"),
    ], [
        dish("家常快手两菜一饭套餐"),
        advice("CHEF-29", "【二阶搭配】番茄炒蛋配蒜蓉炒青菜荤素酸甜互补，15 分钟同步出锅，配米饭最下饭。"),
    ], cf=0.92, priority=15, desc="二阶推理")

    r("CHEF-30", "宴客硬菜双拼菜单", [
        C("菜品:番茄牛腩", O.EQ, "番茄牛腩"), C("菜品:蒜香虾", O.EQ, "蒜香虾"),
    ], [
        dish("宴客红白硬菜双拼席"),
        advice("CHEF-30", "【二阶搭配】浓汤番茄牛腩配清爽蒜香虾兼顾老少口味，建议先炖牛腩再快炒蒜香虾压轴上桌。"),
    ], cf=0.93, priority=16, desc="二阶推理")

    r("CHEF-31", "家常三菜均衡升级宴", [
        C("菜品:家常快手两菜一饭套餐", O.EQ, "家常快手两菜一饭套餐"), has("豆腐"),
    ], [
        dish("三菜均衡快手家庭餐"),
        advice("CHEF-31", "【三阶搭配】在番茄炒蛋+蒜蓉青菜基础上，顺手滚一碗热麻婆豆腐或清淡豆腐汤，蛋白质与维C 全部拉满。"),
    ], cf=0.94, priority=17, desc="三阶推理")

    # ========== 彩蛋（隐藏规则）==========
    r("CHEF-EGG-01", "【隐藏】SOLCAT 黑洞熔岩炭烤香蕉披萨", [
        C("彩蛋关键词", O.EQ, EGG_SECRET),
    ], [
        dish("SOLCAT 黑洞熔岩炭烤香蕉披萨"),
        advice("CHEF-EGG-01", "隐藏菜谱：香蕉 + 花生酱 + 辣椒粉 + 黑洞芝士，烤箱 250℃ 烤至表面出现事件视界。食用时请佩戴护目镜。"),
    ], cf=0.99, priority=99, desc="输入暗号 solcat黑暗料理 解锁")

    r("CHEF-EGG-02", "【隐藏】开发者模式分子料理", [
        C(EGG_DEV, O.TRUE, True),
    ], [
        dish("SOLCAT 实验室分子料理"),
        advice("CHEF-EGG-02", "Konami 秘籍生效：液氮香蕉球、反向煎蛋、零重力沙拉。推理，是一件很酷的事。"),
    ], cf=0.99, priority=98, desc="Konami ↑↑↓↓←→←→BA 解锁")

    return kb


def recommend(ingredients: dict, verbose: bool = True) -> dict:
    """给定事实字典，运行菜谱推荐。"""
    kb = build_chef_kb()
    eng = InferenceEngine(kb)
    facts = [Fact(k, v) for k, v in ingredients.items()]
    wm = eng.forward(facts)

    dishes = [
        {"name": f.value, "cf": round(f.cf, 3), "source": f.source}
        for k, f in wm.items() if k.startswith("菜品:") and f.cf > 0
    ]
    dishes.sort(key=lambda x: -x["cf"])
    advices = [
        {"text": f.value, "cf": round(f.cf, 3)}
        for k, f in wm.items() if k.startswith("建议·") and f.cf > 0
    ]
    advices.sort(key=lambda x: -x["cf"])

    if verbose:
        print("=" * 62)
        print("🍳  智能菜谱搭配专家系统  v2.1")
        print("=" * 62)
        print("输入事实:", ingredients)
        print("\n【推荐菜品】")
        for d in dishes:
            print(f"  • {d['name']}  匹配度 {d['cf']:.1%}  ({d['source']})")
        print("\n【做法与搭配建议】")
        for a in advices:
            print(f"  → {a['text']}  ({a['cf']:.0%})")
        print("\n【推理轨迹】")
        for line in eng.get_explanation().timeline():
            print("  " + line)
        print("\n仅供参考，祝你吃得开心！")

    return {
        "dishes": dishes,
        "advice": advices,
        "trace": eng.get_explanation().to_dict(),
        "kb_size": len(kb),
    }


def export_kb(path=None):
    kb = build_chef_kb()
    path = path or os.path.join(os.path.dirname(os.path.abspath(__file__)), "kb.json")
    kb.save(path)
    return path


if __name__ == "__main__":
    export_kb()
    print("已导出 kb.json，规则数:", len(build_chef_kb()))
    recommend({
        "食材": ["番茄", "鸡蛋", "米饭"],
        "口味": "咸鲜",
        "场景": "快手",
        "忌口": [],
    })
