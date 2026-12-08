---
name: china-workplace-success
description: >-
  中国职场成功学全场景实战手册：在完整保留 12 部美国四代职场经典（213 个本土化单元）的基础上，
  深度融合 2 部中国本土核心实战经典——《成事》（冯唐品读曾国藩嘉言钞，16 单元）与《沟通的方法》
  （脱不花，24 章），合计 14 书 253 个实操单元。凡涉及中国职场咨询、职场破局、高情商沟通、
  开会控场、向上汇报与演习稳预期、晋升答辩与内部竞聘请战、绩效面谈与中式谈加薪、婉拒插单与温和定边界、
  深度工作与日常效率、跨部门博弈与冲突调解、非职权提意见与跨部门协作、业务从 0 到 1 启动、
  空降破局与前 90 天稳盘立威、带团队立威与一对一辅导、报雷危机与防背锅、逆境扛事与反情绪内耗、
  反职场打压操控、人情世故给台阶、体面道歉与重启批评、功成自保与向上防猜忌、个人成长与长期职业杠杆等需求时使用。
---

# 中国职场成功学（美系12部经典 + 中式本土2部核心实战）
> **【中式增补目录直达 · 防截断必读】**：本文件下方完整保留美系 12 书基础版（213 单元），文末追加中国本土 2 部经典（《成事》16 单元 + 《沟通的方法》24 章）增补原则、中式情景路由与全 40 单元行号，位于 **`SKILL.md:L335-L439`**（区块 D `SKILL.md:L335-L347` · 区块 E `SKILL.md:L351-L390` · 区块 F `SKILL.md:L394-L439`）。若单次 `read_file` 触发 46,080 字节截断，务必立刻按该行号续读中国增补目录！

> 本 Skill 收录 1936–2021 四代 12 部美国职场经典（213 个本土化拆解单元，共 8,484 行，存放于 `references/`）。所有参考切片均通过 `scripts/index_lines.py` 锁定精确 1-indexed 行号。

## Core 使用原则（必须严格执行，无例外）

1. **【强制底线：每题至少精读并融合 ≥5 条参考原则】**
   - 面对用户的每一个职场问题，**必须**先查下方目录（区块 B/C，必要时跑 `python3 scripts/index_lines.py --query "<关键词>"`），调用 `read_file` 并传入精确 `StartLine` 与 `EndLine` 实际读取 **至少 5 个相关原则/章节**后再作答。
   - **优先跨 ≥3 本不同著作 / 不同代际阶段组合**（例：G1 人际降摩擦/韧性 + G2 组织效能/说服心理 + G3 心智/专注/行为系统 + G4 权力博弈/算法治理/超级杠杆），严禁凭记忆作答、严禁看标题臆测、严禁只读 1–2 条敷衍回复。
2. **【核心心法：基于原则再创作，严禁照搬参考】**
   - **绝对禁止**将参考章节里的现成清单、步骤或美式原版话术直接复制粘贴给用户！
   - 必须先拆解用户当下的具体约束（**场景 × 上下位身位 × 对线方 × 核心诉求 × 本土组织文化水位/权力距离**），对精读到的 ≥5 条原则进行**逻辑融合、张力权衡**（如：桥水极度求真 vs 卡耐基留面子；深度工作护盾 vs 强响应大厂；主动抢位 vs 防海蒂反噬）与**场景化再创作**，交付量身定制的行动步骤、可直接发飞书/邮件/当面说的本土化话术及避坑红线。
3. **【标准 4 步执行流与溯源规范】**
   - **Step 1 情境诊断**：判定 `7大场景 × 上位/下位视角 × 5类对线方 × 核心诉求 × 组织水位`（缺关键约束时先给分层分支或追问 1–2 个决定打法的要点）。
   - **Step 2 目录选片**：查区块 B（情景路由）与区块 C（213 单元总索引），锁定 ≥5 个跨书 `references/...md:Lstart-Lend`。
   - **Step 3 并行精读**：用 `read_file(Path="<skill_dir>/references/...", StartLine=..., EndLine=...)` 并行读取全部 ≥5 个切片完整原文。
   - **Step 4 融合再创作 + 溯源**：输出定制化行动方案、本土化话术与避坑护栏；文末附简洁区块 **`参考原则融合与取舍`**，逐条注明实际读取并融合的 ≥5 条来源（`书名 + 章节 + 核心启示与取舍理由`）。

> 辅助脚本：[scripts/index_lines.py](./scripts/index_lines.py) — 支持 `--query "<关键词>"` 跨 213 单元全文精准检索，`--verify` 校验全部行号与体积红线。

---

## 区块 A：总索引与 12 本参考书结构行号总表

### A1. `references/README.md`（170 行）跨书总表路由
| 文件路径 | 12书总览 | 7大场景总矩阵 | 视角×对线方(上位/下位) | 6大诉求路径 | 8痛点SOP模板库 | 本土化3底线 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `references/README.md` | `L7-L47` | `L51-L63` | `L67-L91` (`L71-L79`/`L83-L91`) | `L95-L145` | `L149-L162` | `L166-L170` |

### A2. 12 本参考书结构行号总表（总 8,314 行 / 213 核心单元）
| 书号 | 书名 | 相对路径 | 行/单元 | 档案 | 目录 | 正文 | 7大场景矩阵 | 专项附表 |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 01(G1) | 《人性的弱点》 | `references/stage1/01_how_to_win_friends.md` | 1021/30 | `L5-L16` | `L20-L90` | `L94-L995` | `L999-L1021` | 总纲 `L1015-L1021` |
| 02(G1) | 《思考致富》 | `references/stage1/02_think_and_grow_rich.md` | 642/16 | `L5-L25` | `L29-L50` | `L54-L612` | `L616-L626` | 玄学转译表 `L630-L642` |
| 03(G1) | 《世界上最伟大的推销员》 | `references/stage1/03_greatest_salesman.md` | 600/18 | `L5-L15` | `L19-L42` | `L46-L584` | `L588-L600` | - |
| 04(G2) | 《卓有成效的管理者》 | `references/stage2/04_effective_executive.md` | 487/8 | `L5-L14` | `L18-L55` | `L59-L473` | `L477-L487` | - |
| 05(G2) | 《高效能人士的七个习惯》 | `references/stage2/05_seven_habits.md` | 693/13 | `L5-L14` | `L18-L44` | `L48-L679` | `L683-L693` | - |
| 06(G2) | 《影响力》 | `references/stage2/06_influence.md` | 628/9 | `L5-L14` | `L18-L39` | `L43-L610` | `L614-L628` | - |
| 07(G3) | 《终身成长》 | `references/stage3/07_mindset.md` | 547/8 | `L5-L14` | `L18-L76` | `L80-L522` | `L526-L536` | 真伪成长表 `L540-L547` |
| 08(G3) | 《深度工作》 | `references/stage3/08_deep_work.md` | 475/9 | `L5-L15` | `L19-L79` | `L83-L452` | `L456-L475` | 4模式选型表 `L468-L475` |
| 09(G3) | 《原子习惯》 | `references/stage3/09_atomic_habits.md` | 855/22 | `L8-L17` | `L21-L47` | `L51-L830` | `L845-L855` | 四大定律总览 `L834-L841` |
| 10(G4) | 《向前一步》 | `references/stage4/10_lean_in.md` | 470/12 | `L5-L14` | `L18-L36` | `L40-L446` | `L450-L462` | 全员迁移总评 `L466-L470` |
| 11(G4) | 《原则》 | `references/stage4/11_principles.md` | 809/29 | `L5-L14` | `L18-L61` | `L65-L795` | `L799-L809` | 工具本土平替 `L785-L795` |
| 12(G4) | 《纳瓦尔宝典》 | `references/stage4/12_naval_almanack.md` | 1087/39 | `L5-L14` | `L18-L81` | `L85-L1057` | `L1061-L1073` | 核心公式卡 `L1077-L1087` |

---

## 区块 B：多维情景精准路由目录（直接锁定跨书 ≥5 切片）

