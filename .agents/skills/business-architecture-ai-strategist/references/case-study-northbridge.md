# Worked Example: Northbridge Mutual (fictional insurer)

## Part 1: Course case

**Context:** fictional insurer with 9,000 staff in 4 countries, formed by three mergers in six years.

**Challenge:** 3 policy-admin platforms, duplicate claims processes, an 18-day claim cycle, and IT spend not linked to strategy.

**Approach:** BMM to set goals; L1–L2 capability map and heat map; mapped "Settle Claim"; moved to a **coordination** operating model.

**Artefacts on a 3-year capability-based roadmap:**

| Year | Theme | Artefacts and initiatives |
|---|---|---|
| 1 | Foundation | Capability map, heat map, stakeholder grid, BA review board |
| 2 | Consolidate | Single claims platform; shared customer and policy data hub |
| 3 | Optimise | Digital photo claims, rules engine, KPI dashboard per capability |

**Outcomes after 3 years:** claim cycle time −50% (18 → 9 days); policy-admin platforms 3 → 1; IT run cost −22%; 85% of IT spend traced to goals (was 35%).

**Lessons learned:** start with L1–L2 and one value stream; business owners must own the heat-map scores.

## Part 2: AI extension (illustrating this skill)

In Year 2, Northbridge's board asks, "where should we use AI?". Business units have 14 AI pilots between them, three of which are document summarisers.

**Step 1 (BMM):** Goal "Improve the claims experience"; objective "cycle time 18 → 9 days by end-2027". AI appears as a tactic under the strategy "Digitise claims end to end": "AI-assisted FNOL intake" and "AI triage with handler decision". Directive: "Handlers decide any claim denial or fraud referral." Influencer: EU AI Act; Assessment: "Strength: 12 years of claims history; Weakness: scanned documents not indexed."

**Step 2 (operating model):** coordination. AI implication: build shared AI services (document extraction, customer-360 insights) on the shared customer and policy data hub, exposed by API; hub-and-spoke AI CoE; units keep their own claims processes.

**Step 4 (heat map with AI lens, extract):**

| Capability | Imp | Perf | Risk | Action | AI suit. | Data ready | AI position |
|---|---|---|---|---|---|---|---|
| Claims Intake | 5 | 2 | 4 | Invest now + mitigate risk | 5 | 3 | Pursue now |
| Claims Assessment | 5 | 3 | 3 | Improve | 4 | 2 | Fix data first |
| Fraud Detection | 4 | 3 | 4 | Improve + mitigate risk | 4 | 4 | Pursue now (Tier 1: human decides referral) |
| Billing | 2 | 2 | 2 | Tolerate | 3 | 4 | Opportunistic (embedded SaaS AI) |
| Underwriting | 5 | 4 | 3 | Maintain | 4 | 3 | Pursue now, but held: capability is Maintain and no objective needs it this cycle |

**Step 6 (traceability):** of the 14 pilots, 5 traced to an objective and an invest/improve capability; 3 duplicate summarisers were merged into one shared extraction service; 6 were stopped or moved to "opportunistic". AI spend traced to goals rose from about 30% to 90%.

**Step 7 (governance):** AI requests go through the BA review board; each AI-augmented capability has an accountable owner; benefits are reported against the 18-day baseline every quarter.

## Self-check answers

**Q1. Units sell different products to the same customers. Which operating model fits?**
Coordination: high integration (shared customers), low standardisation (different products and processes). Focus on integrated customer data, a single customer view and APIs. For AI, shared customer data products and reusable AI services.

**Q2. A capability is red on performance but low on importance. Invest now?**
Generally no. Tolerate it: contain the risk, keep it running at minimum cost, and consider commodity SaaS or outsourcing. Investment goes first to high-importance, poor-performance capabilities that move objectives. The exception is when risk is high (e.g. a regulatory breach): fund the minimum needed to bring risk within appetite, not a transformation. Don't put a bespoke AI programme there; embedded AI in a commodity product may be fine.

**Q3. Two signs a capability map is really the org chart in disguise.**
Any two of: capabilities named after departments or teams ("Claims Contact Centre", "Finance Dept"); the same capability appearing under several units (duplicates like "Customer Mgmt" under both Sales and Service); the map changes whenever there's a reorganisation; L1 boxes match the divisions one-to-one; a capability's boundary matches a manager's span of control rather than an outcome.

**Q4. Which BMM element is "reduce claim cycle time to 9 days by 2027"?**
An objective: a measurable, time-bound end that quantifies the goal.
