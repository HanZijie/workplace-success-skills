---
name: workplace-success
description: >-
  Use this skill whenever the user seeks workplace advice, executive coaching, leadership strategy,
  communication scripts, or organizational problem-solving grounded in 12 American workplace classics
  across four generations (213 actionable units). Trigger for requests covering: meetings, executive
  reporting, deep work and daily productivity, cross-functional conflict or blame-shifting,
  stakeholder collaboration and negotiation, 0-to-1 business launch, executive onboarding and first
  90 days, promotion and compensation negotiation, managing up, team leadership and 1-on-1 coaching,
  crisis escalation, saying no to ad-hoc requests, anti-manipulation or anti-gaslighting defense,
  emotional resilience, and long-term career leverage.
---

# Workplace Success

> This skill packages 12 foundational American workplace classics spanning 1936-2021 (**213 chapter-level operational units**, **8,216 lines** in `references/`). Every reference slice below carries verified 1-indexed line bounds maintained by `scripts/index_lines.py`.

## Core Operating Principles (Mandatory — Zero Exceptions)

1. **Mandatory Baseline: Read & Synthesize >= 5 Reference Principles per Question**
   - For EVERY workplace question, you **MUST** first consult Blocks B/C below (and optionally run `python3 scripts/index_lines.py --query "<keyword>"`), then call `read_file` with exact `StartLine` and `EndLine` to actually read **at least 5 relevant principles/chapters** before drafting your response.
   - **Strongly prioritize spanning >= 3 distinct books across multiple generations** (e.g., G1 interpersonal friction reduction/grit + G2 executive effectiveness/persuasion science + G3 mindset/deep work/habit systems + G4 table power/decision algorithms/leverage). NEVER answer from training memory, NEVER guess from titles alone, and NEVER stop at 1-2 slices.
2. **Core Craft: Synthesize & Re-Create from First Principles — NEVER Copy-Paste Reference Text**
   - It is **STRICTLY FORBIDDEN** to copy-paste checklists, canned steps, or verbatim script templates from reference chapters into your answer.
   - You MUST diagnose the user's exact operating constraints (**Scenario x Power Angle x Counterpart x Core Goal x Organizational Culture/Power Distance**), resolve tensions across the >= 5 principles you read (e.g., Dalio's radical truth vs. Carnegie's face-saving; Newport's focus shields vs. high-response Slack cultures; Sandberg's seat-claiming vs. Heidi backlash), and **re-create** a bespoke action plan, tailored Slack/Teams/Email/1-on-1 wording, and sharp risk guardrails.
3. **Standard 4-Step Execution Workflow & Source Attribution**
   - **Step 1 — Diagnose Context**: Map `7 Core Scenarios x Power Angle (Upper/Lower) x 5 Counterparts x Core Goal x Org Culture` (if critical constraints are missing, ask 1-2 decisive clarifying questions or branch cleanly by org type).
   - **Step 2 — Lock >= 5 Slices**: Use Block B (multi-dimensional routing) and Block C (213-unit index) to pick >= 5 cross-book `references/...md:Lstart-Lend` ranges.
   - **Step 3 — Parallel `read_file` Deep-Read**: Call `read_file(Path="<skill_dir>/references/...", StartLine=..., EndLine=...)` in parallel across all >= 5 slices to inspect each unit's Core Principle, Actionable Playbook, and Pitfalls.
   - **Step 4 — Re-Create & Cite**: Deliver the tailored playbook and close with a concise **`Principles Synthesized & Trade-offs`** block listing all >= 5 sources actually read (`Book + Chapter + Key Insight / Adaptation Trade-off`).

> Helper CLI: [scripts/index_lines.py](./scripts/index_lines.py) — supports `--query "<keywords>"` for full-text search across all 213 units and `--verify` to validate every line bound, CJK=0 compliance, and size limits.

---

## Block A: Master Index & 12-Book Structural Line Map

### A1. `references/README.md` (146 lines) Cross-Book Synthesis Tables
| File Path | 12-Book Overview | 7-Scenario Matrix | Angle x Counterparts (Upper/Lower) | 6 Goal Paths | 8 Pain-Point Templates | 3 Guardrails |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `references/README.md` | `L7-L45` | `L49-L59` | `L63-L83` (`L65-L73`/`L75-L83`) | `L87-L123` | `L127-L138` | `L142-L146` |

### A2. 12 Reference Books Structural Line Table (8,216 lines / 213 core units)
| # | Book | Relative Path | Lines/Units | Profile | TOC | Body | 7-Scenario Matrix | Bonus Appendix |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 01(G1) | *How to Win Friends* | `references/stage1/01_how_to_win_friends.md` | 1019/30 | `L5-L15` | `L19-L89` | `L93-L993` | `L997-L1019` | Master Guardrails `L1013-L1019` |
| 02(G1) | *Think and Grow Rich* | `references/stage1/02_think_and_grow_rich.md` | 641/16 | `L5-L24` | `L28-L49` | `L53-L611` | `L615-L625` | Metaphor Translation `L629-L641` |
| 03(G1) | *Greatest Salesman* | `references/stage1/03_greatest_salesman.md` | 599/18 | `L5-L14` | `L18-L41` | `L45-L583` | `L587-L599` | - |
| 04(G2) | *Effective Executive* | `references/stage2/04_effective_executive.md` | 498/8 | `L5-L13` | `L17-L54` | `L58-L484` | `L488-L498` | - |
| 05(G2) | *The 7 Habits* | `references/stage2/05_seven_habits.md` | 696/13 | `L5-L13` | `L17-L42` | `L46-L682` | `L686-L696` | - |
| 06(G2) | *Influence (2021)* | `references/stage2/06_influence.md` | 629/9 | `L5-L13` | `L17-L38` | `L42-L611` | `L615-L629` | - |
| 07(G3) | *Mindset* | `references/stage3/07_mindset.md` | 546/8 | `L5-L13` | `L17-L75` | `L79-L521` | `L525-L535` | True/False Growth `L539-L546` |
| 08(G3) | *Deep Work* | `references/stage3/08_deep_work.md` | 474/9 | `L5-L14` | `L18-L78` | `L82-L451` | `L455-L474` | 4 Depth Modes `L467-L474` |
| 09(G3) | *Atomic Habits* | `references/stage3/09_atomic_habits.md` | 853/22 | `L8-L16` | `L20-L46` | `L50-L828` | `L843-L853` | 4 Laws Offense/Def `L832-L839` |
| 10(G4) | *Lean In* | `references/stage4/10_lean_in.md` | 469/12 | `L5-L13` | `L17-L35` | `L39-L445` | `L449-L461` | Exec Synthesis `L465-L469` |
| 11(G4) | *Principles* | `references/stage4/11_principles.md` | 711/29 | `L5-L14` | `L18-L61` | `L65-L697` | `L701-L711` | Corp Alternatives `L687-L697` |
| 12(G4) | *Almanack of Naval* | `references/stage4/12_naval_almanack.md` | 1081/39 | `L5-L13` | `L17-L76` | `L80-L1051` | `L1055-L1067` | 1-Page Formulas `L1071-L1081` |