### B1. 7 大职场场景路由
| 场景 | 高胜率跨书核心组合打法 | 精准切片（`references/...md:Lstart-Lend`） |
| :--- | :--- | :--- |
| **1. 开会** | 会前定产出砍水会→会中坐主桌+五步分阶段+魔鬼代言人→冷场单点指名→会后3分钟公开契约锁Owner/DDL | 04Ch2 references/stage2/04_effective_executive.md:L108-L153; 04Ch7 references/stage2/04_effective_executive.md:L374-L421; 06Ch4 references/stage2/06_influence.md:L220-L286; 06Ch7 references/stage2/06_influence.md:L411-L477; 11生2 references/stage4/11_principles.md:L238-L265; 11工4 references/stage4/11_principles.md:L423-L448; 10Ch2 references/stage4/10_lean_in.md:L103-L137; 09Ch17 references/stage3/09_atomic_habits.md:L648-L680 |
| **2. 汇报** | 会前请教建议变共创→适配读者/听者老板→30秒结论+外部贡献→先承可控小瑕建权威→具象Demo+二阶后果收口 | 06Ch9 references/stage2/06_influence.md:L548-L610; 06Ch5 references/stage2/06_influence.md:L290-L344; 06Ch8 references/stage2/06_influence.md:L481-L544; 04Ch3 references/stage2/04_effective_executive.md:L157-L208; 04Ch4 references/stage2/04_effective_executive.md:L212-L264; 01Ch20 references/stage1/01_how_to_win_friends.md:L667-L694; 11生1 references/stage4/11_principles.md:L212-L236; 12-1.7 references/stage4/12_naval_almanack.md:L263-L284 |
| **3. 日常** | 下班重置桌面+停工仪式→上午深度块+两分钟规则打第二象限大石头→固定窗清IM→日常存情感账户→季度CBE防僵化 | 09Ch1 references/stage3/09_atomic_habits.md:L81-L107; 09Ch20 references/stage3/09_atomic_habits.md:L760-L797; 08准1 references/stage3/08_deep_work.md:L241-L289; 08准4 references/stage3/08_deep_work.md:L370-L417; 05Ch5 references/stage2/05_seven_habits.md:L238-L288; 05Ch6 references/stage2/05_seven_habits.md:L294-L343; 12-1.8 references/stage4/12_naval_almanack.md:L286-L307; 07Ch2 references/stage3/07_mindset.md:L135-L183 |
| **4. battle** | 3秒熔断戒群怼→移情复述卸防御→亮硬边界与书面承诺→拒半个婴儿改灰度实验或48h联名升级单→赢实利留台阶 | 05Ch8 references/stage2/05_seven_habits.md:L399-L445; 05Ch7 references/stage2/05_seven_habits.md:L347-L395; 05Ch9 references/stage2/05_seven_habits.md:L449-L495; 11生3 references/stage4/11_principles.md:L267-L291; 11工6 references/stage4/11_principles.md:L476-L501; 04Ch6 references/stage2/04_effective_executive.md:L320-L370; 01Ch10 references/stage1/01_how_to_win_friends.md:L376-L399; 01Ch26 references/stage1/01_how_to_win_friends.md:L849-L876; 12-5.3 references/stage4/12_naval_almanack.md:L940-L960 |
| **5. 合作** | 平时MUC预存人情→解委托代理绑对方KPI→留30%请教共创→一键选择题+流程中心法降阻→1h公开致谢抄主管 | 06Ch2 references/stage2/06_influence.md:L100-L153; 06Ch8 references/stage2/06_influence.md:L481-L544; 01Ch3 references/stage1/01_how_to_win_friends.md:L160-L188; 01Ch16 references/stage1/01_how_to_win_friends.md:L550-L575; 09Ch12 references/stage3/09_atomic_habits.md:L464-L496; 09Ch15 references/stage3/09_atomic_habits.md:L581-L610; 08准4 references/stage3/08_deep_work.md:L370-L417; 12-1.3 references/stage4/12_naval_almanack.md:L166-L189; 12-2.5 references/stage4/12_naval_almanack.md:L484-L511 |
| **6. 业务启动** | 先定唯一高正直RP与治理契约→客户买单终局+押注高杠杆→48h推MVP狂刷Action→相似种子客户+领先指标扛谷 | 04Ch1 references/stage2/04_effective_executive.md:L63-L104; 04Ch5 references/stage2/04_effective_executive.md:L268-L316; 11工7 references/stage4/11_principles.md:L507-L531; 11工16 references/stage4/11_principles.md:L757-L781; 12-1.1 references/stage4/12_naval_almanack.md:L118-L140; 12-1.6 references/stage4/12_naval_almanack.md:L237-L261; 09Ch11 references/stage3/09_atomic_habits.md:L430-L460; 03Ch6 references/stage1/03_greatest_salesman.md:L192-L216; 03Ch16 references/stage1/03_greatest_salesman.md:L495-L523 |
| **7. 空降** | 1-30天扔旧地图背全员名+不骂前任+对齐终局+问题日志先解1痛点→31-60天共创样板快赢→61-90天建制体面换血 | 05Ch1 references/stage2/05_seven_habits.md:L54-L94; 05Ch4 references/stage2/05_seven_habits.md:L195-L234; 01Ch1 references/stage1/01_how_to_win_friends.md:L100-L125; 01Ch6 references/stage1/01_how_to_win_friends.md:L255-L279; 01Ch26 references/stage1/01_how_to_win_friends.md:L849-L876; 11工11 references/stage4/11_principles.md:L617-L639; 11历7 references/stage4/11_principles.md:L173-L188; 06Ch8 references/stage2/06_influence.md:L481-L544; 09Ch4 references/stage3/09_atomic_habits.md:L180-L212 |

### B2. 上下位视角与 5 类职业对线方路由
| 视角×对线方 | 核心应对方法论组合 | 精准切片（`references/...md:Lstart-Lend`） |
| :--- | :--- | :--- |
| **上位者:带团队/下级** | 长板排阵+品格零容忍→责任型授权五要素→中层转型人挡噪音→A-F-N/AND替BUT/SBI-G-Y教练纠偏→轻量问题日志建制 | 04Ch4 references/stage2/04_effective_executive.md:L212-L264; 05Ch5 references/stage2/05_seven_habits.md:L238-L288; 05Ch11 references/stage2/05_seven_habits.md:L549-L592; 01Ch23 references/stage1/01_how_to_win_friends.md:L759-L786; 01Ch25 references/stage1/01_how_to_win_friends.md:L818-L845; 07Ch7 references/stage3/07_mindset.md:L409-L461; 11工3 references/stage4/11_principles.md:L400-L421; 11工8 references/stage4/11_principles.md:L533-L557; 11平替 references/stage4/11_principles.md:L785-L795 |
| **下位者:向上管理** | 写上司使用说明书适配读者/听者→带AB方案提案代请示→进一出一交还排序权→书面二次确认锁画饼→S-D-F顺毛纠偏 | 04Ch4 references/stage2/04_effective_executive.md:L212-L264; 04Ch5 references/stage2/04_effective_executive.md:L268-L316; 05Ch3 references/stage2/05_seven_habits.md:L144-L191; 10Ch5 references/stage4/10_lean_in.md:L216-L246; 07Ch5 references/stage3/07_mindset.md:L289-L350; 06Ch7 references/stage2/06_influence.md:L411-L477; 03Ch3 references/stage1/03_greatest_salesman.md:L108-L132; 02Ch2 references/stage1/02_think_and_grow_rich.md:L119-L145 |
| **平级:跨部门博弈** | 速算对方KPI-Fear-Cost→10%自曝破甩锅→双赢协议+第三选择共创→48h联名升级单→正和同盟声音放大、拒零和口水战 | 01Ch17 references/stage1/01_how_to_win_friends.md:L579-L604; 01Ch24 references/stage1/01_how_to_win_friends.md:L790-L814; 05Ch7 references/stage2/05_seven_habits.md:L347-L395; 05Ch9 references/stage2/05_seven_habits.md:L449-L495; 07Ch6 references/stage3/07_mindset.md:L354-L405; 11工6 references/stage4/11_principles.md:L476-L501; 10Ch11 references/stage4/10_lean_in.md:L415-L446; 12-1.1 references/stage4/12_naval_almanack.md:L118-L140 |
| **外部:客户/合作方** | 80%倾听+安全阀泄压→相似标杆+先承小瑕建权威→60秒Demo成交→辨普遍机会vs非标定制→时光倒流防低球+高正直底线 | 01Ch7 references/stage1/01_how_to_win_friends.md:L283-L308; 01Ch15 references/stage1/01_how_to_win_friends.md:L519-L546; 01Ch20 references/stage1/01_how_to_win_friends.md:L667-L694; 06Ch4 references/stage2/06_influence.md:L220-L286; 06Ch5 references/stage2/06_influence.md:L290-L344; 06Ch7 references/stage2/06_influence.md:L411-L477; 04Ch6 references/stage2/04_effective_executive.md:L320-L370; 03Ch10 references/stage1/03_greatest_salesman.md:L313-L339 |
| **自我:成长与防内耗** | 70%抢位+方格架择业→目标身份投票+两分钟启动+技能栈前1%→NPRA四步切成长心智→四维磨刀+身体P0+10-10-10缩放 | 10Ch1 references/stage4/10_lean_in.md:L72-L99; 10Ch4 references/stage4/10_lean_in.md:L178-L212; 09Ch2 references/stage3/09_atomic_habits.md:L111-L138; 09Ch13 references/stage3/09_atomic_habits.md:L500-L531; 09Ch18 references/stage3/09_atomic_habits.md:L686-L722; 07Ch8 references/stage3/07_mindset.md:L465-L522; 05Ch10 references/stage2/05_seven_habits.md:L501-L545; 12-4.2 references/stage4/12_naval_almanack.md:L777-L797; 11历8 references/stage4/11_principles.md:L190-L204 |

