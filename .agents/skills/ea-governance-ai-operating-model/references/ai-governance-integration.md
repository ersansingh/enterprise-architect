# Integrating AI Governance into EA Governance

The goal: AI projects move through the same intake, review, enforcement and measurement machinery as every other change, with AI-specific triggers, expertise and checks. One front door, one register, one scorecard.

## Contents
1. Why integrate rather than duplicate
2. AI risk tiers mapped to review tiers
3. AI decision rights (RACI)
4. AI principles and automated enforcement
5. AI review checklist (self-assessment)
6. AI register and repository
7. Agents and autonomy
8. Regulatory alignment
9. Three lines of defence
10. AI KPIs and value
11. Using AI to assist governance

---

## 1. Why integrate rather than duplicate

A standalone AI committee without architecture depth approves designs it can't assess. An ARB without AI expertise misses model risk. Both produce bypasses. Integrate instead:
- **One intake**: AI use cases come through the same request form, with AI questions added.
- **One triage**: AI risk tier is a triage factor.
- **One board for Tier 1**: the ARB, joined by model risk / AI ethics, privacy and security for AI Tier-1 items.
- **One register**: the AI register is part of (or linked from) the EA repository.
- **One scorecard**: AI KPIs sit beside EA KPIs.

The enterprise AI policy and risk appetite are set by the Executive Board and EA Council (or a dedicated AI council reporting into them). The ARB applies them to designs.

## 2. AI risk tiers mapped to review tiers

| AI risk tier | Typical cases | Review route | Extra participants and evidence |
|---|---|---|---|
| Tier 0 Prohibited | Practices banned by law or policy | Rejected at intake | Record the decision |
| Tier 1 High | Consequential decisions about people (credit, claims denial, hiring, health), safety, critical infrastructure, autonomous actions with material effect | **ARB (Tier 1)** | Model risk, privacy/DPO, security; impact assessment, evaluation plan and results, human-oversight design, data readiness, red-team for GenAI |
| Tier 2 Medium | Customer-facing GenAI, decision support, agents with limited write access | **Domain forum (Tier 2)**, with AI platform lead | Eval results, guardrails, disclosure, fallback, monitoring |
| Tier 3 Low | Internal productivity on the approved AI platform and gateway | **Fast lane (Tier 3)**: auto-approved by guardrails | Register entry; acceptable-use policy; platform controls |

Escalation rule: any change in autonomy level, data sensitivity or affected population re-triages the system.

## 3. AI decision rights (RACI)

Exactly one A per row; adapt the roles to the organisation.

| Decision | Exec Board | EA Council | ARB (+ model risk) | AI platform / domain arch. | Solution arch. | Delivery team | Business owner |
|---|---|---|---|---|---|---|---|
| Set AI policy and risk appetite | A | R | C | C | I | I | C |
| Approve AI principles and standards (approved models, gateway) | I | A | C | R | C | I | I |
| Approve a Tier-1 AI system design | I | I | A | C | R | C | C |
| Approve a Tier-2 AI system design | – | I | I | A | R | C | C |
| Approve a new model or provider for enterprise use | I | A | C | R | C | I | I |
| Raise an AI system's autonomy level | I | I | A | C | R | C | C |
| Grant an AI dispensation | – | I | A | C | R | I | C |
| Suspend an AI system (kill switch) | I | I | I | C | C | R | **A** |
| Accept residual AI risk for a business process | C | I | C | I | I | I | **A** |

The business owner is accountable for outcomes and residual risk of their AI-enabled process; the ARB is accountable for design approval. Any tier can trigger the kill switch on safety grounds; the business owner is accountable for the decision to restore service.

## 4. AI principles and automated enforcement

| Principle | Statement | Enforcement |
|---|---|---|
| AI through the enterprise platform | All model calls go through the LLM gateway on approved models | Automate: egress rules, secret scanning for provider keys, gateway auth |
| Register before production | No AI system reaches production without a register entry, owner and tier | Automate: deployment pipeline checks register ID |
| Evaluate before and after release | Behaviour-changing changes pass the eval suite; production quality is monitored | Automate: CI gate; dashboards and alerts |
| Humans accountable | Consequential decisions about people have a human decision-maker with authority | Review: ARB checklist; contract clause |
| Data fit for AI | Training and retrieval data meet readiness checks | Review + automate: catalog flags, pipeline gates |
| Provider-neutral | Abstract providers; exit plan for each external model | Review + embed: gateway pattern |
| Fail safe | Fallback and tested kill switch | Review + automate: chaos or kill-switch tests |
| Value proven | AI funding tranches tied to KPI evidence | Fund |

