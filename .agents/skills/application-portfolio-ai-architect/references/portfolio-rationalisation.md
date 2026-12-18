# Portfolio Rationalisation, Lifecycle, Technical Debt and Maturity

## Contents
1. The seven-step process
2. Scoring criteria
3. TIME model and 7 Rs
4. Lifecycle gates
5. Technical debt
6. KPIs and tools
7. Maturity self-assessment

---

## 1. The seven-step process

| Step | Action | Output |
|---|---|---|
| 1 Inventory | List every app with owner, users, cost and support dates | Application inventory: single source of truth |
| 2 Collect data | Survey owners; pull CMDB, finance and usage data (and SSO / SaaS-management logs for shadow IT and shadow AI) | Validated attributes |
| 3 Score | Rate business value and technical fit from 1 to 5 | Value/fit scorecard: consistent, comparable scores |
| 4 Apply TIME | Place each application in a TIME quadrant | Disposition heatmap: TIME result by business capability |
| 5 Choose 7 R | Pick the disposition: retain, rehost, refactor, retire… | Dispositions |
| 6 Roadmap | Sequence work into waves with costs and savings | Rationalisation roadmap: waves of retire and modernise work |
| 7 Govern | Review quarterly; block new duplicates at design review | Portfolio board decisions |

**Pitfall:** treating rationalisation as a one-off spreadsheet exercise. **Fix:** run it as a quarterly, governed process with named owners and funded retirements.

## 2. Scoring criteria (1–5)

**Business value** (average of criteria; weight if agreed):

| Criterion | 1 | 3 | 5 |
|---|---|---|---|
| Criticality | Nice to have; manual workaround easy | Important; workaround costly | Mission-critical; outage stops the business or breaches regulation |
| Users | Handful | One department / unit | Enterprise-wide or customers |
| Revenue / outcome impact | None | Indirect | Direct revenue, cost or regulatory outcome |
| Strategic fit | Supports a "tolerate" capability | Supports an "improve" capability | Supports an "invest now" capability (from the BA heat map) |

**Technical fit:**

| Criterion | 1 | 3 | 5 |
|---|---|---|---|
| Supportability | Out of vendor support; scarce skills | Supported; ageing stack | Current versions; skills available |
| Security | Known unpatched vulnerabilities; no SSO | Patched; partial controls | Meets standards; SSO/MFA; logging |
| Scalability | Fails at current peaks | Copes with today's load | Scales elastically |
| Cost | High TCO for value delivered | Average | Efficient |

For AI applications, add the AI fit criteria in `ai-application-practices.md` §3.

## 3. TIME model and 7 Rs

| Quadrant | Position | Meaning | Typical 7 Rs |
|---|---|---|---|
| **Invest** | High value, good fit | Fund and grow | Retain and enhance |
| **Migrate** | High value, poor fit | Modernise | Replatform, refactor, repurchase |
| **Tolerate** | Low value, good fit | Keep at minimum cost | Retain; rehost to cut cost |
| **Eliminate** | Low value, poor fit | Retire | Retire or consolidate |

Course terms vs TIME: Keep = Tolerate · Invest = Invest · Migrate = Migrate · Retire = Eliminate.

**How to use it:**
1. Score business value 1–5: criticality, users, revenue impact.
2. Score technical fit 1–5: supportability, security, scalability, cost.
3. Plot each app and agree its quadrant with the business owner.
4. Map the quadrant to a 7 R disposition and add it to the roadmap.

**The 7 Rs:**

| R | Meaning | When |
|---|---|---|
| Retain | Keep as is (optionally enhance) | Invest or Tolerate |
| Rehost | Lift and shift to new infrastructure | Tolerate apps with costly hosting; quick data-centre exits |
| Relocate | Move to another hosting environment without change (e.g. VMware to cloud VMware) | Hosting-driven moves |
| Replatform | Lift, tinker and shift (e.g. managed database, containers) | Migrate apps whose code is sound but whose platform is not |
| Refactor / re-architect | Restructure code, often via Strangler Fig | Migrate apps that are differentiating and must change quickly |
| Repurchase | Replace with SaaS or a product | Migrate apps for commodity capabilities |
| Retire | Decommission (consolidate users and data elsewhere) | Eliminate; duplicates |

