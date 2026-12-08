# Workplace Success Skills

**English** | [简体中文](./README.zh-CN.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-2_Skills-brightgreen.svg)](#two-skills-at-a-glance)
[![Verified Line Index](https://img.shields.io/badge/Line_Index-100%25_Verified-orange.svg)](#verification--search-cli)

Two production-grade **Agent Skills** distilling **14 classic American and Chinese workplace books** into **213 English / 253 Chinese actionable operational units**—engineered with **exact `StartLine-EndLine` progressive disclosure** and a **mandatory 5+ cross-book synthesis protocol** that turns generic LLM advice into tailored, executive-grade playbooks.

---

## Why This Exists

When you ask a standard LLM a nuanced workplace question (*"How do I lead a kickoff meeting as a dotted-line project lead?"*, *"How do I negotiate comp without triggering backlash?"*, *"How do I push back on an ego-sensitive VP?"*), it typically answers from blended averages—producing plausible but generic checklists that miss power dynamics, organizational hierarchy, and competing principles.

**Workplace Success Skills** solves this with three architectural mechanisms:

1. **Exact `StartLine-EndLine` Progressive Disclosure (Zero Context Bloat)**: Instead of stuffing 10,000+ lines into a prompt, each `SKILL.md` acts as a precision routing map carrying **verified 1-indexed line bounds** for every chapter and scenario. The agent reads only the routing index first, then pulls exact chapter slices in parallel via `read_file(Path, StartLine, EndLine)`.
2. **Mandatory 5+ Cross-Book Synthesis Protocol (No Copy-Pasting Allowed)**:
   - Every workplace question requires reading and synthesizing **at least 5 distinct reference principles** (ideally spanning **3+ books across different generations**; in `china-workplace-success`, at least 1-2 principles must come from the Chinese classics).
   - **Strictly forbids copy-pasting** checklists or canned scripts from references. The agent must diagnose the user's exact **Scenario x Power Angle x Counterpart x Core Goal x Organizational Culture**, explicitly reconcile tensions between principles (e.g., Dalio's *radical truth* vs. Carnegie's *face-saving*), and compose custom action sequences, bespoke scripts, and guardrails—closing with a transparent source-and-trade-off attribution block.
3. **Deterministic CLI Verification & Full-Text Search**: Both skills ship with a zero-dependency Python 3 script (`scripts/index_lines.py`) supporting `--verify` (validating 436 English / 616 Chinese exact line ranges and size limits) and `--query "<keyword>"` for instant full-text lookup across all units.

---

## Two Skills at a Glance

| Skill | Directory | Language | Coverage | Verified Units & Lines | Core Operating Rule |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **`workplace-success`** | [`skills/workplace-success/`](./skills/workplace-success/SKILL.md) | 100% English (`CJK=0`) | **12 American classics** across 4 generations (1936-2021) | **213 units** / 8,216 ref lines (`SKILL.md`: 331 lines, 39.6 KB, single-read zero truncation; 436 verified line bounds) | Read & synthesize **>= 5 cross-book principles** per question; never copy-paste; re-create for international English workplace norms (Slack/Teams/QBR/OKRs) |
| **`china-workplace-success`** | [`skills/china-workplace-success/`](./skills/china-workplace-success/SKILL.md) | Simplified Chinese | **12 American classics + 2 Chinese workplace classics** (*Chengshi*《成事》+ *Methods of Communication*《沟通的方法》) | **253 units** / 10,268 ref lines (`SKILL.md`: 439 lines with built-in jump hint `L335-L439`; 616 verified line bounds) | Read & synthesize **>= 5 principles** including **>= 1-2 from Chinese classics**; explicitly reconcile Western frameworks with Chinese power distance, face, and organizational norms |

Every single chapter/unit in both libraries follows a unified **7-module tactical schema**:
`Core Principle` -> `Primary Scenarios (7 Core Scenarios)` -> `Power Angle (Upper/Lower/Both)` -> `Counterparts (5 Groups)` -> `Core Goals` -> `Actionable Playbook & Methodology (Framework + Step 1-3 + Ready-to-Use Scripts & Checklists)` -> `Pitfalls & Guardrails`.

---

## Real-World Case Study: Before vs. After

To see the difference between a vanilla LLM answer and an agent equipped with these skills, compare the **real, unedited outputs** to the exact same workplace question below.

![Case Study: Dotted-Line Project Lead Kickoff — Query, Before vs. After](./assets/case-study-en.svg)

### Key Dimensions Comparison

| Dimension | Before (Vanilla LLM) | After (With Workplace Success Skill) |
| :--- | :--- | :--- |
| **Strategic Framing** | Generic kickoff advice ("align 3 things") | Reframes kickoff as a **one-time low-cost authorization & commitment signing window** backed by the 3 true sources of dotted-line power; shifts **70% of the work to the 48 hours pre-meeting** |
| **Hidden Power Map** | Only mentions talking to resource managers | Explicitly maps **formal org chart vs. informal veto holders** and brings invisible decision-makers into public alignment |
| **Sponsor Alignment** | Abstract ("align 3 sentences") | Provides a **word-for-word executive script** locking priority, scheduling/escalation rights, and reciprocal accountability |
| **Stakeholder Buy-In** | Wait until the meeting to surface conflicts | **Pre-meeting 1-on-1s using 4-Box Incentive Audit + 70/30 co-creation draft** (`[TBD by XX]` slots) to convert likely critics into co-owners |
| **Meeting Choreography** | Flat list of tips | **Strict 60-minute, 5-stage timebox** preventing premature solutioning, banning dual ownership, and using direct named asks + silent-stakeholder handling |
| **Cultural Tension Handling** | Generic ("threaten escalation") | Explicitly resolves **Dalio's devil's advocate vs. Carnegie's face-saving**—replacing public ambush challenges with Plan B risk framing |
| **Post-Meeting Lock-In** | "Send recap within 24h" | **2-hour structured recap with 5 enforceable blocks**, including explicit out-of-scope, **opt-out default execution clause**, and 24h pre-delay escalation trigger |
| **Execution Hygiene & Edge Cases** | Stops at the meeting recap | Adds **30-day momentum cadence**, **5 hard red lines** (with live pushback script against authority-free accountability), **3 scenario variations**, and full **18-slice / 8-book principle attribution** |

<details>
<summary><strong>Click to expand full unedited Before vs. After transcript &amp; copy-ready scripts (Question + Before + After + 18-Slice / 8-Book Attribution)</strong></summary>

### The Question

> **As a dotted-line project leader, what should I do in this project kickoff meeting?**

---

### Before (Vanilla LLM — Without Skill)

For a dotted-line leader running a kickoff meeting, the core goal is not to "explain the project clearly"—it is to lock down three things that have no default answers on the spot: **your decision boundaries, others' commitment of effort, and what counts as success**. If these three remain undefined, no matter how lively the meeting feels, everything will eventually fall back onto your shoulders alone.

Here is how I would handle it:

**Secure real authorization before the meeting, not during it.** Talk to the managers who actually control key resources (not your own boss, but the people who can approve headcount and time) and align on three sentences: what falls within my authority to decide, when I must escalate to you, and what signal you will send to the team. Have them appear for the opening 5 minutes of the kickoff and say one sentence—"Alex is driving this end-to-end"—which is the cheapest form of authorization available. Asking for authority in the room is already too late.

**State clearly what authority you hold—don't make the team guess.** Spell it out directly: these categories of decisions I make myself, these I align on before deciding, and these must be escalated—and to whom. The most common failure mode of dotted-line leaders is assuming they hold authority, only to discover nobody recognizes it once conflict erupts.

**Make everyone's commitment cost visible and verifiable.** What teams resent most is "yet another project eating into my time." So name names explicitly: who, how much weekly bandwidth, what gets delivered by when, and who yields when schedules collide. A dotted-line leader's most potent sentence is *"If you miss delivery, I will escalate—and I actually mean it."* Therefore, the escalation path must be stated clearly and followed through every single time.

**Write success criteria in sentences both sides can verify.** Not "do a good job," but "by Date X, Metric Y reaches Z, and Person W signs off as complete." Most dotted-line projects die from "everyone felt it was roughly good enough."

**Put known flashpoints on the table.** Resource collisions, priority conflicts, and historical cross-team friction—the kickoff is the one moment when everyone is in the room with zero sunk cost invested yet. Miss this window, and you will be reduced to pushing uphill in endless 1-on-1s.

**What NOT to do:** Don't dig into solution details during the kickoff (save that for follow-up working sessions); don't let the sponsor speak and walk out without locking expectations; don't adjourn without explicit owners and dates.

**Send meeting notes within 24 hours**, listing owners and dates line by line and CC'ing every stakeholder's manager. A dotted-line leader expands influence through written trails—in a matrix organization, verbal consensus does not exist.

---

### After (With Skill — Synthesizing 18 Verified Slices Across 8 Books)

A dotted-line leader's power comes from exactly three sources: **visible sponsor backing, written consensus, and tangible value you can trade**. The kickoff meeting is the single window where you can secure all three at low cost—once people leave the room, each one costs ten times as much to win. Therefore, stop running the kickoff as an informational "project presentation"; run it as an **authorization and commitment signing ceremony**. The 48 hours before the meeting determine 70% of the outcome.

#### Before the Meeting: Turn It Into a "Confirmation Meeting," Not a "Debate"

1. **Map both the formal and informal power charts.** On paper you are leading the project, but who actually controls each module's roadmap, headcount, and priority? Usually it is each functional manager—plus one uncredited influencer whose single remark can make or break consensus. Before the kickoff, pull these people into the "public authorization" loop: either put the invisible decider on the hook as a named owner, or have them explicitly state *"I'm backing this piece"* in front of the sponsor. If you trust only the org chart, you will hit thin air the day after kickoff.

2. **Lock three things privately with your sponsor—waiting until the meeting is too late.** (1) Who arbitrates when this project collides with team members' day jobs; (2) what exact authority you hold (scheduling coordination, decision rights within defined thresholds, escalation lane); and (3) which exact lines the sponsor will deliver live in the kickoff. **Get their talking points confirmed before you walk in.**

   > *"Boss, I'm ready to put my name on delivering this outcome. For me to be truly accountable for execution, I need three things from you: first, state openly at kickoff that 'this project outranks default quarterly backlogs and I will arbitrate any priority collision'; second, grant me scheduling coordination rights and a direct escalation path; third, if we miss Metric X in three months, hold me to Review Standard Y. With those three locked in, I'll own execution end-to-end."*

3. **Run 1-on-1 pre-wires with 3-5 key stakeholders.** Spend three minutes per person mapping their four-box incentive grid: what drives their performance review, what blame they fear most, what helping you costs them, and what their own manager is pressuring them on. Then send a **70% draft** containing 2-3 explicit **`[TBD by <Name>]`** slots asking for their input. This converts your sharpest potential critics into co-authors—once in the room, they will defend their section rather than tear the plan apart.

4. **Put exactly one terminal deliverable on the calendar invite:** *"Sole output of this kickoff: lock V1 scope + a single owner per module + Milestone 1 date."* A kickoff without a single binary deliverable always dissolves into circular talk.

5. **Run a private failure pre-mortem first.** Ask yourself: *if this project dies six months from now, what are the top three causes?* (For dotted-line projects, the classic killers are: priority crushed by day jobs, cross-team handoffs with no tie-breaker, and mismatched metric definitions.) Bring those three into the room framed as an upfront **"Risk Register,"** not as objections.

#### During the Meeting: Strict 60-Minute Timebox, 5 Non-Skippable Stages

- **0-8 min — Let the sponsor open.** Have them deliver three crisp points: why this matters, its priority rank, and that they arbitrate conflicts. This is the single most valuable minute of the hour—your entire borrowed authority flows from it. If the sponsor cannot attend (common in practice), open with *"Let me recap the three directives VP X locked in with me"* and secure their written sign-off afterward.
- **8-20 min — Align strictly on goals and success criteria; ban solution talk.** Reduce success to one verifiable sentence: who, by when, moves which metric to what number. Misaligned metric definitions are the #1 silent killer of dotted-line projects.
- **20-35 min — Surface problems and risks; do not jump to fixes.** Put your three pre-mortem failure modes on the screen and invite additions. Whenever someone jumps straight into solutions, park it calmly: *"Great point—let's put that on the whiteboard and come back once we've locked the root risks."*
- **35-50 min — Lock scope and single-point ownership (the hard work).** Every deliverable gets **one and only one owner**—**never accept "A and B jointly."** Never ask *"Who wants to take this?"*; point and name directly: *"For the API spec, @Alex, can you take sole ownership and deliver by Thursday 6:00 PM?"* One person, one deliverable, one timestamp—otherwise diffusion of responsibility takes over.
- **50-60 min — Read-back and commitment lock.** Ask each owner to restate their deliverable and deadline in their own words. Call directly on key stakeholders who stayed quiet to surface reservations. In high-hierarchy cultures, silence often signals unspoken objection or waiting to read higher-ups—don't ignore it, yet don't corner them publicly; follow up 1-on-1 right after to uncover their real concern.

**One crucial trade-off to decide upfront:** **Do NOT play an aggressive, public "devil's advocate" at a kickoff.** Dotted-line status + first meeting + hierarchical culture means public confrontation will get *you* voted off the island first. Reframe risks as protective contingencies: *"I'm not saying this plan won't work—I want to agree upfront on our Plan B if Assumption X doesn't hold."*

#### Within 2 Hours After the Meeting: This Recap Is Your Real Authority

Post a structured recap in the main project channel, CC'ing the sponsor and every functional manager, containing **five mandatory blocks**:

- **Locked Decisions + Explicit Out-of-Scope List** (kills scope creep early)
- **Action Ledger**: `Deliverable | Single Owner | Acceptance Criteria | Deadline`
- **Open Disagreements**: exact unresolved issue + who arbitrates + by when
- **Opt-Out Default Clause**: *"Unless written objections are raised by tomorrow at 12:00 PM, we will proceed as documented above."*
- **Pre-Delay Escalation Trigger**: *"If delivery risk emerges 24 hours before any deadline, please flag it in this channel tagging me and Exec X immediately."*

This transforms the dynamic from *"I'm asking you for a favor"* into *"This is what we all formally signed off on."*

#### Keep Momentum Alive Over the First 30 Days

Lock a recurring **biweekly 30-minute sync + 1-page Red/Yellow/Green dashboard**, routing exceptions straight into an Issue Log instead of spinning up ad-hoc group chats. Scope **Milestone 1 small enough to be a guaranteed win** (visible output within two weeks) to establish early credibility that *"this project ships on time."* List yourself explicitly as **Project Lead** in the charter, and highlight the specific decisions and metrics you drove in weekly executive updates—stop hiding solely behind *"the team."*

#### Five Hard Red Lines for Dotted-Line Leaders

1. **Never accept accountability without matching authority.** If new KPIs get dropped on you mid-meeting, claim the matching authority publicly on the spot: *"I'll take ownership of this target. To be genuinely accountable for delivery, let's confirm three things right now: can I coordinate schedules directly across squads, who arbitrates priority deadlocks, and who backfills resource gaps?"* That is not dodging responsibility—it is matching authority to accountability so you don't end up as the designated scapegoat.
2. **Never accept shared ownership.** *"Alex and Sam co-own this"* means nobody owns it.
3. **Never drop a 100% finalized plan into a group chat as a decree.** Leave 30% co-creation space, or you plant *"that's your project, not ours"* on Day 1.
4. **Never use `@Sponsor` escalation as a routine threat.** Nudge privately 1-on-1 first; escalate publicly only when an explicit pre-agreed red line is crossed.
5. **Never let your sponsor appear only once.** Bring them back visibly at Milestone 1 and at the first slippage—that is how dotted-line authority gets renewed.

#### Three Common Scenario Variations

- **With External Partners / Clients**: Verify who holds actual sign-off authority inside the counterparty before kickoff; write acceptance criteria and change-order rules directly into the recap. External counterparties don't run on *"let's sync again later"*—they respond to explicit commitments and written change control.
- **Purely Internal Cross-Team With No Executive Sponsor**: Downgrade the "kickoff" into a working **co-creation workshop**; ship two small proof-of-value loops first to earn formal charter backing—forcing a grand kickoff without a sponsor reads as theater.
- **Executive-Mandated Urgent Crash Project**: Skip pre-meeting co-creation, but lock two extra guardrails immediately—**an explicit cut list (what stops)** and a **stop-loss threshold**—otherwise you inherit double blame for both "missing the goal" and "failing to rally support."

---

**Principles Synthesized & Trade-offs** *(18 exact slices actually read and synthesized across 8 books)*

- **Drucker, *The Effective Executive* (Ch. 1 / Ch. 2 / Ch. 7)**: Outside-in outcome calibration anchors the success criteria; meeting pruning and consolidated time shape the post-kickoff cadence (biweekly sync + 1-pager) rather than the kickoff itself; structured dissent is retained but reframed gently.
- **Dalio, *Principles* (Life Ch. 2 / Work Ch. 4, 6, 7, 16)**: Stage-gated 5-step agenda + closing read-back + single Responsible Party (RP) + explicit escalation tie-breaker form the core meeting flow; corporate governance boundaries translate in a matrix setting into pre-locked decision rights and escalation lanes with the sponsor.
- **Cialdini, *Influence* (Ch. 4 / Ch. 7)**: Named single-point asks beat bystander diffusion; verbal read-back + written public trail + opt-out default anchor the 2-hour recap.
- **Naval Ravikant, *The Almanack of Naval Ravikant* (1.4)**: Embracing real-name DRI accountability paired with Naval's explicit warning—only take accountability where you hold matching leverage/control (the foundation of Red Line #1).
- **Carnegie, *How to Win Friends and Influence People* (Ch. 16 / Ch. 17)**: 70/30 co-creation + 4-Box Incentive Audit power the pre-meeting 1-on-1s.
- **Covey, *The 7 Habits of Highly Effective People* (Ch. 4 / Ch. 7)**: Begin with the End in Mind (1-page DoD) and "no involvement, no commitment" shape the single-outcome invite; dual-KPI Win/Win accounting connects functional managers' incentives.
- **Sandberg, *Lean In* (Ch. 2) / Clear, *Atomic Habits* (Ch. 17) / Mandino, *The Greatest Salesman in the World* (Ch. 6)**: Claiming the main seat and early voice, 5-element public micro-contracts with escalation triggers, and the 3x1 authorization charter (resources + red lines + aligned accountability).
- **Core Tension Trade-offs**: **Dalio's radical truth & public devil's advocate vs. Carnegie's face-saving**—under the constraints of *dotted-line status + first meeting + hierarchical culture*, Carnegie's wrapper governs Dalio's substance (surfacing risks as pre-mortem contingencies rather than public confrontation). **Covey's co-creation vs. speed**—pre-meeting 1-on-1s carry upfront time cost, but determine whether key peers support or sabotage you in the room, so they are kept non-negotiable.

</details>

---

## Complete Library: 14 Classics Covered

### 12 American Classics (Included in Both `workplace-success` [EN] & `china-workplace-success` [ZH])

| # | Generation | Book | Author | Units | English Reference | Chinese Reference |
| :-: | :-: | :--- | :--- | :-: | :--- | :--- |
| 01 | G1 | *How to Win Friends and Influence People* | Dale Carnegie | 30 | [`stage1/01_how_to_win_friends.md`](./skills/workplace-success/references/stage1/01_how_to_win_friends.md) | [`stage1/01_how_to_win_friends.md`](./skills/china-workplace-success/references/stage1/01_how_to_win_friends.md) |
| 02 | G1 | *Think and Grow Rich* | Napoleon Hill | 16 | [`stage1/02_think_and_grow_rich.md`](./skills/workplace-success/references/stage1/02_think_and_grow_rich.md) | [`stage1/02_think_and_grow_rich.md`](./skills/china-workplace-success/references/stage1/02_think_and_grow_rich.md) |
| 03 | G1 | *The Greatest Salesman in the World* | Og Mandino | 18 | [`stage1/03_greatest_salesman.md`](./skills/workplace-success/references/stage1/03_greatest_salesman.md) | [`stage1/03_greatest_salesman.md`](./skills/china-workplace-success/references/stage1/03_greatest_salesman.md) |
| 04 | G2 | *The Effective Executive* | Peter F. Drucker | 8 | [`stage2/04_effective_executive.md`](./skills/workplace-success/references/stage2/04_effective_executive.md) | [`stage2/04_effective_executive.md`](./skills/china-workplace-success/references/stage2/04_effective_executive.md) |
| 05 | G2 | *The 7 Habits of Highly Effective People* | Stephen R. Covey | 13 | [`stage2/05_seven_habits.md`](./skills/workplace-success/references/stage2/05_seven_habits.md) | [`stage2/05_seven_habits.md`](./skills/china-workplace-success/references/stage2/05_seven_habits.md) |
| 06 | G2 | *Influence: The Psychology of Persuasion* (2021) | Robert B. Cialdini | 9 | [`stage2/06_influence.md`](./skills/workplace-success/references/stage2/06_influence.md) | [`stage2/06_influence.md`](./skills/china-workplace-success/references/stage2/06_influence.md) |
| 07 | G3 | *Mindset: The New Psychology of Success* | Carol S. Dweck | 8 | [`stage3/07_mindset.md`](./skills/workplace-success/references/stage3/07_mindset.md) | [`stage3/07_mindset.md`](./skills/china-workplace-success/references/stage3/07_mindset.md) |
| 08 | G3 | *Deep Work* | Cal Newport | 9 | [`stage3/08_deep_work.md`](./skills/workplace-success/references/stage3/08_deep_work.md) | [`stage3/08_deep_work.md`](./skills/china-workplace-success/references/stage3/08_deep_work.md) |
| 09 | G3 | *Atomic Habits* | James Clear | 22 | [`stage3/09_atomic_habits.md`](./skills/workplace-success/references/stage3/09_atomic_habits.md) | [`stage3/09_atomic_habits.md`](./skills/china-workplace-success/references/stage3/09_atomic_habits.md) |
| 10 | G4 | *Lean In* | Sheryl Sandberg | 12 | [`stage4/10_lean_in.md`](./skills/workplace-success/references/stage4/10_lean_in.md) | [`stage4/10_lean_in.md`](./skills/china-workplace-success/references/stage4/10_lean_in.md) |
| 11 | G4 | *Principles: Life and Work* | Ray Dalio | 29 | [`stage4/11_principles.md`](./skills/workplace-success/references/stage4/11_principles.md) | [`stage4/11_principles.md`](./skills/china-workplace-success/references/stage4/11_principles.md) |
| 12 | G4 | *The Almanack of Naval Ravikant* | Eric Jorgenson / Naval Ravikant | 39 | [`stage4/12_naval_almanack.md`](./skills/workplace-success/references/stage4/12_naval_almanack.md) | [`stage4/12_naval_almanack.md`](./skills/china-workplace-success/references/stage4/12_naval_almanack.md) |

### 2 Chinese Workplace Classics (Appended Exclusively in `china-workplace-success`)

| # | Focus | Book | Author | Units | Reference |
| :-: | :--- | :--- | :--- | :-: | :--- |
| 13 | Chinese Execution & Political Resilience | *Chengshi*《成事》(*Feng Tang on Zeng Guofan*) | Feng Tang / Zeng Guofan | 16 | [`china/13_chengshi.md`](./skills/china-workplace-success/references/china/13_chengshi.md) |
| 14 | Micro-Communication & High-EQ Scripts | *Methods of Communication*《沟通的方法》 | Tuo Buhua | 24 | [`china/14_goutong_de_fangfa.md`](./skills/china-workplace-success/references/china/14_goutong_de_fangfa.md) |

---

## Installation & Usage

### 1. Clone the Repository

```bash
git clone https://github.com/HanZijie/workplace-success-skills.git
cd workplace-success-skills
```

### 2. Install Into Your Agent Environment

**For Google Antigravity (Global Skills):**

```bash
mkdir -p ~/.gemini/config/skills
cp -R skills/workplace-success ~/.gemini/config/skills/
cp -R skills/china-workplace-success ~/.gemini/config/skills/
```

**For Generic Agent Skills / Project-Level `.agents/skills/` (Antigravity, Claude Code, Codex, etc.):**

```bash
mkdir -p .agents/skills
cp -R skills/workplace-success .agents/skills/
cp -R skills/china-workplace-success .agents/skills/
```

*(Install only the English skill, only the Chinese skill, or both—they are completely self-contained.)*

### 3. Triggering in Conversation

Once installed, simply ask your agent real workplace questions in English or Chinese—for example:
- *"I'm a Staff Engineer stepping into a cross-team deadlock where another director is quietly blocking our Q3 launch. How should I handle Monday's sync?"*
- *"I just got promoted to Engineering Manager overseeing former peers. Give me a first-30-days playbook."*
- *"My manager keeps verbally promising a promotion while piling on unplanned urgent asks. How do I reset expectations without sounding uncooperative?"*

---

## Verification & Search CLI

Both skills include a self-contained Python 3 CLI (`scripts/index_lines.py`) with zero external dependencies:

```bash
# Verify 100% line-range accuracy, coverage, size limits, and CJK=0 compliance
python3 skills/workplace-success/scripts/index_lines.py --verify
python3 skills/china-workplace-success/scripts/index_lines.py --verify

# Full-text keyword search returning exact file:Lstart-Lend slices
python3 skills/workplace-success/scripts/index_lines.py --query "blame" --limit 10
python3 skills/china-workplace-success/scripts/index_lines.py --query "KPI" --origin china --limit 10

# Dump complete structured line index as JSON
python3 skills/workplace-success/scripts/index_lines.py --json
```

---

## Repository Structure

```text
workplace-success-skills/
├── README.md                                  # English overview & visual Before/After case study
├── README.zh-CN.md                            # Simplified Chinese overview & original case study
├── LICENSE                                    # MIT License
├── .gitignore
├── assets/
│   ├── case-study-en.svg                      # English Query / Before / After visual infographic
│   └── case-study-zh.svg                      # Chinese Query / Before / After visual infographic
└── skills/
    ├── workplace-success/                     # 100% English Skill (12 US classics, 213 units)
    │   ├── SKILL.md                           # Routing index & mandatory synthesis protocol (331 lines, 39.6 KB)
    │   ├── scripts/index_lines.py             # Line verifier & full-text search CLI
    │   └── references/
    │       ├── README.md                      # Cross-12-book master synthesis matrices
    │       └── stage1..4/                     # 12 English executive playbooks (8,216 lines)
    └── china-workplace-success/               # Chinese Skill (12 US + 2 Chinese classics, 253 units)
        ├── SKILL.md                           # Append-only index + China blocks D-F (439 lines)
        ├── scripts/index_lines.py             # 14-book verifier & origin-filtered search CLI
        └── references/
            ├── README.md                      # Cross-14-book master matrices + China pain points
            ├── stage1..4/                     # 12 Chinese localized US playbooks (8,314 lines)
            └── china/                         # 2 Chinese workplace classics (1,954 lines)
```

---

## License

Released under the [MIT License](./LICENSE). Original book ideas and frameworks belong to their respective authors; this repository contains original analytical teardowns, structured indexing scripts, and operational agent skills for educational and practical coaching use.