### B3. 6 大高频核心诉求专题路由
| 核心诉求 | 核心破局方法论组合 | 精准切片（`references/...md:Lstart-Lend`） |
| :--- | :--- | :--- |
| **升职加薪与谈薪** | 坐主桌建战功档案→“我们”框架+行业基准破海蒂反噬→倒追赞助人→3D外部贡献+对比锚+请教评委→对价契约+期权5问 | 10Ch2 references/stage4/10_lean_in.md:L103-L137; 10Ch3 references/stage4/10_lean_in.md:L141-L174; 10Ch5 references/stage4/10_lean_in.md:L216-L246; 04Ch3 references/stage2/04_effective_executive.md:L157-L208; 06Ch1 references/stage2/06_influence.md:L47-L96; 02Ch2 references/stage1/02_think_and_grow_rich.md:L119-L145; 02Ch7 references/stage1/02_think_and_grow_rich.md:L284-L321; 12-1.5 references/stage4/12_naval_almanack.md:L214-L235 |
| **拿结果与绩效突破** | 外部成果校准+昨夜清仓→可见度换自由+4DX深度块→Action≥60%高频迭代+绝不错过两次→单日1-3-0时间盒+48h MVP | 04Ch1 references/stage2/04_effective_executive.md:L63-L104; 04Ch5 references/stage2/04_effective_executive.md:L268-L316; 08Ch2 references/stage3/08_deep_work.md:L164-L200; 08准1 references/stage3/08_deep_work.md:L241-L289; 09Ch11 references/stage3/09_atomic_habits.md:L430-L460; 09Ch16 references/stage3/09_atomic_habits.md:L614-L644; 03Ch12 references/stage1/03_greatest_salesman.md:L373-L398; 03Ch16 references/stage1/03_greatest_salesman.md:L495-L523 |
| **报雷危机与防背锅** | 黄金30分O-C-P/F-O-R主动送雷→防邮差效应+书面留痕防火墙→48h无指责复盘+动词转形容词5-Whys→4角红队自审 | 01Ch12 references/stage1/01_how_to_win_friends.md:L433-L456; 03Ch5 references/stage1/03_greatest_salesman.md:L164-L188; 06Ch3 references/stage2/06_influence.md:L157-L216; 11工1 references/stage4/11_principles.md:L353-L374; 11工3 references/stage4/11_principles.md:L400-L421; 11工12 references/stage4/11_principles.md:L641-L669; 02Ch14 references/stage1/02_think_and_grow_rich.md:L534-L569; 07Ch4 references/stage3/07_mindset.md:L237-L285 |
| **拒绝插单与深度时间** | 带时间审计谈浮浅预算+流程中心法→R-P-C砍会+进一出一置换→突发插单4D分流+三桶剪枝→伪需求20秒加阻+白名单 | 08准4 references/stage3/08_deep_work.md:L370-L417; 08准2 references/stage3/08_deep_work.md:L293-L328; 04Ch2 references/stage2/04_effective_executive.md:L108-L153; 04Ch5 references/stage2/04_effective_executive.md:L268-L316; 05附二 references/stage2/05_seven_habits.md:L639-L679; 10Ch9 references/stage4/10_lean_in.md:L349-L378; 09Ch7 references/stage3/09_atomic_habits.md:L293-L320; 09Ch12 references/stage3/09_atomic_habits.md:L464-L496 |
| **反职场PUA与情绪止损** | 90秒反假稀缺+时光倒流防低球+真假家文化+24h防火墙→拆伪成长加班PUA→CLA三选一+底气金+反恐吓+情绪急救 | 06Ch6 references/stage2/06_influence.md:L348-L407; 06Ch8 references/stage2/06_influence.md:L481-L544; 06Ch9 references/stage2/06_influence.md:L548-L610; 07伪成长 references/stage3/07_mindset.md:L540-L547; 12-3.9 references/stage4/12_naval_almanack.md:L724-L747; 12-4.6 references/stage4/12_naval_almanack.md:L865-L885; 02Ch15 references/stage1/02_think_and_grow_rich.md:L573-L612; 03Ch13 references/stage1/03_greatest_salesman.md:L402-L432; 05附一 references/stage2/05_seven_habits.md:L598-L635 |
| **业务0到1与个人杠杆** | 产品化自己+专长交叉→无许可代码/媒体杠杆+运气表面积→三大决策闸门+真伪火箭船→WHO>WHAT锁RP+Playbook资产化 | 12-1.2 references/stage4/12_naval_almanack.md:L142-L164; 12-1.6 references/stage4/12_naval_almanack.md:L237-L261; 12-1.10 references/stage4/12_naval_almanack.md:L332-L356; 12-2.4 references/stage4/12_naval_almanack.md:L457-L482; 11工7 references/stage4/11_principles.md:L507-L531; 03Ch2 references/stage1/03_greatest_salesman.md:L80-L104; 02Ch6 references/stage1/02_think_and_grow_rich.md:L249-L280; 10Ch4 references/stage4/10_lean_in.md:L178-L212 |

---

## 区块 C：全 12 本书全 213 个章节/核心单元精确行号总索引

> 格式：`编号 短标题|核心实操方法论|主要场景(启动=业务启动)|Lstart-Lend`（行号归属各自书名标题下的 `references/...md` 路径，可直接传入 `read_file`）。