Rule of thumb for Migrate: commodity capability → repurchase; differentiating and changing often → refactor; sound code, poor platform → replatform.

**Look across capabilities:** the disposition heatmap groups results by capability. Two or more applications serving one capability are consolidation candidates, even if each scores fine on its own.

## 4. Lifecycle gates

Plan → **G1** → Build → **G2** → Run → **G3** → Evolve → **G4** → Retire

| Gate | Purpose | Standard checks | AI checks |
|---|---|---|---|
| G1 Design review | Approve the design and sourcing | Capability fit, no duplicates, architecture style, API contracts, security design | Risk tier; AI pattern justified; evaluation plan and thresholds; LLM gateway use; data-use terms |
| G2 Go-live readiness | Approve production | Tests, monitoring, runbooks, support, DR | Evaluation passed on real data; red-team done for GenAI; human oversight in place; kill switch tested; register entry complete |
| G3 Annual health check | Re-score and decide | Re-score value and fit; debt; cost; support dates | Production quality vs thresholds; drift; model or provider deprecations; cost per transaction; incidents |
| G4 Retirement decision | Approve decommissioning | Data archiving, users migrated, contracts ended, integrations removed | Models, prompts, indexes, embeddings and logs deleted or archived per policy; provider data deleted; register updated |

## 5. Technical debt

| Measure | Definition |
|---|---|
| Debt ratio | Fix cost ÷ build cost |
| Principal | Person-days to fix the known issues |
| Interest | Extra effort per change caused by the debt |
| Exposure | Unsupported versions, known vulnerabilities |

**Rating (SQALE-style):** A ≤ 5% · B ≤ 10% · C ≤ 20% · D ≤ 50% · E > 50%.

**Worked example:** 120 days to fix ÷ 1,500 days to build = 8% → rating B.

**Pitfall:** reporting technical debt as vague "code quality" worries. **Fix:** express it as money, risk and delivery time so leaders can prioritise it on the roadmap (e.g. "120 person-days ≈ €96k principal; adds 3 days to every release; 2 components out of support in 6 months").

## 6. KPIs and tools

**KPIs to track:**
- Run cost per application
- % of portfolio on supported versions
- Integrations per application
- Apps retired vs planned this year
- AI: % of AI apps registered with owner, tier and current evaluation; AI run cost per transaction; embedded AI features reviewed

**Tools:**
- LeanIX / Ardoq: portfolio and APM
- ServiceNow APM: lifecycle linked to CMDB
- SonarQube: code-level debt
- Backstage: service catalogue (also useful for an internal AI/agent tool catalogue)

## 7. Maturity self-assessment

| Level | Name | Description |
|---|---|---|
| 1 | Ad hoc | No single inventory; spreadsheets owned by individuals |
| 2 | Inventoried | Central catalogue with owners, costs and lifecycle dates |
| 3 | Assessed | Every app scored for value and fit; TIME applied |
| 4 | Managed | Dispositions funded, roadmaps tracked, portfolio board in place |
| 5 | Optimised | Continuous, data-driven decisions linked to strategy and FinOps |

**Quick self-assessment** (each "yes" moves you roughly one level up):
1. Can you list every application with an accountable owner?
2. Do you know each app's annual run cost and support end date?
3. Is every app scored for business value and technical fit?
4. Does each retirement decision have a funded plan and date?
5. Is technical debt visible in product roadmaps and budgets?

Optional AI question (does not change the level, but flag a "no"): are all AI applications and embedded AI features registered with an owner and risk tier?

**Red flags:** no single inventory · nobody owns retirement · integration spaghetti · unmanaged SaaS sprawl · debt not on roadmap · unregistered AI.
