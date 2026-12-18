# Transformation Foundations: Concepts, ADM E–H, Target State, Plateaus, Roadmap

## 1. The language of transformation

| Term | Definition | Analogy / example |
|---|---|---|
| Baseline architecture | How the enterprise works today: capabilities, processes, data, apps and technology | The house you live in today |
| Gap | The difference between baseline and target: what to add, change or remove | The snag list against the plans |
| Transition architecture | A stable, valuable intermediate state the business can safely run on | New kitchen done, family still living there |
| Target architecture | The future state that delivers the strategy, described across all domains | The architect's finished drawings |
| Work package | A group of related changes delivered together as projects, epics or a programme | WP3: consolidate 14 CRMs into one SaaS CRM |
| Technical debt | The future cost of shortcuts and ageing technology that slows every change | A 30-year-old COBOL system two people understand |
| Change readiness | How prepared people are to adopt a change: awareness, skills and willingness | Agents trained and confident before CRM go-live |

## 2. TOGAF ADM Phases E–H

Phases B–D design the target; Phases E–H turn it into delivered, governed and sustained change.

| Phase | What it does | Outputs |
|---|---|---|
| E Opportunities and Solutions | Group gaps into work packages, choose build / buy / reuse, define transition architectures | Draft roadmap, transition architectures |
| F Migration Planning | Prioritise work packages by value, cost, risk and dependency; agree the plan with the portfolio | Architecture roadmap, implementation and migration plan |
| G Implementation Governance | Oversee delivery through architecture contracts and compliance reviews of each project | Architecture contracts, compliance assessments |
| H Architecture Change Management | Monitor business and technology change; decide to patch the architecture or start a new cycle | Change requests, updated architecture |

AI additions: in E, AI use cases are work packages with build/buy/reuse choices (platform features, SaaS AI, custom); in F, AI is sequenced after data and platform foundations; in G, contracts carry AI clauses (eval thresholds, oversight, monitoring); in H, new model releases, provider deprecations, drift and AI regulation are change triggers.

## 3. Designing the target state

1. Start from strategy, drivers and capability gaps, not technology.
2. Apply architecture principles and reference architectures.
3. Model target views per domain: business, data, apps, tech (and AI: use cases, platform, governance).
4. Validate with stakeholders against scenarios and constraints.
5. Record key decisions and trade-offs as ADRs.

## 4. Plateaus (ArchiMate plateau view): example

| Baseline (today) | Transition 1 (+9 months) | Transition 2 (+18 months) | Target (+30 months) |
|---|---|---|---|
| 14 regional CRMs | WP 1–3: customer API layer live | WP 4–6: one SaaS CRM | WP 7–9: unified customer platform |
| Nightly batch integration | CRMs reduced to 3 | Event streaming platform | Real-time customer data |
| On-premise data centre | Cloud landing zone ready | 60% of apps in cloud | Data centre exited |

Each plateau must be stable, valuable and operable on its own: the business runs on it, not just passes through it.

**Planning the transitions:**
- Slice by business value delivered, not by system.
- Respect dependencies: data and integration before front-ends.
- Limit concurrent change per business unit.
- Set exit criteria and KPIs for every plateau.
- Keep 3–4 plateaus; more becomes unmanageable.

**Plateau exit criteria checklist:** target capabilities live and stable for N weeks; KPIs at threshold; old components retired or scheduled (no indefinite parallel run); adoption above target; operations handed over (runbooks, SLOs, support); risks and dispensations closed or accepted; for AI, evaluation thresholds met in production and oversight working.

## 5. Building and running the roadmap

1. Anchor on strategy and target capabilities.
2. Assess the baseline and list the gaps.
3. Group gaps into work packages.
4. Prioritise by value, risk and dependency.
5. Sequence into horizons and plateaus.
6. Execute, govern and re-plan every quarter.

Example capability-based roadmap:

| Swimlane | Now (0–6 months) | Next (6–18 months) | Later (18–36 months) |
|---|---|---|---|
| Business and customer | Customer journey redesign | Self-service portal launch | Personalised product bundles |
| Applications | Retire 12 duplicate apps | CRM consolidation onto one SaaS platform | |
| Data | Customer data model and MDM | Event streaming platform | Real-time analytics |
| Technology | Cloud landing zone and migration waves 1–3 | | Data-centre exit |
| People and change | Change network and readiness baseline | Role-based training | Adoption KPIs embedded |
| AI (add) | AI platform and gateway; 2 assistive use cases on governed data | Scale assistive AI; first decision-support with HITL | Higher-autonomy agents where evidence supports |

## 6. Prioritisation (used by `scripts/transform_plan.py`)

Priority score = value (1–5) × 2 − cost (1–5) − risk (1–5) + strategic fit bonus. Work packages are placed in the earliest plateau after all their dependencies, subject to a per-plateau capacity (and a cap on concurrent work packages per business unit). Cycles in dependencies are flagged as errors. Treat the output as a draft for stakeholder discussion.