### 01 《人性的弱点》（`references/stage1/01_how_to_win_friends.md` · 30单元）
- Ch01 不批评谴责抱怨|林肯草稿冷却+FIA事实推演|开会/日常/battle/空降|L100-L125
- Ch02 诚实真诚赞赏|B-I-Q精准赞赏+公开抄送主管|汇报/日常/合作/空降|L129-L156
- Ch03 激发对方渴望|WIIFM利益翻译器|开会/汇报/battle/合作/启动|L160-L188
- Ch04 真诚关心他人|3×30真诚破冰建档|日常/合作/启动/空降|L194-L220
- Ch05 微笑定调|3秒入场定调+微笑声线|开会/汇报/日常/合作/空降|L224-L251
- Ch06 牢记准确姓名|L-I-R-A姓名编码记忆|开会/日常/合作/启动/空降|L255-L279
- Ch07 善于倾听|R-A-S结构化积极倾听|开会/日常/合作/启动/空降|L283-L308
- Ch08 谈对方感兴趣话题|15分钟会前情报+角色语境切换|汇报/日常/合作/启动/空降|L312-L340
- Ch09 让对方感重要|专业请教+舞台让渡|汇报/日常/合作/启动/空降|L344-L370
- Ch10 避免争论|30秒止争转轨(停顿→转试点)|开会/汇报/battle/合作|L376-L399
- Ch11 绝不说你错了|A-Q-F去绝对化公式|开会/汇报/battle/合作/空降|L403-L429
- Ch12 有错迅速承认|黄金30分钟O-C-P危机认错|开会/汇报/日常/battle/合作|L433-L456
- Ch13 以友善开场|外柔内刚30秒破冰三段式|开会/汇报/battle/合作/空降|L460-L485
- Ch14 让对方先说Yes|苏格拉底3-Yes共识阶梯|开会/汇报/battle/合作/启动|L489-L515
- Ch15 让对方多说话|安全阀3D泄压(排空→记录→收口)|开会/日常/battle/合作/空降|L519-L546
- Ch16 让对方觉是自己主意|70/30草案共创+AB锚定选择|开会/汇报/合作/启动/空降|L550-L575
- Ch17 从对方角度看|KPI-Fear-Cost-Boss激励速算|汇报/battle/合作/启动/空降|L579-L604
- Ch18 同情体谅想法|V-A情绪验证+现实约束锚定|开会/日常/battle/合作/空降|L608-L634
- Ch19 诉诸高尚动机|现实底盘+高尚旗帜双轨感召|开会/battle/合作/启动/空降|L638-L663
- Ch20 想法戏剧化呈现|S-C-M 60秒具象Demo冲击|开会/汇报/battle/合作/启动|L667-L694
- Ch21 提出良性挑战|透明基线+跳一跳标杆+荣誉榜|开会/battle/合作/启动/空降|L698-L723
- Ch22 赞美开场再挑错|去套路A-F-N局部亮点+核心缺口|开会/汇报/日常/合作/空降|L729-L755
- Ch23 间接指出错误|AND替BUT+第三方镜像点拨|开会/日常/合作/空降|L759-L786
- Ch24 先谈自己错误|10%破冰自曝M-S-C破甩锅|开会/汇报/日常/battle/空降|L790-L814
- Ch25 提问取代命令|目标锁死+路径开放提问|开会/日常/合作/启动/空降|L818-L845
- Ch26 顾全他人面子|GE实权/体面分离法|开会/日常/battle/合作/空降|L849-L876
- Ch27 称赞微小进步|24h微胜正强化飞轮|日常/合作/启动/空降|L880-L906
- Ch28 赋予值得维护美誉|正向身份锚定(皮格马利翁)|开会/日常/合作/启动/空降|L910-L936
- Ch29 让错显容易改正|去人格化+缩至单一缺口+脚手架|开会/日常/合作/启动/空降|L940-L965
- Ch30 使对方乐意执行|T-A-V-E荣誉-权责-曝光打包|开会/汇报/日常/合作/启动/空降|L969-L995
- 附 总纲|全书专项工具/速查附表|全场景|L1015-L1021
### 02 《思考致富》（`references/stage1/02_think_and_grow_rich.md` · 16单元）
- 序言 出版者序与作者序|P-E-A问题前置定向萃取|日常/启动/空降|L56-L82
- Ch01 思想即实体|生态位跃迁+增量合伙提案|日常/启动/空降|L86-L115
- Ch02 渴望:致富第一步|N-V-D-M量化对价期限契约|汇报/日常/启动|L119-L145
- Ch03 信念:致富第二步|E-C-B证据打底+笃定交付+兜底|开会/汇报/battle/空降|L149-L180
- Ch04 自我暗示|If-Then高压心理预演3轮脱敏|开会/汇报/日常/battle|L184-L213
- Ch05 专业知识|T型单点按钮+5分钟外脑库|汇报/日常/合作/启动|L217-L245
- Ch06 想象力|跨界要素重组+1页微创新ROI|开会/汇报/合作/启动|L249-L280
- Ch07 有组织的计划|Plan B切换+QQS计分+领导力排雷|汇报/日常/合作/启动/空降|L284-L321
- Ch08 决断力|单双门70%信息拍板+≤3人保密圈|开会/battle/启动/空降|L325-L356
- Ch09 毅力|Lead过程指标+同盟互盘+30天止损|日常/battle/启动/空降|L360-L389
- Ch10 智囊团力量|3层互补智囊+署功前置+Pre-meeting|开会/battle/合作/启动/空降|L393-L422
- Ch11 精力升华转化|三断三蓄精力审计+高管气场调频|开会/汇报/日常/battle|L426-L459
- Ch12 潜意识|15分钟情绪熔断+事实任务覆盖|汇报/日常/battle/空降|L463-L494
- Ch13 大脑发射接收|高位情绪发射塔+明暗双栏雷达|开会/battle/合作/空降|L498-L530
- Ch14 第六感(隐形顾问)|CFO/CEO/Peer/Customer红队4角推演|汇报/日常/battle/启动/空降|L534-L569
- Ch15 战胜六大恐惧|恐惧脱敏+安全垫+反恐吓PUA反制|开会/汇报/日常/battle/空降|L573-L612
- 附 玄学转译表|全书专项工具/速查附表|全场景|L630-L642
### 03 《世界上最伟大的推销员》（`references/stage1/03_greatest_salesman.md` · 18单元）
- Ch01 散尽家财托付|体面交割3×3清算留痕退场|汇报/合作/空降|L52-L76
- Ch02 雪松木箱传承|业绩→Playbook资产3阶提炼|汇报/日常/启动|L80-L104
- Ch03 牧驼童请缨|向上请缨4步投名状法则|汇报/battle/启动|L108-L132
- Ch04 四日滞销赠袍|人货场冷启动排雷+合规雪中送炭|日常/合作/启动|L136-L160
- Ch05 返营如实请罪|30分钟F-O-R坏消息极速交付|汇报/battle/空降|L164-L188
- Ch06 三大誓约托孤|授权接盘3×1契约(弹药/红线/分利)|合作/启动/空降|L192-L216
- Ch07 溃败恐惧与麻雀|空降冷启动48h麻雀破冰解冻|日常/启动/空降|L220-L244
- Ch08 卷一:新生活|30天单点习惯替换×每日3锚点|日常/启动/空降|L252-L279
- Ch09 卷二:爱迎今天|善意先行+原则锁死+零背后恶评|开会/日常/battle/合作|L283-L309
- Ch10 卷三:坚持不懈|大数拒绝定价漏斗+收工+1进攻|日常/battle/启动|L313-L339
- Ch11 卷四:伟大奇迹|A+B差异化个人品牌+下班心理闸门|开会/汇报/日常/空降|L343-L369
- Ch12 卷五:最后一天|单日1-3-0极致时间盒(零昨日反刍)|开会/汇报/日常|L373-L398
- Ch13 卷六:控制情绪|情绪主权觉察+反向行为急救处方|开会/日常/battle/合作|L402-L432
- Ch14 卷七:笑遍世界|自嘲破冰+10-10-10缩放减震|开会/日常/battle/空降|L436-L462
- Ch15 卷八:加倍增值|桑叶→丝绸工时升维+公开对赌|汇报/日常/启动|L466-L491
- Ch16 卷九:现在行动|5分钟点火+48h MVP+70分初稿先行|开会/汇报/日常/启动|L495-L523
- Ch17 卷十:只求指引|周度五维自检+带方案求框架请教|汇报/日常/空降|L527-L552
- Ch18 尾声薪火相传|三真接班筛子+布道升维+低谷叩门|合作/启动/空降|L560-L584
### 04 《卓有成效的管理者》（`references/stage2/04_effective_executive.md` · 8单元）
- Ch01 卓有成效可学会|O-I外部成果校准+直触一线破茧|日常/启动/空降|L63-L104
- Ch02 掌握自己时间|R-P-C记录→砍25%水会→整块锁仓|开会/日常/空降|L108-L153
- Ch03 我能贡献什么|3D贡献契约+斯隆会议+内部客户接口|开会/汇报/合作/空降|L157-L208
- Ch04 发挥人的长处|长板排阵+上司使用说明书+反馈分析|汇报/日常/合作/空降|L212-L264
- Ch05 要事优先|P-P优先/置后双清单+昨夜清仓置换|日常/battle/启动/空降|L268-L316
- Ch06 决策的要素|5E决策画布(定性/硬边界/防半婴儿/改KPI)|开会/battle/启动/空降|L320-L370
- Ch07 有效的决策|H-D-A假设先行+魔鬼代言人+验证尺度|开会/汇报/battle/启动|L374-L421
- Ch08 结论:必须有效|5习惯×4周个人操作系统迭代飞轮|日常/合作/启动/空降|L425-L473
### 05 《高效能人士的七个习惯》（`references/stage2/05_seven_habits.md` · 13单元）
- Ch01 由内而外造就|旧地图排雷→事实重绘→由内而外|日常/battle/空降|L54-L94
- Ch02 七个习惯概论|P/PC金蛋与鹅80/20双轨+KSD排障|汇报/日常/启动|L98-L138
- Ch03 习惯1:积极主动|暂停键+影响圈带方案提案四步闭环|开会/汇报/日常/空降|L144-L191
- Ch04 习惯2:以终为始|两次创造+一页纸终局DoD契约|开会/汇报/启动/空降|L195-L234
- Ch05 习惯3:要事第一|周度第二象限大石头+责任型授权5要素|开会/日常/battle/启动|L238-L288
- Ch06 情感账户|关键干系人EBA台账+无但是三步致歉|日常/battle/合作/空降|L294-L343
- Ch07 习惯4:双赢思维|双向KPI账本+四步双赢+No Deal底牌|汇报/battle/合作/启动|L347-L395
- Ch08 习惯5:知彼解己|先吸氧后开方(戒四毒→移情复述→EPL)|开会/汇报/battle/空降|L399-L445
- Ch09 习惯6:统合综效|第三选择三栏共创+力场阻力转化|开会/battle/启动/空降|L449-L495
- Ch10 习惯7:不断更新|四维MVP磨刀表+LCD螺旋更新|汇报/日常/启动|L501-L545
- Ch11 结语:转型人|中层减震器三阶转译+30天单习惯攻坚|日常/合作/空降|L549-L592
- 附一 生活重心面面观|情绪过激→重心溯源→原则重锚审计|日常/battle/空降|L598-L635
- 附二 办公室的一天|晨间10分钟定锚+突发插单4D分流树|开会/日常/合作|L639-L679
### 06 《影响力》（`references/stage2/06_influence.md` · 9单元）
- Ch01 影响力的武器|B-C-V理由+三档对比锚定/价值孤立防|汇报/日常/battle/合作|L47-L96
- Ch02 互惠|MUC意外定制预存+D-I-T-F阶梯退让|汇报/日常/battle/合作/空降|L100-L153
- Ch03 喜好|3-S相似赞赏建联+防邮差效应/人事剥离|开会/汇报/日常/合作/空降|L157-L216
- Ch04 社会认同|同温层相似种子+破旁观者单点指名|开会/汇报/日常/battle/启动|L220-L286
- Ch05 权威|T-E-C先承可控小瑕建权威+双维安检|开会/汇报/battle/启动/空降|L290-L344
- Ch06 稀缺|损失框架重塑+90秒反假稀缺急刹车|汇报/日常/battle/合作/启动|L348-L407
- Ch07 承诺与一致|F-A-P-E登门槛书面锁画饼+时光倒流防低球|开会/日常/battle/合作/启动/空降|L411-L477
- Ch08 联盟(2021新增)|A-B-C请教建议共创+行动合一/真假家文化|开会/汇报/battle/合作/启动/空降|L481-L544
- Ch09 即时影响力|30秒高信噪比决策包+24h红灯防火墙|开会/汇报/日常/battle/空降|L548-L610
### 07 《终身成长》（`references/stage3/07_mindset.md` · 8单元）
- Ch01 思维模式|B-G-M诚实基线诊断+30天文化探针|日常/启动/空降|L86-L131
- Ch02 思维模式解析|EEG评判滤噪+T-3天60分丑陋初稿|汇报/日常/battle|L135-L183
- Ch03 能力与成就真相|能力黑箱5维拆解+P-S-R过程策略表扬|汇报/日常/启动|L187-L233
- Ch04 体育:冠军思维|可控/不可控剥离+48h无甩锅战损复盘|battle/启动/空降|L237-L285
- Ch05 商业与领导力|上位红队异议防CEO病/下位S-D-F对固定老板|开会/汇报/battle/空降|L289-L350
- Ch06 人际关系思维|跨部门协作公约+共同敌人+三阶微暴露|日常/battle/合作|L354-L405
- Ch07 父母老师与教练|SBI-G-Y教练面谈(高标准+策略脚手架)|开会/汇报/日常/合作|L409-L461
- Ch08 改变思维模式|N-P-R-A四步切换(命名→3秒停→Yet→行动)|日常/battle/启动/空降|L465-L522
- 附 真伪成长表|全书专项工具/速查附表|全场景|L540-L547
### 08 《深度工作》（`references/stage3/08_deep_work.md` · 9单元）
- 前言 深度工作假设|深浅双轨分类+每日90-120分精神博林根塔|日常/启动/空降|L85-L118
- Ch01 深度是有价值的|单线程髓鞘质攻坚+反注意力残留隔离|汇报/日常/启动/空降|L122-L160
- Ch02 深度是稀缺的|度量黑洞可见度换自由+最小阻力前置门槛|开会/汇报/battle/合作|L164-L200
- Ch03 深度是有意义的|工匠手艺锚定+每日高标准心流微作品|日常/合作/启动|L204-L237
- 准1 工作要深入|模式选型×仪式×4DX记分牌×停工仪式|开会/汇报/日常/启动|L241-L289
- 准2 拥抱无聊|默认离线窗口+罗斯福冲刺+通勤有成果冥想|汇报/日常/battle/启动|L293-L328
- 准3 远离社交媒体|80/20工具审计+30天断舍离+结构化休闲|日常/合作/空降|L332-L366
- 准4 摒弃浮浅|时间块动态排程+浮浅预算谈判+流程中心法|开会/汇报/日常/battle/合作|L370-L417
- 结论 深度人生复利|季度微缩思考周+年度深度代表作资产表|汇报/日常/启动|L421-L452
- 附 4模式选型表|全书专项工具/速查附表|全场景|L468-L475
### 09 《原子习惯》（`references/stage3/09_atomic_habits.md` · 22单元）
- 引言 我的故事|低谷稳盘3-1-1最小秩序重建|日常/启动/空降|L53-L75
- Ch01 原子习惯力量|1%边际收益系统+潜能蓄积领先指标|汇报/日常/启动/空降|L81-L107
- Ch02 习惯塑造身份|目标职级身份投票清单|开会/汇报/日常/battle/空降|L111-L138
- Ch03 四步培养习惯|提示-渴求-反应-奖赏四步卡点排障|开会/日常/合作/启动|L142-L174
- Ch04 隐性习惯觉察|团队/个人习惯计分卡+30秒指差确认|开会/汇报/日常/空降|L180-L212
- Ch05 最佳启动方式|时间地点执行意图+会后3分钟习惯叠加|开会/汇报/日常/合作/启动|L216-L251
- Ch06 环境重于动机|物理数字第一屏架构+一物一用隔离|开会/日常/合作/启动/空降|L255-L289
- Ch07 自控的秘密|干扰物理清零+紧急白名单分流|开会/汇报/日常/battle|L293-L320
- Ch08 让习惯有吸引力|苦活×感官捆绑+平级需求利益钩子|开会/汇报/日常/合作/启动|L326-L353
- Ch09 群体与圈层|锚定标杆→高标准小圈→多数常态|开会/日常/合作/启动/空降|L357-L387
- Ch10 坏习惯根因|根因去魅四栏法+90秒高压动机仪式|开会/汇报/日常/battle/空降|L391-L424
- Ch11 慢步不后退|60分MVP高频迭代+Action≥60%审计|开会/汇报/日常/合作/启动|L430-L460
- Ch12 最省力法则|双向摩擦力(一键降阻/伪需求20秒加阻/重置)|开会/日常/合作/启动/空降|L464-L496
- Ch13 两分钟规则|畏难任务两分钟降维启动+3大决定瞬间|开会/汇报/日常/启动/空降|L500-L531
- Ch14 让好习惯必发生|收银机式系统防呆+一次性锁死机制|开会/日常/合作/启动/空降|L535-L575
- Ch15 行为转变铁律|24h即时发糖认可+长期硬仗微里程碑|汇报/日常/合作/启动/空降|L581-L610
- Ch16 每日坚持追踪|数量×质量双轨追踪+绝不错过两次保底|汇报/日常/合作/启动/空降|L614-L644
- Ch17 问责伙伴契约|5要素公开微契约+双人真金白银问责|开会/汇报/battle/合作/启动/空降|L648-L680
- Ch18 天才与基因真相|天赋四问+技能组合前25%³垄断+80/20探索|汇报/日常/合作/启动/空降|L686-L722
- Ch19 金发姑娘原则|+4%难度动态调音+枯燥期职业上场纪律|汇报/日常/合作/启动/空降|L726-L756
- Ch20 好习惯负面影响|季度CBE纠偏+6/12月刚性审计+弹性身份|汇报/日常/battle/启动/空降|L760-L797
- 结语 持久成果秘诀|每月一螺丝30天单点微调飞轮|汇报/日常/启动/空降|L801-L830
- 附 四大定律总览|全书专项工具/速查附表|全场景|L834-L841
### 10 《向前一步》（`references/stage4/10_lean_in.md` · 12单元）
- 导言 内心的革命|内外壁垒双轨拆解+低成本微提案|开会/日常/合作|L42-L68
- Ch01 领导力鸿沟|恐惧剥离+70%准备度抢位+30天兜底|开会/日常/启动/空降|L72-L99
- Ch02 往桌前坐|物理坐主桌+战功档案反冒充+去矮化归因|开会/汇报/启动/空降|L103-L137
- Ch03 成功与受欢迎|海蒂反噬破解(“我们”框架+基准+微笑坚持)|开会/汇报/battle/合作|L141-L174
- Ch04 方格架非梯子|双轨方格架+18月滚动卡+真伪火箭船4维滤网|汇报/日常/启动/空降|L178-L212
- Ch05 寻找导师赞助人|一线洞察前置供给→15分请教→14天反哺闭环|汇报/日常/合作/空降|L216-L246
- Ch06 寻找并表达真实|SBI-我句式有分寸诚实+周度双向纠偏|开会/汇报/battle/合作/空降|L250-L281
- Ch07 勿身在心已远|油门锁死+窗口高点卡位+休假连续性绑定|汇报/日常/启动|L285-L312
- Ch08 另一半成真搭档|50/50领域切块+反守门人真授权|日常/合作/启动|L316-L345
- Ch09 全能神话破除|红黄绿三桶剪枝+完成好过完美+菜单反推|开会/汇报/日常/合作|L349-L378
- Ch10 开始讨论偏见|前置硬标尺+会中3秒拦截+数据化校偏|开会/汇报/battle/空降|L382-L411
- Ch11 正和共同努力|会议室声音放大法+实战私董会+高位1+1赞助|开会/日常/合作/空降|L415-L446
- 附 全员迁移总评|全书专项工具/速查附表|全场景|L466-L470
### 11 《原则》（`references/stage4/11_principles.md` · 29单元）
- 历1 探险召唤(49-67)|球童旁听观察+小筹码闭环下注|日常/启动|L71-L86
- 历2 跨越门槛(67-79)|长周期历史压测+客户痛点对冲提案|汇报/合作/启动|L88-L103
- 历3 我的低谷(79-82)|事前验尸+红队强压测(我怎么知道我对)|开会/日常/battle|L105-L120
- 历4 试炼之路(83-94)|经验算法化+非相关能力组合防单点崩|汇报/日常/合作/启动|L122-L137
- 历5 终极恩惠(95-10)|Alpha/Beta剥离审计+全天候危机剧本|汇报/日常/启动|L139-L154
- 历6 回报恩惠(11-15)|影子接班+隐性规则三清单移交|日常/合作/空降|L156-L171
- 历7 最后一年(16-17)|空降文化排异体检+放权边界4问沙盘|battle/合作/空降|L173-L188
- 历8 更高层面回顾|10-10-10时间缩放镜+职业三阶段校准|汇报/日常/空降|L190-L204
- 生1 拥抱应对现实|超级现实三栏账+痛苦反思+二阶后果|汇报/日常/启动/空降|L212-L236
- 生2 五步流程|五步严格分阶段议程+短板角色补位卡|开会/汇报/日常/启动|L238-L265
- 生3 头脑极度开放|3秒杏仁核熔断+三角验证+深思熟虑分歧|开会/battle/合作/空降|L267-L291
- 生4 大脑连线不同|大脑接口适配表+老板互补件定位|开会/日常/合作/空降|L293-L315
- 生5 有效决策|层级对齐+趋势斜率+期望值出局底线|开会/汇报/battle/启动|L317-L343
- 工01 极度求真透明|分级透明协议+事实留痕防火墙|开会/汇报/日常/battle|L353-L374
- 工02 有意义工作关系|先存信任再Tough Love+公平/慷慨分层|日常/合作/启动/空降|L376-L398
- 工03 容错不容不复盘|试错红线预算+48h无指责复盘闭环|开会/汇报/日常/启动|L400-L421
- 工04 求取共识并坚持|2分钟不打断+闭会三复述+默认生效纪要|开会/汇报/battle/合作|L423-L448
- 工05 可信度加权决策|3次成功+因果逻辑可信度校准+借力背书|开会/battle/启动/空降|L450-L474
- 工06 超越分歧|48h僵局熔断+联名一页纸升级+D&C|开会/battle/合作/空降|L476-L501
- 工07 WHO重于WHAT|单点唯一RP授权书+明暗双层权力地图|开会/合作/启动/空降|L507-L531
- 工08 用对人|V-A-S(价值观>能力>技能)评分+透明压面|日常/合作/启动/空降|L533-L557
- 工09 持续测试调配|90天实战测试+私密1-on-1棒球卡|汇报/日常/合作/空降|L559-L584
- 工10 像操作机器管理|IPO机器仪表盘+定期三层钻探摸底|汇报/日常/启动/空降|L590-L615
- 工11 发现不容忍问题|红绿灯异常例会+问题日志吹哨免责|开会/日常/启动/空降|L617-L639
- 工12 诊断问题根源|动词转形容词5-Whys+流程/人二分诊断|开会/汇报/日常/battle/空降|L641-L669
- 工13 改进机器解问题|电影剧本SOP+2周小试点减脂再推广|日常/合作/启动/空降|L671-L696
- 工14 按既定计划行事|周里程碑+必检清单+优先级置换协议|开会/汇报/日常/启动|L698-L724
- 工15 工具准则指导|原则→表单→自动化三阶(只工具化对事)|开会/日常/battle/启动|L726-L755
- 工16 勿忽视公司治理|治理水位5项尽调+三权边界制衡契约|battle/合作/启动/空降|L757-L781
- 附 工具本土平替|全书专项工具/速查附表|全场景|L785-L795
### 12 《纳瓦尔宝典》（`references/stage4/12_naval_almanack.md` · 39单元）
- 导读 序言经历与亲述|求生/积累/杠杆三阶段双轨校准|日常/启动/空降|L87-L108
- 1.1 财富创造原理|睡后资产+正和/零和游戏分流矩阵|日常/battle/启动|L118-L140
- 1.2 找到天赋与专长|产品化自己+专长交叉+事实学徒|日常/启动/空降|L142-L164
- 1.3 投资交友着眼长远|HIE选人漏斗(高正直一票否决)+10年复利|日常/合作/空降|L166-L189
- 1.4 承担责任|DRI实名权责对等契约+个人信用杠杆|汇报/合作/启动/空降|L191-L212
- 1.5 创立企业或买股权|薪酬期权尽调5问×工资资本化双轨|汇报/合作/启动|L214-L235
- 1.6 找到杠杆|无许可杠杆阶梯(AI/代码→媒体→产品)|日常/合作/启动/空降|L237-L261
- 1.7 用判断力赚钱|结论-二阶后果-止损三段式+价值定价|开会/汇报/启动/空降|L263-L284
- 1.8 分清主次聚焦|3×心理时薪过滤+日历零基预算|开会/日常/启动/空降|L286-L307
- 1.9 如玩耍般的工作|14天能量日志审计+岗位内微迁移|日常/启动|L309-L330
- 1.10 如何获得运气|运气表面积扩张(深耕实干×公开广播)|日常/合作/启动|L332-L356
- 1.11 保持耐心|冲刺-复盘-迭代狮子周期+万次迭代|日常/启动/空降|L358-L379
- 2.1 判断力|个人决策日志+10/10/10二阶后果验真|开会/汇报/启动/空降|L387-L408
- 2.2 如何清晰思考|费曼大白话去黑话+1页纸逻辑备忘录|开会/汇报/battle|L410-L431
- 2.3 摆脱自我看真相|观点与自我解耦+钢人论证防傲慢|汇报/日常/battle/空降|L433-L455
- 2.4 学习决策技巧|三大闸门(可逆分流/犹豫即否/选短期痛)|汇报/日常/合作/启动/空降|L457-L482
- 2.5 收集心智模型|委托代理+事前验尸+微观供需+跳局部极值|汇报/battle/合作/启动/空降|L484-L511
- 2.6 学会热爱阅读|林迪效应原著+30页弃书+一动作转化|日常/启动/空降|L513-L537
- 3.1 幸福是技能|情绪触发器日志+每日心理防线训练|日常/启动/空降|L547-L567
- 3.2 幸福是选择|10分钟ABC叙事重构剥离受害者剧本|日常/battle/空降|L569-L589
- 3.3 活在当下|15分钟专设忧虑槽+单线程全在场|开会/汇报/日常|L591-L611
- 3.4 心境平和|3秒物理降噪暂停+虚假紧迫感过滤器|开会/日常/battle/空降|L613-L633
- 3.5 欲望即选择不开心|1+99半年单一欲望契约清焦虑杂念|日常/启动/空降|L635-L656
- 3.6 成功不等于幸福|外部战绩×内在充实双轨生活计分卡|日常/启动|L658-L678
- 3.7 嫉妒是幸福敌人|全盘互换秒杀测试+嫉妒转蓝图拆解|日常/battle/合作|L680-L700
- 3.8 幸福源于好习惯|60天单习惯1-In-1-Out替换引擎|日常|L702-L722
- 3.9 于接受中寻幸福|CLA改变/离开/接受三选一斩内耗|汇报/日常/battle/空降|L724-L747
- 4.1 选择做自己|个人工作说明书+实力换真我两步|日常/合作/启动/空降|L755-L775
- 4.2 选择关爱自己|健康P0日历铁律(体能>心理>关系>工作)|日常/启动/空降|L777-L797
- 4.3 冥想与精神力量|10分钟无目标静坐清缓存+战前3分抽离|开会/日常/battle/空降|L799-L819
- 4.4 选择自我塑造|24h灵感保鲜0.1草稿+零阻力微启动|日常/启动|L821-L841
- 4.5 选择自我成长|自尊信用账本+半年认知清零重启|汇报/日常/启动/空降|L843-L863
- 4.6 选择解放自己|底气金F-You Money阶梯+锁死消费升级|汇报/日常/启动|L865-L885
- 5.1 生命的意义|个人意义自建宪章+公司/人生解耦|日常/启动|L893-L913
- 5.2 按价值观生活|建设性极度诚实+3条不可逾越红线|开会/汇报/battle/合作/空降|L915-L938
- 5.3 理性佛教|假设→14天A/B灰度实验→Keep/Kill|日常/battle/启动/空降|L940-L960
- 5.4 唯一拥有是当下|向死而生10年透镜+此刻15分钟启动|日常/启动|L962-L985
- 附A 纳瓦尔推荐读物|按痛点配药阅读+《合作的进化》四原则|日常/合作/启动/空降|L993-L1020
- 附B 生命公式与个人原则|季度生命公式仪表盘+3大职场铁律反射卡|开会/汇报/日常/battle/合作/启动/空降|L1022-L1057
- 附 核心公式卡|全书专项工具/速查附表|全场景|L1077-L1087

