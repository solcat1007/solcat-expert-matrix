# -*- coding: UTF-8 -*-
'''
法律咨询专家系统
==================================================
复用 SOLCAT 专家系统内核（engine/core.py）构建的领域知识库。
共 29 条产生式规则，含 1 条隐藏彩蛋规则。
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

_RULES_JSON = r'''[{"id":"LEG-01","name":"拖欠劳动报酬","cf":0.92,"level":"仲裁前置","diag":"劳动争议（拖欠劳动报酬）","advice":"维权路径：先书面催告公司支付并保留记录→协商不成向用工所在地劳动监察大队投诉→仍未解决的，自知道权利受侵害起 1 年内向劳动争议仲裁委员会申请仲裁。证据清单：劳动合同、工资条与银行流水、考勤记录、工作群聊天记录、催要欠薪的录音。","conds":[["问题类型","==","劳动仲裁",true,false],["关键情节","contains","未发工资",true,false]],"priority":20,"desc":"","egg":null},{"id":"LEG-02","name":"违法解除劳动合同","cf":0.94,"level":"仲裁前置","diag":"劳动争议（违法解除）","advice":"维权路径：要求公司出具书面解除通知→可主张继续履行或赔偿金（2N）→申请劳动仲裁。证据清单：解除通知/聊天记录、劳动合同、工资流水、工牌与考勤、公司规章制度。","conds":[["问题类型","==","劳动仲裁",true,false],["关键情节","contains","被辞退",true,false]],"priority":22,"desc":"","egg":null},{"id":"LEG-03","name":"未签书面劳动合同二倍工资","cf":0.9,"level":"仲裁前置","diag":"劳动争议（二倍工资）","advice":"维权路径：自用工满 1 个月起未签书面合同的，可主张最多 11 个月二倍工资差额，先协商后仲裁。证据清单：工资流水、考勤、工牌、工作安排聊天记录、入职登记表、同事证言。","conds":[["问题类型","==","劳动仲裁",true,false],["关键情节","contains","无书面合同",true,false]],"priority":18,"desc":"","egg":null},{"id":"LEG-04","name":"加班费争议","cf":0.88,"level":"仲裁前置","diag":"劳动争议（加班费）","advice":"维权路径：核算工作日 1.5 倍、休息日 2 倍、法定节假日 3 倍工资→先协商，不成则仲裁。证据清单：考勤表、加班审批单、排班表、加班期间工作沟通记录、工资条。","conds":[["问题类型","==","劳动仲裁",true,false],["关键情节","contains","加班未付酬",true,false]],"priority":18,"desc":"","egg":null},{"id":"LEG-05","name":"试用期违法约定","cf":0.86,"level":"协商优先","diag":"劳动争议（试用期违法）","advice":"维权路径：试用期长度与工资不得低于法定下限，可先向用人单位书面提出异议，必要时仲裁。证据清单：劳动合同、录用通知、工资流水、试用期考核记录。","conds":[["问题类型","==","劳动仲裁",true,false],["关键情节","contains","试用期纠纷",true,false]],"priority":15,"desc":"","egg":null},{"id":"LEG-06","name":"虚假宣传与欺诈消费","cf":0.91,"level":"投诉举报","diag":"消费者权益争议（虚假宣传）","advice":"维权路径：与商家协商退货退款→向 12315 平台或市场监管部门投诉→金额较大可主张欺诈性三倍赔偿。证据清单：宣传页面截图、商品实物照片、订单与支付凭证、沟通记录。","conds":[["问题类型","==","消费维权",true,false],["关键情节","contains","虚假宣传",true,false]],"priority":20,"desc":"","egg":null},{"id":"LEG-07","name":"网络购物七天无理由退货","cf":0.93,"level":"协商优先","diag":"消费者权益争议（无理由退货）","advice":"维权路径：在签收后 7 日内申请无理由退货（定制、鲜活等特殊商品除外）→商家拒绝可申请平台介入并投诉。证据清单：订单快照、物流签收记录、商品完好照片、退货申请记录。","conds":[["问题类型","==","消费维权",true,false],["关键情节","contains","网购退货",true,false]],"priority":19,"desc":"","egg":null},{"id":"LEG-08","name":"商品质量与三包责任","cf":0.89,"level":"投诉举报","diag":"消费者权益争议（质量责任）","advice":"维权路径：要求修理、更换或退货→商家拒不履行时向 12315 投诉，必要时起诉。证据清单：购买发票、保修卡、故障照片或检测报告、维修记录。","conds":[["问题类型","==","消费维权",true,false],["关键情节","contains","质量问题",true,false]],"priority":18,"desc":"","egg":null},{"id":"LEG-09","name":"预付卡商家跑路","cf":0.87,"level":"投诉举报","diag":"消费者权益争议（预付卡）","advice":"维权路径：联合其他消费者向市场监管部门投诉→涉及诈骗的及时报警→可通过集体诉讼追偿。证据清单：预付合同或会员协议、充值凭证、剩余余额截图、商家失联证据。","conds":[["问题类型","==","消费维权",true,false],["关键情节","contains","预付卡跑路",true,false]],"priority":17,"desc":"","egg":null},{"id":"LEG-10","name":"租房押金不退","cf":0.9,"level":"协商优先","diag":"房屋租赁合同纠纷（押金）","advice":"维权路径：先与房东书面沟通并要求列明扣款依据→协商不成向街道/社区调解组织或住建部门投诉→金额较大可起诉。证据清单：租赁合同、押金转账凭证、交房时房屋状况照片、水电燃气结算单。","conds":[["问题类型","==","租房纠纷",true,false],["关键情节","contains","押金不退",true,false]],"priority":19,"desc":"","egg":null},{"id":"LEG-11","name":"提前解约与违约金","cf":0.88,"level":"协商优先","diag":"房屋租赁合同纠纷（违约金）","advice":"维权路径：核对合同约定的解除条件与违约金标准→违约金过分高于损失可请求调减→协商不成诉讼。证据清单：租赁合同、解约通知、房屋交接记录、损失计算依据。","conds":[["问题类型","==","租房纠纷",true,false],["关键情节","contains","提前解约",true,false]],"priority":17,"desc":"","egg":null},{"id":"LEG-12","name":"出租人维修义务","cf":0.85,"level":"协商优先","diag":"房屋租赁合同纠纷（维修义务）","advice":"维权路径：书面要求房东在合理期限内维修→房东不履行可自行维修并保留票据主张抵扣租金→严重危及安全可解除合同。证据清单：报修聊天记录、故障照片、维修发票、租金支付凭证。","conds":[["问题类型","==","租房纠纷",true,false],["关键情节","contains","房屋质量问题",true,false]],"priority":16,"desc":"","egg":null},{"id":"LEG-13","name":"交通事故责任认定","cf":0.95,"level":"建议诉讼","diag":"机动车交通事故责任纠纷","advice":"维权路径：及时报警并由交警出具事故认定书→对认定不服可在 3 日内申请复核→协商赔偿不成起诉。证据清单：事故认定书、现场照片与监控、行车记录仪视频、车辆定损单。","conds":[["问题类型","==","交通事故",true,false],["关键情节","contains","事故认定",true,false]],"priority":26,"desc":"","egg":null},{"id":"LEG-14","name":"交通事故人身损害赔偿","cf":0.94,"level":"建议诉讼","diag":"机动车交通事故责任纠纷（人身损害）","advice":"维权路径：先由交强险与商业三者险在限额内赔付→不足部分向侵权人主张→赔偿含医疗费、误工费、护理费、伤残赔偿金等。证据清单：事故认定书、病历与医疗票据、误工证明、伤残鉴定意见。","conds":[["问题类型","==","交通事故",true,false],["关键情节","contains","人身受伤",true,false]],"priority":25,"desc":"","egg":null},{"id":"LEG-15","name":"交通肇事逃逸","cf":0.96,"level":"紧急求助","diag":"交通事故（肇事逃逸）","advice":"维权路径：立即报警并保护现场、调取监控→警方追查肇事方→刑事附带民事赔偿或单独起诉。证据清单：报警回执、现场照片、监控与目击者信息、行车记录仪视频、医疗记录。","conds":[["问题类型","==","交通事故",true,false],["关键情节","contains","肇事逃逸",true,false]],"priority":30,"desc":"","egg":null},{"id":"LEG-16","name":"协议离婚","cf":0.9,"level":"协商优先","diag":"婚姻家庭纠纷（协议离婚）","advice":"维权路径：双方就子女抚养与财产债务达成书面协议→共同到婚姻登记机关申请，经过 30 天冷静期后办理。证据清单：结婚证、离婚协议书、财产清单、子女出生证明。","conds":[["问题类型","==","婚姻家庭",true,false],["关键情节","contains","双方同意离婚",true,false]],"priority":19,"desc":"","egg":null},{"id":"LEG-17","name":"家庭暴力与诉讼离婚","cf":0.96,"level":"紧急求助","diag":"婚姻家庭纠纷（家暴/离婚）","advice":"维权路径：第一时间报警并申请人身安全保护令→向妇联/社区求助→起诉离婚并可主张损害赔偿。证据清单：报警记录与告诫书、伤情鉴定与就医记录、录音录像、证人证言。","conds":[["问题类型","==","婚姻家庭",true,false],["关键情节","contains","家庭暴力",true,false]],"priority":30,"desc":"","egg":null},{"id":"LEG-18","name":"子女抚养权争议","cf":0.89,"level":"建议诉讼","diag":"婚姻家庭纠纷（抚养权）","advice":"维权路径：先协商抚养安排→不成则诉讼，法院以最有利于未成年人为原则判决，已满 8 周岁子女应尊重其意愿。证据清单：子女出生证明、收入与居住条件证明、日常照料记录、子女意愿材料。","conds":[["问题类型","==","婚姻家庭",true,false],["关键情节","contains","子女抚养",true,false]],"priority":21,"desc":"","egg":null},{"id":"LEG-19","name":"夫妻共同财产分割","cf":0.88,"level":"建议诉讼","diag":"婚姻家庭纠纷（财产分割）","advice":"维权路径：区分个人财产与共同财产→协商分割方案→不成诉讼，可主张照顾子女、女方和无过错方。证据清单：房产证与购房合同、银行流水、股权与车辆登记信息、财产约定协议。","conds":[["问题类型","==","婚姻家庭",true,false],["关键情节","contains","财产分割",true,false]],"priority":20,"desc":"","egg":null},{"id":"LEG-20","name":"法定继承","cf":0.9,"level":"协商优先","diag":"继承纠纷（法定继承）","advice":"维权路径：确定第一顺序继承人（配偶、子女、父母）→协商分割遗产→不成向被继承人住所地法院起诉。证据清单：死亡证明、亲属关系证明、遗产清单与权属凭证、尽扶养义务情况证明。","conds":[["问题类型","==","继承纠纷",true,false],["关键情节","contains","无遗嘱",true,false]],"priority":19,"desc":"","egg":null},{"id":"LEG-21","name":"遗嘱继承争议","cf":0.92,"level":"建议诉讼","diag":"继承纠纷（遗嘱效力）","advice":"维权路径：审查遗嘱形式与实质要件→对效力有争议可起诉确认→公证遗嘱不再当然优先，以最后遗嘱为准。证据清单：遗嘱原件、立遗嘱时的录像或见证人证言、精神状态病历、遗产权属证明。","conds":[["问题类型","==","继承纠纷",true,false],["关键情节","contains","有遗嘱",true,false]],"priority":22,"desc":"","egg":null},{"id":"LEG-22","name":"定金罚则","cf":0.91,"level":"协商优先","diag":"合同纠纷（定金）","advice":"维权路径：给付定金方违约不得要求返还，收受方违约应双倍返还→先发函催告，不成起诉。证据清单：书面合同、定金支付凭证、违约事实证据、催告函及送达记录。","conds":[["问题类型","==","合同违约",true,false],["关键情节","contains","定金纠纷",true,false]],"priority":20,"desc":"","egg":null},{"id":"LEG-23","name":"违约金过高调减","cf":0.87,"level":"建议诉讼","diag":"合同纠纷（违约金调整）","advice":"维权路径：约定违约金超过实际损失 30% 的可请求法院或仲裁机构适当减少→协商不成起诉。证据清单：合同文本、实际损失计算与凭证、履约进度记录、沟通催告记录。","conds":[["问题类型","==","合同违约",true,false],["关键情节","contains","违约金争议",true,false]],"priority":18,"desc":"","egg":null},{"id":"LEG-24","name":"工伤认定","cf":0.94,"level":"投诉举报","diag":"工伤保险待遇争议（工伤认定）","advice":"维权路径：用人单位应在事故伤害发生起 30 日内申请工伤认定，单位不申请的职工或近亲属可在 1 年内直接申请→认定后申请劳动能力鉴定并主张待遇。证据清单：劳动合同或劳动关系证明、事故经过说明、首次就诊病历、现场照片与证人证言。","conds":[["问题类型","==","工伤认定",true,false],["关键情节","contains","工作中受伤",true,false]],"priority":26,"desc":"","egg":null},{"id":"LEG-25","name":"上下班途中工伤","cf":0.9,"level":"投诉举报","diag":"工伤保险待遇争议（通勤工伤）","advice":"维权路径：在上下班途中受到非本人主要责任的交通事故伤害可申请工伤认定→需先取得交警责任认定书。证据清单：事故认定书、通勤路线与时间证明、考勤记录、医疗记录。","conds":[["问题类型","==","工伤认定",true,false],["关键情节","contains","上下班途中受伤",true,false]],"priority":24,"desc":"","egg":null},{"id":"LEG-26","name":"邻里噪音与漏水纠纷","cf":0.86,"level":"协商优先","diag":"相邻关系纠纷","advice":"维权路径：先友好协商并留存记录→请物业/居委会调解→持续性侵害可起诉要求停止侵害、排除妨碍并赔偿损失。证据清单：噪音分贝检测或视频、漏水现场照片、报修与投诉记录、损失凭证。","conds":[["问题类型","==","邻里纠纷",true,false]],"priority":17,"desc":"","egg":null},{"id":"LEG-27","name":"民间借贷无借条","cf":0.88,"level":"建议诉讼","diag":"民间借贷纠纷","advice":"维权路径：先补全书面借条或还款协议→通过微信/录音确认债务→协商不成向被告住所地法院起诉，注意 3 年诉讼时效。证据清单：转账凭证、聊天记录中借款表述、通话录音、催收记录。","conds":[["问题类型","==","债务借贷",true,false],["关键情节","contains","无借条",true,false]],"priority":20,"desc":"","egg":null},{"id":"LEG-28","name":"诉讼时效风险提示","cf":0.78,"level":"时效警示","diag":"诉讼时效风险","advice":"维权路径：普通诉讼时效为 3 年，自知道或应当知道权利受损及义务人起算→及时通过催告、起诉或达成还款协议中断时效。证据清单：催告函与送达凭证、对方回复确认、既往还款记录。","conds":[["时间","==","3年以上",true,false]],"priority":3,"desc":"","egg":null},{"id":"LEG-29","name":"工伤认定与劳动关系证据链","cf":0.94,"level":"紧急求助","diag":"工作或上下班途中受伤工伤认定流程","advice":"发生工作期间或上下班合理路线非本人主要责任交通事故受伤时：立即保留就诊病历、急诊发票、事故认定书与劳动关系证明，注意用人单位未在 30 日内申请时，本人/近亲属须在 1 年内向人社局提出工伤认定。","conds":[["问题类型","==","工伤认定"],["关键情节","contains","工作中受伤"]],"priority":28,"desc":"","egg":null},{"id":"LEG-30","name":"邻里漏水噪音证据固定与协商","cf":0.87,"level":"协商优先","diag":"邻里漏水/噪音侵害相邻权取证处置","advice":"房屋漏水或持续噪声纠纷切勿采取极端报复手段：拍摄带时间戳的渗水视频/分贝仪记录，联系物业上门做书面勘验记录留存，先书面沟通再考虑居委调解或向法院起诉恢复原状与赔偿。","conds":[["问题类型","==","邻里纠纷"],["关键情节","contains","漏水纠纷"]],"priority":23,"desc":"","egg":null},{"id":"LEG-31","name":"有效遗嘱效力审查与遗产分配","cf":0.91,"level":"建议诉讼","diag":"有遗嘱继承纠纷与必留份效力审查","advice":"存在遗嘱时遗嘱继承优先于法定继承，但须审查形式要件（自书需亲笔签名并注明年月日，代书/打印需两名无利害关系见证人全程签名及音视频同步录制）：注意核查是否给缺乏劳动能力又无生活来源继承人保留必留份，先协商分割不成再起诉确权。","conds":[["问题类型","==","继承纠纷"],["关键情节","contains","有遗嘱"],["证据情况","contains","录音录像"]],"priority":27,"desc":"","egg":null},{"id":"LEG-32","name":"拖欠工资超1年仲裁时效核查预警","cf":0.93,"level":"时效警示","diag":"劳动报酬仲裁时效核对与在职特殊起算规则","advice":"【二阶推导】劳动仲裁一般时效为知道权利受侵害起 1 年，但若是拖欠劳动报酬，在劳动关系存续期间不受 1 年限制（自离职之日起算 1 年）：迅速整理工资流水与考勤记录固定离职与欠薪时间点。","conds":[["结论:劳动争议（拖欠劳动报酬）","==","劳动争议（拖欠劳动报酬）"],["距今月数",">=",10]],"priority":33,"desc":"二阶推理","egg":null},{"id":"LEG-33","name":"无借条借贷叠加缺乏凭证补证警示","cf":0.94,"level":"建议诉讼","diag":"无借条且暂无凭证民间借贷紧急补证方案","advice":"【三阶推导】仅有转账而无借条甚至暂无完整证据时，对方极易抗辩为赠与或货款：切勿打草惊蛇起诉，先通过电话/微信平和核对借款金额与还款日期（录音+聊天截图固定借贷合意），再补全银行转账流水回执。","conds":[["结论:民间借贷纠纷","==","民间借贷纠纷"],["证据情况","contains","暂无证据"]],"priority":34,"desc":"三阶推理","egg":null},{"id":"LEG-EGG","name":"SOLCAT 至高法典","cf":0.99,"level":"彩蛋模式","diag":"SOLCAT 至高法典（隐藏）","advice":"【隐藏规则】当用户在关键词中输入「solcat法典」时触发。秘籍：法典第一条——一切推理皆始于事实，一切正义皆源于证据。愿你始终保持理性与善意。","conds":[["关键词","contains","solcat法典",true,false]],"priority":99,"desc":"","egg":"★ 你已解锁「SOLCAT 至高法典」：推理，是一件很酷的事。"}]'''
_FACTS_JSON = r'''{"multi": [{"key": "关键情节", "label": "关键情节（可多选）", "options": ["未发工资", "被辞退", "无书面合同", "加班未付酬", "试用期纠纷", "虚假宣传", "网购退货", "质量问题", "预付卡跑路", "押金不退", "提前解约", "房屋质量问题", "事故认定", "人身受伤", "肇事逃逸", "双方同意离婚", "家庭暴力", "子女抚养", "财产分割", "无遗嘱", "有遗嘱", "定金纠纷", "违约金争议", "工作中受伤", "上下班途中受伤", "噪音扰民", "漏水纠纷", "无借条"]}, {"key": "证据情况", "label": "现有证据（可多选）", "options": ["劳动合同", "工资流水", "考勤记录", "聊天记录", "转账凭证", "书面合同", "录音录像", "证人证言", "事故认定书", "医疗记录", "聊天截图", "暂无证据"]}], "single": [{"key": "问题类型", "label": "问题类型", "options": ["劳动仲裁", "消费维权", "租房纠纷", "交通事故", "婚姻家庭", "继承纠纷", "合同违约", "工伤认定", "邻里纠纷", "债务借贷"]}, {"key": "主体身份", "label": "你的主体身份", "options": ["劳动者", "消费者", "承租人", "出租人", "机动车方", "配偶", "继承人", "债权人", "债务人", "业主", "其他"]}, {"key": "金额区间", "label": "涉事金额区间", "options": ["1万元以下", "1万-5万元", "5万-20万元", "20万元以上"]}, {"key": "时间", "label": "事情发生距今", "options": ["3个月内", "6个月内", "1年内", "1-3年", "3年以上"]}], "number": [{"key": "金额", "label": "涉事金额（元）", "min": 0, "max": 10000000}, {"key": "距今月数", "label": "距今时间（月）", "min": 0, "max": 120}], "text": [{"key": "关键词", "label": "特殊关键词（可选）", "placeholder": "有隐藏线索就填…"}], "demo": {"问题类型": "劳动仲裁", "关键情节": ["未发工资", "无书面合同"], "证据情况": ["工资流水", "考勤记录"], "主体身份": "劳动者", "金额区间": "1万-5万元", "时间": "6个月内", "金额": 32000, "距今月数": 4}}'''
LEVEL_CF = {'紧急求助': 1.0, '建议诉讼': 1.0, '仲裁前置': 1.0, '时效警示': 1.0, '投诉举报': 1.0, '协商优先': 1.0, '彩蛋模式': 1.0}
FACT_CONFIG = json.loads(_FACTS_JSON)
DISCLAIMER = "本系统仅供法律科普与娱乐演示，不构成法律意见或律师代理。个案差异巨大，复杂案件请咨询执业律师；请勿据此作出重大决策。"


def build_kb():
    kb = KnowledgeBase("法律咨询专家系统", "劳动争议 · 消费维权 · 婚姻家庭 · 交通事故 · 25+ 产生式规则")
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
        print("⚖ 法律咨询专家系统 v2.1")
        print("=" * 62)
        print("⚠ " + DISCLAIMER)
        print("\n输入事实: " + json.dumps(facts, ensure_ascii=False))
        print("\n【可能涉及法律关系】")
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
        print("\n【维权路径与证据清单】")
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
