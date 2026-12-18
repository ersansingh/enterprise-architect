# Worked Example: Astra Mutual Insurance (fictional)

## Part 1: Course case

**Context:** fictional mid-size insurer, 8,000 staff, 620 applications after two acquisitions.

**Challenge:** 300+ point-to-point links, 9-month product launches, rising run costs.

**Approach:**
1. Inventory and TIME scoring of all 620 apps in 10 weeks.
2. Strangler Fig to carve claims out of the policy monolith.
3. API-first contracts plus a Kafka event backbone.
4. SaaS-first policy with weighted vendor scorecards.
5. Debt ratio per app reviewed every quarter.

**Before → after:** tangled point-to-point links → channels, API gateway, event backbone, core SaaS and data on a layered API and event backbone.

**Artefacts produced:** app inventory, TIME heatmap, target state, roadmap, API catalogue, vendor scorecards.

**Outcomes (3 years):** applications −34% (620 → 410); annual run cost −22%; integration links 300+ → 90; product launch time 9 → 4 months.

**Lessons learned:** retirement needs funding and an owner; fix inventory data quality first; sponsor-backed decisions stick.

## Part 2: AI extension (illustrating this skill)

During the inventory, Astra found **23 AI-related items**: 4 bespoke AI services, 6 AI SaaS subscriptions bought by departments, 11 embedded AI features in existing SaaS (7 enabled by default), and 2 agents built by a digital team with broad CRM credentials.

| Finding | Decision |
|---|---|
| 3 document summarisers in Claims, Underwriting and Legal, each calling a provider directly | **Migrate/consolidate**: one extraction and summarisation service behind a new LLM gateway; 2 retired |
| Claims triage model: high value, no evaluation since launch, pinned model deprecated in 4 months | **Migrate (refactor)**: build an evaluation set, route through the gateway, migrate model with re-evaluation; Tier 1 human oversight confirmed |
| 4 AI SaaS with unknown training-on-data terms | 2 **repurchased** under enterprise terms; 2 **eliminated** |
| Embedded CRM copilot enabled for all users | **Tolerate** with controls: enabled for service teams only; registered; data terms reviewed |
| 2 agents with broad CRM write access | **Migrate**: tools re-exposed as process APIs with least-privilege scopes and approval for updates |

AI outcomes after 12 months (illustrative): direct provider integrations 9 → 0; AI SaaS spend −30%; 100% of AI items registered with owner and tier; claims triage evaluated on every release.

## Self-check answers

**Q1. A 15-year-old core policy system: high business value, poor technical fit.**
**Migrate** (modernise). Options: replatform (if the code is sound but the platform is not), refactor or re-architect incrementally via Strangler Fig (if it is differentiating and must change quickly), or repurchase a SaaS policy platform (if policy admin is commodity for you). Choose by differentiation, cost, risk and the team's capacity. Keep it running while carving out, and fund the final retirement.

**Q2. A 12-person team wants to split a stable monolith into 40 microservices. What would you ask first?**
What problem are we solving: release independence, scaling, team autonomy? Are the bounded contexts clear? Can 12 people own 40 services (on-call, upgrades, data consistency)? Is DevOps maturity there: CI/CD, containers, observability? Which parts scale or change differently? Likely answer: move to a modular monolith first, and extract a few services along clear bounded contexts where there is a proven need, to avoid a distributed monolith.

**Q3. Two SaaS vendors score 3.65 and 3.80; stakeholders prefer the lower one's features.**
The scores are close, so check sensitivity: if small weight changes flip the result, don't decide on arithmetic alone. Weights were agreed before scoring, so don't change them now. Vendor B wins on security, integration and exit terms, which are hard to fix later, while feature gaps can often be closed by configuration, the vendor roadmap or APIs. Test the critical feature gaps in a proof of concept, quantify their business impact, and record the decision and rationale. If features truly matter more, that should have been reflected in the agreed weights. Re-open the weights openly with the decision makers, not quietly.