---

## Block B: Multi-Dimensional Tactical Routing Directory (Lock >= 5 Cross-Book Slices Fast)

### B1. 7 Core Workplace Scenarios
| Scenario | High-Win Cross-Book Playbook | Exact Slices (`references/...md:Lstart-Lend`) |
| :--- | :--- | :--- |
| **1. Meetings** | Cut 25% status meetings -> take main seat + stage-gate agenda + devil's advocate -> name DRIs vs bystander effect -> ship 3-min public written recap | 04Ch2 references/stage2/04_effective_executive.md:L108-L155; 04Ch7 references/stage2/04_effective_executive.md:L382-L431; 06Ch4 references/stage2/06_influence.md:L221-L287; 06Ch7 references/stage2/06_influence.md:L412-L478; 11P2-2 references/stage4/11_principles.md:L233-L250; 11WP4 references/stage4/11_principles.md:L385-L405; 10Ch2 references/stage4/10_lean_in.md:L102-L136; 09Ch17 references/stage3/09_atomic_habits.md:L646-L678 |
| **2. Reporting** | Pre-wire via advice-asking -> match Reader/Listener boss -> 30s bottom line + 3D external impact -> concede minor flaw for trust -> vivid demo + 2nd-order trade-offs | 06Ch9 references/stage2/06_influence.md:L549-L611; 06Ch5 references/stage2/06_influence.md:L291-L345; 06Ch8 references/stage2/06_influence.md:L482-L545; 04Ch3 references/stage2/04_effective_executive.md:L159-L211; 04Ch4 references/stage2/04_effective_executive.md:L215-L268; 01Ch20 references/stage1/01_how_to_win_friends.md:L665-L692; 11P2-1 references/stage4/11_principles.md:L212-L231; 12-1.7 references/stage4/12_naval_almanack.md:L258-L279 |
| **3. Daily Work** | Reset desk + shutdown ritual -> guard morning deep block for Q-II Big Rocks via 2-min start -> batch Slack -> deposit EBA goodwill -> quarterly CBE reset | 09Ch1 references/stage3/09_atomic_habits.md:L80-L106; 09Ch20 references/stage3/09_atomic_habits.md:L758-L795; 08R1 references/stage3/08_deep_work.md:L240-L288; 08R4 references/stage3/08_deep_work.md:L369-L416; 05Ch5 references/stage2/05_seven_habits.md:L241-L291; 05Ch6 references/stage2/05_seven_habits.md:L297-L346; 12-1.8 references/stage4/12_naval_almanack.md:L281-L302; 07Ch2 references/stage3/07_mindset.md:L134-L182 |
| **4. Conflict/Battle** | 3s pause, no Slack flames -> mirror peer KPIs -> anchor hard boundaries & written history -> break deadlocks via 14d A/B pilot or 48h joint 1-pager -> save face after win | 05Ch8 references/stage2/05_seven_habits.md:L402-L448; 05Ch7 references/stage2/05_seven_habits.md:L350-L398; 05Ch9 references/stage2/05_seven_habits.md:L452-L498; 11P2-3 references/stage4/11_principles.md:L252-L270; 11WP6 references/stage4/11_principles.md:L429-L448; 04Ch6 references/stage2/04_effective_executive.md:L326-L378; 01Ch10 references/stage1/01_how_to_win_friends.md:L375-L398; 01Ch26 references/stage1/01_how_to_win_friends.md:L847-L874; 12-5.3 references/stage4/12_naval_almanack.md:L935-L955 |
| **5. Collaboration** | Pre-deposit tailored MUC goodwill -> fix principal-agent KPI friction -> co-create via 70% draft -> 1-click asks & process-centric messages -> public praise CC manager in 1h | 06Ch2 references/stage2/06_influence.md:L101-L154; 06Ch8 references/stage2/06_influence.md:L482-L545; 01Ch3 references/stage1/01_how_to_win_friends.md:L159-L187; 01Ch16 references/stage1/01_how_to_win_friends.md:L548-L573; 09Ch12 references/stage3/09_atomic_habits.md:L463-L494; 09Ch15 references/stage3/09_atomic_habits.md:L579-L608; 08R4 references/stage3/08_deep_work.md:L369-L416; 12-1.3 references/stage4/12_naval_almanack.md:L161-L184; 12-2.5 references/stage4/12_naval_almanack.md:L479-L506 |
| **6. Business Launch** | Lock single high-integrity DRI & governance charter -> define buyer-paid outcome & scalable leverage -> ship 48h MVP (Action>Motion) -> peer design partners + lead metrics | 04Ch1 references/stage2/04_effective_executive.md:L62-L104; 04Ch5 references/stage2/04_effective_executive.md:L272-L322; 11WP7 references/stage4/11_principles.md:L454-L473; 11WP16 references/stage4/11_principles.md:L664-L683; 12-1.1 references/stage4/12_naval_almanack.md:L113-L135; 12-1.6 references/stage4/12_naval_almanack.md:L232-L256; 09Ch11 references/stage3/09_atomic_habits.md:L429-L459; 03Ch6 references/stage1/03_greatest_salesman.md:L191-L215; 03Ch16 references/stage1/03_greatest_salesman.md:L494-L522 |
| **7. Onboarding/Parachute** | Days 1-30: drop legacy maps, learn all names, never bash past, lock 6m goals, build Issue Log & clear 1 pain -> Days 31-60: co-create quick win -> Days 61-90: systemize & reorg gracefully | 05Ch1 references/stage2/05_seven_habits.md:L52-L92; 05Ch4 references/stage2/05_seven_habits.md:L198-L237; 01Ch1 references/stage1/01_how_to_win_friends.md:L99-L124; 01Ch6 references/stage1/01_how_to_win_friends.md:L254-L278; 01Ch26 references/stage1/01_how_to_win_friends.md:L847-L874; 11WP11 references/stage4/11_principles.md:L546-L566; 11P1-7 references/stage4/11_principles.md:L173-L188; 06Ch8 references/stage2/06_influence.md:L482-L545; 09Ch4 references/stage3/09_atomic_habits.md:L179-L211 |

