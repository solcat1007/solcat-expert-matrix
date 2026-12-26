# -*- coding: UTF-8 -*-
'''
个人理财规划专家系统
==================================================
复用 SOLCAT 专家系统内核（engine/core.py）构建的领域知识库。
共 28 条产生式规则，含 1 条隐藏彩蛋规则。
运行 `python3 kb.py --export` 导出 kb.json。
'''
import json, os, sys

_HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(_HERE, "engine"),
           os.path.join(_HERE, "..", "expert-system", "engine")):
    if os.path.isdir(_p):
        sys.path.insert(0, _p)
        break
from core import (KnowledgeBase, Rule, Condition, Action, Operator,
                  Fact, InferenceEngine, EGG_BANNER)

_RULES_JSON = r'''[{"id":"FIN-01","name":"应急金储备","cf":0.92,"level":"保守型","diag":"应急金规划","advice":"资产配置：先预留 3-6 个月家庭必要开支作为应急金，以活期/货币基金形式存放。产品类别：现金、货币基金、短债基金。风险提示：应急金首要目标是流动性与安全，不追求高收益，切勿投入股票或长期封闭产品。","conds":[["理财目标","contains","应急金",true,false]],"priority":22,"desc":"","egg":null},{"id":"FIN-02","name":"低收入月光族储蓄","cf":0.85,"level":"稳健型","diag":"储蓄起步规划","advice":"资产配置：采用「先储蓄后消费」，每月工资到账即划转 10%-20% 至独立账户。产品类别：银行定存、货币基金、国债逆回购。风险提示：收入有限时优先建立 1 个月应急垫，避免接触信用贷与杠杆。","conds":[["收入区间","==","月薪5千以下",true,false]],"priority":16,"desc":"","egg":null},{"id":"FIN-03","name":"工薪阶层稳健储蓄","cf":0.88,"level":"稳健型","diag":"工薪家庭储蓄配置","advice":"资产配置：按 50/30/20 法则分配必要开支、弹性消费与储蓄投资。产品类别：定期存款、债券基金、货币基金。风险提示：保持 6 个月应急金后再考虑权益类资产。","conds":[["收入区间","==","5千-1万",true,false]],"priority":17,"desc":"","egg":null},{"id":"FIN-04","name":"双职工家庭资产配置","cf":0.89,"level":"平衡型","diag":"双职工家庭配置","advice":"资产配置：家庭资产按「活钱/保障/稳健/进取」四账户分层，建议权益类占比不超过 (80-年龄)%。产品类别：指数基金、债券基金、保险、货币基金。风险提示：夫妻应就风险偏好达成一致，避免重复投保。","conds":[["家庭状况","==","双职工无子女",true,false]],"priority":18,"desc":"","egg":null},{"id":"FIN-05","name":"子女教育金规划","cf":0.91,"level":"稳健型","diag":"子女教育金规划","advice":"资产配置：教育金期限明确、刚性支出，宜采用目标日期基金或「债券+定投指数」组合，临近用款逐年降低权益比例。产品类别：教育金保险、债券基金、指数基金定投。风险提示：切勿挪用应急金或借债投资教育金。","conds":[["理财目标","contains","子女教育",true,false]],"priority":21,"desc":"","egg":null},{"id":"FIN-06","name":"长期养老储备复利","cf":0.93,"level":"平衡型","diag":"养老储备规划","advice":"资产配置：距离退休 10 年以上，可提升权益类比例至 50%-70%，利用时间换取复利。产品类别：宽基指数基金、养老目标基金（FOF）、年金险。风险提示：养老投资忌频繁申赎，注意费率对长期收益的侵蚀。","conds":[["理财目标","contains","养老储备",true,false],["投资期限","==","10年以上",true,false]],"priority":24,"desc":"","egg":null},{"id":"FIN-07","name":"退休人群保守配置","cf":0.94,"level":"保守型","diag":"退休期资产配置","advice":"资产配置：以本金安全和稳定现金流为核心，权益类比例建议不超过 20%-30%。产品类别：大额存单、国债、货币基金、养老年金。风险提示：警惕以高息为诱饵的非法集资，提防长寿风险与医疗支出。","conds":[["家庭状况","==","退休",true,false]],"priority":25,"desc":"","egg":null},{"id":"FIN-08","name":"保守型风险偏好","cf":0.9,"level":"保守型","diag":"保守型投资者配置","advice":"资产配置：固收类占 80% 以上，权益类少量参与。产品类别：国债、银行定存、货币基金、低风险银行理财。风险提示：低风险意味着低预期收益，需接受收益跑输通胀的可能。","conds":[["风险偏好","==","保守型",true,false]],"priority":20,"desc":"","egg":null},{"id":"FIN-09","name":"稳健型风险偏好","cf":0.89,"level":"稳健型","diag":"稳健型投资者配置","advice":"资产配置：固收为主、权益为辅，典型比例 7:3。产品类别：债券基金、固收+基金、二级债基、少量指数基金。风险提示：固收+ 并非保本，需关注回撤与信用踩雷风险。","conds":[["风险偏好","==","稳健型",true,false]],"priority":20,"desc":"","egg":null},{"id":"FIN-10","name":"平衡型风险偏好","cf":0.9,"level":"平衡型","diag":"平衡型投资者配置","advice":"资产配置：股债均衡，建议 5:5 或 6:4，并坚持定期再平衡。产品类别：沪深300指数基金、中证500指数基金、债券基金、黄金ETF。风险提示：再平衡可平滑波动，但无法消除系统性风险。","conds":[["风险偏好","==","平衡型",true,false]],"priority":21,"desc":"","egg":null},{"id":"FIN-11","name":"成长型风险偏好","cf":0.91,"level":"进取型","diag":"成长型投资者配置","advice":"资产配置：权益类占 60%-80%，以宽基指数为核心卫星配置行业主题。产品类别：指数基金、股票型基金、可转债基金。风险提示：需承受 20% 以上阶段性回撤，切勿在暴跌时恐慌性清仓。","conds":[["风险偏好","==","成长型",true,false]],"priority":22,"desc":"","egg":null},{"id":"FIN-12","name":"进取型风险偏好","cf":0.92,"level":"进取型","diag":"进取型投资者配置","advice":"资产配置：权益类 80% 以上，可适度使用行业轮动与全球分散。产品类别：股票、行业ETF、QDII基金、可转债。风险提示：高波动伴随高概率亏损，务必用闲钱投资并严格止损。","conds":[["风险偏好","==","进取型",true,false]],"priority":23,"desc":"","egg":null},{"id":"FIN-13","name":"房贷家庭优先还贷","cf":0.9,"level":"债务优先","diag":"房贷家庭配置","advice":"资产配置：房贷利率若高于稳健理财收益率，优先提前还贷或缩短年限；保留应急金后再投资。产品类别：货币基金、短债基金。风险提示：提前还贷会损失流动性，需结合收入稳定性判断。","conds":[["负债情况","==","房贷",true,false]],"priority":22,"desc":"","egg":null},{"id":"FIN-14","name":"车贷与消费贷清偿","cf":0.88,"level":"债务优先","diag":"消费债务清偿规划","advice":"资产配置：优先偿还高息消费贷与车贷，使用「滚雪球」或「雪崩」法。产品类别：无（以还债为主）。风险提示：严禁以贷养贷，关闭不必要的分期与信用额度。","conds":[["负债情况","==","车贷",true,false]],"priority":21,"desc":"","egg":null},{"id":"FIN-15","name":"多笔负债整合","cf":0.89,"level":"债务优先","diag":"多笔负债整合规划","advice":"资产配置：列出全部债务的利率与期限，先还利率最高者，必要时申请低息置换。产品类别：低息消费贷（仅用于置换）。风险提示：警惕债务重组骗局，避免再次新增负债。","conds":[["负债情况","==","多笔负债",true,false]],"priority":22,"desc":"","egg":null},{"id":"FIN-16","name":"买房首付短期储备","cf":0.88,"level":"稳健型","diag":"购房首付规划","advice":"资产配置：首付资金 1-3 年内要用，应以保本和流动性为先，不建议投入权益市场。产品类别：定期存款、大额存单、货币基金、短债基金。风险提示：首付比例与贷款政策可能变化，预留额外税费空间。","conds":[["理财目标","contains","买房首付",true,false]],"priority":20,"desc":"","egg":null},{"id":"FIN-17","name":"短期消费资金管理","cf":0.87,"level":"保守型","diag":"短期资金管理","advice":"资产配置：随时可能使用的资金放入 T+0 或 T+1 产品，兼顾收益与取用便利。产品类别：货币基金、银行活期+、国债逆回购。风险提示：勿为追求几厘收益牺牲流动性。","conds":[["投资期限","==","1年内",true,false]],"priority":19,"desc":"","egg":null},{"id":"FIN-18","name":"家庭保障型保险配置","cf":0.9,"level":"稳健型","diag":"家庭保险规划","advice":"资产配置：先配置医疗险、意外险与定期寿险，再考虑重疾险，保费建议不超过家庭年收入 10%。产品类别：百万医疗险、意外险、定期寿险、重疾险。风险提示：先保障后理财，谨慎对待返还型与分红型产品。","conds":[["理财目标","contains","保险保障",true,false]],"priority":21,"desc":"","egg":null},{"id":"FIN-19","name":"高收入税务优化","cf":0.86,"level":"平衡型","diag":"高收入税务规划","advice":"资产配置：在合规前提下利用专项附加扣除、年金与长期投资工具进行税务递延。产品类别：个人养老金账户、企业年金、长期持有基金。风险提示：一切税务安排须合法合规，远离避税黑产。","conds":[["收入区间","==","5万以上",true,false]],"priority":18,"desc":"","egg":null},{"id":"FIN-20","name":"财富传承规划","cf":0.85,"level":"稳健型","diag":"财富传承规划","advice":"资产配置：通过遗嘱、保险金信托与终身寿险指定受益人实现有序传承。产品类别：终身寿险、保险金信托、公证遗嘱。风险提示：传承安排涉及复杂法律问题，务必咨询专业律师与税务师。","conds":[["理财目标","contains","财富传承",true,false]],"priority":18,"desc":"","egg":null},{"id":"FIN-21","name":"短期限流动性优先","cf":0.88,"level":"保守型","diag":"短期投资流动性管理","advice":"资产配置：投资期限不足 1 年时回避股票与长期债基，以货币工具为主。产品类别：货币基金、同业存单指数基金、短债基金。风险提示：短期波动可能吞噬收益，时间不站在你这边。","conds":[["投资期限","==","1-3年",true,false]],"priority":18,"desc":"","egg":null},{"id":"FIN-22","name":"投资经验不足先学习","cf":0.84,"level":"风险提示","diag":"投资经验不足提示","advice":"资产配置：从货币基金与指数基金定投开始，用小额资金积累经验。产品类别：货币基金、宽基指数基金。风险提示：不懂不投，警惕「稳赚不赔」话术与荐股群。","conds":[["投资经验","contains","无投资经验",true,false]],"priority":16,"desc":"","egg":null},{"id":"FIN-23","name":"青年提高权益比例","cf":0.87,"level":"进取型","diag":"青年长期配置","advice":"资产配置：年龄 30 岁以下、收入稳定，可适当提高权益类比例至 60%-80%。产品类别：宽基指数基金、指数增强基金、QDII。风险提示：年轻不是盲目冒险的理由，仍需保留应急金。","conds":[["年龄","<",30,true,false]],"priority":19,"desc":"","egg":null},{"id":"FIN-24","name":"临近退休降低风险","cf":0.91,"level":"稳健型","diag":"中老年风险缓释","advice":"资产配置：年龄 50 岁以上逐步降低权益比例至 30% 以下，增加稳健现金流资产。产品类别：债券基金、年金险、大额存单。风险提示：避免为追求收益参与高风险投资。","conds":[["年龄",">=",50,true,false]],"priority":22,"desc":"","egg":null},{"id":"FIN-25","name":"持仓集中度风险","cf":0.86,"level":"风险提示","diag":"资产集中度风险","advice":"资产配置：单一资产或单一行业占比过高时，应分散至不同资产类别与地区。产品类别：宽基指数基金、债券基金、黄金ETF、QDII。风险提示：分散不能消除系统性风险，但可降低非系统性风险。","conds":[["投资经验","contains","股票",true,false]],"priority":17,"desc":"","egg":null},{"id":"FIN-26","name":"基金定投微笑曲线","cf":0.88,"level":"平衡型","diag":"基金定投策略","advice":"资产配置：选定宽基指数基金，按月固定金额投入并在下跌期坚持扣款。产品类别：沪深300/中证500指数基金、红利指数基金。风险提示：定投需 3-5 年以上周期，无法保证盈利。","conds":[["投资经验","contains","基金定投",true,false]],"priority":19,"desc":"","egg":null},{"id":"FIN-27","name":"风险偏好与期限错配","cf":0.87,"level":"风险提示","diag":"风险期限错配提示","advice":"资产配置：短期目标不应匹配高风险产品，长期目标也不宜过度保守。产品类别：按期限匹配货币/债券/权益资产。风险提示：错配是个人理财最常见的亏损原因之一。","conds":[["投资期限","==","5-10年",true,false],["风险偏好","==","保守型",true,false]],"priority":16,"desc":"","egg":null},{"id":"FIN-28","name":"养老年金与长周期复利配置","cf":0.9,"level":"稳健型","diag":"中青年10年以上养老储备权益+固收配置","advice":"10 年以上长期养老资金可承受短期波动以换取抗通胀复利：采用「宽基指数基金定投 + 个人养老金税优账户 + 分红/红利低波」组合，临近退休前 5 年逐步向国债/存单迁移。","conds":[["理财目标","contains","养老储备"],["投资期限","==","10年以上"],["年龄","<=",45]],"priority":25,"desc":"","egg":null},{"id":"FIN-29","name":"多笔高息负债雪球清偿顺序","cf":0.95,"level":"债务优先","diag":"多笔高息消费贷优先级重组清偿方案","advice":"同时背负多笔负债尤其含高息消费贷时，理财投资收益通常跑不赢贷款真实年化利率（APR）：暂停高风险投资，保留 3 个月应急金后按利率从高到低「雪崩法」提前还清高息贷。","conds":[["负债情况","==","多笔负债"],["理财目标","contains","债务清偿"]],"priority":30,"desc":"","egg":null},{"id":"FIN-30","name":"家庭顶梁柱重疾与定期寿险托底","cf":0.91,"level":"稳健型","diag":"上有老下有小家庭保障杠杆优先级","advice":"家庭经济支柱承担子女教育与赡养老人双重责任：优先用年收入 5%–8% 配置「百万医疗 + 定期寿险（保额覆盖房贷及5年家庭支出）+ 重疾险」，先保障后投资。","conds":[["家庭状况","==","上有老下有小"],["理财目标","contains","保险保障"]],"priority":27,"desc":"","egg":null},{"id":"FIN-31","name":"保守长周期配置叠加定投矫正","cf":0.89,"level":"平衡型","diag":"长周期保守配置防购买力贬值渐变方案","advice":"【二阶推导】在 5–10 年以上长周期仍全仓极度保守存款会面临长期实际购买力缩水：在保留 70% 大额存单/国债底仓基础上，将 20%–30% 分批定投低波动红利或沪深300宽基以平衡通胀。","conds":[["结论:风险期限错配提示","==","风险期限错配提示"],["投资经验","contains","基金定投"]],"priority":31,"desc":"二阶推理","egg":null},{"id":"FIN-32","name":"进取增值叠加应急金防断流底线","cf":0.93,"level":"风险提示","diag":"高波动配置前先锁死6个月刚性应急备用金","advice":"【三阶推导】已有长期限配置并伴高风险偏好时，最致命的风险是在市场大跌时因突发用钱被迫割肉：务必先将 6 个月刚性生活费隔离在货币基金/活期中，再用闲钱参与权益市场。","conds":[["结论:应急金规划","==","应急金规划"],["风险偏好","==","进取型"]],"priority":32,"desc":"三阶推理","egg":null},{"id":"FIN-EGG","name":"SOLCAT 财富密码","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT 财富密码（隐藏）","advice":"【隐藏规则】关键词输入「solcat财富密码」触发。秘籍：真正的财富，是让复利与时间站在你这边，也别忘记每月留一点钱给自己喜欢的事。","conds":[["关键词","contains","solcat财富密码",true,false]],"priority":99,"desc":"","egg":"★ 你已解锁「SOLCAT 财富密码」：最好的投资，是投资自己的认知。"}]'''
_FACTS_JSON = r'''{"multi": [{"key": "理财目标", "label": "理财目标（可多选）", "options": ["应急金", "子女教育", "养老储备", "买房首付", "保险保障", "债务清偿", "财富传承", "资产增值"]}, {"key": "投资经验", "label": "现有资产/投资经验（可多选）", "options": ["银行储蓄", "货币基金", "债券", "股票", "基金定投", "保险", "房产", "无投资经验"]}], "single": [{"key": "风险偏好", "label": "风险偏好", "options": ["保守型", "稳健型", "平衡型", "成长型", "进取型"]}, {"key": "家庭状况", "label": "家庭状况", "options": ["单身", "双职工无子女", "有子女", "上有老下有小", "退休"]}, {"key": "投资期限", "label": "投资期限", "options": ["1年内", "1-3年", "3-5年", "5-10年", "10年以上"]}, {"key": "收入区间", "label": "月收入区间", "options": ["月薪5千以下", "5千-1万", "1万-2万", "2万-5万", "5万以上"]}, {"key": "负债情况", "label": "负债情况", "options": ["无负债", "房贷", "车贷", "消费贷", "多笔负债"]}], "number": [{"key": "年龄", "label": "年龄（岁）", "min": 18, "max": 100}, {"key": "可投资金额", "label": "可投资金额（万元）", "min": 0, "max": 10000}], "text": [{"key": "关键词", "label": "特殊关键词（可选）", "placeholder": "有隐藏线索就填…"}], "demo": {"理财目标": ["养老储备", "应急金"], "投资经验": ["基金定投", "货币基金"], "风险偏好": "平衡型", "家庭状况": "有子女", "投资期限": "10年以上", "收入区间": "1万-2万", "负债情况": "房贷", "年龄": 35, "可投资金额": 50}}'''
LEVEL_CF = {'进取型': 1.0, '债务优先': 1.0, '风险提示': 1.0, '平衡型': 1.0, '稳健型': 1.0, '保守型': 1.0, '彩蛋模式': 1.0}
FACT_CONFIG = json.loads(_FACTS_JSON)
DISCLAIMER = "本系统仅供理财科普与娱乐演示，不构成投资建议或收益承诺。投资有风险，入市需谨慎；任何决策请结合自身情况并咨询持牌专业人士。"