---

## 区块 D：中国职场成功学增补 Core 原则（处理中式职场问题必读）

> 本区块以严格 Append-Only 方式追加于美系 12 书基础版之上；基础版 Core 原则、区块 A–C 全部保持有效，处理中国职场问题时须同步强制执行以下 3 条中式增补铁律：

1. **【硬规则升级：每题 ≥5 条实读原则中，必须至少包含 1–2 条中国本土经典原则】**
   - 在严格遵守基础版“每题至少实读并融合 ≥5 条参考原则、严禁凭记忆臆测作答”底线的前提下，面对中国职场问题（央国企、本土大厂、民企、创业公司或高权力距离/人情网络语境），调用 `read_file` 实读并融合的 **≥5 条原则中，必须至少包含 1–2 条来自中国本土两部核心经典（`references/china/13_chengshi.md`《成事》与 `references/china/14_goutong_de_fangfa.md`《沟通的方法》）的章节/单元**，其余 3–4 条从美系 12 书跨阶段精选，形成“美系科学骨架 × 中式本土筋骨”的交叉印证组合。
2. **【中西张力权衡与防“水土不服”再创作规范（严禁照搬）】**
   - **绝对禁止**直接复制粘贴美系或中式参考章节中的现成示范话术、模板或步骤清单给用户！
   - 必须先诊断用户当下的具体约束（**7 大场景 × 上下位身位 × 对线方与四型沟通风格 × 核心诉求 × 组织权力距离水位**），主动化解中西方法论张力（例如：桥水极度透明 vs 曾氏花未全开防猜忌；美式直接拒绝 vs 脱不花开门见山加移花接木；美式高调争功 vs 中式 3:4:3 分功降温；曾氏打脱牙和血吞 vs 现代劳动契约与纳瓦尔三选一退路），再创作为量身定制的行动步骤、可直接发飞书/微信/邮件或当面开口的地道中式话术及防踩坑红线。
   - 严守现代法治与职业尊严红线：吸收《成事》的大局观、耐烦定力与抗压韧性，坚决剔除封建家长威权、无底线愚忠与奴性隐忍；吸收《沟通的方法》的高情商润滑与给台阶设计，同步叠加书面留痕与硬边界，严防沦为无原则油滑讨好。