### B2. Power Angle & 5 Counterpart Groups
| Angle & Counterpart | Core Tactical Combination | Exact Slices (`references/...md:Lstart-Lend`) |
| :--- | :--- | :--- |
| **Upper/Leader: Managing Team** | Staff strengths + zero integrity compromise -> 5-part Stewardship Delegation -> filter upward noise -> A-F-N / AND-bridge / SBI-G-Y coaching -> lightweight Issue Log | 04Ch4 references/stage2/04_effective_executive.md:L215-L268; 05Ch5 references/stage2/05_seven_habits.md:L241-L291; 05Ch11 references/stage2/05_seven_habits.md:L552-L595; 01Ch23 references/stage1/01_how_to_win_friends.md:L757-L784; 01Ch25 references/stage1/01_how_to_win_friends.md:L816-L843; 07Ch7 references/stage3/07_mindset.md:L408-L460; 11WP3 references/stage4/11_principles.md:L364-L383; 11WP8 references/stage4/11_principles.md:L475-L497; 11Alt references/stage4/11_principles.md:L687-L697 |
| **Lower/IC: Managing Up** | Build Boss Manual (Reader/Listener) -> bring A/B proposals over complaints -> trade priorities via 1-in-1-out -> lock verbal promises in writing -> private S-D-F alignment | 04Ch4 references/stage2/04_effective_executive.md:L215-L268; 04Ch5 references/stage2/04_effective_executive.md:L272-L322; 05Ch3 references/stage2/05_seven_habits.md:L142-L194; 10Ch5 references/stage4/10_lean_in.md:L215-L245; 07Ch5 references/stage3/07_mindset.md:L288-L349; 06Ch7 references/stage2/06_influence.md:L412-L478; 03Ch3 references/stage1/03_greatest_salesman.md:L107-L131; 02Ch2 references/stage1/02_think_and_grow_rich.md:L118-L144 |
| **Peer: Cross-Team Dynamics** | Audit counterpart KPI-Fear-Cost -> 10% self-disclosure breaks blame loops -> Win/Win + 3rd Alternative -> 48h joint 1-pager -> amplification allyship, exit status games | 01Ch17 references/stage1/01_how_to_win_friends.md:L577-L602; 01Ch24 references/stage1/01_how_to_win_friends.md:L788-L812; 05Ch7 references/stage2/05_seven_habits.md:L350-L398; 05Ch9 references/stage2/05_seven_habits.md:L452-L498; 07Ch6 references/stage3/07_mindset.md:L353-L404; 11WP6 references/stage4/11_principles.md:L429-L448; 10Ch11 references/stage4/10_lean_in.md:L414-L445; 12-1.1 references/stage4/12_naval_almanack.md:L113-L135 |
| **External: Client & Partner** | 80% R-A-S listening + safety-valve drain -> peer case studies + candid caveats -> 60s vivid demo -> separate product vs custom one-off -> Rewind Test vs low-ball | 01Ch7 references/stage1/01_how_to_win_friends.md:L282-L307; 01Ch15 references/stage1/01_how_to_win_friends.md:L517-L544; 01Ch20 references/stage1/01_how_to_win_friends.md:L665-L692; 06Ch4 references/stage2/06_influence.md:L221-L287; 06Ch5 references/stage2/06_influence.md:L291-L345; 06Ch7 references/stage2/06_influence.md:L412-L478; 04Ch6 references/stage2/04_effective_executive.md:L326-L378; 03Ch10 references/stage1/03_greatest_salesman.md:L312-L338 |
| **Self: Growth & Resilience** | 70% hand-raise + jungle-gym canvas -> identity votes + 2-min start + top-1% skill stack -> N-P-R-A mindset switch -> 4D renewal + Health P0 + 10-10-10 zoom | 10Ch1 references/stage4/10_lean_in.md:L71-L98; 10Ch4 references/stage4/10_lean_in.md:L177-L211; 09Ch2 references/stage3/09_atomic_habits.md:L110-L137; 09Ch13 references/stage3/09_atomic_habits.md:L498-L529; 09Ch18 references/stage3/09_atomic_habits.md:L684-L720; 07Ch8 references/stage3/07_mindset.md:L464-L521; 05Ch10 references/stage2/05_seven_habits.md:L504-L548; 12-4.2 references/stage4/12_naval_almanack.md:L772-L792; 11P1-8 references/stage4/11_principles.md:L190-L204 |

