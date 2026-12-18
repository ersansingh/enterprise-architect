# Capability Modelling, Heat Maps and the AI Capability Assessment

## Contents
1. Capability map structure and tiers
2. Naming rules and lint checks
3. Sample L1–L2 map (fictional insurer)
4. Capability-based planning cycle
5. Heat map: criteria, evidence, actions
6. AI capability assessment
7. Common errors

---

## 1. Capability map structure and tiers

- **L1**: broad areas (10–20 for most enterprises), e.g. Claims Mgmt.
- **L2**: the working level for heat maps and planning (5–10 per L1), e.g. Claims Intake.
- **L3**: only where change is planned, e.g. Claims Intake > First Notice of Loss Capture.
- **Tiers** (rows on the one-page map):
  - **Strategic**: direct and plan the enterprise (Strategic Planning, Portfolio Mgmt, Enterprise Risk, Compliance).
  - **Core**: deliver value to customers (Product Mgmt, Distribution, Policy Admin, Claims Mgmt).
  - **Supporting**: enable everything else (Finance, People, Technology).

Start from a reference (BIZBOK industry reference models, ACORD for insurance, BIAN for banking, APQC for cross-industry), then adapt names to the organisation's language. Don't invent from scratch, and don't copy blindly.

## 2. Naming rules and lint checks

Rules: **nouns that describe outcomes; stable for years; independent of org chart, process and system names.**

| Smell | Example | Fix |
|---|---|---|
| Verb (process, not capability) | "Settle claims" | "Claims Settlement" |
| Org unit | "Claims Contact Centre" | "Customer Contact Mgmt" (the unit performs it) |
| System | "Guidewire ClaimCenter", "CRM" | "Claims Case Mgmt"; list systems separately and map them |
| Project/initiative | "Photo Claims App" | An initiative that uplifts "Claims Intake" |
| Technology as capability | "AI", "GenAI Chatbot" | AI *augments* a business capability; it is not one. The exceptions are supporting capabilities like "AI Model Mgmt" or "Data Science" under Technology. |
| Duplicates | "Customer Mgmt" under Sales and Service | One capability, mapped to many units |

`scripts/ba_analyze.py` flags verbs, org and system words, AI-as-capability, duplicates, and L3+ outside change scope.

## 3. Sample L1–L2 capability map (fictional insurer)

| Tier | L1 → L2 |
|---|---|
| Strategic | Strategy & Planning → Strategic Planning, Portfolio Mgmt · Risk & Compliance → Enterprise Risk, Compliance |
| Core | Product Mgmt → Product Design, Pricing · Distribution → Broker Mgmt, Digital Sales · Policy Admin → Underwriting, Servicing · Claims Mgmt → Claims Intake, Settlement |
| Supporting | Finance → Accounting, Billing · People → Workforce, Talent · Technology → Data Mgmt, IT Operations |

## 4. Capability-based planning cycle

1. **Clarify strategy**: goals, objectives and KPIs.
2. **Define the target capability levels** needed.
3. **Assess gaps** with a capability heat map.
4. **Plan capability increments** and dependencies.
5. **Fund initiatives** that deliver the increments.
6. **Repeat**: measure outcomes and reassess each planning cycle.

AI plugs in at steps 2–4: the target level may need AI (e.g. "Claims Intake: 80% of simple claims registered digitally within 5 minutes"). The gap assessment includes AI suitability and data readiness. Increments sequence data and process prerequisites before AI.

## 5. Heat map: criteria, evidence, actions

Template:

| Capability (L2) | Importance | Performance | Risk | Action |
|---|---|---|---|---|
| Claims Intake | High | Poor | High | Invest now |
| Claims Assessment | High | Fair | Medium | Improve |
| Underwriting | High | Good | Low | Maintain |
| Broker Mgmt | Medium | Fair | Medium | Improve |
| Billing | Low | Poor | Low | Tolerate |

Legend: critical gap · watch · fit for purpose.

**Scoring rules:**
- Score each L2 capability 1–5 on agreed criteria, with its business owner.
- Back every score with data: KPIs, incidents, cost, complaints.
- High importance + red performance = invest first; feed the roadmap.

**Suggested criteria (agree them before scoring):**

| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| Importance | Commodity; no strategic link | Supports an objective | Differentiating; directly drives a top objective |
| Performance | Fails KPIs, frequent incidents, high cost/complaints | Meets most KPIs | Best in class; KPIs consistently met at efficient cost |
| Risk | Low regulatory/operational exposure | Moderate exposure | Severe regulatory, financial or reputational exposure |

**Action derivation (used by the script):**

| Condition | Action |
|---|---|
| Importance ≥ 4 and performance ≤ 2 | **Invest now** (critical gap) |
| Importance ≥ 3 and performance ≤ 3 | **Improve** |
| Performance ≥ 4 | **Maintain** |
| Importance ≤ 2 and performance ≤ 3 | **Tolerate** (contain risk; consider commodity SaaS or outsourcing) |
| Any action with risk ≥ 4 | Add **mitigate risk** (minimum spend to bring risk within appetite) |

Other useful heat maps: investment spend vs importance (finds over-funded commodity capabilities), application count per capability (finds duplication), and AI opportunity (§6).

## 6. AI capability assessment

For each L2 capability where AI is plausible, add:

| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| **AI suitability** (nature of the work) | Physical, relationship-led, rare judgement calls | Mixed; some repetitive information work | Information-heavy, high-volume, pattern- or language-based, clear success criteria |
| **Data readiness** | Data missing, siloed, poor quality, unclear rights | Data exists, partly catalogued, quality known | Owned, catalogued, good quality, lawful basis for AI use, history for evaluation |
| **AI risk tier** (provisional) | Tier 3 low: internal productivity | Tier 2: customer-facing / generative | Tier 1 high: consequential decisions about people (credit, claims denial, hiring, health) |

**Positioning (as computed by the script):**
- AI value = 0.4 × importance + 0.3 × (6 − performance) + 0.3 × AI suitability (1–5 scale).
- Feasibility = data readiness, optionally averaged with organisational AI readiness.
- **Pursue now**: value ≥ 3.5 and feasibility ≥ 3.
- **Fix data first**: value ≥ 3.5 and feasibility < 3. Fund the data increment, not the model.
- **Opportunistic**: value < 3.5 and feasibility ≥ 3. Use bought or embedded AI, or a platform capability; don't run a bespoke programme.
- **Defer**: value < 3.5 and feasibility < 3.

Tier 1 does not mean "don't". It means human decision rights, evaluation and governance are part of the scope and cost. Treat the position as an input to the value × feasibility prioritisation in `ai-business-architecture-practices.md`, not the final decision.

## 7. Common errors

- Capability map mirrors the org chart: breaks with every reorganisation and hides duplicates across units. Model what the business does, independent of who does it.
- Mixing capabilities, processes and systems: the map becomes inconsistent and impossible to analyse. Capabilities are nouns (what); processes are verbs (how); list systems separately.
- Boiling the ocean with L4 detail everywhere: months of modelling before any decision is supported. Model L1–L2 fully; go deeper only where change is planned.
- Heat maps based on opinion only: scores are disputed and investment calls lose credibility. Agree criteria; combine KPIs, incidents and cost with interviews.
- AI hype on the heat map: "AI opportunity" scored by enthusiasm. Score suitability and data readiness against criteria, with evidence.
