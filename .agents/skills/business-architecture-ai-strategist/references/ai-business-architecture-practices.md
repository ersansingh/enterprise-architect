# AI Best Practices through the Business Architecture Lens

What the business architect must make sure is decided before AI money is committed, and tracked after. Technical controls (evaluation harnesses, guardrails, LLMOps) belong to solution and EA work. This file covers the business decisions those controls depend on.

## Contents
1. Discover AI use cases from the capability map
2. Qualify each use case (the AI use-case card)
3. Prioritise: value × feasibility
4. Risk tiering (business view)
5. Baselines, benefits and kill criteria
6. Decision rights and human-in-the-loop
7. Workforce, change and literacy
8. AI operating model and reuse
9. AI policies as BMM directives
10. Data as a business asset
11. Buy, build or embed
12. Value realisation and governance cadence

---

## 1. Discover AI use cases from the capability map

Don't start with "where can we use AI?". Start with the heat map:
1. Take **invest-now** and **improve** capabilities that matter to objectives.
2. For each, ask what makes performance poor: volume, delay, error, cost, inconsistency, missing insight?
3. Only then ask whether AI can address that cause (see AI suitability in `capability-modeling.md` §6). Often the answer is process redesign, rules automation or data cleanup, not AI.
4. Walk the priority value streams stage by stage for AI insertion points (`value-streams-processes.md` §4).
5. Collect existing pilots and shadow AI and map each to a capability. Unmappable pilots are candidates to stop.

## 2. Qualify each use case: the AI use-case card

| Field | Content |
|---|---|
| Capability (L2) and value-stream stage | e.g. Claims Intake · Report Loss |
| Objective and KPI moved | e.g. cycle time 18 → 9 days; this use case targets −2 days |
| Baseline (measured, with source) | e.g. 2.1 days from FNOL to registration, Q3 data |
| Problem cause | e.g. manual keying of documents |
| AI pattern | assist / extract / classify / predict / generate / retrieve / act |
| Autonomy level | assist → recommend → act with approval → act autonomously |
| Decision owner | Role accountable for outcomes |
| Affected people | Customers, employees, third parties |
| Data needed and readiness | Sources, owner, quality, lawful basis |
| Provisional risk tier | Tier 0–3 with rationale |
| Value estimate (range) | Benefit levers with assumptions |
| Feasibility | Technical, data, operational, regulatory |
| Kill criteria | Metric thresholds and dates to stop or pivot |
| Dependencies | Data, process or platform prerequisites |

## 3. Prioritise: value × feasibility

Score feasibility 1–10 on four factors with these weights (consistent with `ai-business-strategy-roadmap`): **technical 30%**, **data 30%**, **operational 20%**, **regulatory and compliance 20%**. Score value on capability importance, size of gap, KPI impact and strategic fit.

| | Lower feasibility | Higher feasibility |
|---|---|---|
| **Higher value** | Strategic bet: fix prerequisites first (often data) | **Priority 1: quick win / do now** |
| **Lower value** | Avoid | Opportunistic: buy or embed, no bespoke programme |

Balance the portfolio: a few quick wins to build credibility within about 90 days, one or two strategic bets with stage gates, and no "science projects" without an objective.

## 4. Risk tiering (business view)

| Tier | Business trigger | What it means for scope |
|---|---|---|
| 0 Prohibited | Practices banned by law or policy (e.g. social scoring, manipulative techniques) | Do not pursue |
| 1 High | Consequential decisions about people (credit, insurance pricing or claims denial, employment, health, education, essential services), safety | Human decision rights, impact assessment, evaluation and audit are in scope and in cost; longer timeline |
| 2 Medium / transparency | Customer- or public-facing generative AI; material decision support | Disclosure, guardrails, monitoring, escalation path |
| 3 Low | Internal productivity with human use of outputs | Acceptable-use policy, register entry |