### B3. 6 High-Frequency Core Career Goals
| Core Goal | Core Breakthrough Combination | Exact Slices (`references/...md:Lstart-Lend`) |
| :--- | :--- | :--- |
| **Promotion & Comp Negotiation** | Claim table seat + brag doc -> 'We' frame + market benchmark neutralizes Heidi backlash -> earn sponsors -> 3D external impact + contrast anchor -> value contract + equity 5-Q | 10Ch2 references/stage4/10_lean_in.md:L102-L136; 10Ch3 references/stage4/10_lean_in.md:L140-L173; 10Ch5 references/stage4/10_lean_in.md:L215-L245; 04Ch3 references/stage2/04_effective_executive.md:L159-L211; 06Ch1 references/stage2/06_influence.md:L46-L97; 02Ch2 references/stage1/02_think_and_grow_rich.md:L118-L144; 02Ch7 references/stage1/02_think_and_grow_rich.md:L283-L320; 12-1.5 references/stage4/12_naval_almanack.md:L209-L230 |
| **Results & Output Breakthrough** | Outside-In outcome audit + abandon yesterday -> visibility-for-autonomy + 4DX deep blocks -> Action>=60% + Never Miss Twice -> 1-3-0 timebox + 48h MVP | 04Ch1 references/stage2/04_effective_executive.md:L62-L104; 04Ch5 references/stage2/04_effective_executive.md:L272-L322; 08Ch2 references/stage3/08_deep_work.md:L163-L199; 08R1 references/stage3/08_deep_work.md:L240-L288; 09Ch11 references/stage3/09_atomic_habits.md:L429-L459; 09Ch16 references/stage3/09_atomic_habits.md:L612-L642; 03Ch12 references/stage1/03_greatest_salesman.md:L372-L397; 03Ch16 references/stage1/03_greatest_salesman.md:L494-L522 |
| **Crisis Escalation & Anti-Blame** | Golden-30m O-C-P / F-O-R bad-news ownership -> avoid messenger penalty + written audit-trail -> 48h blameless postmortem + Verb-to-Adj 5-Whys -> 4-role virtual board red-team | 01Ch12 references/stage1/01_how_to_win_friends.md:L432-L455; 03Ch5 references/stage1/03_greatest_salesman.md:L163-L187; 06Ch3 references/stage2/06_influence.md:L158-L217; 11WP1 references/stage4/11_principles.md:L321-L340; 11WP3 references/stage4/11_principles.md:L364-L383; 11WP12 references/stage4/11_principles.md:L568-L591; 02Ch14 references/stage1/02_think_and_grow_rich.md:L533-L568; 07Ch4 references/stage3/07_mindset.md:L236-L284 |
| **Saying No & Deep Time Defense** | Negotiate shallow-work budget + process-centric messaging -> R-P-C prune + 1-in-1-out menu -> 4D daily triage + RYG pruning -> 20s request gate + urgent whitelist | 08R4 references/stage3/08_deep_work.md:L369-L416; 08R2 references/stage3/08_deep_work.md:L292-L327; 04Ch2 references/stage2/04_effective_executive.md:L108-L155; 04Ch5 references/stage2/04_effective_executive.md:L272-L322; 05AppB references/stage2/05_seven_habits.md:L642-L682; 10Ch9 references/stage4/10_lean_in.md:L348-L377; 09Ch7 references/stage3/09_atomic_habits.md:L292-L319; 09Ch12 references/stage3/09_atomic_habits.md:L463-L494 |
| **Anti-Manipulation & Emotional Reset** | 90s scarcity brake + Rewind Test + Real/Fake Family check + 24h firewall -> expose False Growth overwork -> CLA ruling + Walk-Away Runway + anti-intimidation + opposite action | 06Ch6 references/stage2/06_influence.md:L349-L408; 06Ch8 references/stage2/06_influence.md:L482-L545; 06Ch9 references/stage2/06_influence.md:L549-L611; 07App references/stage3/07_mindset.md:L539-L546; 12-3.9 references/stage4/12_naval_almanack.md:L719-L742; 12-4.6 references/stage4/12_naval_almanack.md:L860-L880; 02Ch15 references/stage1/02_think_and_grow_rich.md:L572-L611; 03Ch13 references/stage1/03_greatest_salesman.md:L401-L431; 05AppA references/stage2/05_seven_habits.md:L601-L638 |
| **0-to-1 Launch & Career Leverage** | Productize yourself + specific knowledge -> code/media leverage + Luck Surface Area -> 3-Gate decisions + rocket-ship filter -> WHO>WHAT single DRI + Playbook assetization | 12-1.2 references/stage4/12_naval_almanack.md:L137-L159; 12-1.6 references/stage4/12_naval_almanack.md:L232-L256; 12-1.10 references/stage4/12_naval_almanack.md:L327-L351; 12-2.4 references/stage4/12_naval_almanack.md:L452-L477; 11WP7 references/stage4/11_principles.md:L454-L473; 03Ch2 references/stage1/03_greatest_salesman.md:L79-L103; 02Ch6 references/stage1/02_think_and_grow_rich.md:L248-L279; 10Ch4 references/stage4/10_lean_in.md:L177-L211 |

---

## Block C: Complete 12-Book, 213-Unit Exact Line Index

