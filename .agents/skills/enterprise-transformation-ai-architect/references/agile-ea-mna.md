# Agile EA and M&A Integration

## Part A: Agile EA and continuous architecture

Architecture evolves with delivery: guardrails and feedback instead of gates and big documents. Loop: sense business and tech change → decide just enough (ADRs) → build the architecture runway → deliver with teams (MVA) → measure with fitness functions → sense again.

| Practice | What it means |
|---|---|
| Architecture runway | Enablers built just ahead of the features that need them (SAFe) |
| Minimum viable architecture (MVA) | Decide only what is needed now; defer the rest until you learn more |
| Architecture decision records | One-page decisions with context and trade-offs, kept in the repo (e.g. adr-tools) |
| Fitness functions | Automated checks for latency, coupling and security in CI/CD |
| Embedded architects | EAs join PI planning and team rituals; guardrails, not gates |

AI additions: the AI runway (LLM gateway, evaluation harness, vector store, feature store, observability) is built just ahead of AI features; ADRs for model and provider choices with re-evaluation triggers; **AI fitness functions** in CI (eval suite thresholds, latency and cost per call budgets, no direct provider calls, prompt-injection test suite).

**Self-check Q3: "Teams say EA reviews slow them down. Name two practices that keep control but add speed."** (1) **Guardrails and fitness functions**: automate the checks (policy-as-code, CI fitness functions, golden paths) so compliant changes are approved by default and only high-risk ones go to review. (2) **Embedded architects with ADRs**: architects join PI planning and team rituals and decisions are recorded as lightweight ADRs in the repo, replacing late, document-heavy gate reviews. Risk-tiered review fast lanes (module 7) are a third.

## Part B: M&A integration

Choose the strategy per capability, decide it before Day 1, and plan the IT timeline with the deal.

| Strategy | Target company's IT | Architecture pattern | Use when | Main risk |
|---|---|---|---|---|
| Preservation | Stays separate; only reporting links | Federated; data feeds for finance and compliance | Diversified deal; target's IT is a differentiator | Duplicate run costs remain |
| Symbiosis | Both estates kept; linked where value is | Integration / API layer, shared identity, MDM | Synergies needed and both estates are strong | Integration layer grows complex |
| Absorption | Moved onto acquirer's platforms; old apps retired | Consolidate onto acquirer's standard stack | Acquirer's platforms are mature; cost synergies drive the deal | Lost capabilities; staff attrition |
| Best-of-breed / transformation | Best of each kept, or a new combined platform | Capability-by-capability selection; new target state | Merger of equals; both estates are dated | Longest, costliest; decision paralysis |

### Selection rule (used by `scripts/transform_plan.py`, per capability)

Inputs: acquirer quality (1–5), target quality (1–5), whether the target's capability is a differentiator, whether synergies are required, deal type.
- Target capability is a differentiator and no synergy needed, or diversified deal → **Preservation**
- Acquirer ≥ 4 and acquirer ≥ target + 1 → **Absorption**
- Both ≥ 3 and synergy needed → **Symbiosis**
- Both ≤ 2 (both dated) → **Best-of-breed / transformation** (new combined platform)
- Otherwise → choose best-of-breed per capability by score, with criteria agreed up front

### Timeline

| Phase | Activities |
|---|---|
| Due diligence | IT due diligence, app overlap matrix, TSA scope, integration cost |
| Day 1 | Email, identity federation, network link, financial reporting, security baseline |
| Day 100 | Strategy confirmed per capability; first consolidations; TSA exit plan |
| Year 1–2 | Migrate and retire; exit TSAs; realise synergies; reach target state |

**Overlap matrix:** capabilities as rows; acquirer and target applications as columns, with quality, cost, users and contract end dates; the chosen strategy and the surviving app per row. **TSA register:** service, provider, cost, end date, exit plan, owner, status.

**Day-1 readiness checklist:** identity federation and access; email and collaboration; network connectivity with security controls; financial consolidation feed; security baseline and incident contacts; communications to staff and customers; no changes to customer-facing systems on Day 1.

**Self-check Q2: "The acquirer runs a mature ERP; the target's ERP is 15 years old. Which strategy fits?"** **Absorption** for ERP (finance, procurement, HR as applicable): move the target onto the acquirer's mature ERP and retire the old one, capturing cost synergies and reducing risk. Plan data migration, a TSA if the target's ERP is supplied by the seller, and change management for target staff; retain any genuinely differentiating capabilities elsewhere under preservation or symbiosis.

### AI in M&A

- **Due diligence**: inventory the target's AI systems (register, risk tiers, models and providers), AI regulatory exposure, training data provenance and **rights** (consents, licences, whether data may be used by the combined entity), model ownership and IP, provider contracts (change-of-control clauses), and AI incidents.
- **Integration**: merge AI registers and governance; consolidate AI platforms per capability like any other application; re-evaluate models on combined data before reuse; don't train on the target's customer data without confirming lawful basis.
- **AI to speed integration**: AI-assisted overlap analysis (matching application inventories, contracts), data mapping for migrations, and knowledge capture from departing staff, with human validation.