Check the current text and application dates of the applicable law (e.g. EU AI Act) and sector rules with compliance. Treat this tier as provisional until they confirm.

## 5. Baselines, benefits and kill criteria

- **Measure the baseline before the pilot**: KPI, volume, unit cost, error rate, cycle time, customer satisfaction.
- **Benefit levers** per use case: time saved × volume × loaded cost × realisation factor (capacity freed only becomes cash if redeployed or not backfilled); error and rework avoided; loss avoided; revenue retained or gained; risk reduced. List soft benefits separately.
- **Full cost**: build, run (per-transaction inference, platform), human review effort, change management, compliance, ongoing evaluation.
- **Unit economics**: AI cost per transaction (including human review) must beat the current process.
- **Kill criteria** agreed up front: evaluation thresholds, adoption, unit cost and dates.
- For detailed financial modelling (r-ROI, EMV, NPV, stage-gate funding), hand off to `ai-business-strategy-roadmap`.

## 6. Decision rights and human-in-the-loop

- For each AI-touched decision, build a decision-rights row: decision, who decides, the AI's role (inform / recommend / decide within limits), who is accountable, escalation, and override authority.
- Humans must have the information, time and authority to override; a rubber stamp is not oversight. Size the reviewer capacity in the operating model.
- Adverse or significant decisions about people normally stay with a human decision-maker for Tier 1 systems.
- Autonomy rises only on evidence: production metrics and override rates hold over an agreed period.

## 7. Workforce, change and literacy

- Map role impacts per capability: tasks automated, tasks augmented, new tasks (review, exception handling, AI supervision).
- Plan the change with a structured model (e.g. ADKAR: awareness, desire, knowledge, ability, reinforcement); involve works councils or unions early where relevant.
- Literacy by persona: executives (risk appetite, value), managers (use-case qualification, oversight), staff (safe use, verifying outputs).
- Adoption is part of value: track usage and override rates, not just deployment.

## 8. AI operating model and reuse

- The AI operating model follows the business operating model (`operating-models.md` §4).
- Map AI building blocks to capabilities to spot reuse: one "document extraction" service may serve Claims Intake, Underwriting and Billing.
- Typical evolution: centralised CoE (early) → hub-and-spoke (scaling) → platform-as-a-product (mature). Don't skip straight to federated autonomy without shared guardrails.
- Keep an enterprise **AI register** linking each system to capability, value-stream stage, objective, owner and risk tier.

## 9. AI policies as BMM directives

Write AI governance as business policies and business rules, owned by the business and linked to capabilities:
- Policies: AI acceptable use; "humans decide adverse outcomes about customers"; vendor AI policy; transparency to customers; data use for AI.
- Business rules: confidence thresholds that route to humans; value limits for straight-through processing; prohibited data for external models.
Version them, review them with risk and compliance, and keep them out of code where possible so the business can change them.

## 10. Data as a business asset

- Information concepts (Claim, Policy, Customer) have business owners. AI use of them needs owner approval and a lawful basis.
- Data readiness is usually the critical path. Fund data increments as capability increments (e.g. "Data Mgmt: claims document history digitised").
- Shared customer and product data is the prerequisite for AI in coordination and unification models.

## 11. Buy, build or embed

| Option | When |
|---|---|
| Embedded AI in existing SaaS/ERP | Commodity capabilities (tolerate/maintain), opportunistic quadrant |
| Buy a specialised AI product | Common industry problem, mature vendors, moderate differentiation |
| Build on an enterprise AI platform | Differentiating capability, proprietary data, high importance |

In every case: register it, map it to a capability, check data terms and residency, and plan an exit.

## 12. Value realisation and governance cadence

- Review AI initiatives at the BA review board alongside other investments, using the same traceability.
- Quarterly: refresh heat-map scores (including AI-augmented capabilities), benefits vs baseline, kill-criteria checks, and AI register currency.
- Annually: re-plan capability increments; retire AI that no longer earns its cost or risk.
