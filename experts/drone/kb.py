# -*- coding: UTF-8 -*-
"""无人机飞行与故障诊断专家系统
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

_RULES_JSON = r'''[{"id":"DR-01","name":"电芯老化与单体压差","cf":0.96,"level":"进阶方案","diag":"锂电池单体压差/老化致大电流下电压骤降","advice":"满电悬停或推油门瞬间电压急跌，多是循环次数较高的电芯内阻增大、单体一致性变差：降落断电后用平衡充/放电仪或飞控电池遥测查看各单体电压差（一般 >0.05V 即需警惕），压差明显或内阻异常应整组退役，切勿继续带病起飞；日常避免过放到截止电压以下、长期满电存放与高温暴晒。","conds":[["异常现象","contains","电池电压骤降"],["运维记录","contains","电池循环次数高"]],"priority":30,"desc":"","egg":null},{"id":"DR-02","name":"低温内阻升高致电压跌落","cf":0.93,"level":"标准方案","diag":"低温环境致锂电内阻升高与电压跌落","advice":"0℃ 以下电池可用容量与放电倍率显著下降，起飞瞬间易触发低压报警：起飞前将电池预热至 15–25℃（保温箱/暖手宝包裹，禁止明火或高温烘烤），飞行中温和推油门、预留更多返航余量，低温悬停耗电可按常温 1.3–1.5 倍估算，降落前避免满油门拉高。","conds":[["异常现象","contains","电池电压骤降"],["飞行场景","contains","低温环境"]],"priority":29,"desc":"","egg":null},{"id":"DR-03","name":"电量计估算漂移","cf":0.86,"level":"快速建议","diag":"电池电量计校准漂移致百分比跳变","advice":"电量百分比忽高忽低但单体电压平稳，通常不是电芯坏了而是电量计未校准或 BMS 估算漂移：先测量静置单体电压确认真实余量，按说明书执行一次完整的满充—静置—放电标定，更新飞控与电调固件；飞行以电压与实时功耗为准，不盲信百分比，存疑电池先做地面放电容量测试。","conds":[["异常现象","contains","电池电压骤降"],["电量状态","==","电量显示跳变"]],"priority":28,"desc":"","egg":null},{"id":"DR-04","name":"触点氧化与电池鼓包","cf":0.9,"level":"进阶方案","diag":"供电触点氧化或电芯鼓包致瞬时断电风险","advice":"插拔处发热、偶发瞬间黑屏或断电，需检查电池与机臂触点是否氧化、发黑、弹片松弛，用无水酒精擦拭并保持干燥；发现外壳鼓包、漏液、异味或磕碰变形应立即隔离停用并按危废规范回收，禁止继续充电或装机试飞，避免空中断电炸机。","conds":[["异常现象","contains","电池电压骤降"],["运维记录","contains","未清理桨叶与散热"]],"priority":27,"desc":"","egg":null},{"id":"DR-05","name":"桨叶缺损破坏动平衡","cf":0.95,"level":"进阶方案","diag":"桨叶缺口/裂纹致动平衡破坏与剧烈震动","advice":"摔机、磕碰或运输挤压造成的细小缺口也会在高速旋转时放大成周期性震动，进而污染 IMU 数据：逐片检查桨叶前缘、叶尖与根部是否有裂纹、缺口、变形，成对更换同型号同批次桨叶（不要新旧混装），按扭矩锁紧桨帽并检查桨座是否松动，装复后先低速悬停验证震动值再执行航线。","conds":[["异常现象","contains","电机异响/震动异常"],["运维记录","contains","近期摔机/碰撞"]],"priority":26,"desc":"","egg":null},{"id":"DR-06","name":"桨叶转向或型号装反","cf":0.91,"level":"标准方案","diag":"桨叶安装方向/型号错误致推力异常与抖动","advice":"多旋翼相邻电机转向相反，正桨反桨不可混装；装反或错用尺寸/螺距不符的桨叶会导致悬停油门异常偏高、机身难以稳定：对照机身箭头与桨叶标识逐轴核对 CW/CCW 转向与桨叶型号，确认桨帽自锁方向正确，通电前手动轻拨确认各轴旋转方向与飞控定义一致。","conds":[["异常现象","contains","电机异响/震动异常"],["飞行场景","contains","起飞阶段"]],"priority":25,"desc":"","egg":null},{"id":"DR-07","name":"电机轴承磨损与进沙","cf":0.9,"level":"进阶方案","diag":"电机轴承磨损/进沙致异响与工作电流升高","advice":"单轴出现金属摩擦声、空转有顿挫或该轴电流明显高于其他轴，多为轴承磨损、磁钢退磁或沙尘进入：拆下桨叶后空载运转听声并对比各轴电流，轻微进沙可清洁并少量补充专用润滑，轴承旷动、磁钢损伤或线圈烧蚀应更换整颗电机，同时检查电机座是否变形导致轴系偏载。","conds":[["异常现象","contains","电机异响/震动异常"],["运维记录","contains","未清理桨叶与散热"]],"priority":24,"desc":"","egg":null},{"id":"DR-08","name":"电调过载与堵转保护","cf":0.94,"level":"进阶方案","diag":"电调过载过热触发堵转/限流保护","advice":"强风大倾角抗风或桨叶受阻时电机电流激增，电调过热会主动限流甚至触发堵转保护导致单边失力：降落检查电调散热与缆线固定，清灰保证风道畅通，确认桨叶未触碰机臂/线材，检查电调参数中的堵转阈值与启动油门是否匹配当前桨叶负载；反复过热需升级散热或降低起飞重量。","conds":[["异常现象","contains","电机异响/震动异常"],["飞行场景","contains","强风/阵风环境"]],"priority":23,"desc":"","egg":null},{"id":"DR-09","name":"指南针强磁干扰","cf":0.95,"level":"进阶方案","diag":"高压线/磁矿附近强磁干扰致指南针航向漂移","advice":"悬停时缓慢画圈、航向指示无故偏转甚至提示指南针干扰，多为高压输电线、铁磁性建筑、矿体或车内磁铁造成：立即升空或平移脱离干扰源后在空旷处重做指南针校准，校准时远离手机、钥匙、钢筋与车辆；若校准反复失败，检查机内磁传感器排线与功率线是否过近，必要时更换磁罗盘模块。","conds":[["异常现象","contains","悬停漂移/无法悬停"],["运维记录","contains","在高压线/磁矿附近飞行"]],"priority":22,"desc":"","egg":null},{"id":"DR-10","name":"IMU 未校准与零偏温漂","cf":0.92,"level":"标准方案","diag":"IMU 加速度计/陀螺仪零偏致姿态漂移","advice":"长期未校准或经历温差较大的转场后，飞机在无风环境仍缓慢单向漂移、水平姿态显示偏移：在水平稳固台面按飞控指引完成加速度计六面校准与陀螺仪零偏校准，待机身温度稳定后再执行；摔机后需复检减震泡棉与飞控安装是否松动，避免机械振动持续污染惯导读数。","conds":[["异常现象","contains","悬停漂移/无法悬停"],["运维记录","contains","长期未校准传感器"]],"priority":21,"desc":"","egg":null},{"id":"DR-11","name":"GPS 星数不足与多径效应","cf":0.93,"level":"标准方案","diag":"GPS 星数不足/多径致定位漂移或无法进入 GPS 模式","advice":"室内、高楼峡谷、金属棚架下卫星信号易被遮挡反射，出现星数不足、坐标跳动与水平锁不住：起飞前确认星数与定位精度达标并等待 GPS 锁定提示，尽量避开高楼夹角与大面积金属反射面，必要时改用视觉/光流定位或切换姿态模式并在视距内手动飞行；切勿在定位未就绪时启动自动航线或返航。","conds":[["异常现象","contains","GPS定位异常"],["飞行场景","contains","室内/近障碍物"]],"priority":20,"desc":"","egg":null},{"id":"DR-12","name":"气压计阵风扰动致定高波动","cf":0.88,"level":"标准方案","diag":"阵风与机身湍流致气压计高度读数波动","advice":"高度在半米内上下起伏、无明显水平位移却反复修正油门，常见于阵风经过或机身遮挡气压计进气口：避开建筑物背风涡流与地面强上升气流，检查气压计防风泡棉是否脱落、是否被桨叶下洗气流直吹，固定好外壳避免漏风，必要时在飞控参数中适度平滑高度环增益并复测悬停。","conds":[["异常现象","contains","悬停漂移/无法悬停"],["飞行场景","contains","强风/阵风环境"]],"priority":19,"desc":"","egg":null},{"id":"DR-13","name":"视觉/光流定位失效","cf":0.87,"level":"标准方案","diag":"室内弱纹理或反光地面致视觉/光流定位失效","advice":"室内无 GPS 辅助时，纯色地面、镜面反光、快速移动纹理或光照突变会让下视视觉/光流失去特征点而漂移：选择纹理清晰、漫反射的地面与稳定照明，起飞前清洁下视镜头并按提示完成视觉标定，保持定高在传感器有效量程内；一旦提示视觉定位丢失，立即切手动稳定悬停并缓慢降落，勿依赖自动刹车。","conds":[["异常现象","contains","悬停漂移/无法悬停"],["飞行场景","contains","室内/近障碍物"]],"priority":18,"desc":"","egg":null},{"id":"DR-14","name":"遥控链路遮挡与同频干扰","cf":0.94,"level":"进阶方案","diag":"遮挡/2.4G 同频干扰致遥控信号丢失","advice":"遥控距离骤缩、信号格数陡降甚至短暂失控，多因建筑/树木遮挡、Wi-Fi 与蓝牙密集或天线被机身挡住：保持遥控器与机身天线正交、不被手掌或机臂遮挡，避开人群密集的 2.4G 热点区域并手动择清信道，飞行中始终保持在视距与遥控有效范围内，提前设定信号丢失后的返航/悬停动作并实际验证。","conds":[["异常现象","contains","遥控信号丢失"],["飞行场景","contains","室内/近障碍物"]],"priority":17,"desc":"","egg":null},{"id":"DR-15","name":"图传天线姿态与信道拥塞","cf":0.9,"level":"标准方案","diag":"图传天线极化失配或信道拥塞致卡顿中断","advice":"遥控正常但画面马赛克、延迟陡增或断续黑屏，通常是图传天线角度不对、极化方向与机身相对旋转失配，或周边同频段设备拥塞：调整遥控器天线使面对机头方向、避免平行贴机身，远离强干扰源并切换相对空闲信道与合适码率；定期紧固图传同轴接头与天线，出现持续掉帧应检查模块供电与散热。","conds":[["异常现象","contains","图传卡顿/中断"],["飞行场景","contains","航线飞行中"]],"priority":16,"desc":"","egg":null},{"id":"DR-16","name":"固件与失控保护配置缺失","cf":0.89,"level":"标准方案","diag":"固件版本不匹配或失控保护参数未配置","advice":"信号丢失后未按预期返航/悬停、或升级后告警异常，要核对飞控、电调、遥控器与电池固件是否互相兼容，以及失控保护（Failsafe）动作、触发阈值、返航高度是否已逐项设置并写入：按官方配套版本成套升级，升级后先做地面通断与失控保护演练再放飞，禁止混用不同批次的非配套固件。","conds":[["异常现象","contains","遥控信号丢失"],["运维记录","contains","固件未更新"]],"priority":15,"desc":"","egg":null},{"id":"DR-17","name":"返航高度与障碍物冲突","cf":0.93,"level":"标准方案","diag":"返航高度低于周边障碍致 RTH 路径受阻","advice":"自动返航时贴着树梢/楼顶飞行或触发避障停飞，多因返航高度设置偏低、起飞点与降落点存在高差：将返航高度设为高于航线沿途最高障碍物并留出安全裕量，注意气压高度以起飞点为基准，跨山坡/高楼作业要重算相对高度；返航前手动观察上方净空，切勿把返航当成免检的自动驾驶。","conds":[["异常现象","contains","返航/航线异常"],["飞行场景","contains","室内/近障碍物"]],"priority":14,"desc":"","egg":null},{"id":"DR-18","name":"航线断点与避障误判","cf":0.9,"level":"进阶方案","diag":"航线断点续飞或避障误判致任务中断","advice":"航线执行到某点突然暂停、绕行或返航，除信号因素外常是精细电线、玻璃幕墙、细枝被避障误判，或航点间距/高度设置不合理：回放飞行日志定位中断坐标，核查该处障碍物与航线高度余量，适当调整航点高度、速度与避障灵敏度并分段试飞；复杂场景优先人工确认关键航点，不盲目开启全自动。","conds":[["异常现象","contains","返航/航线异常"],["飞行场景","contains","航线飞行中"]],"priority":13,"desc":"","egg":null},{"id":"DR-19","name":"强风超出机型抗风上限","cf":0.92,"level":"标准方案","diag":"风速超出机型抗风上限致悬停倾角过大与耗电激增","advice":"机身大角度顶风倾斜、悬停油门逼近上限且电量掉得飞快，说明风况已接近或超过机型抗风能力：查看飞控倾角与电机输出告警，立即降低高度至避风区、缩短航程并提早返航，勿强行顶风远飞或做急转；风切变与阵风环境下保持机头迎风、减少大机动，必要时改期飞行。","conds":[["异常现象","contains","悬停漂移/无法悬停"],["飞行场景","contains","强风/阵风环境"]],"priority":12,"desc":"","egg":null},{"id":"DR-20","name":"云台减震老化与轴臂变形","cf":0.89,"level":"标准方案","diag":"云台减震球老化/轴臂变形致画面抖动","advice":"画面出现规律高频微抖或水平倾斜无法回正，先排查是否桨叶动平衡传导振动，再检查云台减震球是否老化开裂、轴臂是否摔后变形、限位卡扣是否顶死：更换同规格减震球并复做云台自动校准，摔机后送检轴臂与电机，切勿在减震件失效时长时间悬停拍摄；低温下橡胶变硬也需预热后再校准。","conds":[["异常现象","contains","云台画面抖动"],["运维记录","contains","近期摔机/碰撞"]],"priority":11,"desc":"","egg":null},{"id":"DR-21","name":"相机参数与航线运动不匹配","cf":0.85,"level":"快速建议","diag":"快门/对焦参数与航线运动不匹配致画面模糊","advice":"静态清晰但航线飞行时画面发虚、拖影或反复拉风箱，多为快门过慢、AF 在低对比场景反复搜索或 ND 滤镜选择不当：按运动速度将快门设为至少 1/2×帧率（如 30fps 用 1/60s 或更快），固定对焦至无穷远或预对焦目标，日落与高速飞行配合适 ND 滤镜，并在起飞前录制 5 秒样片复核。","conds":[["异常现象","contains","云台画面抖动"],["飞行模式","==","智能航线"]],"priority":10,"desc":"","egg":null},{"id":"DR-22","name":"起飞前系统点检清单","cf":0.84,"level":"快速建议","diag":"传感器与固件长期未维护的综合点检建议","advice":"传感器长期未校准且固件滞后时，建议按「电池—桨叶—链路—定位—参数」五步点检：电池电压与单体一致性、桨叶与电机紧固、遥控与图传信号及天线、指南针/IMU/视觉校准状态、返航高度与失控保护设定；每次固件升级后先地面演练再升空，建立飞行日志与维护台账，异常趋势早发现早处置。","conds":[["运维记录","contains","长期未校准传感器"],["运维记录","contains","固件未更新"]],"priority":9,"desc":"","egg":null},{"id":"DR-EGG","name":"SOLCAT 云端守航者（彩蛋）","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT飞行（传说级）","advice":"恭喜解锁隐藏航路：SOLCAT 飞行心法 —— 电池足则心不慌，校准准则不迷航，链路稳则返得回；起飞前绕机一圈点检，降落后再看一遍日志，风起时懂得收翼，推理亦如悬停般从容。🛸 一路顺风。","conds":[["关键词","contains","solcat飞行"]],"priority":999,"desc":"","egg":"🏆 隐藏彩蛋已解锁：SOLCAT 云端守航者 —— 每一次平稳返航，都是严谨点检与从容推理的结果。"}]'''

_FACTS_JSON = r'''{"multi":[{"key":"异常现象","label":"异常现象（可多选）","options":["电池电压骤降","悬停漂移/无法悬停","电机异响/震动异常","遥控信号丢失","图传卡顿/中断","云台画面抖动","GPS定位异常","返航/航线异常"]},{"key":"飞行场景","label":"发生场景（可多选）","options":["起飞阶段","悬停阶段","航线飞行中","降落阶段","低温环境","强风/阵风环境","室内/近障碍物"]},{"key":"运维记录","label":"近期运维记录（可多选）","options":["长期未校准传感器","近期摔机/碰撞","电池循环次数高","固件未更新","未清理桨叶与散热","在高压线/磁矿附近飞行"]}],"single":[{"key":"机型","label":"机型","options":["多旋翼消费级","穿越机","行业级测绘机","折叠便携机","植保多旋翼"]},{"key":"电量状态","label":"电量显示状态","options":["满电起飞","电量偏低","电量显示跳变"]},{"key":"飞行模式","label":"当前飞行模式","options":["GPS模式","姿态/ATTI模式","自动返航RTH","智能航线"]}],"number":[{"key":"飞行时长_min","label":"本次已飞行时长（分钟）","min":0,"max":60},{"key":"电池循环次数","label":"电池循环次数","min":0,"max":500},{"key":"卫星数","label":"GPS 卫星数","min":0,"max":30}],"text":[{"key":"关键词","label":"特殊关键词（可选）","placeholder":"有线索就填…"}],"demo":{"异常现象":["电池电压骤降"],"飞行场景":["起飞阶段"],"运维记录":["电池循环次数高"],"机型":"多旋翼消费级","电量状态":"满电起飞","飞行模式":"GPS模式","飞行时长_min":3,"电池循环次数":180,"卫星数":16}}'''
LEVEL_CF = {'快速建议': 0.82, '标准方案': 0.9, '进阶方案': 0.96, '彩蛋模式': 1.0}

FACT_CONFIG = json.loads(_FACTS_JSON)


def build_kb():
    kb = KnowledgeBase("无人机飞行与故障诊断专家系统", "基于 MYCIN 置信度的飞行异常与故障研判 · 22 条产生式规则")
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
    """facts: dict 形式的事实，如 {"异常现象": ["电池电压骤降"], "飞行场景": ["起飞阶段"]}"""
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
        print("🛸 无人机飞行与故障诊断专家系统 v2.1")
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
        print("\n【处置建议】")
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
        kb_json["egg"] = "SOLCAT-DRONE-2K26"
        kb_json["fact_config"] = FACT_CONFIG
        kb_json["level_cf"] = LEVEL_CF
        kb_json.pop("meta", None)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(kb_json, f, ensure_ascii=False, indent=2)
        print("已导出 %s（%d 条规则）" % (out, len(kb)))
    else:
        print(EGG_BANNER)
        diagnose(FACT_CONFIG["demo"])