## 5. AI review checklist (self-assessment)

- [ ] Use case, business owner, objective and baseline KPI stated
- [ ] AI risk tier and rationale; autonomy level
- [ ] Simplest suitable pattern justified (rules → ML → RAG → fine-tune → agent)
- [ ] Data readiness: owner approval, lawful basis, residency, quality, access control for retrieval
- [ ] Evaluation plan: metrics, golden set, thresholds, sign-off; results for Tier 1/2
- [ ] Guardrails: input/output controls, prompt-injection handling, PII redaction
- [ ] Human oversight design and reviewer capacity
- [ ] Platform use: LLM gateway, approved model and version, logging and tracing
- [ ] Fallback, kill switch, rollback
- [ ] Cost per transaction vs baseline; budgets
- [ ] Provider terms: data use, retention, deprecation, exit
- [ ] Documentation: model or system card, register entry, runbook
- [ ] Post-go-live: 90-day check metrics and owners

## 6. AI register and repository

Fields: system, owner, business process and capability, risk tier, autonomy level, models and providers (versions), data categories, evaluation status and date, human oversight, approvals (ADR links), dispensations, incidents, retirement date. Link to the application inventory, data catalog and model registry. Feed it from the gateway (which applications call which models) and from SaaS discovery (embedded AI features), so it doesn't go stale.

## 7. Agents and autonomy

- Treat each agent as an application with an owner, tier and register entry.
- Tools are governed APIs with least-privilege scopes; state-changing tools need approval rules.
- Autonomy increases are ARB decisions backed by production evidence.
- Log every tool call with correlation IDs; budgets and step limits; kill switch per agent.

## 8. Regulatory alignment

| Framework | How EA governance supports it |
|---|---|
| EU AI Act | Risk classification at intake; for high-risk systems: risk management, data governance, technical documentation, logging, human oversight, accuracy and robustness, post-market monitoring; transparency for certain systems. Confirm current obligations and dates with legal. |
| NIST AI RMF 1.0 | GOVERN (policies, roles, RACI, register), MAP (intake and triage), MEASURE (evaluation, KPIs), MANAGE (controls, monitoring, incident and change) |
| ISO/IEC 42001 | AI management system: governance bodies, policy, risk assessment, controls, internal audit, management review and continual improvement. The EA governance cadence can host its reviews. |
| Sector rules | Model risk management (banking), medical device or health data rules, and so on |

## 9. Three lines of defence

- **Line 1**: delivery teams and business owners (design within guardrails, self-assess, operate controls).
- **Line 2**: EA/ARB with model risk, security, privacy and compliance (standards, independent review, challenge).
- **Line 3**: internal audit (assurance that governance works, using the decision log, register and dispensation register).

## 10. AI KPIs and value

- % of AI systems registered with owner, tier and current evaluation
- AI review lead time by tier; % AI requests in the fast lane
- % of AI releases passing eval gates first time
- AI incidents (by severity) and time to contain
- Shadow AI discovered vs onboarded or retired
- Direct model integrations bypassing the gateway (target 0)
- AI value realised vs business case (from the business owner)

In the EA ROI, AI governance adds benefits through duplicate AI builds avoided, AI spend consolidated, and incident or regulatory risk reduced (likelihood × impact). Count conservatively.

## 11. Using AI to assist governance

| Use | Guardrail |
|---|---|
| Pre-check submissions against principles and checklists | Advisory only; reviewers decide; log the AI pre-check output |
| Draft ADRs and summarise review discussions | Author confirms; decisions are human |
| Search the repository for reusable patterns and duplicates | Human validates matches |
| Classify requests into tiers | Rules first; AI suggestions reviewed; monitor misclassification |
| Monitor dispensation expiries and register gaps | Automated reminders; owners act |

AI that assists governance is itself an AI system: register it (usually Tier 3) and evaluate its accuracy.