3. **【升级版 14 书 / 253 单元检索流与双源溯源要求】**
   - 配套检索脚本 [scripts/index_lines.py](./scripts/index_lines.py) 已升级覆盖全 **14 书 / 253 单元**（支持 `--dump`、`--query "<关键词>"`、`--origin china|us` 过滤及 `--verify` 精准行号校验）。
   - 文末 **`参考原则融合与取舍`** 区块须逐条列出实际 `read_file` 精读并融合的 ≥5 条来源，**明确标注其中 ≥1–2 条中国本土经典来源与美系来源**，并简述中西张力取舍逻辑。

---

## 区块 E：中国本土 2 部经典结构行号表与中式高频情景增补路由

### E1. `references/README.md` 中国增补段落与 2 部中国经典结构行号总表（增补 1,954 行 / 40 核心单元）
| 书号 | 书名 / 总表 | 相对路径 | 行/单元 | 档案 / 总览 | 目录 / 场景协同 | 正文 / 痛点速查 | 7大场景矩阵 / 红线 | 专项附表 |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 00(中式) | 《README 中国增补总览》 | `references/README.md` | 216(增46) | `L178-L185` | `L187-L197` | `L199-L210` | `L212-L216` | 全段 `L174-L216` |
| 13(中式) | 《成事》 | `references/china/13_chengshi.md` | 838/16 | `L5-L13` | `L17-L40` | `L44-L824` | `L828-L838` | 梁序与红线 `L783-L824` |
| 14(中式) | 《沟通的方法》 | `references/china/14_goutong_de_fangfa.md` | 1116/24 | `L5-L15` | `L19-L62` | `L66-L1102` | `L1106-L1116` | - |