def build_kb():
    kb = KnowledgeBase("个人理财规划专家系统", "资产配置 · 风险偏好 · 储蓄保险 · 养老规划 · 25+ 产生式规则")
    kb.version = "2.1"
    kb.author = "SOLCAT Expert Systems Lab"
    for d in json.loads(_RULES_JSON):
        conds = [Condition(c[0], Operator(c[1]), c[2],
                           c[3] if len(c) > 3 else True,
                           c[4] if len(c) > 4 else False) for c in d["conds"]]
        acts = [
            Action("结论", d["diag"], 1.0),
            Action("结论:" + d["diag"], d["diag"], 1.0),
            Action("路径", d["level"], LEVEL_CF.get(d["level"], 0.8)),
            Action("建议#" + d["id"], d["advice"], 1.0, "recommend"),
        ]
        if d.get("egg"):
            acts.append(Action("彩蛋", d["egg"], 1.0))
        kb.add(Rule(d["id"], d["name"], conds, acts, cf=d["cf"],
                    priority=d["priority"], description=d["desc"],
                    tags={d["id"], d["level"]}))
    return kb


def diagnose(facts, verbose=True):
    '''facts: dict 形式的事实，如 {"训练目标": "减脂", "每周天数": "4天"}'''
    kb = build_kb()
    eng = InferenceEngine(kb)
    flist = [Fact(k, v) for k, v in facts.items()]
    wm = eng.forward(flist)
    primary = wm.get("结论")
    level = wm.get("路径")
    egg = wm.get("彩蛋")
    cands = sorted(
        [(k[3:], f.cf) for k, f in wm.items() if k.startswith("结论:")],
        key=lambda x: x[1], reverse=True)
    advice = sorted(
        [(f.value, f.cf) for k, f in wm.items() if k.startswith("建议#")],
        key=lambda x: x[1], reverse=True)
    if verbose:
        print("=" * 62)
        print("◆ 个人理财规划专家系统 v2.1")
        print("=" * 62)
        print("⚠ " + DISCLAIMER)
        print("\n输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【规划结论】")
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
                print("  - %-26s %6.1f%%  %s" % (name, cf * 100, "#" * int(cf * 30)))
        print("\n【资产配置与风险提示】")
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
        kb_json = json.loads(kb.to_json())
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        kb_json["disclaimer"] = DISCLAIMER
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose(FACT_CONFIG["demo"])