> Format: `Code Short Title|Core Actionable Framework|Scenarios|Lstart-Lend` (`M`=Meetings, `R`=Reporting, `D`=Daily, `B`=Battle, `C`=Collab, `L`=Launch, `O`=Onboarding; line bounds apply to each book header's `references/...md` path).

### 01 *How to Win Friends* (`references/stage1/01_how_to_win_friends.md` | 30 units)
- Ch01 Don't Criticize/Complain|Lincoln Draft Cooldown + F-I-A Factual Pivot|M/D/B/O|L99-L124
- Ch02 Sincere Appreciation|B-I-Q Precision Praise + Public Manager CC|R/D/C/O|L128-L155
- Ch03 Arouse Eager Want|WIIFM Stakeholder Incentive Translator|M/R/B/C/L|L159-L187
- Ch04 Genuine Interest|3x30 Discovery & Lightweight Stakeholder CRM|D/C/L/O|L193-L219
- Ch05 Smile|3-Sec Entry Reset + Vocal Smile Calibration|M/R/D/C/O|L223-L250
- Ch06 Remember Names|L-I-R-A Name Encoding + Room Recall|M/D/C/L/O|L254-L278
- Ch07 Active Listening|R-A-S Restrain-Ask-Summarize Listening|M/D/C/L/O|L282-L307
- Ch08 Other's Interests|Roosevelt 15-Min Brief + Role-Based Framing|R/D/C/L/O|L311-L339
- Ch09 Make Others Important|Advice-Seeking & Spotlight Sharing|R/D/C/L/O|L343-L369
- Ch10 Avoid Arguments|30-Sec Circuit-Breaker (Pause-Pivot-Pilot)|M/R/B/C|L375-L398
- Ch11 Never Say You're Wrong|A-Q-F Acknowledge-Question-Facts Formula|M/R/B/C/O|L402-L428
- Ch12 Admit Mistakes Swiftly|Golden 30-Min O-C-P Ownership Loop|M/R/D/B/C|L432-L455
- Ch13 Begin Friendly|Velvet Fist 30-Sec Opener (Warmth+Firm Ask)|M/R/B/C/O|L459-L483
- Ch14 Get Early Yeses|Socratic 3-Yes Consensus Ladder|M/R/B/C/L|L487-L513
- Ch15 Safety Valve Listening|3D Safety-Valve (Drain-Document-Direct)|M/D/B/C/O|L517-L544
- Ch16 Co-Owned Ideas|70/30 Co-Creation + Anchored Options|M/R/C/L/O|L548-L573
- Ch17 Other's Point of View|4-Box Incentive Audit (KPI-Fear-Cost-Boss)|R/B/C/L/O|L577-L602
- Ch18 Genuine Sympathy|V-A Validate Emotion + Align Reality|M/D/B/C/O|L606-L632
- Ch19 Appeal to Nobler Motives|Dual-Track Motivation (Stake Floor + Noble Frame)|M/B/C/L/O|L636-L661
- Ch20 Dramatize Ideas|S-C-M 60-Sec Vivid Demo/Contrast/Money|M/R/B/C/L|L665-L692
- Ch21 Throw Down a Challenge|Transparent Scoreboard Sprint + Public Trophy|M/B/C/L/O|L696-L721
- Ch22 Start With Praise|Anti-Sandwich A-F-N Feedback Formula|M/R/D/C/O|L727-L753
- Ch23 Indirect Critique|AND Bridge Rewrite + Third-Party Mirror|M/D/C/O|L757-L784
- Ch24 Own Your Mistakes First|10% Icebreaker Confession (M-S-C)|M/R/D/B/O|L788-L812
- Ch25 Ask Instead of Order|Constraint + Choice Open Questioning|M/D/C/L/O|L816-L843
- Ch26 Let Others Save Face|Steinmetz Authority/Dignity Separation|M/D/B/C/O|L847-L874
- Ch27 Praise Slightest Progress|24h Micro-Win Shaping Flywheel|D/C/L/O|L878-L904
- Ch28 Give a Fine Reputation|Pygmalion Positive Identity Anchoring|M/D/C/L/O|L908-L934
- Ch29 Make Faults Easy to Fix|De-Label + Shrink-to-1 + Scaffold 3-Step|M/D/C/L/O|L938-L963
- Ch30 Make People Glad to Act|T-A-V-E Title-Authority-Visibility-Equity|M/R/D/C/L/O|L967-L993
- App Master Guardrails|Book-level diagnostic/reference appendix|All|L1013-L1019
### 02 *Think and Grow Rich* (`references/stage1/02_think_and_grow_rich.md` | 16 units)
- Pref Original Prefaces|P-E-A Problem-First Selective Extraction|D/L/O|L55-L81
- Ch01 Thoughts Are Things|3-Step Niche Leapfrog & Incremental Pitch|D/L/O|L85-L114
- Ch02 Desire|N-V-D-M Quantified Value-Exchange Contract|R/D/L|L118-L144
- Ch03 Faith|E-C-B Evidence-Conclusion-Backup Premium|M/R/B/O|L148-L179
- Ch04 Auto-Suggestion|If-Then Stress Rehearsal & 3-Round Desensitization|M/R/D/B|L183-L212
- Ch05 Specialized Knowledge|Dual-Track T-Shaped Scarce Button + Expert Bench|R/D/C/L|L216-L244
- Ch06 Imagination|Cross-Industry Recombination + 1-Page ROI Pilot|M/R/C/L|L248-L279
- Ch07 Organized Planning|Plan-B Pivot + QQS Scorecard + 11/10 Audit|R/D/C/L/O|L283-L320
- Ch08 Decision|1-Way/2-Way Door 70%-Info Call + <=3 Circle|M/B/L/O|L324-L355
- Ch09 Persistence|Cold-Start Lead-Indicator Shield + 30d Stop-Loss|D/B/L/O|L359-L388
- Ch10 Master Mind|3-Tier Coalition + Upfront Credit + Pre-Wire|M/B/C/L/O|L392-L421
- Ch11 Energy Transmutation|3-Cut/3-Build Energy Audit + Exec Presence|M/R/D/B|L425-L458
- Ch12 Subconscious Mind|15-Min Emotional Fuse + Fact Task Overwrite|R/D/B/O|L462-L493
- Ch13 The Brain|Leader Composure Broadcast + 2-Col Room Radar|M/B/C/O|L497-L529
- Ch14 Sixth Sense (Advisors)|4-Persona Virtual Board Red-Team (CFO/CEO/Peer/Buyer)|R/D/B/L/O|L533-L568
- Ch15 Six Ghosts of Fear|Fear Desensitization + Runway + Anti-Gaslighting|M/R/D/B/O|L572-L611
- App Metaphor Translation|Book-level diagnostic/reference appendix|All|L629-L641
### 03 *Greatest Salesman* (`references/stage1/03_greatest_salesman.md` | 18 units)
- Ch01 Merchant Liquidates|3x3 Dignified Handoff & Preemptive Credit|R/C/O|L51-L75
- Ch02 Cedar Chest Legacy|3-Stage Results-to-Playbook Asset Distillation|R/D/L|L79-L103
- Ch03 Hafid Petitions Pathros|4-Step Proving-Ground Upward Pitch|R/B/L|L107-L131
- Ch04 Bethlehem & Red Robe|Cold-Start Segment Audit + Ethical Goodwill|D/C/L|L135-L159
- Ch05 Return & Own Failure|30-Min F-O-R Bad-News Protocol|R/B/O|L163-L187
- Ch06 Three Covenants|3x1 Mandate Charter (Ammo/Guardrails/Terms)|C/L/O|L191-L215
- Ch07 Damascus Sparrow|48h Sparrow Unfreeze (Paper Fear -> 3 Wins)|D/L/O|L219-L243
- Ch08 Scroll I: New Life|30-Day Single-Habit Swap x 3 Daily Anchors|D/L/O|L251-L278
- Ch09 Scroll II: Love|Soft Entry, Firm Core High-Trust Protocol|M/D/B/C|L282-L308
- Ch10 Scroll III: Persist|Funnel-Priced Grit + Closing +1 Inflection|D/B/L|L312-L338
- Ch11 Scroll IV: Miracle|A+B Compound Brand + 3-Min Shutdown Airlock|M/R/D/O|L342-L368
- Ch12 Scroll V: Last Day|1-3-0 Single-Day Scarcity Timebox|M/R/D|L372-L397
- Ch13 Scroll VI: Emotions|3-Stage Emotional Sovereignty & Opposite Action|M/D/B/C|L401-L431
- Ch14 Scroll VII: Laugh|3-Layer Perspective Shock Absorber (10-10-10)|M/D/B/O|L435-L461
- Ch15 Scroll VIII: 100x Value|Leaf-to-Silk Value Tiering + Stretch Bargain|R/D/L|L465-L490
- Ch16 Scroll IX: Act Now|5-Min Ignition + 48h MVP + 70%-Draft First|M/R/D/L|L494-L522
- Ch17 Scroll X: Guidance|Weekly 5-Lever Audit + Options-First Advice|R/D/O|L526-L551
- Ch18 Epilogue: Paul|Endgame 3-Axis (3-Scars Filter + Category Lead)|C/L/O|L559-L583
### 04 *Effective Executive* (`references/stage2/04_effective_executive.md` | 8 units)
- Ch01 Effectiveness Learned|Outside-In Effectiveness Audit + Direct Frontline|D/L/O|L62-L104
- Ch02 Know Thy Time|R-P-C Engine (Record -> Prune 25% Mtgs -> Consolidate)|M/D/O|L108-L155
- Ch03 What Can I Contribute|3D Contribution Contract + Sloan Meetings|M/R/C/O|L159-L211
- Ch04 Make Strength Productive|Strength Staffing + Boss Manual (Reader/Listener)|R/D/C/O|L215-L268
- Ch05 First Things First|Priority/Posteriority Dual List + Abandon Yesterday|D/B/L/O|L272-L322
- Ch06 Elements of Decisions|5E Canvas (Classify/Boundaries/No Half-Baby/KPIs)|M/B/L/O|L326-L378
- Ch07 Effective Decisions|H-D-A Hypothesis + Structured Dissent + Action Test|M/R/B/L|L382-L431
- Ch08 Conclusion: Exec OS|5 Habits x 4-Week Sequential Flywheel|D/C/L/O|L435-L484
### 05 *The 7 Habits* (`references/stage2/05_seven_habits.md` | 13 units)
- Ch01 Inside-Out|Old-Map Audit -> Fact Reset -> Inside-Out|D/B/O|L52-L92
- Ch02 7 Habits Overview|P/PC 80/20 Dual-Track + KxSxD Diagnostic|R/D/L|L96-L136
- Ch03 Habit 1: Proactive|Pause -> Circle of Influence -> Proposal Loop|M/R/D/O|L142-L194
- Ch04 Habit 2: End in Mind|First-Creation 1-Page DoD Reverse Anchor|M/R/L/O|L198-L237
- Ch05 Habit 3: First Things|Q-II Big Rocks Block + 5-Part Stewardship Delegation|M/D/B/L|L241-L291
- Ch06 Emotional Bank Account|Key Stakeholder EBA Ledger + Zero-But Apology|D/B/C/O|L297-L346
- Ch07 Habit 4: Think Win/Win|Dual-KPI Ledger + 4-Step Win/Win + No Deal|R/B/C/L|L350-L398
- Ch08 Habit 5: Empathic Comm|Oxygen First (Ban 4 Traps -> Mirror -> E-P-L)|M/R/B/O|L402-L448
- Ch09 Habit 6: Synergize|3-Column 3rd Alternative + Force Field|M/B/L/O|L452-L498
- Ch10 Habit 7: Sharpen Saw|4D MVP Renewal + Weekly L-C-D Spiral|R/D/L|L504-L548
- Ch11 Inside-Out Again|Transition Person (Absorb-Filter-Translate)|D/C/O|L552-L595
- AppA Life Centers Matrix|Emotion Spike -> Center Audit -> Principle Anchor|D/B/O|L601-L638
- AppB Q-II Day at Office|10-Min Morning Anchor + 4D Disruption Triage|M/D/C|L642-L682
### 06 *Influence (2021)* (`references/stage2/06_influence.md` | 9 units)
- Ch01 Weapons of Influence|B-C-V Because + 3-Tier Contrast / Value Isolation|R/D/B/C|L46-L97
- Ch02 Reciprocation|MUC Tailored Goodwill Bank + D-I-T-F Retreat|R/D/B/C/O|L101-L154
- Ch03 Liking|3-S Rapport + Messenger Guard / Person-Deal Split|M/R/D/C/O|L158-L217
- Ch04 Social Proof|Peer-Lighthouse Seed + Single-Point Naming|M/R/D/B/L|L221-L287
- Ch05 Authority|T-E-C Concede Minor Flaw First + 2-Gate Audit|M/R/B/L/O|L291-L345
- Ch06 Scarcity|Loss-Framing Reframe + 90-Sec Scarcity Brake|R/D/B/C/L|L349-L408
- Ch07 Commitment/Consistency|F-A-P-E Written Lock + Time-Machine Rewind Test|M/D/B/C/L/O|L412-L478
- Ch08 Unity (2021 New)|A-B-C Ask-Advice Co-Create / Real vs Fake Family|M/R/B/C/L/O|L482-L545
- Ch09 Instant Influence|30-Sec High-SNR Packet + 24h Red-Light Firewall|M/R/D/B/O|L549-L611
### 07 *Mindset* (`references/stage3/07_mindset.md` | 8 units)
- Ch01 The Mindsets|B-G-M Honest Baseline + 30-Day Culture Probe|D/L/O|L85-L130
- Ch02 Inside the Mindsets|EEG Feedback Filter + T-3d 60% Ugly First Draft|R/D/B|L134-L182
- Ch03 Ability & Accomplish|5-Component Skill Unpacking + P-S-R Process Praise|R/D/L|L186-L232
- Ch04 Sports: Champion|Controllable Split + 48h Blameless Postmortem|B/L/O|L236-L284
- Ch05 Business & Leadership|Leader Red-Team / IC S-D-F Fixed-Boss Alignment|M/R/B/O|L288-L349
- Ch06 Relationships|4-Part Working Agreement + Shared-Enemy Reframe|D/B/C|L353-L404
- Ch07 Parents & Coaches|SBI-G-Y Coaching (High Bar + Strategy Scaffold)|M/R/D/C|L408-L460
- Ch08 Changing Mindsets|N-P-R-A 4-Step Rewire (Name-Pause-Yet-Act)|D/B/L/O|L464-L521
- App True/False Growth|Book-level diagnostic/reference appendix|All|L539-L546
### 08 *Deep Work* (`references/stage3/08_deep_work.md` | 9 units)
- Intro Deep Work Hypothesis|Two-Track Ledger + Daily 90-120m Bollingen Tower|D/L/O|L84-L117
- Ch01 Deep Work Is Valuable|Single-Threaded Myelin Sprint + Zero Residue|R/D/L/O|L121-L159
- Ch02 Deep Work Is Rare|Visibility-for-Autonomy + Written Intake Gate|M/R/B/C|L163-L199
- Ch03 Deep Work Meaningful|Portable Craft Anchor + Daily Micro-Masterpiece|D/C/L|L203-L236
- Rule1 Work Deeply|Philosophy x Ritual x 4DX Scoreboard x Shutdown|M/R/D/L|L240-L288
- Rule2 Embrace Boredom|Offline-by-Default + Roosevelt Sprint + Meditate|R/D/B/L|L292-L327
- Rule3 Quit Social Media|Craftsman 80/20 Audit + 30d Packing Party|D/C/O|L331-L365
- Rule4 Drain the Shallows|Time-Blocking + Shallow Budget + Process-Centric|M/R/D/B/C|L369-L416
- Concl Deep Life Compounding|Quarterly Mini Think Week + Deep-Work Balance|R/D/L|L420-L451
- App 4 Depth Modes|Book-level diagnostic/reference appendix|All|L467-L474
### 09 *Atomic Habits* (`references/stage3/09_atomic_habits.md` | 22 units)
- Intro My Story|3-1-1 Turnaround Baseline Micro-Order|D/L/O|L52-L74
- Ch01 Power of Atomic Habits|1% Marginal-Gains Chain + Leading Indicators|R/D/L/O|L80-L106
- Ch02 Habits Shape Identity|Next-Level Identity Voting Ledger|M/R/D/B/O|L110-L137
- Ch03 4 Steps to Build Habits|Cue-Craving-Response-Reward SOP Audit|M/D/C/L|L141-L173
- Ch04 Obvious: Awareness|3-Day +/-/= Habits Scorecard + Point-and-Call|M/R/D/O|L179-L211
- Ch05 Best Way to Start|Time-Location Lock + 3-Min Post-Meeting Stack|M/R/D/C/L|L215-L250
- Ch06 Environment > Motivation|First-Screen Physical/Digital Architecture|M/D/C/L/O|L254-L288
- Ch07 Secret to Self-Control|Zero-Cue Isolation + Urgent Bypass Whitelist|M/R/D/B|L292-L319
- Ch08 Make It Attractive|Dual-Track Temptation Bundling + Peer KPI Hook|M/R/D/C/L|L325-L352
- Ch09 Family & Friends|3-Group Lever (Powerful -> Close -> Many)|M/D/C/L/O|L356-L386
- Ch10 Fix Bad Habit Causes|4-Col Root-Craving Debunk + 90-Sec Reframe|M/R/D/B/O|L390-L423
- Ch11 Walk Slowly, Not Back|60% v0.1 Iteration + Action >= 60% Audit|M/R/D/C/L|L429-L459
- Ch12 Law of Least Effort|Bidirectional Friction (1-Click / 20s Gate / Reset)|M/D/C/L/O|L463-L494
- Ch13 Two-Minute Rule|2-Min Entry Ramp + 3 Decisive Moments|M/R/D/L/O|L498-L529
- Ch14 Make Good Inevitable|Cash-Register Error-Proofing + One-Time Locks|M/R/D/C/L/O|L533-L573
- Ch15 Cardinal Rule|24h SBI Micro-Recognition + Milestone Rituals|R/D/C/L/O|L579-L608
- Ch16 Stick Every Day|Dual-Axis Visual Tracker + Never Miss Twice|R/D/C/L/O|L612-L642
- Ch17 Accountability Partner|5-Element Public Micro-Contract + Stakes Pact|M/R/D/B/C/L/O|L646-L678
- Ch18 Truth About Talent|Strength Quadrant + Top-25%^3 Skill Stacking|R/D/C/L/O|L684-L720
- Ch19 Goldilocks Rule|+4% Stretch Calibration + Show-Up Discipline|R/D/C/L/O|L724-L754
- Ch20 Downside of Habits|Quarterly CBE Audit + Elastic Identity Review|R/D/B/L/O|L758-L795
- Concl Results That Last|One Screw Per Month 30-Day Flywheel|R/D/L/O|L799-L828
- App 4 Laws Offense/Def|Book-level diagnostic/reference appendix|All|L832-L839
### 10 *Lean In* (`references/stage4/10_lean_in.md` | 12 units)
- Intro Internalize Revolution|Dual-Barrier Audit + Low-Cost Micro-Proposal|M/D/C|L41-L67
- Ch01 Ambition Gap|Fear-Setting + 70% Readiness Trigger + 30d Floor|M/D/L/O|L71-L98
- Ch02 Sit at the Table|Core Seating + Brag Doc + Non-Shrinking Credit|M/R/L/O|L102-L136
- Ch03 Success & Likeability|Heidi Neutralizer (We-Frame + Benchmark + Warmth)|M/R/B/C|L140-L173
- Ch04 Jungle Gym Career|Dual-Horizon Canvas + 4-Axis Rocket-Ship Filter|R/D/L/O|L177-L211
- Ch05 Are You My Mentor|Reciprocal Sponsor Flywheel (Insight -> 15m -> Loop)|R/D/C/O|L215-L245
- Ch06 Seek & Speak Truth|SBI + I-Statement Candor + Weekly Feedback Pact|M/R/B/C/O|L249-L280
- Ch07 Don't Leave Early|Gas-Pedal Lock-In + Peak-Leverage Continuity|R/D/L|L284-L311
- Ch08 Real Partner|50/50 End-to-End Domain Split + Anti-Gatekeep|D/C/L|L315-L344
- Ch09 Myth of Doing It All|Red-Yellow-Green Triage + Done > Perfect Pushback|M/R/D/C|L348-L377
- Ch10 Start Talking About It|Pre-Set Rubrics + 3-Sec Bias Interrupt + Data|M/R/B/O|L381-L410
- Ch11 Work Together Equality|Live Meeting Amplification + Peer Advisory Board|M/D/C/O|L414-L445
- App Exec Synthesis|Book-level diagnostic/reference appendix|All|L465-L469
### 11 *Principles* (`references/stage4/11_principles.md` | 29 units)
- P1-1 Call to Adventure|Caddie-to-Bet Loop (Shadow -> Hypothesis -> Micro-Bet)|D/L|L71-L86
- P1-2 Crossing Threshold|Multi-Cycle History Stress-Test + Hedge Pitch|R/C/L|L88-L103
- P1-3 My Abyss (79-82)|Pre-Mortem & Red-Team ('How Do I Know I'm Right?')|M/D/B|L105-L120
- P1-4 Road of Trials|Playbook Codification + Uncorrelated Skill Stack|R/D/C/L|L122-L137
- P1-5 Ultimate Boon|Alpha/Beta Attribution + All-Weather Crisis Script|R/D/L|L139-L154
- P1-6 Returning the Boon|Shadow-to-Handover 3-List Succession Protocol|D/C/O|L156-L171
- P1-7 Last Year / Challenge|Parachute Culture Audit + 4-Q Authority Check|B/C/O|L173-L188
- P1-8 Higher Level Review|10-10-10 Horizon Zoom + 3-Phase Career Check|R/D/O|L190-L204
- P2-1 Embrace Reality|Hyperrealist 3-Col Ledger + 2nd-Order Matrix|R/D/L/O|L212-L231
- P2-2 5-Step Process|Stage-Gated Agenda + Role Complement Card|M/R/D/L|L233-L250
- P2-3 Radically Open-Minded|3-Sec Ego Breaker + Triangulation + Thoughtful Dissent|M/B/C/O|L252-L270
- P2-4 Wired Differently|Wiring Interface Map + Boss Complement Role|M/D/C/O|L272-L290
- P2-5 Effective Decisions|3-Part Decision Card (Level / Slope / EV Floor)|M/R/B/L|L292-L311
- WP01 Radical Truth/Transp|Tiered Transparency + Written Audit-Trail|M/R/D/B|L321-L340
- WP02 Meaningful Work/Rels|Trust-First Tough Love + Fair-Before-Generous|D/C/L/O|L342-L362
- WP03 Mistakes Okay, Learn|Safe-Fail Budget + 48h Blameless Post-Mortem|M/R/D/L|L364-L383
- WP04 Get & Stay in Sync|2-Min Rule + Final-5-Min Recap + Sync-Lock|M/R/B/C|L385-L405
- WP05 Believability Weight|3-Wins Believability Calibration + Borrowed Authority|M/B/L/O|L407-L427
- WP06 Beyond Disagreements|48h Deadlock Breaker + Joint 1-Pager + D&C|M/B/C/O|L429-L448
- WP07 WHO Over WHAT|Single-RP Charter + Formal/Informal Power Map|M/C/L/O|L454-L473
- WP08 Hire Right|V-A-S (Values>Abilities>Skills) + Stress Interview|D/C/L/O|L475-L497
- WP09 Train, Test & Sort|90-Day Live Trial + Private 1-on-1 Baseball Card|R/D/C/O|L499-L518
- WP10 Operate a Machine|IPO Machine Dashboard + 3-Layer Probing|R/D/L/O|L524-L544
- WP11 Perceive Problems|Red-Light Exception Standups + Issue Log Whistle|M/D/L/O|L546-L566
- WP12 Diagnose Root Causes|Verb-to-Adjective 5-Whys + Process/People Split|M/R/D/B/O|L568-L591
- WP13 Improve Your Machine|Movie-Script SOP + 2-Week Add-One/Cut-One Pilot|D/C/L/O|L593-L612
- WP14 Do What You Set Out|Biweekly Milestones + Checklists + Trade-Off Pact|M/R/D/L|L614-L633
- WP15 Tools & Protocols|Principle->Form->Automation (Process Rules Only)|M/D/B/L|L635-L662
- WP16 Company Governance|5-Item Governance Waterline + Checks Charter|B/C/L/O|L664-L683
- App Corp Alternatives|Book-level diagnostic/reference appendix|All|L687-L697
### 12 *Almanack of Naval* (`references/stage4/12_naval_almanack.md` | 39 units)
- Front Foreword & Timeline|Stage Calibration (Cash Runway x Leverage Ladder)|D/L/O|L82-L103
- 1.1 How Wealth Is Created|Positive-Sum Assets vs Zero-Sum Status Split|D/B/L|L113-L135
- 1.2 Specific Knowledge|Productize Yourself + Skills Intersection Map|D/L/O|L137-L159
- 1.3 Long-Term Games|HIE Filter (Integrity Veto) + 10-Year Trust Ledger|D/C/O|L161-L184
- 1.4 Accountability|Matched-Authority DRI Contract + Name-Brand Risk|R/C/L/O|L186-L207
- 1.5 Build or Buy Equity|5-Q Equity/409A Audit x Automated Capitalizing|R/C/L|L209-L230
- 1.6 Position of Leverage|Permissionless Ladder (AI/Code -> Media -> Product)|D/C/L/O|L232-L256
- 1.7 Paid for Judgment|Recommendation-2ndOrder-StopLoss + Value Pricing|M/R/L/O|L258-L279
- 1.8 Prioritize & Focus|3x Aspirational Hourly Rate + Zero-Based Calendar|M/D/L/O|L281-L302
- 1.9 Work Like Play|14-Day Energy Audit + 20% In-Role Craft Shift|D/L|L304-L325
- 1.10 How to Get Lucky|Luck Surface Area (Deep Execution x Public Proof)|D/C/L|L327-L351
- 1.11 Be Patient|Lion Sprint-Review-Iterate + 10k Iterations|D/L/O|L353-L374
- 2.1 Judgment|Decision Journal + 10/10/10 Consequence Verify|M/R/L/O|L382-L403
- 2.2 Think Clearly|Feynman Plain-English Filter + 1-Page Causal Memo|M/R/B|L405-L426
- 2.3 Shed Identity|Opinion-Ego Decoupling + Steelmanning Protocol|R/D/B/O|L428-L450
- 2.4 Decision Skills|3-Gate Filter (Door / No-If-Unsure / Harder Short)|R/D/C/L/O|L452-L477
- 2.5 Mental Models|4-Model Check (Principal-Agent/PreMortem/Econ/Peak)|R/B/C/L/O|L479-L506
- 2.6 Love to Read|70/20/10 Lindy Reading + 30-Page Quit + 1 Action|D/L/O|L508-L532
- 3.1 Happiness Is Learned|Trigger-Response Emotional Log + Daily Drills|D/L/O|L542-L562
- 3.2 Happiness Is a Choice|10-Min ABC Narrative Reframe (Fact vs Drama)|D/B/O|L564-L584
- 3.3 Requires Presence|15-Min Worry Containment + Single-Thread Presence|M/R/D|L586-L606
- 3.4 Requires Peace|3-Sec De-Escalation Pause + Fake-Urgency Filter|M/D/B/O|L608-L628
- 3.5 Desire = Unhappiness|1-over-99 Desire Contract + Explicit Not-To-Do|D/L/O|L630-L651
- 3.6 Success != Happiness|Parallel Two-Track Scorecard (Wins x Inner Joy)|D/L|L653-L673
- 3.7 Envy Is the Enemy|100% Full-Swap Kill-Switch + Envy-to-Blueprint|D/B/C|L675-L695
- 3.8 Built by Habits|60-Day 1-In-1-Out Mood-Habit Replacement|D|L697-L717
- 3.9 Happiness in Acceptance|CLA Binding Triage (Change / Leave / Accept)|R/D/B/O|L719-L742
- 4.1 Choose to Be Yourself|Personal User Manual + Competence-Backed Bounds|D/C/L/O|L750-L770
- 4.2 Care for Yourself|Health-First P0 Calendar Lock (Body>Mind>Work)|D/L/O|L772-L792
- 4.3 Meditation & Strength|10-Min Mental Garbage Collection + 3m Pre-Battle|M/D/B/O|L794-L814
- 4.4 Build Yourself|24h Perishable-Inspiration v0.1 + 2-Min Launch|D/L|L816-L836
- 4.5 Grow Yourself|Self-Esteem Ledger + Semi-Annual Beginner Reset|R/D/L/O|L838-L858
- 4.6 Free Yourself|3-Tier Walk-Away Runway + 80% Raise-Lock|R/D/L|L860-L880
- 5.1 Meanings of Life|Self-Authored Meaning + Adult Employer Contract|D/L|L888-L908
- 5.2 Live by Your Values|Constructive Radical Honesty + 3 Hard Red Lines|M/R/B/C/O|L910-L933
- 5.3 Rational Buddhism|14-Day Workplace A/B Pilot (Keep/Kill Loop)|D/B/L/O|L935-L955
- 5.4 Present Is All We Have|10-Year Mortality Lens + Tonight 15-Min Start|D/L|L957-L979
- AppA Recommended Reading|Problem-Driven Reading + Tit-for-Tat 4-Step|D/C/L/O|L987-L1014
- AppB Life Formulas & Rules|Quarterly 6-Metric Formula + 3 Daily Reflex Rules|M/R/D/B/C/L/O|L1016-L1051
- App 1-Page Formulas|Book-level diagnostic/reference appendix|All|L1071-L1081
