# AI in Enterprise Transformation: Best Practices

Scaling AI is a transformation like any other: target state, plateaus, dependencies, people change and benefits. Most AI value is lost between pilot and adoption, not in the model.

## Contents
1. AI in the target state
2. AI use cases as work packages
3. Autonomy plateaus
4. Pilot to production (and kill criteria)
5. Foundations before features
6. AI in modernisation and M&A
7. AI workforce change and literacy
8. Governing AI delivery (Phases G–H)
9. AI benefits realisation and KPIs
10. AI anti-patterns in transformation

---

## 1. AI in the target state

Describe AI across the domains, not as a separate island:
- **Business**: which capabilities and value-stream stages AI augments or automates, and the target human-AI division of work.
- **Data**: governed data products, MDM, catalog, and AI data readiness.
- **Applications**: AI services and agents, and where AI is embedded in SaaS.
- **Technology**: AI platform (LLM gateway, model access, evaluation, vector and feature stores, observability), cost controls.
- **Governance**: AI risk tiers, register, review route, monitoring.

## 2. AI use cases as work packages

Each AI use case is a work package with value, cost, risk, an owner, and **explicit dependencies**: on data products (e.g. customer MDM), the AI platform, integration (APIs, events), governance approval, and change readiness. Prioritise with the same value/cost/risk/dependency logic. A high-value use case with unmet data dependencies goes in a later plateau, and its data work package goes earlier.

## 3. Autonomy plateaus

Treat increasing AI autonomy as transition architectures, each stable and valuable on its own:

| Plateau | Autonomy | Example | Exit criteria to next |
|---|---|---|---|
| P1 | L0–L1: AI suggests, human decides | Drafting replies, summarising cases | Quality ≥ threshold on golden set; acceptance rate; no severe incidents |
| P2 | L2: AI acts on low-risk cases, human approves others | Auto-resolve simple requests; human approves refunds | Override rate below threshold for N weeks; monitoring and kill switch tested |
| P3 | L3: AI acts within limits, human monitors | Agents executing bounded workflows | ARB approval with production evidence; audit trail; business owner accepts residual risk |

Autonomy only increases with evidence and an approval (see module 7 governance). Some decisions should stay at L1 permanently (consequential decisions about people).

## 4. Pilot to production (and kill criteria)

Pilots fail to scale when they were never designed for production. Before a pilot starts, define:
- **Production criteria**: evaluation thresholds, cost per transaction, latency, security review, data readiness, owner, operating model and support.
- **Kill criteria**: what result by what date stops the pilot (e.g. quality below threshold after two iterations, cost exceeds value, adoption below X%).
- **Scale path**: which plateau it lands in and what it depends on.

Track a pilot-to-production funnel: ideas → pilots → production → adopted → value realised. Stop pilots that don't meet criteria; consolidate duplicates.

## 5. Foundations before features

Sequence: data foundations (owned, quality-measured, governed data products) and the AI platform (gateway, evaluation harness, observability, guardrails) in Now; assistive use cases on governed data in Now/Next; decision support and agents later. This mirrors "data and integration before front-ends" and "build the integration layer first".

## 6. AI in modernisation and M&A

- Use AI to accelerate modernisation (code comprehension, test generation, translation assistance, data mapping) with characterisation tests and human review. See `modernisation.md` §5.
- Apply an R to existing AI assets too (duplicate pilots, direct model integrations, unmonitored models). See `modernisation.md` §6.
- M&A: AI due diligence (register, models, data rights, provider change-of-control, regulatory exposure), register merge, re-evaluation on combined data. See `agile-ea-mna.md`.

## 7. AI workforce change and literacy

- Run change impact analysis with an added **decision authority / trust** dimension for AI.
- ADKAR with AI-specific focus (jobs and fears, literacy tracks, human-in-the-loop practice, reinforcement through objectives). See `change-management.md` §5.
- Role-based literacy tracks: executives (value, risk, governance), product and business leaders (use-case selection, HITL design, evaluating outputs), knowledge workers (safe use, verification, data rules), technical teams (RAG, evaluation, LLMOps, security).
- Champions network (about 1–2 per 50 staff) and a governed sandbox for safe experimentation.
- Work redesign: update processes, roles and job descriptions, not just tools; reinvest time saved in visible ways.
- Consult works councils or unions where AI affects monitoring, roles or performance management.

## 8. Governing AI delivery (Phases G–H)

- **Architecture contracts** for AI work packages include evaluation thresholds, human oversight, monitoring, logging, fallback and kill switch, provider terms, documentation.
- **Fitness functions** in CI: eval suite, cost and latency budgets, no direct provider calls, injection tests.
- **Change triggers (Phase H)**: new model versions or provider deprecation, drift or quality decline, incidents, new regulation, cost changes. Decide to patch (swap model behind gateway, re-evaluate) or start a new cycle (re-architect).
- Re-plan the AI portfolio quarterly with the rest of the roadmap.

## 9. AI benefits realisation and KPIs

- Baseline KPIs before go-live (handling time, cost per case, error rate, revenue per customer).
- Measure after go-live, at 30, 90 and 180 days; compare to the business case; attribute conservatively (control groups or phased rollouts where possible).
- KPIs: pilots promoted to production (%); production AI use cases adopted (active users, acceptance rate); quality in production vs thresholds; override and correction rates; cost per transaction; value realised vs plan; incidents.

## 10. AI anti-patterns in transformation

| Anti-pattern | Fix |
|---|---|
| Pilot purgatory: many pilots, none in production | Production and kill criteria up front; funnel tracking; platform reuse |
| AI before data: models on ungoverned, poor-quality data | Data work packages sequenced first; readiness gate |
| Big-bang autonomy: agents with broad write access at launch | Autonomy plateaus with exit criteria |
| AI live, nobody uses it (or blindly trusts it) | ADKAR and literacy; HITL design; measure acceptance and override |
| Tool-led AI strategy | Start from capability gaps and value streams |
| Every team builds its own AI stack | Shared AI platform in the runway; consolidate duplicates |
| Measuring demos, not value | Benefits realisation at 30/90/180 days |
