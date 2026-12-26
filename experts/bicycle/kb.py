# -*- coding: UTF-8 -*-
"""自行车故障诊断与养护专家系统
==================================================
复用 SOLCAT 专家系统内核（engine/core.py）构建的领域知识库。
共 23 条产生式规则，含 1 条隐藏彩蛋规则。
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

_RULES_JSON = r'''[{"id":"BI-01","name":"外胎异物穿刺","cf":0.95,"level":"进阶方案","diag":"外胎异物穿刺致爆胎/慢撒气","advice":"骑行中突然失压多为玻璃碴、铁钉或尖石扎破外胎并带伤内胎：先安全靠边，拆胎后沿内胎对应外胎位置摸查异物、用肥皂水检漏，补胎或更换内胎，并翻检外胎胎面是否残留尖物，装复时按胎侧标注气压充气。","conds":[["故障现象","contains","爆胎/慢撒气"],["发生场景","contains","骑行中突然出现"]],"priority":30,"desc":"","egg":null},{"id":"BI-02","name":"胎压不足与气密衰减","cf":0.93,"level":"标准方案","diag":"胎压不足或自然渗透致慢撒气","advice":"内胎橡胶本身会缓慢渗透气体，胎压长期偏低且隔夜明显下降时尤需排查：按外胎侧壁标注的上/下限用带表打气筒补气（公路车约 6–8 bar、通勤车约 2.5–4 bar），每周固定检查一次，同时检查气门嘴是否歪斜、胎唇是否压实。","conds":[["故障现象","contains","爆胎/慢撒气"],["胎压状态","==","明显不足"]],"priority":29,"desc":"","egg":null},{"id":"BI-03","name":"气门芯老化漏气","cf":0.89,"level":"标准方案","diag":"气门芯松动或气门嘴橡胶老化漏气","advice":"长期露天停放会使法嘴/美嘴的橡胶密封件老化、气门芯松动：在气门嘴处涂肥皂水观察是否持续冒泡，可先用气门扳手轻紧法嘴锁母或更换气门芯；美嘴芯可用专用工具更换，并盖好防尘帽挡住泥沙。","conds":[["故障现象","contains","爆胎/慢撒气"],["养护记录","contains","长期停放在户外"]],"priority":28,"desc":"","egg":null},{"id":"BI-04","name":"胎垫错位致反复爆胎","cf":0.92,"level":"进阶方案","diag":"胎垫移位或辐条帽毛刺致内胎反复扎破","advice":"换胎或换轮后同一位置反复爆胎，通常不是运气差而是胎垫偏移、宽度不足或辐条帽毛刺外露：拆胎后检查轮圈内侧胎垫是否居中覆盖全部辐条孔，必要时更换胎垫并用细砂纸/锉刀磨平辐条帽尖端，装胎时避免撬胎棒夹伤内胎。","conds":[["故障现象","contains","爆胎/慢撒气"],["养护记录","contains","近期换过零件"]],"priority":27,"desc":"","egg":null},{"id":"BI-05","name":"变速线张力衰减","cf":0.93,"level":"标准方案","diag":"变速线松弛或线管老化致换挡迟滞","advice":"机械变速线使用久了会拉伸、线管内衬磨损，表现为挂挡要等多拍或需要再拨一下才到位：在指拨端调节张力微调螺母（通常逆时针加张力），若线芯发涩、起毛或套管破裂则整套更换线芯与线管，换后重新限位调试。","conds":[["故障现象","contains","变速不准/跳档"],["养护记录","contains","长期未清洗润滑"]],"priority":26,"desc":"","egg":null},{"id":"BI-06","name":"传动系统磨耗跳档","cf":0.91,"level":"进阶方案","diag":"链条/飞轮/导轮磨损致跳档","advice":"高频通勤下链条滚子与飞轮齿同步磨耗，重踩时容易越齿打滑：用链条尺测 24 节长度，若已达 0.75%–1% 伸长即应换链，并检查飞轮齿是否呈 sharks-fin 状、导轮是否旷动，传动件常需成套更换以免新链加速磨损旧飞轮。","conds":[["故障现象","contains","变速不准/跳档"],["使用频率","==","每天通勤"]],"priority":25,"desc":"","egg":null},{"id":"BI-07","name":"尾钩弯曲致变速错乱","cf":0.94,"level":"进阶方案","diag":"后拨尾钩变形致变速错乱","advice":"摔车、倒车或大石头撞击后，看似完好的尾钩可能已轻微弯曲，导致后拨与飞轮平面不对齐、高低挡都调不准：先目视从后方看后拨导轮是否与飞轮共面，怀疑变形应更换同型号尾钩（它是设计上的可牺牲件），切勿强行掰回反复使用。","conds":[["故障现象","contains","变速不准/跳档"],["发生场景","contains","颠簸路面"]],"priority":24,"desc":"","egg":null},{"id":"BI-08","name":"线管进水锈蚀卡滞","cf":0.88,"level":"标准方案","diag":"变速线管进水锈蚀致换挡卡滞","advice":"雨天骑行后未擦干，水沿线管端口进入会令钢芯生锈、内衬膨胀，换挡手感发涩回位慢：擦干整车后向线管内喷少量防锈润滑剂，检查各段线管端帽是否密封，锈蚀严重时直接更换线芯与线管，并给外露段留出顺滑弯折半径。","conds":[["故障现象","contains","变速不准/跳档"],["养护记录","contains","雨天骑行后未擦干"]],"priority":23,"desc":"","egg":null},{"id":"BI-09","name":"碟片油污致制动力骤降","cf":0.95,"level":"进阶方案","diag":"碟片或来令片沾油致制动力下降","advice":"换胎、上链油或搬运时手摸碟片都可能把油带到刹车面，出现异响且制动力明显下降：用异丙醇/专用碟片清洁剂彻底擦拭碟片，污染严重的来令片需更换（切勿用普通 WD-40 喷刹车），今后给链条上油时先遮住碟片并擦去多余油渍。","conds":[["故障现象","contains","刹车异响/制动力弱"],["养护记录","contains","近期换过零件"]],"priority":22,"desc":"","egg":null},{"id":"BI-10","name":"刹车片磨耗到限","cf":0.92,"level":"标准方案","diag":"刹车片/来令片磨耗致异响与制动力衰减","advice":"累计里程较长后V刹胶块或碟刹来令片会磨薄，金属背板接触轮圈/碟片会产生尖锐刮擦并削弱制动：检查来令片剩余厚度（一般低于 1.5 mm 即更换）、V刹胶是否磨到沟槽耗尽，换片时同步清洁刹车面并检查刹把行程。","conds":[["故障现象","contains","刹车异响/制动力弱"],["骑行里程_km",">=",3000]],"priority":21,"desc":"","egg":null},{"id":"BI-11","name":"轮组偏摆蹭碟刮擦","cf":0.9,"level":"标准方案","diag":"轮组偏摆或碟片变形致蹭碟异响","advice":"轮圈侧向偏摆或碟片受撞变形都会让刹车面周期性擦碰，空转时听到规律“沙沙”声：把车架空转观察间隙，轻微碟片弯曲可用碟片校正工具微调，轮圈偏摆需调辐条张力，先排除了蹭碟再谈制动力不足。","conds":[["故障现象","contains","刹车异响/制动力弱"],["故障现象","contains","轮组偏摆/蹭碟"]],"priority":20,"desc":"","egg":null},{"id":"BI-12","name":"刹把行程过长/油压不足","cf":0.89,"level":"标准方案","diag":"刹车线松弛或油压不足致手感发软","advice":"刹把捏到底才制动多因拉线伸长、刹车块间隙过大或油压系统进气：机械刹调紧拉线并校准两侧间隙对称；油压刹若手感海绵状需按厂家指引排气补油，若持续泄压则检查油管接头与活塞密封，制动失效风险不可带病骑行。","conds":[["故障现象","contains","刹车异响/制动力弱"],["养护记录","contains","长期未清洗润滑"]],"priority":19,"desc":"","egg":null},{"id":"BI-13","name":"链条干涩与泥沙研磨","cf":0.93,"level":"标准方案","diag":"链条缺油或夹带泥沙致传动异响","advice":"链条过干或沾满油泥会发出“咯吱”磨擦声并加速齿盘磨损：先用刷子与 degreaser 清洗链条、飞轮和牙盘，彻底擦干后按环境选干性/湿性链条油，逐节滴入滚子、静置后擦去链节外表多余油膜，切忌油太多反而吸灰。","conds":[["故障现象","contains","链条异响/跳齿"],["养护记录","contains","长期未清洗润滑"]],"priority":18,"desc":"","egg":null},{"id":"BI-14","name":"链条拉长致大扭矩跳齿","cf":0.94,"level":"进阶方案","diag":"链条磨损拉长致上坡发力跳齿","advice":"平路尚可但一站起来爬坡就“咔哒”跳齿，是链条节距被磨长后与牙盘齿形不吻合的典型表现：用链条尺测量并尽快更换链条，同时检查牙盘齿尖是否已钩状磨损；若新链装上仍跳齿，说明飞轮/牙盘也需一并更换。","conds":[["故障现象","contains","链条异响/跳齿"],["发生场景","contains","上坡/发力时"]],"priority":17,"desc":"","egg":null},{"id":"BI-15","name":"中轴轴承磨损或曲柄松旷","cf":0.92,"level":"进阶方案","diag":"中轴轴承磨损或曲柄松动致踩踏异响","advice":"每踩到特定角度就“咯噔”一声，多来自中轴轴承磨损、曲柄固定螺栓松动或五通螺纹异响：先按扭矩锁紧左右曲柄螺栓，空转曲柄听是否有沙沙声与轴向晃动；方孔/花键/一体式中轴需按规格更换并检查五通螺纹，避免异响扩大为脱落。","conds":[["故障现象","contains","中轴/曲柄异响"],["发生场景","contains","上坡/发力时"]],"priority":16,"desc":"","egg":null},{"id":"BI-16","name":"脚踏轴承进水锈蚀","cf":0.86,"level":"快速建议","diag":"脚踏轴承进水锈蚀或松旷致异响","advice":"脚踏长期淋雨、涉水后润滑脂流失，踩踏会出现沙沙声或晃动：单脚踩转检查是否松旷、是否随踏板位置周期性响，普通密封脚踏建议直接更换（拆修成本常高于换新），并在雨天骑行后擦干踏板轴端。","conds":[["故障现象","contains","中轴/曲柄异响"],["养护记录","contains","长期停放在户外"]],"priority":15,"desc":"","egg":null},{"id":"BI-17","name":"辐条张力不均致轮组偏摆","cf":0.9,"level":"标准方案","diag":"辐条张力不均致轮组侧向偏摆","advice":"过坎颠簸后轮圈左右摆动、刹车蹭边，常是部分辐条松脱或张力失衡：用辐条扳手按校正台/车圈跳动标记逐圈微调，每转半圈只调 1/4 圈并交替对称收紧，张力需均匀；若轮圈已有硬性变形或辐条断裂，应送车店上校正台处理。","conds":[["故障现象","contains","轮组偏摆/蹭碟"],["发生场景","contains","颠簸路面"]],"priority":14,"desc":"","egg":null},{"id":"BI-18","name":"花鼓轴承磨损晃动","cf":0.88,"level":"标准方案","diag":"花鼓轴承磨损致轮组晃动与异响","advice":"长里程后轮组在侧向轻推时出现间隙感、转动发涩或有细碎颗粒感，多提示花鼓珠档/密封轴承磨损：拆下轮组检查轴向旷量，珠档式可清洗换钢珠并重新调预压，密封轴承式直接压入同型号新轴承，务必避免过度预压导致转动阻力升高。","conds":[["故障现象","contains","轮组偏摆/蹭碟"],["骑行里程_km",">=",5000]],"priority":13,"desc":"","egg":null},{"id":"BI-19","name":"碗组锈蚀或预压不当","cf":0.91,"level":"进阶方案","diag":"碗组进水锈蚀或预压不当致转向发紧卡滞","advice":"抬起前轮转把若在某角度发涩、回正不顺或前叉底部有旷动，通常是碗组进水锈蚀、预压过紧或轴承损坏：松开把立拆检上下碗组，清洗换脂、按规格设定预压（既无旷量又能顺滑回正），淋雨后及时擦干头管接缝并加装挡泥/密封盖。","conds":[["故障现象","contains","转向发紧/异响"],["养护记录","contains","雨天骑行后未擦干"]],"priority":12,"desc":"","egg":null},{"id":"BI-20","name":"公路车坐垫高度与前后位置不当","cf":0.9,"level":"标准方案","diag":"坐垫过高或前移致颈肩腰不适","advice":"公路车骑久了腰骶酸痛、肩颈紧绷或手掌发麻，常与坐垫过高/过于前伸有关：坐垫高度可先以脚跟踩踏板时腿刚好伸直为参考，骑行时髋部不应左右摇摆；坐垫前后以膝盖过踏板轴心时小腿近垂直为准，每次只调 2–3 mm 并试骑记录。","conds":[["故障现象","contains","骑行姿势不适"],["车型档","==","公路车"]],"priority":11,"desc":"","egg":null},{"id":"BI-21","name":"山地车把宽与把立适配不当","cf":0.86,"level":"快速建议","diag":"把宽/把立长度不匹配致手腕肩背压力","advice":"山地车下坡或长途时手腕酸、上肩紧，可能是车把过窄转向发飘或把立过长使身体过度前倾：车把宽度大致与肩宽相当，把立长度结合上管长度与臂长调整，先把立垫高 5–10 mm 缓解手腕压力，再逐步找兼顾操控与舒适的设定。","conds":[["故障现象","contains","骑行姿势不适"],["车型档","==","山地车"]],"priority":10,"desc":"","egg":null},{"id":"BI-22","name":"高频通勤综合保养清单","cf":0.84,"level":"快速建议","diag":"高频通勤缺乏定期保养的综合检查建议","advice":"每天通勤却长期未做系统养护时，建议按“ABCDE 快速点检”执行：A 胎压与外胎割伤、B 刹车行程与制动力、C 链条清洁润滑与伸长、D 变速换挡与尾钩、E 螺丝扭矩与车轮快拆/桶轴；每 500–1000 km 做一次全车清洁润滑，每年至少一次全面保养。","conds":[["养护记录","contains","长期未清洗润滑"],["使用频率","==","每天通勤"]],"priority":9,"desc":"","egg":null},{"id":"BI-23","name":"电助力车低温续航衰减","cf":0.87,"level":"标准方案","diag":"电助力系统低温或传感器输出异常","advice":"电助力车出现发力不稳或续航骤降，常见于低温锂电池内阻增大或力矩/踏频磁环脏污：先用干布清理五通踏频感应器，冬季勿在 0℃ 以下直接充电。","conds":[["车型档","==","电助力车"],["发生场景","contains","上坡/发力时"]],"priority":24,"desc":"","egg":null},{"id":"BI-24","name":"折叠车折叠扣与头管异响","cf":0.89,"level":"进阶方案","diag":"折叠机构锁扣松旷或衬套磨损","advice":"折叠车颠簸路出现转向发紧或中段咯吱响，多为车架主锁扣预紧力松弛或竖管折叠铰链磨损：停骑检查安全保险扣锁定状态，按扭矩微调锁紧螺母并清洁接触面。","conds":[["车型档","==","折叠车"],["发生场景","contains","颠簸路面"]],"priority":26,"desc":"","egg":null},{"id":"BI-25","name":"城市通勤高压防刺胎管理","cf":0.86,"level":"快速建议","diag":"通勤高压不足引发蛇咬爆胎风险","advice":"每天高频通勤却胎压偏低，过井盖或路肩极易发生内胎双孔“蛇咬”爆胎：每周按胎侧推荐区间中上限补气，优先更换带凯夫拉防刺层外胎。","conds":[["车型档","==","通勤/城市车"],["胎压状态","==","明显不足"],["使用频率","==","每天通勤"]],"priority":25,"desc":"","egg":null},{"id":"BI-26","name":"雨后传动与转向双维护联动","cf":0.92,"level":"进阶方案","diag":"雨淋进水致转向与变速双系统锈蚀预警","advice":"【二阶推导】已确认雨天骑行后碗组进水卡滞且伴随变速/传动滞涩，说明雨水已同时渗入多组轴承与线管：需一次性拆洗碗组培林补涂防水脂，并同步更换不锈钢内线与滴注湿性链条油。","conds":[["诊断:碗组进水锈蚀或预压不当致转向发紧卡滞","==","碗组进水锈蚀或预压不当致转向发紧卡滞"],["故障现象","contains","变速不准/跳档"]],"priority":31,"desc":"二阶推理","egg":null},{"id":"BI-27","name":"链条拉长连带飞轮磨损审计","cf":0.94,"level":"进阶方案","diag":"链条超限连带飞轮齿形磨耗整套更换预警","advice":"【三阶推导】链条拉长伴随高里程/跳档时，单换新链条往往会在常用飞轮齿片上直接打滑：用链条尺确认伸长率超 0.75% 时，需同步检查飞轮与牙盘齿尖是否呈鲨鱼鳍状并联动更换。","conds":[["诊断:链条磨损拉长致上坡发力跳齿","==","链条磨损拉长致上坡发力跳齿"],["骑行里程_km",">=",3000]],"priority":32,"desc":"三阶推理","egg":null},{"id":"BI-EGG","name":"SOLCAT 双轮守护者（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT骑行（传说级）","advice":"恭喜解锁隐藏车棚：SOLCAT 骑行心法 —— 胎压足则滚阻低，链条净则传动顺，刹车灵则心不慌；出发前绕车一圈点检，归来后擦净上油，轮子转得稳，推理也转得稳。🚲 一路顺风。","conds":[["关键词","contains","solcat骑行"]],"priority":999,"desc":"","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 双轮守护者 —— 每一次安全抵达，都是严谨点检与从容推理的结果。"}]'''

_FACTS_JSON = r'''{"multi":[{"key":"故障现象","label":"故障现象（可多选）","options":["爆胎/慢撒气","变速不准/跳档","刹车异响/制动力弱","链条异响/跳齿","中轴/曲柄异响","轮组偏摆/蹭碟","转向发紧/异响","骑行姿势不适"]},{"key":"发生场景","label":"发生场景（可多选）","options":["骑行中突然出现","上坡/发力时","湿滑/雨天","颠簸路面","长时间未保养","刚做完保养"]},{"key":"养护记录","label":"近期养护记录（可多选）","options":["长期未清洗润滑","胎压长期偏低","近期换过零件","雨天骑行后未擦干","长期停放在户外"]}],"single":[{"key":"车型档","label":"车型","options":["公路车","山地车","通勤/城市车","折叠车","电助力车"]},{"key":"使用频率","label":"使用频率","options":["每天通勤","每周数次","偶尔骑行"]},{"key":"胎压状态","label":"当前胎压感受","options":["明显不足","正常","偏高"]}],"number":[{"key":"骑行里程_km","label":"累计骑行里程（km）","min":0,"max":30000},{"key":"胎压_bar","label":"实测胎压（bar）","min":0,"max":12}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"故障现象":["爆胎/慢撒气"],"发生场景":["骑行中突然出现"],"养护记录":["胎压长期偏低"],"车型档":"通勤/城市车","使用频率":"每天通勤","胎压状态":"明显不足","骑行里程_km":1200,"胎压_bar":2.2}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("自行车故障诊断与养护专家系统", "基于 MYCIN 置信度的自行车故障研判 · 23 条产生式规则")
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
    """facts: dict 形式的事实，如 {"故障现象": ["爆胎/慢撒气"], "胎压状态": "明显不足"}"""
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
        print("🚲 自行车故障诊断与养护专家系统 v2.1")
        print("=" * 62)
        print("输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【诊断结论】")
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
                print("  - %-28s %6.1f%%  %s" % (name, cf * 100, "#" * int(cf * 30)))
        print("\n【养护建议】")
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
        kb_json["egg"] = "SOLCAT-BICYCLE-2K26"
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        kb_json.pop("meta", None)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose(FACT_CONFIG["demo"])
