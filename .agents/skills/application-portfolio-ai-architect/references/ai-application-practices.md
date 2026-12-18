# AI Applications in the Portfolio: Best Practices

## Contents
1. What counts as an AI application
2. AI attributes in the inventory
3. Scoring AI applications (value and fit)
4. TIME and 7 Rs for AI
5. AI technical debt
6. AI lifecycle gates and risk tiers
7. Target-state patterns for AI in the landscape
8. Using AI to accelerate portfolio work and modernisation
9. AI KPIs and governance

---

## 1. What counts as an AI application

| Type | Examples | Typical owner gap |
|---|---|---|
| Bespoke AI application or service | Claims triage service, RAG knowledge assistant, fraud model | Owned by a data science team, not a business owner |
| AI SaaS | Specialised AI products (transcription, contract review, coding assistants) | Bought by a department card; no security review |
| Embedded AI feature | Copilot in CRM, office suite, ITSM, HCM | Switched on by default at a vendor update |
| AI platform component | LLM gateway, vector store, model registry, evaluation service | Treated as infrastructure; no portfolio scoring |
| Agents | Assistants that call tools/APIs across systems | Credentials and permissions sprawl |

All of them belong in the application inventory (or a linked AI register) so they are scored, governed, and retired like everything else.

## 2. AI attributes in the inventory

Add to each application record:
- `ai.type`: bespoke / ai_saas / embedded / platform / agent
- `ai.provider_model`: e.g. provider + model + version (or "vendor-managed")
- `ai.risk_tier`: 0–3 (provisional until confirmed by risk/compliance)
- `ai.eval_status`: current / stale / none (date of last evaluation on representative data)
- `ai.data_sent`: categories sent to the provider (none, internal, personal, special category)
- `ai.trains_on_our_data`: true / false / unknown
- `ai.model_deprecation`: date the pinned model or API version is retired, if announced
- `ai.monthly_cost` and `ai.cost_per_txn`
- `ai.human_oversight`: none / review sample / review all / approve actions

`scripts/apm_analyze.py` flags missing tiers, stale or absent evaluation, unknown or "true" training-on-data, deprecation within 6 months, and personal data sent with no human oversight for Tier 1.

## 3. Scoring AI applications (value and fit)

