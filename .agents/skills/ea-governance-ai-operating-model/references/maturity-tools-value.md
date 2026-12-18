# EA Maturity, Tools, Value Measurement and Anti-patterns

## 1. EA maturity models

Most models use a cumulative five-level scale to show where you are and what comes next. Levels are cumulative: you cannot reach "Managed" without "Defined" processes underneath.

| Level | Name | Description |
|---|---|---|
| 1 | Initial | Ad hoc, hero-driven, no shared standards |
| 2 | Developing | Some standards; reviews on big projects |
| 3 | Defined | ARB, principles and repository in place |
| 4 | Managed | KPIs tracked; tied to portfolio and funding |
| 5 | Optimising | EA shapes strategy; continuous improvement |

| Model | What it offers |
|---|---|
| Gartner IT Score for EA | Five-level scale across 6 objectives and 26 activities, with peer benchmarks |
| Forrester EA assessment | Rates the practice's capabilities and compares you with peer organisations |
| TOGAF ACMM | Levels 0–5 across 9 elements, such as governance and IT investment; free and open |

## 2. Assessing your organisation

Dimensions (score 1–5 now and target, with evidence):
1. Governance and decision rights
2. Review and approval process
3. Principles and enforcement
4. Repository and EA tooling
5. Value measurement
6. Business engagement
7. (AI in scope) AI governance integration: AI intake, tiering, register, AI decision rights, automated AI controls, AI KPIs

How to use it:
1. Score each dimension 1–5 with evidence, not opinion.
2. Set targets from business ambition, not perfection.
3. Close the 2–3 biggest gaps on high-impact dimensions first.
4. Re-assess every 6–12 months; show sponsors the trend.

Evidence for Level 3 governance: a published ARB charter, a RACI and a live decision log.

Example (mid-size bank): governance 2 → 4; review process 2 → 4; principles 3 → 4; repository 1 → 3; value measurement 1 → 3; business engagement 2 → 4.

## 3. Choosing EA tools

Choose by use case and users, not by feature lists. Verify against current analyst reports.

| Tool and approach | Strengths | Watch-outs | Choose it when... |
|---|---|---|---|
| Sparx EA: desktop modeller for UML, SysML, BPMN, ArchiMate | Deep technical modelling at a low licence cost | Steep learning curve; less business-friendly | Engineers need detailed, model-driven designs |
| Bizzdesign (now with MEGA and Alfabet): ArchiMate-native suite | Rigorous modelling, analytics, portfolio and governance workflows | Higher cost; needs skilled modellers | A large, regulated firm wants formal EA at scale |
| Ardoq: graph-based SaaS with a flexible metamodel | Fast time-to-value, impact analysis, scenarios, integrations | Flexibility needs metamodel discipline | You want collaborative, data-driven EA quickly |
| SAP LeanIX: fact-sheet SaaS for portfolio management | Application portfolio management, obsolescence risk, SaaS discovery | Opinionated model; light on detailed design | Priority is app rationalisation or SAP and cloud moves |

**Select and implement:** define your top 5 use cases → shortlist 3 → proof of concept on your own data → score fit, usability, integration and TCO → go live with the app inventory and a CMDB feed first.

AI-relevant use cases to include: AI system register with risk tier and owner; links to model registry and data catalog; SaaS discovery of AI features; impact analysis when a model provider changes.

## 4. KPI scorecard

| KPI | How to measure | Example target |
|---|---|---|
| Speed: review lead time | Days from submission to decision | ≤ 10 days (Tier 1) |
| Compliance at go-live | % of projects passing compliance review | ≥ 90% |
| Application rationalisation | Apps retired ÷ total apps, per year | 10–15% a year |
| End-of-life technology risk | % of apps on unsupported versions | < 10% |
| Reuse of patterns | % of new solutions using approved patterns | ≥ 60% |
| Strategic traceability | % of funded initiatives mapped to capabilities | 100% |

AI KPIs (add): % of AI systems registered with owner, tier and current evaluation (100%); AI Tier-1 review lead time; % of AI releases passing eval gates; AI incidents and time to contain; shadow AI discovered vs onboarded; direct (non-gateway) model integrations (0).

## 5. EA ROI model

**ROI = (Benefits − EA cost) ÷ EA cost**, where Benefits = savings + cost avoided + risk reduced (likelihood × impact).

Worked example (illustrative, per year):

| Item | Value |
|---|---|
| Licence and hosting retired | $3.2M |
| Duplicate builds avoided | $1.5M |
| Audit and incident risk reduced | $0.6M |
| **Benefits** | **$5.3M** |
| EA cost (team + tool) | $1.4M |
| **ROI** | (5.3 − 1.4) ÷ 1.4 ≈ **279%** |

Be conservative: count only benefits that EA decisions caused or materially enabled, agree the method with Finance, and label estimates. Risk reduced uses (likelihood before − after) × impact.

**Self-check Q4. Your CFO asks what EA saved last year. Which three KPIs do you show?** Application rationalisation (apps retired with licence and hosting savings), duplicate builds avoided through reuse of patterns (cost avoided), and end-of-life or compliance risk reduced (expressed as likelihood × impact, plus audit findings closed). Put them in the ROI model; mention review lead time as the speed benefit.

## 6. Common anti-patterns and fixes

| Anti-pattern | Fix or best practice |
|---|---|
| Ivory-tower EA: standards written without delivery teams | Co-create in domain forums; publish patterns teams actually use |
| ARB bottleneck: every change waits weeks for a slot | Risk-tier reviews; add fast lanes and self-service guardrails |
| Principles without teeth: posters that nobody checks | Link each principle to a check, an owner and a funding gate |
| Tool first: buy a repository, then watch models go stale | Define use cases first; automate feeds from CMDB and cloud |
| Measuring activity, not value: counting diagrams | Report business KPIs: cost avoided, speed, risk reduced |

AI anti-patterns:

| Anti-pattern | Fix |
|---|---|
| Parallel AI governance (an AI committee with no link to the ARB) | One intake and review flow; model risk sits on the ARB for AI Tier 1 |
| AI ethics reviews without technical depth | Review evidence: eval results, red-team, architecture, data readiness |
| Approve at launch, never look again | 90-day and annual AI checks; drift and incidents as change triggers |
| AI blocked by default | Tier-3 fast lane for low-risk AI on the approved platform |
