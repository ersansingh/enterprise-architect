# Framework Selection, Maturity, Pitfalls and KPIs

## 1. Comparing the frameworks

| Option | What it is | Use it when... | Watch out for | Prescriptiveness |
|---|---|---|---|---|
| TOGAF 10 | Method + content framework | You need a repeatable, end-to-end EA process and shared artefacts | Heavy if not tailored; artefact overload | Structured and governed |
| Zachman | Classification grid | You need to check completeness or organise existing artefacts | No process; cells filled without purpose | Structure, no process |
| FEAF v2 | Reference models + planning (CPM) | Public sector or multi-agency portfolios needing comparable reporting | Government-specific; rigid elsewhere | Structured |
| Gartner | Outcome-driven practice | Leaders want fast, visible business value with lean deliverables | Not a standard; relies on team skill | Light and outcome-led |
| Hybrid / custom | Tailored blend | Mature teams mixing TOGAF method, Zachman checks and ArchiMate | Needs strong governance to stay consistent | Varies |

Positioning: process prescriptiveness rises from Gartner (light) through hybrid to TOGAF and FEAF (structured and governed). Fit for organisational scale and regulation rises in the same direction. Zachman sits apart: structure, no process.

## 2. Framework fit scorecard

| If this describes you... | Start with |
|---|---|
| Heavily regulated or public sector | FEAF models + TOGAF ADM |
| Large, multi-unit, many projects | TOGAF (tailored) |
| Need an inventory or completeness check | Zachman |
| Fast-moving, value-focused leadership | Gartner-style practice |
| Mature team with mixed needs | Hybrid / custom |
| Many teams drawing models | ArchiMate (with any) |

Also weigh existing skills, tooling, sponsor appetite and time to first value.

**AI modifiers** (apply on top of the scorecard):

| AI situation | Add |
|---|---|
| Any Tier 1 (high-risk) AI system | TOGAF Phase G rigour: Architecture Contracts with AI clauses, compliance reviews per release; NIST AI RMF / ISO 42001 as reference models |
| Many AI pilots, little visibility ("shadow AI") | Preliminary-phase AI intake + AI system register (a Zachman Executive-row What/Who check) |
| First GenAI use case, sponsor wants results fast | Gartner-style 90-day outcome cycle, with a thin ADM (A → C → E/F) and evaluation as the acceptance gate |
| Multiple business units building AI on shared platforms | ABB/SBB catalogue and Enterprise Continuum reuse; platform ABBs in Common Systems |
| EU, or customers in the EU, with high-risk use | EU AI Act classification in Phase A; technical documentation and post-market monitoring in G/H |

## 3. EA maturity (score your practice 1–5)

Based on the TOGAF Architecture Capability Maturity Model.

| Level | Name | Description | Next step |
|---|---|---|---|
| 1 | Initial | Ad hoc; depends on individual heroes | Pick a framework; agree principles; produce first starter artefacts for one priority initiative |
| 2 | Under development | Framework chosen; first artefacts produced | Make the ADM repeatable; stand up a repository and modelling standard |
| 3 | Defined | Repeatable ADM; repository and standards in use | Enforce governance gates; start tracking EA KPIs |
| 4 | Managed | Governance gates enforced; KPIs tracked | Measure EA value in business terms; feed results into continuous improvement |
| 5 | Measured | EA value measured and continuously improved | Sustain; harvest patterns into reference models |

Suggested dimensions to score (1–5 each): method, repository and standards, governance gates, stakeholder engagement, value measurement.

### AI readiness (same 1–5 scale)