### E2. 7 大职场场景中式增补路由（与区块 B1 联动，按需配 1–2 条中式 + 3–4 条美系）
| 场景 | 中式增补核心打法（补齐美系本土盲区） | 中式精准切片（`references/china/...md:Lstart-Lend`） |
| :--- | :--- | :--- |
| **1. 开会** | 牧羊人降存在感控场+行为设计+停车场截跑题→“我们”共同体拉目标→词气和婉戒简傲+望远镜排等差→被点名 10 秒现场即兴接棒 | 14Ch16 references/china/14_goutong_de_fangfa.md:L711-L752; 14Ch04 references/china/14_goutong_de_fangfa.md:L201-L239; 14Ch21 references/china/14_goutong_de_fangfa.md:L927-L965; 13U05 references/china/13_chengshi.md:L239-L284; 13U08 references/china/13_chengshi.md:L384-L425; 13U02 references/china/13_chengshi.md:L100-L141 |
| **2. 汇报** | 识别老板四型风格→总指挥演习（融目标+抢进度+最小诉求）→零吉祥话早报小雷→大胜后花未全开 3:4:3 分功防猜忌→请战型竞聘答辩 | 14Ch23 references/china/14_goutong_de_fangfa.md:L1009-L1048; 14Ch24 references/china/14_goutong_de_fangfa.md:L1052-L1102; 14Ch02 references/china/14_goutong_de_fangfa.md:L110-L149; 13U04 references/china/13_chengshi.md:L190-L235; 13U07 references/china/13_chengshi.md:L332-L374; 13U08 references/china/13_chengshi.md:L384-L425 |
| **3. 日常** | 成事三阶自诊+掘井及泉耐烦笨功夫→日课四条与 5 分钟三省杀心魔→从“我要”切“我来”禁负面词→追光三度赞美+涟漪闲谈攒人缘 | 13U01 references/china/13_chengshi.md:L50-L90; 13U10 references/china/13_chengshi.md:L474-L517; 13U13 references/china/13_chengshi.md:L632-L681; 13U14 references/china/13_chengshi.md:L685-L724; 14Ch06 references/china/14_goutong_de_fangfa.md:L282-L321; 14Ch08 references/china/14_goutong_de_fangfa.md:L369-L409; 14Ch22 references/china/14_goutong_de_fangfa.md:L969-L1005 |
| **4. battle** | 三框倾听反向叙述→遇刁难“四个换”卸力不硬怼→忘机打阳谋×懵懂滤噪音→24h 吞血静默防自爆→关过去诺未来道歉+赢后留三分台阶 | 14Ch03 references/china/14_goutong_de_fangfa.md:L153-L195; 14Ch01 references/china/14_goutong_de_fangfa.md:L72-L106; 14Ch17 references/china/14_goutong_de_fangfa.md:L758-L796; 14Ch18 references/china/14_goutong_de_fangfa.md:L800-L837; 13U06 references/china/13_chengshi.md:L287-L328; 13U09 references/china/13_chengshi.md:L429-L470; 13U05 references/china/13_chengshi.md:L239-L284 |
| **5. 合作** | 事前吹风慢熬+目标子集化→非职权敲门结盟递梯子提意见→功课前置低耗切片求助→立信不妄许+欲立立人先助合作方出彩 | 14Ch10 references/china/14_goutong_de_fangfa.md:L457-L494; 14Ch14 references/china/14_goutong_de_fangfa.md:L622-L664; 14Ch19 references/china/14_goutong_de_fangfa.md:L841-L878; 14Ch04 references/china/14_goutong_de_fangfa.md:L201-L239; 13U05 references/china/13_chengshi.md:L239-L284; 13U06 references/china/13_chengshi.md:L287-L328; 13U10 references/china/13_chengshi.md:L474-L517 |
| **6. 业务启动** | 先得 2–3 位朴实扛事核心干将→深沟高垒止损线+哨探实测→抢进度演习拿最小授权→14 天首战小胜蓄锐气+行为建模批量复制 | 13U03 references/china/13_chengshi.md:L145-L186; 13U04 references/china/13_chengshi.md:L190-L235; 13U08 references/china/13_chengshi.md:L384-L425; 13U02 references/china/13_chengshi.md:L100-L141; 14Ch05 references/china/14_goutong_de_fangfa.md:L243-L278; 14Ch23 references/china/14_goutong_de_fangfa.md:L1009-L1048; 14Ch09 references/china/14_goutong_de_fangfa.md:L413-L453 |
| **7. 空降** | 双线卡位破冰+亮纸笔三框听老员工→四型雷达摸关键人→明牌稳平级消群疑+捞屈居卑下老将→习劳下沉一线+真赏罚转风气 | 14Ch07 references/china/14_goutong_de_fangfa.md:L327-L365; 14Ch01 references/china/14_goutong_de_fangfa.md:L72-L106; 14Ch02 references/china/14_goutong_de_fangfa.md:L110-L149; 13U03 references/china/13_chengshi.md:L145-L186; 13U06 references/china/13_chengshi.md:L287-L328; 13U15 references/china/13_chengshi.md:L734-L777 |

### E3. 上下位视角与 5 类职业对线方中式增补路由（与区块 B2 联动）
| 视角×对线方 | 中式本土应对核心组合 | 中式精准切片（`references/china/...md:Lstart-Lend`） |
| :--- | :--- | :--- |
| **上位者:带团队/下级** | 识人三验一置+减耗/胜仗/休整三阀蓄气→行为建模零预算激励→动作本位辅导+五步重启批评+正式绩效面谈→原才真赏罚转风气 | 13U02 references/china/13_chengshi.md:L100-L141; 13U03 references/china/13_chengshi.md:L145-L186; 13U15 references/china/13_chengshi.md:L734-L777; 14Ch09 references/china/14_goutong_de_fangfa.md:L413-L453; 14Ch11 references/china/14_goutong_de_fangfa.md:L498-L533; 14Ch13 references/china/14_goutong_de_fangfa.md:L579-L618; 14Ch15 references/china/14_goutong_de_fangfa.md:L668-L707 |
| **下位者:向上管理** | 四型雷达读老板弦外之音→演习式汇报融目标抢进度→敲门结盟递梯子安全提反对意见→零吉祥话早报雷→大胜后花未全开 3:4:3 分功自保 | 14Ch02 references/china/14_goutong_de_fangfa.md:L110-L149; 14Ch23 references/china/14_goutong_de_fangfa.md:L1009-L1048; 14Ch14 references/china/14_goutong_de_fangfa.md:L622-L664; 14Ch06 references/china/14_goutong_de_fangfa.md:L282-L321; 13U04 references/china/13_chengshi.md:L190-L235; 13U07 references/china/13_chengshi.md:L332-L374 |
| **平级:跨部门博弈** | 忘机明牌消群疑+四个换防当众踩坑→“我们”共同体+事前吹风目标子集化→直给移花接木拒插单→背靠背补网调解+立信留台阶 | 13U06 references/china/13_chengshi.md:L287-L328; 13U05 references/china/13_chengshi.md:L239-L284; 14Ch03 references/china/14_goutong_de_fangfa.md:L153-L195; 14Ch10 references/china/14_goutong_de_fangfa.md:L457-L494; 14Ch18 references/china/14_goutong_de_fangfa.md:L800-L837; 14Ch20 references/china/14_goutong_de_fangfa.md:L882-L921 |
| **外部:客户/合作方** | 双线卡位破冰+三框听客诉→立信不妄许许必践+极端耐烦啃硬骨头→关过去诺未来道歉止血→可视化新方案替代旧方案+功课前置求助 | 14Ch07 references/china/14_goutong_de_fangfa.md:L327-L365; 14Ch01 references/china/14_goutong_de_fangfa.md:L72-L106; 14Ch10 references/china/14_goutong_de_fangfa.md:L457-L494; 14Ch17 references/china/14_goutong_de_fangfa.md:L758-L796; 13U05 references/china/13_chengshi.md:L239-L284; 13U10 references/china/13_chengshi.md:L474-L517 |
| **自我:定力与反内耗** | 极难候 24h 吞血止损+72h 冷血拆伤→日课四条（慎独主敬求仁习劳）→5 分钟三省破喜誉恶毁→掘井及泉+盛时念下场+口风铁闸 | 13U09 references/china/13_chengshi.md:L429-L470; 13U11 references/china/13_chengshi.md:L521-L566; 13U12 references/china/13_chengshi.md:L575-L622; 13U13 references/china/13_chengshi.md:L632-L681; 13U14 references/china/13_chengshi.md:L685-L724; 13U16 references/china/13_chengshi.md:L783-L824 |