**Business value**: same criteria as other apps, but with evidence of **realised** benefit against a baseline (pilots often claim value they haven't shown).

**Technical fit for AI** (average with the standard fit criteria):

| Criterion | 1 | 3 | 5 |
|---|---|---|---|
| Evaluation health | No evaluation set or results | Evaluated at launch; not since | Evaluated on every change; production quality monitored |
| Model / provider supportability | Deprecated or unpinned model; single unsupported provider | Supported; no fallback | Pinned, supported, with tested fallback |
| Guardrails and security | Direct provider calls with app keys; no input/output controls | Some controls | Through the LLM gateway with redaction, injection defence and logging |
| Cost efficiency | Cost per transaction above manual baseline | Roughly at baseline | Clearly below baseline with routing and caching |
| Integration hygiene | Point-to-point calls, writes directly to systems of record | Mixed | Managed APIs/events; recommendations committed by owning apps |

## 4. TIME and 7 Rs for AI

| Quadrant | AI interpretation | Dispositions |
|---|---|---|
| Invest | Proven value, healthy evaluation and controls | Retain and enhance; raise autonomy only on evidence; harvest as reusable platform service |
| Migrate | Valuable but poor fit (direct provider calls, no evaluation, deprecated model) | Replatform behind the LLM gateway; refactor to add evaluation and guardrails; repurchase if a mature product now exists |
| Tolerate | Low value, healthy (e.g. a small internal assistant) | Retain at minimum cost; move to embedded AI in existing SaaS if cheaper |
| Eliminate | Pilots with no proven value; duplicate assistants; unregistered AI SaaS | Retire or consolidate into one shared service; delete data held by the provider |

Duplicate AI is the new duplicate CRM: three summarisers in three units → consolidate into one service behind the gateway.

## 5. AI technical debt

AI systems accrue debt that classic code metrics miss:

| Debt | Symptom | Fix |
|---|---|---|
| Evaluation debt | No golden set; quality unknown after changes | Build a versioned evaluation set; gate releases on it |
| Prompt and config debt | Prompts and thresholds scattered in code; no versioning | Prompt/policy registry; version and review like code |
| Model dependency debt | Pinned to a model or API version being deprecated | Track deprecation dates; abstract via gateway; re-evaluate on migration |
| Data dependency debt | Unclear upstream data; silent schema changes break features or retrieval | Data contracts; lineage; monitoring |
| Glue code and pipeline jungles | Bespoke scripts around models | Standard platform components; remove dead paths |
| Feedback-loop entanglement | Model outputs influence future training data | Track provenance; separate training data from model-influenced data |
| Observability debt | No traces of prompts, context and outputs | Trace through the gateway; quality metrics in production |

Quantify like other debt: principal (person-days to fix), interest (extra effort and risk per change, e.g. manual re-testing because there is no eval suite) and exposure (deprecation dates, Tier 1 apps without evaluation).

## 6. AI lifecycle gates and risk tiers

Use the standard gates (G1–G4) with the AI checks in `portfolio-rationalisation.md` §4. Scale them by tier:

| Tier | Trigger | Gate emphasis |
|---|---|---|
| 0 Prohibited | Practices banned by law or policy | Rejected at G1 |
| 1 High | Consequential decisions about people (credit, claims denial, hiring, health), safety | Full G1–G4 checks; impact assessment; human oversight; second-line validation; audit logging |
| 2 Medium | Customer-facing or generative output | Evaluation, guardrails, disclosure, red-team at G2; monitoring at G3 |
| 3 Low | Internal productivity | Register, AUP, basic telemetry |

Confirm tiers against current regulation (e.g. EU AI Act) and sector rules with compliance.

## 7. Target-state patterns for AI in the landscape

- **One LLM/model gateway** for all model calls: provider abstraction, auth, quotas, cost attribution, logging, redaction, guardrails, failover. It is the AI equivalent of the API gateway and removes point-to-point links to AI providers.
- **AI as a service layer, not inside every app**: shared extraction, summarisation and retrieval services exposed as process or system APIs and reused across applications.
- **Systems of record stay authoritative**: AI produces recommendations or drafts; the owning application (and a human where required) commits the change via its API.
- **Events for scale**: asynchronous inference via the event backbone; idempotent consumers; replay for re-processing after model upgrades.
- **Agent tools are governed APIs** listed in a catalogue with owners, scopes and approval rules.
- **Pace layers**: AI experiments live in the innovation layer with light governance and time-boxes; promotion to differentiation requires passing G2 with evaluation on real data.
- **Fallback**: every AI-dependent flow has a non-AI path (manual queue, rules) and a kill switch.

## 8. Using AI to accelerate portfolio work and modernisation

- **Inventory enrichment**: classify applications to capabilities from descriptions, contracts and CMDB data, then have owners validate. Never publish unvalidated AI classifications as fact.
- **Code comprehension for Migrate apps**: AI-assisted analysis of legacy code to map modules, dependencies and candidate bounded contexts for Strangler Fig. Architects confirm boundaries; tests are written before refactoring.
- **Test and documentation generation** to pay down debt, with human review.
- **API design assistance**: draft OpenAPI contracts from consumer needs, then run the normal review and linting.
- Track the effect: debt ratio, lead time and defect rate before and after.

## 9. AI KPIs and governance

- % of AI applications and embedded features registered with owner, risk tier and current evaluation
- AI run cost per transaction vs baseline; AI spend by application
- Number of direct (non-gateway) model integrations (target: zero)
- Duplicate AI capabilities consolidated
- AI apps with model deprecation within 6 months and a migration plan
- Production quality vs thresholds; incidents

Governance: AI applications go through the same quarterly portfolio review and design review (which blocks duplicate AI), plus risk-tier controls. Retiring an AI app includes deleting or archiving models, prompts, indexes, logs and provider-held data.
