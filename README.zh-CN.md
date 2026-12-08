# 职场成功学 Agent Skills（Workplace Success Skills）

[English](./README.md) | **简体中文**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-双语双版本-brightgreen.svg)](#两个-skill-核心对比)
[![Verified Line Index](https://img.shields.io/badge/行号索引-100%25_程序校验通过-orange.svg)](#校验与全文检索脚本)

两套面向 AI Agent 的生产级**职场成功学实战 Skill**：深度拆解 **14 部中美职场经典**（12 部美国四代职场经典 + 2 部中国本土实战经典），沉淀为 **213 个英文单元 / 253 个中文单元**；通过**精确 `StartLine-EndLine` 渐进式按行切片读取机制**与**强制每题跨书融合 ≥5 条原则、严禁照搬参考**的 Core 协议，让大模型告别泛泛而谈的职场鸡汤，交付真正贴合身位、组织水位与权力博弈的高管级破局方案。

---

## 为什么做这个项目？

直接向通用大模型提问复杂职场问题（例如“作为虚线项目负责人如何开启动会”“如何向爱面子老板谈加薪又不招反感”“跨部门甩锅怎么破局”），模型通常会基于平均语料输出一套四平八稳的通用清单——看似都对，却常常忽略**隐性权力图谱、利益交换对价、中式层级面子水位以及不同原则之间的真实冲突**。

**Workplace Success Skills** 通过三层工程机制彻底解决这个问题：

1. **精确 `StartLine-EndLine` 渐进式按行读取（零上下文膨胀）**：不在提示词里硬塞上万行参考文本，而是由 `SKILL.md` 作为高精度路由总图，为每本书、每个场景与全部章节锁定**经过校验的 1-indexed 起止行号**。Agent 先按场景锁定目标切片，再通过 `read_file(Path, StartLine, EndLine)` 并行精准抽取原文，实现低 Token 消耗与零信息遗漏的平衡。
2. **强制跨书融合 ≥5 条原则 + 严禁照搬参考（Core 协议）**：
   - 面对每一个职场问题，Agent **必须**实际读取并融合 **至少 5 条不同参考原则**（优先跨 ≥3 本不同著作/代际组合；在 `china-workplace-success` 中，针对中国职场问题还**强制至少融合 1–2 条中国本土经典原则**）。
   - **绝对禁止**把参考书里的清单、模板或话术原封不动照抄给用户；必须先拆解用户当下的**场景 × 上下位身位 × 职业对线方 × 核心诉求 × 组织文化水位**，显性权衡不同原则间的张力（如桥水“极度求真” vs 卡耐基“留足面子”），再创作出量身定制的行动步骤、可直接发飞书/邮件/当面说的话术与避坑红线，并在文末公开透明地列出本次融合的原则出处与取舍理由。
3. **零依赖 Python 校验与检索工具链**：两个 Skill 均内置 `scripts/index_lines.py`，支持 `--verify`（程序化校验英文 436 处 / 中文 616 处精确起止行号与体量红线）及 `--query "<关键词>"` 跨全库全文检索。

---

## 两个 Skill 核心对比

| Skill 名称 | 目录路径 | 语言 | 典籍覆盖 | 实操单元与行号校验 | 核心运行规则 |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **`workplace-success`** | [`skills/workplace-success/`](./skills/workplace-success/SKILL.md) | 100% 英文（`CJK=0`） | **12 部美国四代职场经典**（1936–2021） | **213 单元** / 8,216 行参考书（`SKILL.md` 331 行 / 39.6 KB，单次读取零截断；436 处行号 100% 校验） | 每题实读并融合 **≥5 条跨书原则**；严禁照搬；面向国际英语职场（Slack/Teams/QBR/OKRs）再创作 |
| **`china-workplace-success`** | [`skills/china-workplace-success/`](./skills/china-workplace-success/SKILL.md) | 简体中文 | **12 部美国四代经典 + 2 部中国本土核心实战经典**（《成事》+《沟通的方法》） | **253 单元** / 10,268 行参考书（`SKILL.md` 439 行，顶部自带防截断跳转行号 `L335-L439`；616 处行号 100% 校验） | 每题实读并融合 **≥5 条原则**且**至少含 1–2 条中式本土原则**；显性化解美系方法论在中式层级与人情文化中的水土不服 |

两套参考库内每一个章节/单元均严格统一为 **7 大实战模块**：
`核心原理` → `主要应用场景（7大场景）` → `适用角度（上位/下位/皆宜）` → `职业对线方（5类）` → `面向核心诉求` → `具体做法与实操方法论（框架公式 + Step 1→3 + 可直接照搬话术/自检清单）` → `避坑提醒`。

---

## 重磅实战对比案例：Before vs. After

下面展示同一个真实职场难题下，**裸大模型（Before）**与**启用本 Skill 后（After）**的完整输出对比（以下为真实未删减案例全文）。

![实战案例：虚线项目领导者启动会 — Query / Before / After](./assets/case-study-zh.svg)

### 核心维度差异一览

| 对比维度 | Before（无 Skill 裸模型） | After（启用本 Skill 跨 8 书 18 切片融合） |
| :--- | :--- | :--- |
| **破局定性** | 停留在“把三件事当场定死”的常规会议建议 | 一针见血点破虚线领导权力的**三大真实来源**（sponsor 背书、书面共识、可交换筹码），把启动会重定义为**授权与承诺签约会**，且指出**会前 48 小时决定七成成败** |
| **权力图谱** | 仅提到找关键资源老板沟通 | 明确画出**明暗两张权力图**，把组织架构表外“一句话能定调的隐形拍板人”拉进公开授权闭环 |
| **借势话术** | 抽象概括“对齐三句” | 直接给出可照搬的 **sponsor 会前锁台词脚本**（优先级裁决权 + 排期协调/升级通道 + 对等复盘承诺） |
| **防拆台机制** | 等到会上把争抢点摆上台面 | **会前 3–5 人 1-on-1 四格激励速算 + 70% 草案预留 `[待XX定]` 共创槽位**，提前把挑刺者转化为联合发起人 |
| **会中节奏** | 零散要点罗列 | 精确到分钟的 **60 分钟 5 段不可跳步时间盒**（隔离目标/问题/分工，禁多头负责，单点指名，沉默者会后 1-on-1 摸底） |
| **张力权衡** | 强调“你不交我就升级”的硬对抗 | 主动权衡**桥水公开挑刺 vs 卡耐基留面子**——在虚线+首会+强层级约束下，用“失败预演 / Plan B 兜底”替代公开拆台 |
| **会后锁权** | 24 小时内发普通纪要 | **会后 2 小时结构化纪要 5 大强制模块**，含**明确不做的范围**、**默认生效条款**与**24h 预警升级机制** |
| **长效闭环与边界** | 停在发完纪要 | 补齐 **30 天防熄火节奏**、**虚线领导五条红线**（含当场把无授权责任谈成权责对等的现成话术）、**三种场景变形**及文末 **18 切片跨 8 书溯源与取舍说明** |

<details>
<summary><strong>点击展开完整未删减 Before vs. After 原文与可照搬话术（Question + Before + After + 18 切片跨 8 书原则融合与取舍）</strong></summary>

### 提问（Question）

> **作为一个虚线的项目领导者，在这个项目启动会上，我应该怎么做？**

---

### Before（未使用 Skill）

虚线领导开启动会，核心不是"把事讲清楚"，是把三件没有默认答案的事当场定死：你的决策边界、别人的投入承诺、什么算成功。这三件不定，会开得再热闹，后面都会变成你一个人的事。

我会这样做：

会前先拿到真授权，别在会上要。 找关键资源的老板（不是你的老板，是能拍资源的人）对齐三句：我负责什么范围内拍板、什么情况我必须找你、你会给团队什么信号。让他在启动会开场 5 分钟露个面，说一句"这事由稼轩拉通"，这是最便宜的授权方式。会上再要权力，已经晚了。

会上先把"我有什么权"讲明白，别让团队猜。 直接说：这几类决定我自己拍，这几类我拉齐再定，这几类必须上升、上升到谁。虚线领导最常见的失败是默认自己有权力，等冲突出现才发现没人认。

让每个人的投入成本可见、可验。 团队最反感的是"又来一个项目占我时间"。所以要点名：谁、每周多少投入、什么时候交什么、撞车时谁让路。虚线领导最有力的一句话是"你不交我就升级，而且我真的会升级"——所以升级路径必须说清，且必须说到做到。

把成功标准写成双方都能验收的句子。 不是"做好"，是"X 日前 Y 指标到 Z，谁确认算完成"。虚线项目大多死于"大家都觉得差不多了"。

把已知的争抢点摆到台面上。 资源撞车、优先级冲突、跨团队历史恩怨——启动会是唯一一次所有人都在场、还没投入沉没成本的时刻，过了这村就只能靠单聊硬推。

别做的事： 不在会上抠方案细节（那是后面的工作会）；不让老板讲完就走；不在没有明确 owner 和日期的情况下散会。

会后 24 小时内发纪要，逐条 owner + 日期，抄送所有相关方的老板。虚线领导的影响半径靠书面留痕扩大——口头共识在矩阵组织里等于不存在。

---

### After（启用本 Skill 后）

虚线领导者的权力只有三个来源：**sponsor 的公开背书、书面共识、你手上可交换的东西**。启动会是这三样唯一能一次性低成本拿到的窗口——散会后每一样都要用十倍成本去换。所以别把启动会开成"介绍项目"的宣讲会，要开成**授权与承诺的签约会**。会前 48 小时的活决定七成成败。

#### 会前：把会议变成"确认会"而不是"讨论会"

1. **先画明暗两张权力图。** 名义上你牵头，但每个模块的排期、HC、优先级实际握在谁手里——通常是各直线老板，外加一个不挂名但一句话能定调的人。启动会前必须把这些人拉进"公开授权"环节：让隐形拍板人要么挂名负责人，要么当着 sponsor 的面说"这块我支持"。只认组织架构表，开完会一定踩空。

2. **跟 sponsor 单独锁三件事，会上才谈就晚了。** ①这个项目和各成员本职冲突时谁裁决；②你能拿到什么授权（排期协调权、一定额度内的决策权、升级通道）；③他愿意在会上公开说哪几句。**让他会前就把台词给你。**

   > "老板，这个项目我愿意实名扛结果。为了让我对交付负责，需要您帮三件事：一是会上公开讲一句'这个项目的优先级高于各团队本季度的默认排期，冲突由我来裁决'；二是给我排期协调权和升级通道；三是三个月后指标没到 X，我按 Y 复盘。这三条到位，执行我全包。"

3. **对 3–5 个关键干系人做会前 1-on-1。** 每人三分钟算清四格：他靠什么拿绩效、最怕背什么锅、帮我干要消耗什么、他老板在逼他什么。然后把 70% 草案发过去，留 2–3 个明确标着「待 XX 定」的槽位请他拍砖。这一步把最可能挑刺的人变成联合发起人——会上他就不会拆台，而是护着自己的那部分。

4. **议程只写一个终局产出**，并且写进会议邀请：「本次会议唯一产出：锁定 V1 范围 + 每个模块的唯一负责人 + 第一个里程碑日期。」没有终局的启动会必然变成各说各话。

5. **自己先做完失败预演**：如果这项目半年后死掉，最可能死在哪三点（虚线项目的标准死法是：优先级被本职挤掉、跨团队接口无人拍板、指标定义不一致）。会上把这三点当"风险登记"抛出来，而不是当反对意见。

#### 会中：60 分钟时间盒，五段不许跳步

- **0–8 min 让 sponsor 先讲。** 让他公开说三句：为什么做、优先级、冲突时他裁决。这是全场最重要的一分钟，你的权威全是从这里借来的。sponsor 不在场（很常见）就换成"我复述一下 X 总上次明确的三点"，会后请他书面确认。
- **8–20 min 只对齐目标与成功标准，不谈方案。** 写成一句可验证的话：谁、在什么时间、哪个指标变成多少。指标口径不一致是虚线项目最常见的死法。
- **20–35 min 摆问题与风险，不许跳到方案。** 抛出你预演的三个死法，请大家补。有人抢答方案就归位：「先记白板，根因对齐后再聊。」
- **35–50 min 锁范围与分工，这是硬动作。** 每个交付物有且只有一个负责人，**不接受"A 和 B 一起"**；不要问"谁愿意"，直接单点指名：「接口文档这块，@张三，你当唯一负责人，周四 18:00 前给，行不行？」一个人、一个动作、一个时间点，责任分散才不会发生。
- **50–60 min 复述加锁承诺。** 点名让执行人用自己的话复述交付物和时间；一直沉默的关键人要单独点名问保留意见。中国职场里沉默常常是反对或等更高层定调——别放过，但也别当众逼签，会后 1-on-1 摸清真实顾虑。

一个取舍要提前想清楚：**不要在启动会上做公开拆台式的"魔鬼代言人"**。虚线身份 + 第一次会 + 强层级文化，公开硬刚会让你先出局。把风险包装成兜底：「我不是说方案不行，我是想先说清楚如果 X 不成立，Plan B 是什么。」

#### 会后 2 小时：这份纪要才是你真正的权力

发结构化纪要到项目大群，抄送 sponsor 和各直线老板，必须包含五块：

- 已拍板结论 + **明确不做的范围**（防蔓延）
- 行动项表：交付物 | 唯一负责人 | 验收标准 | 截止时间
- 待决分歧项 + 谁在什么时候拍板
- 默认生效条款：「以上如明日 12:00 前无书面异议，即按此执行。」
- 逾期升级机制：「如截止前 24h 评估有延期风险，请提前在群里同步我与 X 总。」

它的作用是把"我请你帮忙"变成"我们共同确认过的事"。

#### 30 天内别熄火

固定双周 30 分钟 sync + 一页纸红黄绿看板，异常项进问题日志，不要靠临时拉群。第一个里程碑必须小到一定能赢（两周内可见的交付），用它建立"这个项目说话算数"的口碑。立项文档里把自己写成 Project Lead，周报里写你主导的决策和指标，不要只写"团队"。

#### 虚线领导者的五条红线

1. **不接无授权的责任。** 会上被塞指标时，正确回应是当众把授权一起要回来：「这个目标我接。为了对交付负责，我需要确认三件事：排期冲突时我能不能直接协调、升级找谁、缺资源时谁补。」这不是推责，是把权责谈成对等；否则你接的是背锅位。
2. **不接受多头负责。**「A 和 B 共同负责」等于没人负责。
3. **不把 100% 终稿直接群发通知。** 留 30% 共创，否则第一次会就埋下"这是你的事"的种子。
4. **不把@老板施压当常规武器。** 先私聊提醒，触红线再按既定机制公开升级。
5. **不让 sponsor 只出现一次。** 让他在第一个里程碑和第一次延期时各出现一次——这是虚线权威的续费。

#### 三种常见变形的调整

- **含外部合作方/客户**：会前先问对方内部谁拍板、签字权在谁；会上把验收标准和变更流程写进纪要。外部不吃"我们再对齐一下"这套，要的是明确承诺和书面变更。
- **纯内部跨部门、没有 sponsor 站台**：把启动会降级成共创会，先做两个小闭环拿结果再争取正式立项，硬开启动会容易被当成走过场。
- **老板强推的紧急项目**：跳过共创，但额外锁两件事——砍范围（不做的清单）和止损线，否则你会同时背"没做成"和"没人配合"两口锅。

---

**参考原则融合与取舍**（实际读取并融合 18 个切片，跨 8 本书）

- **德鲁克《卓有成效的管理者》Ch1/Ch2/Ch7**：外部成果校准用于定义成功标准；砍会与整块时间用于会后节奏设计（双周 + 一页纸），不用于启动会本身；反面意见机制保留但改了包装。
- **桥水《原则》生2/工4/工6/工7/工16**：五步隔离议程 + 闭会三复述 + 唯一 RP + 裁决权归属，直接构成会中流程；治理三权边界在虚线场景转译成"裁决权与升级路径"，会前跟 sponsor 锁。
- **西奥迪尼《影响力》Ch4/Ch7**：单点指名破冷场、当众复述加书面留痕、默认生效，是纪要设计的核心。
- **纳瓦尔《纳瓦尔宝典》1.4**：DRI 实名担责，但同时取其警告——只承担有控制权的责任，这是红线 1 的来源。
- **卡耐基《人性的弱点》Ch16/Ch17**：70/30 共创 + 四格激励速算，用于会前 1-on-1。
- **柯维《高效能人士的七个习惯》Ch4/Ch7**：一页纸终局（DoD）与"无参与无认同"决定议程只写一个产出；双赢账本用于把直线老板的 KPI 接进来。
- **桑德伯格《向前一步》Ch2 / 《原子习惯》Ch17 / 《世界上最伟大的推销员》Ch6**：坐主桌与开场发声、5 要素公开微契约与逾期升级、3×1 授权契约（资源+红线+回报对等）。
- **核心张力取舍**：桥水"极度求真 + 公开魔鬼代言人" vs 卡耐基"留面子"——在虚线 + 首会 + 强层级文化的约束下，选了后者包装前者（失败预演式提风险，不做公开拆台）；柯维"共创参与" vs 效率——会前 1-on-1 成本高但决定会中有没有人拆台，保留。

</details>

---

## 全库 14 部职场经典清单

### 12 部美国四代职场经典（同时收录于英文版 `workplace-success` 与中文版 `china-workplace-success`）

| 序号 | 代际 | 书名 | 作者 | 单元数 | 英文拆解链接 | 中文拆解链接 |
| :-: | :-: | :--- | :--- | :-: | :--- | :--- |
| 01 | G1 | 《人性的弱点》(*How to Win Friends*) | 戴尔·卡耐基 | 30 | [`stage1/01_how_to_win_friends.md`](./skills/workplace-success/references/stage1/01_how_to_win_friends.md) | [`stage1/01_how_to_win_friends.md`](./skills/china-workplace-success/references/stage1/01_how_to_win_friends.md) |
| 02 | G1 | 《思考致富》(*Think and Grow Rich*) | 拿破仑·希尔 | 16 | [`stage1/02_think_and_grow_rich.md`](./skills/workplace-success/references/stage1/02_think_and_grow_rich.md) | [`stage1/02_think_and_grow_rich.md`](./skills/china-workplace-success/references/stage1/02_think_and_grow_rich.md) |
| 03 | G1 | 《世界上最伟大的推销员》(*The Greatest Salesman*) | 奥格·曼狄诺 | 18 | [`stage1/03_greatest_salesman.md`](./skills/workplace-success/references/stage1/03_greatest_salesman.md) | [`stage1/03_greatest_salesman.md`](./skills/china-workplace-success/references/stage1/03_greatest_salesman.md) |
| 04 | G2 | 《卓有成效的管理者》(*The Effective Executive*) | 彼得·德鲁克 | 8 | [`stage2/04_effective_executive.md`](./skills/workplace-success/references/stage2/04_effective_executive.md) | [`stage2/04_effective_executive.md`](./skills/china-workplace-success/references/stage2/04_effective_executive.md) |
| 05 | G2 | 《高效能人士的七个习惯》(*The 7 Habits*) | 史蒂芬·柯维 | 13 | [`stage2/05_seven_habits.md`](./skills/workplace-success/references/stage2/05_seven_habits.md) | [`stage2/05_seven_habits.md`](./skills/china-workplace-success/references/stage2/05_seven_habits.md) |
| 06 | G2 | 《影响力》（2021 新版）(*Influence*) | 罗伯特·西奥迪尼 | 9 | [`stage2/06_influence.md`](./skills/workplace-success/references/stage2/06_influence.md) | [`stage2/06_influence.md`](./skills/china-workplace-success/references/stage2/06_influence.md) |
| 07 | G3 | 《终身成长》(*Mindset*) | 卡罗尔·德韦克 | 8 | [`stage3/07_mindset.md`](./skills/workplace-success/references/stage3/07_mindset.md) | [`stage3/07_mindset.md`](./skills/china-workplace-success/references/stage3/07_mindset.md) |
| 08 | G3 | 《深度工作》(*Deep Work*) | 卡尔·纽波特 | 9 | [`stage3/08_deep_work.md`](./skills/workplace-success/references/stage3/08_deep_work.md) | [`stage3/08_deep_work.md`](./skills/china-workplace-success/references/stage3/08_deep_work.md) |
| 09 | G3 | 《原子习惯》(*Atomic Habits*) | 詹姆斯·克利尔 | 22 | [`stage3/09_atomic_habits.md`](./skills/workplace-success/references/stage3/09_atomic_habits.md) | [`stage3/09_atomic_habits.md`](./skills/china-workplace-success/references/stage3/09_atomic_habits.md) |
| 10 | G4 | 《向前一步》(*Lean In*) | 谢丽尔·桑德伯格 | 12 | [`stage4/10_lean_in.md`](./skills/workplace-success/references/stage4/10_lean_in.md) | [`stage4/10_lean_in.md`](./skills/china-workplace-success/references/stage4/10_lean_in.md) |
| 11 | G4 | 《原则》(*Principles: Life and Work*) | 瑞·达利欧 | 29 | [`stage4/11_principles.md`](./skills/workplace-success/references/stage4/11_principles.md) | [`stage4/11_principles.md`](./skills/china-workplace-success/references/stage4/11_principles.md) |
| 12 | G4 | 《纳瓦尔宝典》(*The Almanack of Naval Ravikant*) | 埃里克·乔根森 / 纳瓦尔 | 39 | [`stage4/12_naval_almanack.md`](./skills/workplace-success/references/stage4/12_naval_almanack.md) | [`stage4/12_naval_almanack.md`](./skills/china-workplace-success/references/stage4/12_naval_almanack.md) |

### 2 部中国本土核心实战经典（专属增补于 `china-workplace-success`）

| 序号 | 核心补位 | 书名 | 作者 | 单元数 | 拆解链接 |
| :-: | :--- | :--- | :--- | :-: | :--- |
| 13 | 逆境扛事、识人立威、功成自保与官僚体系稳盘 | 《成事：冯唐品读曾国藩嘉言钞》 | 冯唐 / 曾国藩 | 16 | [`china/13_chengshi.md`](./skills/china-workplace-success/references/china/13_chengshi.md) |
| 14 | 中式向上汇报、晋升答辩、谈加薪、婉拒插单、道歉给台阶 | 《沟通的方法》 | 脱不花 | 24 | [`china/14_goutong_de_fangfa.md`](./skills/china-workplace-success/references/china/14_goutong_de_fangfa.md) |

---

## 安装与使用指南

### 1. 克隆仓库

```bash
git clone https://github.com/HanZijie/workplace-success-skills.git
cd workplace-success-skills
```

### 2. 安装到你的 Agent 环境

**Google Antigravity（全局 Skill）：**

```bash
mkdir -p ~/.gemini/config/skills
cp -R skills/workplace-success ~/.gemini/config/skills/
cp -R skills/china-workplace-success ~/.gemini/config/skills/
```

**通用 Agent Skills / 项目级 `.agents/skills/`（支持 Antigravity、Claude Code、Codex 等）：**

```bash
mkdir -p .agents/skills
cp -R skills/workplace-success .agents/skills/
cp -R skills/china-workplace-success .agents/skills/
```

*（两个 Skill 相互独立，可按需只装中文版、只装英文版或同时安装。）*

### 3. 对话触发示例

安装完成后，直接在对话中提出你的真实职场难题即可自动触发：
- “作为一个虚线项目负责人，下周的项目启动会我应该怎么设计议程和拿授权？”
- “我带了一个跨部门核心项目刚拿到结果，平级同事在群里暗暗抢功，而且下个月就是晋升答辩和谈加薪，怎么一步步破局？”
- “空降到一个老员工抱团、前任留下很多历史遗留问题的团队，前 90 天怎么稳盘立威？”

---

## 校验与全文检索脚本

两个 Skill 均自带零外部依赖的 Python 3 脚本（`scripts/index_lines.py`）：

```bash
# 一键校验全部起止行号、单元覆盖率、体积红线与语言纯度
python3 skills/workplace-success/scripts/index_lines.py --verify
python3 skills/china-workplace-success/scripts/index_lines.py --verify

# 跨全库按关键词检索，直接输出精确 file:Lstart-Lend 切片坐标
python3 skills/workplace-success/scripts/index_lines.py --query "blame" --limit 10
python3 skills/china-workplace-success/scripts/index_lines.py --query "谈加薪" --origin china --limit 10

# 导出完整结构化 JSON 行号索引
python3 skills/china-workplace-success/scripts/index_lines.py --json
```

---

## 仓库目录结构

```text
workplace-success-skills/
├── README.md                                  # 英文首页介绍与 Before/After 视觉案例图
├── README.zh-CN.md                            # 简体中文介绍与原版 Before/After 案例图
├── LICENSE                                    # MIT 开源协议
├── .gitignore
├── assets/
│   ├── case-study-en.svg                      # 英文版 Query / Before / After 信息图
│   └── case-study-zh.svg                      # 中文版 Query / Before / After 信息图
└── skills/
    ├── workplace-success/                     # 全英文全局 Skill（12 部美系经典，213 单元）
    │   ├── SKILL.md                           # 路由总表与强制综合协议（331 行 / 39.6 KB）
    │   ├── scripts/index_lines.py             # 行号校验与全文检索 CLI
    │   └── references/
    │       ├── README.md                      # 跨 12 书总索引矩阵
    │       └── stage1..4/                     # 12 册全英文高管级拆解手册（8,216 行）
    └── china-workplace-success/               # 中国职场成功学 Skill（12 美 + 2 中，253 单元）
        ├── SKILL.md                           # Append-Only 索引 + 中国增补区块 D-F（439 行）
        ├── scripts/index_lines.py             # 14 书行号校验与分源检索 CLI
        └── references/
            ├── README.md                      # 跨 14 书总索引矩阵 + 中式痛点速查
            ├── stage1..4/                     # 12 册本土化中文拆解手册（8,314 行）
            └── china/                         # 2 册中国职场经典拆解（1,954 行）
```

---

## 开源协议

本项目基于 [MIT License](./LICENSE) 开源。所涉经典著作的原始思想与框架版权归原作者及出版方所有；本仓库内容为面向学习与实战辅导的原创结构化拆解、索引脚本与 Agent Skill 工程封装。
