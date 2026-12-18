# Architecture Principles and Enforcement

Define each principle so it can be checked, then choose how hard to enforce it.

## 1. Anatomy of a principle (TOGAF format)

| Part | Example |
|---|---|
| Name | Reuse before buy before build |
| Statement | Reuse an enterprise capability first, buy SaaS next, and build only to differentiate |
| Rationale | Cuts duplicate spend, speeds delivery and focuses engineers on what sets us apart |
| Implications | Every design shows a reuse check; any custom build needs ARB approval |

Add for operability: **owner**, **check** (how compliance is tested), **enforcement level**, **review date**.

Keep **8–12 principles**. Make each testable, owned and reviewed yearly.

## 2. Enforcement ladder: soft to hard

| Level | Mechanism | Examples |
|---|---|---|
| 1 Educate | Playbooks, training, briefings | Principle explainer, brown-bags |
| 2 Embed | Templates, reference designs, golden paths | Service templates with logging, auth, CI baked in |
| 3 Review | ARB checklists, design reviews, ADRs | Reuse check section in every ADR |
| 4 Automate (scales best) | Policy-as-code, CI/CD fitness checks, cloud guardrails | Azure Policy, AWS SCPs, OPA/Conftest, architecture fitness functions in CI |
| 5 Fund | Investment gating | No compliance plan, no funding |

Principles stuck at levels 1–2 for critical risks are "principles without teeth". Link each one to a check, an owner and a funding gate.

## 3. Example principle set (adapt; 10 shown)

| # | Principle | Check | Enforcement |
|---|---|---|---|
| P1 | Reuse before buy before build | Reuse section in ADR; repository search | Review + fund |
| P2 | API-first | OpenAPI contract linted in CI | Automate |
| P3 | Secure by design | Threat model for Tier 1/2; security scans in CI | Review + automate |
| P4 | Data is owned and classified | Catalog entry with owner and classification before production | Automate (pipeline gate) |
| P5 | Cloud guardrails by default | Landing zone policies (SCP / Azure Policy) | Automate |
| P6 | Supported technology only | No EOL versions; lifecycle check | Automate + review |
| P7 | Observable by default | Logs, metrics, traces in the golden path | Embed + automate |
| P8 | Design for change (loose coupling) | No new point-to-point integrations without a dispensation | Review |
| P9 | **AI through the enterprise AI platform** | Model calls only via the LLM gateway; no provider keys in apps (secret scanning, egress rules) | Automate |
| P10 | **Evaluate AI before and after release** | Eval suite thresholds as a CI gate; production quality monitored | Automate + fund |

Other AI principles to consider: humans accountable for consequential AI decisions; register all AI systems before production; AI risk tier drives controls; provider-neutral by design. See `ai-governance-integration.md` §4.

## 4. Policy-as-code and fitness functions

- **Cloud guardrails**: deny unapproved regions or services (data residency, unapproved AI services), require encryption and tags, block public storage.
- **CI/CD fitness checks**: dependency and licence policy, EOL versions, API linting, architecture rules (e.g. no direct database access across bounded contexts), IaC scanning.
- **AI checks**: no direct calls to model provider endpoints (egress via gateway only), eval suite pass required for prompt or model changes, model version pinned and on the approved list, AI register ID present in deployment metadata.
- Report automated check results in the scorecard (first-time compliance).

## 5. Funding gates

Investment requests must show: capability and strategic traceability, a compliance plan against principles, risk tier and review status, and for AI, risk tier, evaluation plan and data readiness. No compliance plan, no funding.
