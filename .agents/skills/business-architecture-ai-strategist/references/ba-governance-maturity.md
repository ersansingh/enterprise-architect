# BA Governance, Stakeholders, Maturity and Pitfalls

## 1. Common pitfalls and fixes

| Pitfall | Why it hurts | Fix / best practice |
|---|---|---|
| Capability map mirrors the org chart | Breaks with every reorganisation; hides duplicates across units | Model what the business does, independent of who does it |
| Mixing capabilities, processes and systems | The map becomes inconsistent and impossible to analyse | Capabilities are nouns (what); processes are verbs (how); list systems separately |
| Boiling the ocean: L4 detail everywhere | Months of modelling before any decision is supported | Model L1–L2 fully; go deeper only where change is planned |
| Heat maps based on opinion only | Scores are disputed and investment calls lose credibility | Agree scoring criteria; combine KPIs, incidents and cost with interviews |
| Business architecture as documentation | Artefacts go stale and investment boards ignore them | Link artefacts to portfolio funding and architecture review decisions |
| No business ownership | IT "owns" the business view, so leaders do not trust it | Name a business owner per capability; review scores quarterly |

**Rule of thumb:** if no decision used an artefact this quarter, simplify it or retire it.

AI-specific pitfalls:

| Pitfall | Why it hurts | Fix |
|---|---|---|
| Technology-first AI ("where can we use GenAI?") | Pilots with no business outcome; none scale | Start from heat-map gaps and objectives; AI is a means |
| AI as a capability on the map | Hides which business capability changes | AI augments business capabilities; technology capabilities sit under Supporting |
| No baseline | Benefits can never be proven | Measure the KPI before the pilot |
| Duplicate AI pilots across units | Wasted spend; inconsistent risk | Map every AI request to a capability; reuse per operating model |
| Decision rights unclear | Accountability gaps; regulatory exposure | Decision-rights matrix per AI-touched decision |
| Business rules buried in prompts | Policy changes need engineers; no audit | Thresholds and rules as business-owned directives, versioned |

## 2. Stakeholder power / interest grid

| | Low interest | High interest |
|---|---|---|
| **High power** | **Keep satisfied**: CFO, Chief Risk Officer, regulators | **Manage closely**: CEO and exec team, BU heads, CIO |
| **Low power** | **Monitor**: wider staff, suppliers | **Keep informed**: process owners, PMO, domain architects |

For AI programmes, also place the DPO or privacy lead, the model risk or validation function, works councils or unions where workforce changes, frontline staff whose work changes, and customer advocates. Interest in AI often rises sharply after an incident, so revisit the grid each quarter.

**RACI for artefacts:** capability owner (A), business architect (R), domain architects (C), PMO and delivery (I).

## 3. Business architecture maturity model

| Level | Name | Description |
|---|---|---|
| 1 | Initial | Ad hoc models per project; no shared capability map |
| 2 | Developing | An L1–L2 capability map exists; used by a few architects |
| 3 | Defined | Standard artefacts, owners and review cadence agreed |
| 4 | Managed | Heat maps and roadmaps drive portfolio funding |
| 5 | Optimised | Outcomes measured; BA embedded in strategy cycles |

**Realistic target for a new practice: level 3 within 12–18 months.**

## 4. Governance checklist

- [ ] A BA review board meets monthly with business and IT members.
- [ ] Every L1/L2 capability has a named business owner.
- [ ] Artefacts carry an owner, version and review date.
- [ ] Investment requests must map to goals and capabilities.
- [ ] Decision rights are clear: who approves, who is consulted.
- [ ] KPIs tracked, e.g. % of spend mapped to capabilities.

AI additions:
- [ ] AI requests use the same capability-mapped intake; no separate "AI budget" bypasses it.
- [ ] Every AI-augmented capability has an accountable business owner for AI outcomes and risk.
- [ ] The AI register links each AI system to capability, value-stream stage, objective and risk tier.
- [ ] AI benefits are reported against the baseline at each planning cycle; kill criteria are reviewed.
- [ ] AI policies and business rules are owned by the business and reviewed with risk and compliance.

## 5. BA KPIs

| KPI | Definition |
|---|---|
| % of spend traced to goals | Initiative spend mapped to an objective and capability ÷ total change spend |
| % capabilities with owner | L1/L2 capabilities with a named business owner |
| Heat-map currency | % of L2 scores reviewed in the last quarter with evidence |
| Duplicate applications per capability | Count of applications delivering the same L2 capability |
| Decisions supported | Number of investment or architecture decisions that used BA artefacts |
| AI alignment | % of AI initiatives traced to an objective with a measured baseline |
| AI benefit realisation | Realised vs planned KPI improvement for AI initiatives |
