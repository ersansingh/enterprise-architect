# Pitfalls, Toolkit, KPIs, Maturity, Case Study and Self-check

## 1. Common pitfalls and fixes

| Anti-pattern | Fix / best practice |
|---|---|
| Big-bang target state with no plateaus | Plan 3–4 stable transitions, each delivering value |
| Lift-and-shift everything, then discover the cloud bill | Run a 6R assessment per app; rehost only where it fits |
| Roadmap as a static slide, never updated | Re-plan quarterly; link items to backlog epics and KPIs |
| Ivory-tower EA: gates, long documents, late reviews | Guardrails, ADRs, fitness functions, architects in teams |
| M&A integration decided by politics, not capability | Use an overlap matrix and agreed selection criteria |
| Technology goes live, but people don't adopt it | Run change impact analysis and ADKAR from day one |

AI pitfalls: see `ai-transformation-practices.md` §10.

## 2. Practitioner toolkit

**Artefacts and templates:** capability-based roadmap (Now / Next / Later); application disposition matrix (an R per app); plateau and migration views (ArchiMate); change impact heatmap and stakeholder map; ADR template. AI additions: AI use-case portfolio with dependencies; autonomy plateau plan; AI literacy plan.

**Checklists:** target-state design review; migration wave readiness (data, cutover, rollback); M&A Day-1 readiness (identity, email, finance); go-live adoption and hypercare; plateau exit criteria sign-off. AI additions: pilot production and kill criteria; AI go-live (evaluation, oversight, monitoring, kill switch).

**Tools:** EA repositories (LeanIX, Ardoq, Sparx EA, Archi); portfolio and delivery (Jira Align, Azure DevOps); migration (AWS Migration Hub, Azure Migrate); change (Prosci ADKAR assessment, pulse surveys); decisions (ADR files in Git, e.g. adr-tools). Verify current product names and capabilities.

**KPIs to track:**

| Area | KPIs |
|---|---|
| Roadmap | Milestones on time, benefits vs plan |
| Modernisation | Apps retired, run-cost reduction |
| Tech debt | Share of estate on unsupported tech |
| M&A | TSAs exited on time, synergy capture |
| Adoption | Active users, readiness score |
| AI (add) | Pilots promoted to production, adoption and acceptance, value realised vs business case, override rate |

## 3. Transformation and change maturity

| Level | Name | Description |
|---|---|---|
| 1 | Ad hoc | Projects change systems independently; no target or roadmap |
| 2 | Defined | A target state exists, but the roadmap is a static document |
| 3 | Managed | Roadmap linked to portfolio; R decisions and transitions governed |
| 4 | Integrated | Architecture, delivery and change planned as one programme |
| 5 | Adaptive | Continuous architecture; roadmap re-planned on live data |

Self-assessment (score each 1–5):
1. Agreed target state tied to strategy?
2. Transitions with exit criteria and KPIs?
3. An R decision for every legacy app?
4. Roadmap reviewed at least quarterly?
5. Architects working inside delivery teams?
6. Change impact assessed before each wave?
7. Benefits measured after go-live?

Total: 7–14 → Level 1–2 · 15–25 → Level 3 · 26–35 → Level 4–5.

Optional AI questions (scored separately so the course bands stay intact): AI use cases sequenced after data and platform foundations? Pilots have production and kill criteria? AI adoption and value measured after go-live?

## 4. Case study: Meridian Freight Group (fictional)

**Context:** logistics group, 11,000 employees, 9 countries; has just acquired NordLink (2,000 staff).

**Challenge:** 30-year-old mainframe transport system, 140 overlapping apps, nightly batch data, no real-time tracking, and customers leaving for digital rivals.

| Before | After (month 30) |
|---|---|
| Mainframe TMS + 2 ERPs | Cloud TMS on microservices |
| 140 apps, heavy overlap | 1 ERP, 85 apps |
| Nightly batch integration | Event streaming, real-time data |
| NordLink estate separate | One customer portal |

**Approach:** target state + 3 plateaus (TOGAF E–F); R per app: 55 retire, 40 rehost, 25 replatform, 20 refactor; NordLink: absorb finance and HR, symbiosis for warehousing; agile EA: runway, ADRs, fitness functions; heatmap + ADKAR for 4,000 users.

**Artefacts:** capability roadmap · app disposition matrix · plateau views · overlap matrix · TSA register · impact heatmap.

**Timeline:** M0 assess and target state → M6 NordLink Day 1 → M12 plateau 1 live → M24 plateau 2 live → M30 target; DC exited.

**Results:** −32% IT run cost · 55 apps retired · order-to-cash 9 → 4 days · 87% adoption at 90 days.

**Lessons learned:** build the integration layer first; retire before you migrate; measure adoption, not go-lives.

(Check: 55 + 40 + 25 + 20 = 140 apps; 140 − 55 retired = 85 remaining.)

### AI extension (illustrating this skill)

- **Target state AI**: ETA prediction and exception handling for shipments, a customer-service assistant on the one portal, and AI-assisted document processing (customs, proof of delivery).
- **Sequencing**: event streaming and the shipment data product in plateau 1 (dependency); ETA prediction (L1, advisory to planners) and document extraction with human verification in plateau 2; automated exception rerouting for low-value shipments (L2) at target, after override rates fell below 5% for 8 weeks.
- **Modernisation**: AI-assisted comprehension of the mainframe TMS extracted 1,900 business rules, validated by the two remaining SMEs before refactoring; characterisation tests guarded the refactor.
- **NordLink**: AI due diligence found a route-optimisation model trained on customer data under contracts that did not permit reuse; it was preserved and retrained on permitted data.
- **People**: planners' heatmap showed high impact on roles and decision authority; ADKAR barrier was Desire (fear of deskilling). Planners co-designed the override workflow; 81% acceptance of AI ETAs at 90 days.

Illustrative AI figures; not from the course.

## 5. Self-check answers

- **Q1. CFO wants all 200 apps in the cloud within 12 months:** a 6R/7R assessment per app, retire first, rehost only where it fits, waves and plateaus with a landing zone first; commit to a realistic 12-month plateau. See `modernisation.md` §4.
- **Q2. Mature acquirer ERP vs 15-year-old target ERP:** Absorption for that capability. See `agile-ea-mna.md` Part B.
- **Q3. EA reviews slow teams down:** guardrails and fitness functions (automated checks), and embedded architects with ADRs (plus risk-tiered fast lanes). See `agile-ea-mna.md` Part A.
- **Q4. Go-live in 8 weeks with low readiness:** find the ADKAR barrier point, target interventions, re-measure, readiness gate, phase the rollout if needed, hypercare. See `change-management.md` §4.