| Dimension | Level 1 | Level 3 | Level 5 |
|---|---|---|---|
| AI governance | No policy; shadow AI | Risk tiering and review board operate for new use cases | Continuous compliance; register complete; audits pass first time |
| Data foundation | Siloed, unknown quality | Catalogued key domains, lineage for AI data, quality SLAs | Data products with contracts; lineage end-to-end incl. embeddings |
| MLOps / LLMOps platform | Notebooks and manual deploys | Shared gateway, registry, CI/CD for models and prompts | Self-service platform with automated eval gates and rollback |
| Evaluation practice | Demos and anecdotes | Golden sets, thresholds, pre-release eval for each change | Online + offline eval, drift alerts tied to Phase H triggers |
| AI skills and literacy | A few experts | Role-based training; champions network | AI literacy across workforce; internal reference patterns reused |

Rule of thumb: if AI readiness is lower than EA maturity, the roadmap must start with AI governance and data foundation, however attractive the use case.

## 4. Common pitfalls and fixes

| Pitfall / anti-pattern | Fix / best practice |
|---|---|
| Framework dogma: "doing TOGAF" instead of solving business problems | Start from a business question; use only the ADM phases that answer it |
| Artefact overload: dozens of diagrams nobody reads | Agree a minimum artefact set per stakeholder before you model |
| Treating Zachman as a to-do list and filling every cell | Use the grid as a completeness check, not a work plan |
| Inconsistent notation: boxes and lines with private meanings | Adopt ArchiMate with a modelling style guide and one repository |
| Ivory-tower EA, disconnected from delivery teams | Embed architects in portfolio and agile planning; review at key gates |
| Choosing a framework before defining EA goals | Define goals and stakeholders first, then select and tailor |

AI-specific pitfalls:

| Pitfall | Fix |
|---|---|
| Demo-driven scope: a slick prototype becomes the requirement | Phase A value baseline and kill criteria; feasibility spike on real data |
| No evaluation baseline: "it seems good" | Golden set and thresholds agreed before build; evaluation is an acceptance criterion |
| Model treated as the whole architecture | Require gateway, guardrails, fallback, evaluation, feedback and monitoring ABBs |
| Nobody owns model risk | Named business owner per AI system; model risk on the Architecture Board |
| Unbounded autonomy from day one | Transition architectures that raise autonomy on evidence |
| Vendor lock-in by default | ABBs first; SBB choice in Phase E with an exit plan |
| Cost surprises at scale | Unit economics per transition; cost telemetry and budgets in contracts |

## 5. EA KPIs to track from day one

| KPI | Definition |
|---|---|
| App rationalisation | % of redundant applications retired |
| Reuse rate | % of projects reusing approved building blocks |
| Time to decision | Days from request to architecture decision |
| First-time compliance | % of projects passing architecture review first time |

AI programme KPIs to add:

| KPI | Definition |
|---|---|
| Outcome KPI | The business measure in the vision (cycle time, loss ratio, CSAT...) vs baseline |
| Evaluation pass rate | % of releases passing the eval gate first time |
| Quality in production | Accuracy / groundedness / task success on sampled production traffic |
| Human override rate | % of AI outputs changed or rejected by reviewers (trend matters) |
| AI incidents | Count and severity of AI-related incidents; time to contain |
| Unit cost | AI cost per transaction vs manual baseline |
| Time to governed production | Weeks from approved intake to production with controls in place |
| AI register coverage | % of AI systems in the register with owner, tier and current eval |

## 6. Practitioner toolkit

**Starter artefact set:** architecture principles catalogue; stakeholder map with concerns; business capability map; gap analysis matrix; transition roadmap. For AI, add: AI system register (with risk tier), evaluation plan, and the AI clauses for the Architecture Contract.

**Modelling tools:** Archi (free ArchiMate modeller); Sparx EA (broad, low cost); BiZZdesign and MEGA HOPEX (enterprise suites); SAP LeanIX and Ardoq (SaaS, portfolio focus).

## 7. Self-check questions (answers in `case-study-asterra.md`)

1. A 300-person fintech wants visible EA value in 90 days. Which approach fits, and why?
2. Your CIO asks for "a complete picture". How can Zachman help, and where does it stop?
3. In which ADM phase do you build the migration roadmap, and what feeds it?
4. How would you model "the claims system serves the Assess Claim process" in ArchiMate?
