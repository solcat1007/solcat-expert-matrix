# -*- coding: UTF-8 -*-
'''
健身训练专家系统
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

_RULES_JSON = r'''[{"id":"FIT-01","name":"新手增肌全身训练","cf":0.91,"level":"入门计划","diag":"增肌（新手期）","advice":"训练方案：每周 2-3 次全身性训练，动作以深蹲、卧推、划船、硬拉为主，每个动作 3 组 × 8-12 次。周计划：周一/周三/周五全身训练，其余休息。饮食建议：每日蛋白质 1.6-2.0g/kg 体重，热量盈余 200-300 千卡。注意事项：先学动作模式再加重量，避免盲目冲大重量。","conds":[["训练目标","==","增肌",true,false],["训练年限","==","新手(<1年)",true,false]],"priority":22,"desc":"","egg":null},{"id":"FIT-02","name":"中级增肌分化训练","cf":0.9,"level":"进阶计划","diag":"增肌（中级期）","advice":"训练方案：采用_push/pull/legs_或上下肢分化，每周 4 次，每肌群每周 10-20 组有效容量。周计划：周一推、周二拉、周四腿、周五上肢补充。饮食建议：蛋白质 1.6-2.2g/kg，碳水围绕训练日分配。注意事项：每 4-8 周安排 1 周减量周。","conds":[["训练目标","==","增肌",true,false],["训练年限","==","中级(2-5年)",true,false]],"priority":22,"desc":"","egg":null},{"id":"FIT-03","name":"高级增肌周期化训练","cf":0.9,"level":"高阶计划","diag":"增肌（高级期）","advice":"训练方案：采用线性或波动周期化，分肌肥大期与力量期，配合 RPE 自评强度。周计划：每周 5-6 次部位分化，单肌群每周 12-20 组。饮食建议：分阶段小幅盈余，监控体重周增幅不超过 0.5%。注意事项：重视睡眠与关节健康，定期评估进展。","conds":[["训练目标","==","增肌",true,false],["训练年限","==","高级(5年以上)",true,false]],"priority":22,"desc":"","egg":null},{"id":"FIT-04","name":"减脂热量缺口","cf":0.94,"level":"进阶计划","diag":"减脂（热量控制）","advice":"训练方案：以力量训练保肌为核心，配合每周 2-3 次有氧。周计划：周一/三/五力量，周二/四 30 分钟快走或椭圆机。饮食建议：每日热量缺口 300-500 千卡，蛋白质 1.8-2.2g/kg。注意事项：每周减重不超过体重的 0.5%-1%，避免极端节食。","conds":[["训练目标","==","减脂",true,false]],"priority":24,"desc":"","egg":null},{"id":"FIT-05","name":"减脂有氧力量结合","cf":0.92,"level":"进阶计划","diag":"减脂（有氧+力量）","advice":"训练方案：先力量后有氧，优先低冲击有氧以保护关节。周计划：3 次力量 + 2 次 30-45 分钟中等强度有氧。饮食建议：训练前后补充蛋白质与适量碳水。注意事项：体重下降停滞时先检查饮食记录，再调整有氧量。","conds":[["训练目标","==","减脂",true,false],["器械条件","contains","跑步机",true,false]],"priority":22,"desc":"","egg":null},{"id":"FIT-06","name":"HIIT 高效燃脂","cf":0.87,"level":"进阶计划","diag":"减脂（HIIT）","advice":"训练方案：每周 1-2 次 HIIT，20 秒冲刺 + 40 秒慢速，循环 8-10 组。周计划：HIIT 与力量训练间隔至少 24 小时。饮食建议：保证训练后蛋白质摄入。注意事项：HIIT 对关节与心血管负荷较大，新手与伤病者慎做。","conds":[["训练目标","==","减脂",true,false],["训练年限","==","初级(1-2年)",true,false]],"priority":19,"desc":"","egg":null},{"id":"FIT-07","name":"力量提升复合动作","cf":0.93,"level":"进阶计划","diag":"力量提升（复合动作）","advice":"训练方案：以深蹲、硬拉、卧推、引体向上为主，每组 3-5 次、3-5 组，组间休息 2-3 分钟。周计划：周一深蹲、周三卧推、周五硬拉。饮食建议：充足碳水与肌酸补给。注意事项：复合动作对技术要求高，务必先打磨动作。","conds":[["训练目标","==","力量提升",true,false]],"priority":23,"desc":"","egg":null},{"id":"FIT-08","name":"渐进超负荷原则","cf":0.92,"level":"进阶计划","diag":"力量提升（渐进超负荷）","advice":"训练方案：每周在动作、次数或重量上小幅递增，记录训练日志追踪进步。周计划：固定动作 4-6 周再评估调整。饮食建议：保证蛋白质与总热量支持恢复。注意事项：进步停滞时先检查睡眠与营养，而非盲目加重量。","conds":[["训练目标","==","力量提升",true,false],["训练年限","!=","新手(<1年)",true,false]],"priority":22,"desc":"","egg":null},{"id":"FIT-09","name":"有氧耐力跑步计划","cf":0.9,"level":"入门计划","diag":"有氧耐力（跑步）","advice":"训练方案：采用 MAF 低强度法或跑走结合，每周 3 次、每次 20-40 分钟。周计划：周一/三/五慢跑，周末长距离轻松跑。饮食建议：长跑前 1-2 小时补充易消化碳水。注意事项：跑量每周增幅不超过 10%，注意跑鞋与跑姿。","conds":[["训练目标","==","有氧耐力",true,false]],"priority":21,"desc":"","egg":null},{"id":"FIT-10","name":"低强度稳态有氧","cf":0.89,"level":"入门计划","diag":"有氧耐力（LISS）","advice":"训练方案：心率维持在最大心率的 60%-70%，每次 30-60 分钟。周计划：每周 3-5 次，可安排在日常通勤。饮食建议：保持水分与电解质。注意事项：低强度不等于无效，适合恢复日与减脂期。","conds":[["训练目标","==","有氧耐力",true,false],["体脂区间","==","偏高(20-25%)",true,false]],"priority":20,"desc":"","egg":null},{"id":"FIT-11","name":"柔韧提升拉伸计划","cf":0.88,"level":"入门计划","diag":"柔韧提升","advice":"训练方案：每周 4-5 次静态拉伸，每个部位保持 30 秒 × 2-3 组，训练后优先。周计划：全身主要肌群轮换，配合泡沫轴放松。饮食建议：保持充足饮水。注意事项：拉伸应感到轻微牵拉而非疼痛，避免弹震式拉伸。","conds":[["训练目标","==","柔韧提升",true,false]],"priority":20,"desc":"","egg":null},{"id":"FIT-12","name":"瑜伽普拉提核心","cf":0.87,"level":"入门计划","diag":"柔韧与核心（瑜伽/普拉提）","advice":"训练方案：每周 2-3 次瑜伽或普拉提课程，重点练习核心稳定与呼吸控制。周计划：与力量训练交替安排。饮食建议：轻食避免饱腹练习。注意事项：孕期、腰椎间盘突出者需在专业指导下练习。","conds":[["训练目标","==","柔韧提升",true,false],["性别","==","女",true,false]],"priority":19,"desc":"","egg":null},{"id":"FIT-13","name":"腰伤康复训练","cf":0.95,"level":"康复优先","diag":"康复训练（腰部）","advice":"训练方案：以核心稳定与 McKeenzie 方向偏好训练为主，避免负重屈膝与体前屈。周计划：每日 15 分钟低强度激活。饮食建议：控制体重减轻腰椎负担。注意事项：急性期先就医，遵医嘱后再训练；出现下肢麻木立即停止。","conds":[["伤病史","contains","腰伤",true,false]],"priority":28,"desc":"","egg":null},{"id":"FIT-14","name":"膝伤康复训练","cf":0.94,"level":"康复优先","diag":"康复训练（膝关节）","advice":"训练方案：强化股四头肌与臀中肌，选择直腿抬高、终末膝伸展等低冲击动作。周计划：隔日训练，配合冰敷与抬高。饮食建议：补充蛋白质与抗炎食物。注意事项：避免深蹲过低、跳跃与急停动作，疼痛超过 3/10 分应停止。","conds":[["伤病史","contains","膝伤",true,false]],"priority":28,"desc":"","egg":null},{"id":"FIT-15","name":"肩伤康复训练","cf":0.93,"level":"康复优先","diag":"康复训练（肩部）","advice":"训练方案：以肩袖外旋、面拉与肩胛稳定训练为主，避免过头推举。周计划：每日 10-15 分钟轻量练习。饮食建议：保证蛋白质摄入。注意事项：夜间痛或活动受限明显者先就诊排除肩袖撕裂。","conds":[["伤病史","contains","肩伤",true,false]],"priority":27,"desc":"","egg":null},{"id":"FIT-16","name":"体态改善圆肩驼背","cf":0.89,"level":"进阶计划","diag":"体态改善","advice":"训练方案：加强背部与核心、拉伸胸小肌与髋屈肌，练习面拉与墙天使。周计划：每天 10 分钟矫正训练 + 每周 2 次背部力量。饮食建议：维持健康体重。注意事项：体态改善需 8-12 周坚持，避免久坐不动。","conds":[["训练目标","==","体态改善",true,false]],"priority":20,"desc":"","egg":null},{"id":"FIT-17","name":"居家无器械训练","cf":0.88,"level":"入门计划","diag":"居家无器械训练","advice":"训练方案：自重深蹲、俯卧撑、臀桥、平板支撑循环训练，每个动作 3 组。周计划：每周 3 次、每次 20-30 分钟。饮食建议：保证蛋白质摄入。注意事项：注意动作标准与居家安全，清理周围障碍物。","conds":[["器械条件","contains","无器械",true,false]],"priority":19,"desc":"","egg":null},{"id":"FIT-18","name":"哑铃家庭训练","cf":0.89,"level":"进阶计划","diag":"哑铃家庭训练","advice":"训练方案：哑铃深蹲、俯身划船、推举与弯举，采用超级组提升效率。周计划：每周 3-4 次上下肢分化。饮食建议：蛋白质 1.6g/kg 以上。注意事项：重量循序渐进，注意握力与手腕保护。","conds":[["器械条件","contains","有哑铃",true,false]],"priority":20,"desc":"","egg":null},{"id":"FIT-19","name":"健身房五分化训练","cf":0.91,"level":"高阶计划","diag":"健身房分部位训练","advice":"训练方案：胸/背/肩/手臂/腿五分化，每部位每周 12-20 组。周计划：周一至周五各练一个部位，周末休息。饮食建议：训练日碳水略高、休息日略低。注意事项：保证睡眠与训练容量管理，避免过度训练。","conds":[["器械条件","contains","健身房",true,false],["训练年限","==","高级(5年以上)",true,false]],"priority":22,"desc":"","egg":null},{"id":"FIT-20","name":"每周两天上下肢分化","cf":0.87,"level":"入门计划","diag":"低频分化训练","advice":"训练方案：每次训练覆盖全身或上下肢，采用复合动作优先。周计划：周六上肢、周日下肢，工作日保持日常活动量。饮食建议：非训练日适当减少碳水。注意事项：时间有限更要保证动作质量与强度。","conds":[["每周天数","==","2天",true,false]],"priority":18,"desc":"","egg":null},{"id":"FIT-21","name":"每周六天高频训练","cf":0.88,"level":"高阶计划","diag":"高频训练安排","advice":"训练方案：采用推拉腿或部位分化，每周 6 练 1 休，注意容量控制。周计划：安排 1 天完全休息与 1-2 天低强度恢复。饮食建议：高训练量需更多热量与蛋白质。注意事项：警惕过度训练综合征，关注心率变异与睡眠质量。","conds":[["每周天数","==","6天以上",true,false]],"priority":19,"desc":"","egg":null},{"id":"FIT-22","name":"女性周期化训练","cf":0.86,"level":"进阶计划","diag":"女性周期训练","advice":"训练方案：根据月经周期调整强度，经前与经期降低负荷、侧重技术练习。周计划：高强度安排在卵泡期与排卵期前后。饮食建议：经期注意补铁与水分。注意事项：个体差异大，以身体感受为准，不必机械套用。","conds":[["性别","==","女",true,false],["训练年限","==","中级(2-5年)",true,false]],"priority":18,"desc":"","egg":null},{"id":"FIT-23","name":"高龄训练安全第一","cf":0.92,"level":"康复优先","diag":"中老年训练","advice":"训练方案：以低冲击有氧、力量与平衡训练为主，每周 2-3 次。周计划：避免连续高强度训练日。饮食建议：保证蛋白质与钙、维生素D摄入。注意事项：训练前建议体检，关注血压与关节状况。","conds":[["年龄",">=",60,true,false]],"priority":25,"desc":"","egg":null},{"id":"FIT-24","name":"高蛋白饮食配合","cf":0.9,"level":"进阶计划","diag":"高蛋白饮食规划","advice":"训练方案：力量训练配合蛋白质均匀分配到 3-4 餐，每餐 20-40g。周计划：训练日与休息日蛋白质摄入保持一致。饮食建议：优先天然食物，蛋白粉仅作为补充。注意事项：肾功能异常者需遵医嘱控制蛋白质。","conds":[["饮食情况","==","高蛋白",true,false]],"priority":21,"desc":"","egg":null},{"id":"FIT-25","name":"减脂期蛋白质摄入","cf":0.91,"level":"进阶计划","diag":"减脂期营养","advice":"训练方案：减脂期提高蛋白质至 1.8-2.2g/kg 以帮助保留肌肉。周计划：力量训练 3 次以上。饮食建议：每餐有优质蛋白，控制油脂与精制糖。注意事项：极端低脂饮食可能影响激素水平。","conds":[["训练目标","==","减脂",true,false],["饮食情况","==","控制热量",true,false]],"priority":22,"desc":"","egg":null},{"id":"FIT-26","name":"心血管风险医学评估","cf":0.96,"level":"医学评估","diag":"心血管风险提示","advice":"训练方案：在开始或提升训练强度前先进行医学评估，从低强度开始逐步适应。周计划：初期每周 2-3 次低强度活动。饮食建议：低盐低脂、控制体重。注意事项：出现胸闷、头晕、异常心悸立即停止运动并就医。","conds":[["伤病史","contains","心血管疾病",true,false]],"priority":30,"desc":"","egg":null},{"id":"FIT-27","name":"睡眠与恢复","cf":0.87,"level":"恢复优先","diag":"恢复与睡眠管理","advice":"训练方案：保证每晚 7-9 小时睡眠，训练日安排 1-2 天完全休息。周计划：每 4-6 周安排 1 周减量。饮食建议：睡前避免咖啡因与过量进食。注意事项：恢复不足会显著削弱训练效果并增加受伤风险。","conds":[["每周天数","==","5天",true,false]],"priority":17,"desc":"","egg":null},{"id":"FIT-28","name":"体态改善与弹性恢复","cf":0.87,"level":"入门计划","diag":"体态改善与核心柔韧强化","advice":"训练方案：每周 3 次瑜伽垫核心与肩髋稳定性练习（死虫式、臀桥、YTWL），每次 25–35 分钟，重点放松胸小肌与屈髋肌群，久坐人群每小时起身活动 3 分钟。","conds":[["训练目标","==","体态改善"],["器械条件","contains","瑜伽垫"]],"priority":14,"desc":"","egg":null},{"id":"FIT-29","name":"银发肌力与防跌倒训练","cf":0.9,"level":"恢复优先","diag":"中老年安全抗阻与平衡训练","advice":"训练方案：使用弹力带或轻哑铃执行坐姿推举、扶椅半蹲与单腿站立平衡练习，每周 2–3 次；训练前充分热身，避免憋气发力与高冲击跳跃。","conds":[["年龄",">=",60],["器械条件","contains","弹力带"]],"priority":18,"desc":"","egg":null},{"id":"FIT-30","name":"减脂高蛋白保肌营养协同","cf":0.91,"level":"进阶计划","diag":"减脂期高蛋白防掉肌肉协同","advice":"【二阶推导】减脂制造热量缺口时若蛋白质不足易同步流失宝贵瘦体重：当前已匹配减脂控制且饮食偏好高蛋白，每日蛋白提高至 1.8g/kg 体重并保留每周 2–3 次复合力量训练。","conds":[["结论:减脂（热量控制）","==","减脂（热量控制）"],["饮食情况","==","高蛋白"]],"priority":22,"desc":"二阶推理","egg":null},{"id":"FIT-31","name":"新手增肌频率叠加休息警告","cf":0.88,"level":"恢复优先","diag":"新手高频训练过度疲劳预警","advice":"【二阶推导】新手神经招募与恢复能力仍在适应期，每周 6 天以上高频率分化容易积劳伤肩/腰：将周训练减至 3–4 次全身或上下肢分化，保证每晚 7.5 小时睡眠。","conds":[["结论:增肌（新手期）","==","增肌（新手期）"],["每周天数","==","6天以上"]],"priority":23,"desc":"二阶推理","egg":null},{"id":"FIT-32","name":"心血管风险叠加减脂高强度禁令","cf":0.96,"level":"医学评估","diag":"心血管高危人群禁止高强度减脂HIIT","advice":"【三阶推导】存在心血管疾病史且处于减脂周期时，严禁盲目冲刺高强度 HIIT 或极限负重：经医师许可后，仅采用 RPE 5–6 分匀速低冲击快走/功率车，并佩戴心率带控在安全靶区。","conds":[["结论:心血管风险提示","==","心血管风险提示"],["结论:减脂（热量控制）","==","减脂（热量控制）"]],"priority":28,"desc":"三阶推理","egg":null},{"id":"FIT-EGG","name":"SOLCAT 传说训练法","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT 传说训练法（隐藏）","advice":"【隐藏规则】关键词输入「solcat训练法」触发。秘籍：最强的一式，是每天坚持一点点，然后睡个好觉。练得聪明，比练得拼命更重要。","conds":[["关键词","contains","solcat训练法",true,false]],"priority":99,"desc":"","egg":"★ 你已解锁「SOLCAT 传说训练法」：坚持，是最强的天赋。"}]'''
_FACTS_JSON = r'''{"multi": [{"key": "器械条件", "label": "器械条件（可多选）", "options": ["无器械", "有哑铃", "有杠铃", "有跑步机", "健身房", "弹力带", "瑜伽垫"]}, {"key": "伤病史", "label": "伤病史（可多选）", "options": ["无伤病", "腰伤", "膝伤", "肩伤", "踝伤", "手腕伤", "心血管疾病"]}], "single": [{"key": "训练目标", "label": "训练目标", "options": ["增肌", "减脂", "力量提升", "有氧耐力", "柔韧提升", "体态改善"]}, {"key": "性别", "label": "性别", "options": ["男", "女"]}, {"key": "训练年限", "label": "训练年限", "options": ["新手(<1年)", "初级(1-2年)", "中级(2-5年)", "高级(5年以上)"]}, {"key": "每周天数", "label": "每周可训练天数", "options": ["2天", "3天", "4天", "5天", "6天以上"]}, {"key": "体脂区间", "label": "体脂区间（参考）", "options": ["偏低(<15%)", "正常(15-20%)", "偏高(20-25%)", "肥胖(>25%)"]}, {"key": "饮食情况", "label": "日常饮食情况", "options": ["高蛋白", "均衡", "外卖多", "控制热量", "不规律"]}], "number": [{"key": "年龄", "label": "年龄（岁）", "min": 12, "max": 90}, {"key": "体重", "label": "体重（kg）", "min": 30, "max": 250}], "text": [{"key": "关键词", "label": "特殊关键词（可选）", "placeholder": "有隐藏线索就填…"}], "demo": {"训练目标": "减脂", "性别": "女", "训练年限": "初级(1-2年)", "每周天数": "4天", "器械条件": ["有哑铃", "有跑步机"], "伤病史": ["无伤病"], "体脂区间": "偏高(20-25%)", "饮食情况": "控制热量", "年龄": 29, "体重": 62}}'''
LEVEL_CF = {'医学评估': 1.0, '康复优先': 1.0, '高阶计划': 1.0, '进阶计划': 1.0, '恢复优先': 1.0, '入门计划': 1.0, '彩蛋模式': 1.0}
FACT_CONFIG = json.loads(_FACTS_JSON)
DISCLAIMER = "本系统仅供健身科普与娱乐演示，不构成训练或医疗建议。训练有风险，请循序渐进；有伤病或基础疾病者请先咨询专业教练或医生。"


def build_kb():
    kb = KnowledgeBase("健身训练专家系统", "增肌 · 减脂 · 力量 · 康复 · 饮食搭配 · 25+ 产生式规则")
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
        print("✦ 健身训练专家系统 v2.1")
        print("=" * 62)
        print("⚠ " + DISCLAIMER)
        print("\n输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【训练方案结论】")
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
        print("\n【训练方案与饮食建议】")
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