### E4. 中式 8 大刚需痛点专题直达路由（与区块 B3 联动）
| 中式高频刚需 | 中式破局核心方法论组合 | 中式精准切片（`references/china/...md:Lstart-Lend`） |
| :--- | :--- | :--- |
| **向上汇报与防猜忌自保** | 总指挥演习（融目标+抢进度+最小诉求）+四型雷达适配+零吉祥话早报雷+望远镜显微镜双焦+大胜后花未全开 3:4:3 分功 | 14Ch23 references/china/14_goutong_de_fangfa.md:L1009-L1048; 14Ch02 references/china/14_goutong_de_fangfa.md:L110-L149; 13U04 references/china/13_chengshi.md:L190-L235; 13U07 references/china/13_chengshi.md:L332-L374; 13U08 references/china/13_chengshi.md:L384-L425 |
| **晋升答辩与竞聘请战** | 请战型 B-P-R 三段稿（20%肯定战场+60%未来抓手+20%准备特质）+5 大避雷红线+败选体面预案+会前吹风+宏观微观双焦表达 | 14Ch24 references/china/14_goutong_de_fangfa.md:L1052-L1102; 14Ch10 references/china/14_goutong_de_fangfa.md:L457-L494; 14Ch23 references/china/14_goutong_de_fangfa.md:L1009-L1048; 13U08 references/china/13_chengshi.md:L384-L425; 13U01 references/china/13_chengshi.md:L50-L90 |
| **中式谈加薪与绩效面谈** | 绩效面谈“正式感-换框架-留白收尾”+目标子集化嵌老板 KPI+6 个月时光机+超前抢进度演习+请战增量对标（原书谈加薪全落点） | 14Ch15 references/china/14_goutong_de_fangfa.md:L668-L707; 14Ch05 references/china/14_goutong_de_fangfa.md:L243-L278; 14Ch10 references/china/14_goutong_de_fangfa.md:L457-L494; 14Ch23 references/china/14_goutong_de_fangfa.md:L1009-L1048; 14Ch24 references/china/14_goutong_de_fangfa.md:L1052-L1102; 13U11 references/china/13_chengshi.md:L521-L566 |
| **婉拒插单与温和定边界** | 开门见山直给边界+移花接木递替代梯子+建公开准入规则+“我来”最小首步化不合理需求+外软词气和婉/内硬不妄许 | 14Ch20 references/china/14_goutong_de_fangfa.md:L882-L921; 14Ch06 references/china/14_goutong_de_fangfa.md:L282-L321; 14Ch03 references/china/14_goutong_de_fangfa.md:L153-L195; 13U05 references/china/13_chengshi.md:L239-L284; 13U10 references/china/13_chengshi.md:L474-L517 |
| **逆境扛事与反情绪内耗** | 极难候 24h 打脱牙和血吞防自爆→72h 拆伤留证→30 天倔强翻盘+5 分钟三省破喜誉恶毁+日课四条稳底盘+四个换化当众刁难 | 13U09 references/china/13_chengshi.md:L429-L470; 13U14 references/china/13_chengshi.md:L685-L724; 13U13 references/china/13_chengshi.md:L632-L681; 13U11 references/china/13_chengshi.md:L521-L566; 14Ch03 references/china/14_goutong_de_fangfa.md:L153-L195; 14Ch12 references/china/14_goutong_de_fangfa.md:L537-L573 |
| **空降立威与消解群疑** | 忘机明牌稳平级+捞屈居卑下实干老将+双线卡位破冰+亮纸笔三框倾听+减耗胜仗三阀蓄气+习劳下沉一线+原才真赏罚立新风 | 13U06 references/china/13_chengshi.md:L287-L328; 13U03 references/china/13_chengshi.md:L145-L186; 13U02 references/china/13_chengshi.md:L100-L141; 13U15 references/china/13_chengshi.md:L734-L777; 14Ch07 references/china/14_goutong_de_fangfa.md:L327-L365; 14Ch01 references/china/14_goutong_de_fangfa.md:L72-L106 |
| **人情给台阶与道歉批评调解** | 关过去诺未来零借口道歉+五步重启式批评不伤自尊+背靠背补网调解落最小改善+轻介入微托底安慰+赢后留三分余地 | 14Ch17 references/china/14_goutong_de_fangfa.md:L758-L796; 14Ch13 references/china/14_goutong_de_fangfa.md:L579-L618; 14Ch18 references/china/14_goutong_de_fangfa.md:L800-L837; 14Ch12 references/china/14_goutong_de_fangfa.md:L537-L573; 13U05 references/china/13_chengshi.md:L239-L284; 13U07 references/china/13_chengshi.md:L332-L374 |
| **非职权提意见与求助社交** | 敲门-结盟-递梯子向上/平级提意见+功课前置切片求助变贵人+追光三度赞美+10 秒即兴发言+涟漪闲谈立辨识度+家训口风铁闸 | 14Ch14 references/china/14_goutong_de_fangfa.md:L622-L664; 14Ch19 references/china/14_goutong_de_fangfa.md:L841-L878; 14Ch08 references/china/14_goutong_de_fangfa.md:L369-L409; 14Ch21 references/china/14_goutong_de_fangfa.md:L927-L965; 14Ch22 references/china/14_goutong_de_fangfa.md:L969-L1005; 13U12 references/china/13_chengshi.md:L575-L622 |

---

## 区块 F：中国本土 2 部经典全部 40 个章节/单元精确起止行号总索引

> 格式同区块 C：`编号 短标题|核心实操方法论|主要场景(启动=业务启动)|Lstart-Lend`（行号归属各自书名标题下的 `references/china/...md` 路径，可直接传入 `read_file`）。

### 13 《成事：冯唐品读曾国藩嘉言钞》（`references/china/13_chengshi.md` · 16单元）
- U01 序言总纲:如何持续成事|成事三阶自诊(管己→管事→管人)+五问开工单|汇报/日常/启动/空降|L50-L90
- U02 书札·团队锐气与士气维护|常存有余不尽之气+减耗/胜仗/休整蓄气三阀|开会/日常/启动/空降|L100-L141
- U03 书札·识人用人与破局担当|三验一置识人法+打捞屈居卑下实干老将|日常/合作/启动/空降|L145-L186
- U04 书札·扎营防线与务实汇报|深沟高垒止损+哨探实测+零吉祥话报雷+戒客气|汇报/battle/启动/空降|L190-L235
- U05 书札·信用底线与和婉风骨|外软词气和婉×内硬不妄许许必践双层沟通|开会/汇报/battle/合作|L239-L284
- U06 书札·去心机与消解群疑|忘机明牌打阳谋×懵懂战略钝感消群疑|日常/battle/合作/空降|L287-L328
- U07 书札·居安思危与向上自保|花未全开月未圆+大胜后分名/退半步/查破绽|开会/汇报/日常/battle|L332-L374
- U08 家书·规模远大与综理密微|望远镜宏观3问×显微镜细账4清双焦作战|开会/汇报/启动/空降|L384-L425
- U09 家书·逆境扛压与屈辱转化|极难候24h打脱牙和血吞→72h拆伤→30天翻盘|汇报/日常/battle/空降|L429-L470
- U10 家书·治愚破傲与耐烦笨功夫|以拙为本+戒傲戒惰+耐烦啃脏活壁垒复利|汇报/日常/合作/启动|L474-L517
- U11 家书·立志有识有恒与盛衰|猛火慢火掘井及泉+盛时思衰上场念下场|日常/合作/启动/空降|L521-L566
- U12 家训·八本底线与戒奢戒傲|口风铁闸+早起不恋床+少怒情绪阀+克俭线|开会/日常/合作/启动|L575-L622
- U13 日记·日课四条心智工程|慎独合规×主敬专注×求仁利他×习劳一线|开会/日常/合作/空降|L632-L681
- U14 日记·每日自省破喜誉恶毁|求阙斋5分钟三省手术台+君逸臣劳切行动|开会/汇报/日常/battle|L685-L724
- U15 文集·原才转风气与圣哲标杆|一号位赏罚转风气+圣哲3×3顶级源头精读|开会/日常/启动/空降|L734-L777
- U16 附录·梁启超序与钞例边界|但求受用个人嘉言钞+反封建/奴性/厚黑三红线|汇报/日常/启动/空降|L783-L824
### 14 《沟通的方法》（`references/china/14_goutong_de_fangfa.md` · 24章）
- Ch01 先听再说:画好三个框|情绪/事实/期待三框结构化倾听+反向叙述闭环|开会/汇报/日常/battle/空降|L72-L106
- Ch02 听话听音:听懂弦外之音|虎/孔雀/猫头鹰/考拉四型沟通雷达+频道适配|开会/汇报/日常/合作/空降|L110-L149
- Ch03 积极回应:让不友好者好说|换口径/换时间/换场合/换角色四个换卸力破局|开会/汇报/日常/battle/空降|L153-L195
- Ch04 开放性:学会说我们|“我们”共同体置换+分段问意见+万能接话|开会/battle/合作/启动/空降|L201-L239
- Ch05 目标感:掌握主动权|目标感=方案力+双轨提案+6个月时光机破僵|开会/汇报/日常/battle/启动|L243-L278
- Ch06 建设性:从我要到我来|接意图→“我来”最小首步→亮选择题+禁负面词|汇报/日常/battle/合作/启动|L282-L321
- Ch07 破冰:让人印象深刻|经纬双线卡位+展现关切+交掌控权+次日回访|开会/日常/合作/启动/空降|L327-L365
- Ch08 赞美:提升人际友好度|打追光×轻轻/深深/常常三度赞美+反打追光回应|开会/汇报/日常/合作/空降|L369-L409
- Ch09 激励:成为鼓舞人心高手|零预算行为建模冠名+四阶场合升级激励|开会/汇报/日常/合作/空降|L413-L453
- Ch10 说服:让别人愿意支持你|目标子集化+事前吹风慢熬+可视化新方案替代|开会/汇报/battle/合作/启动|L457-L494
- Ch11 辅导:教会别人更好做事|教行动不教价值观+植入目标/找盲区/实战演习|日常/合作/启动/空降|L498-L533
- Ch12 安慰:得体表达你的善意|承认痛苦+轻度介入留空间+免思考微托底支持|汇报/日常/合作/空降|L537-L573
- Ch13 批评:难听话获正反馈|控环境→定问题→刷动作→设节点→完重启五步|开会/日常/battle/空降|L579-L618
- Ch14 提意见:改变说了不算的事|事前敲门征同意→定义同盟关系→递具体梯子|开会/汇报/日常/battle/合作|L622-L664
- Ch15 绩效面谈:放大领导力|营造正式感→换未来成长框架→结尾留白(含谈加薪)|汇报/日常/battle/空降|L668-L707
- Ch16 主持会议:降存在提控场|牧羊人行为设计+1分钉目标+停车场+5分落责|开会/battle/合作/启动/空降|L711-L752
- Ch17 道歉:错变关系促进机会|黄金窗零借口关过去+带方案请教承诺未来|汇报/日常/battle/合作|L758-L796
- Ch18 调解:优化社会网络|背靠背单独泄洪→重建共同目标→落最小改善|日常/battle/合作/空降|L800-L837
- Ch19 求助:用示弱增强关系网|亮70%功课+切5分钟低耗动作+战果回传救生员|汇报/日常/合作/启动/空降|L841-L878
- Ch20 拒绝:说不依然受欢迎|开门见山直给+移花接木递梯子+前置准入规则|汇报/日常/battle/合作|L882-L921
- Ch21 即兴发言:告别张口结舌|10秒接棒公式(万能开头+现场素材+感受/行动)|开会/汇报/日常/空降|L927-L965
- Ch22 闲谈:谁都觉得聊得来|涟漪闲谈(尊重请教+递微价值+留专业辨识度)|开会/日常/合作/空降|L969-L1005
- Ch23 汇报:让方案被人重视|总指挥演习(穿越大法融目标+抢进度+最小诉求)|开会/汇报/启动/空降|L1009-L1048
- Ch24 竞聘:竞争中笑到最后|请战三段稿B-P-R+5大避雷红线+败选体面预案|开会/汇报/启动/空降|L1052-L1102
