# [Organisation]: EA Governance Charter & Operating Model (incl. AI Governance)

| Field | Value |
|---|---|
| Sponsor (Executive Board) | |
| Owner (Chief Architect) | |
| Date / version / next review | |
| Evidence status | Measured, or Provisional (see §12) |

---

## 1. Executive Governance Card

| Item | Now | Target (date) |
|---|---|---|
| EA maturity (mean, 1–5) | | |
| Operating model | | |
| Tier-1 review lead time | | ≤ 10 days |
| % projects bypassing EA | | |
| Compliance at go-live | | ≥ 90% |
| AI systems registered with owner and tier | | 100% |
| EA ROI headline | | |
| Top 3 changes | | |
| Decisions needed from sponsors | | |

## 2. Purpose and Scope

Why governance (the problem and its cost), what it covers (domains, AI systems, SaaS), and what it does not. Governance (evaluate, direct, monitor) vs management (plan, build, run, monitor).

## 3. Operating Model

Archetype (centralised / federated / hybrid) and rationale. Roles, embedded architects, AI platform and model risk placement, cadence, tools, funding.

## 4. Governance Bodies

| Body | Chair and members | Decides | Cadence | Inputs / outputs |
|---|---|---|---|---|
| Executive / Investment Board | | EA strategy, funding, top-risk escalations, AI policy and risk appetite | Quarterly | |
| EA Council | | Principles, standards, roadmaps, approved models and providers | Monthly | |
| ARB (+ model risk for AI Tier 1) | | Tier-1 designs, dispensations, autonomy increases | Weekly / fortnightly | |
| Domain forums (+ AI platform) | | Domain patterns, Tier-2 designs | Fortnightly | |
| Delivery teams | | Tier-3 designs within guardrails (ADRs) | Continuous | |

```mermaid
flowchart TB
```

## 5. Decision Rights (RACI, exactly one A per row)

| Decision | Exec Board | EA Council | ARB | Domain Arch. | Solution Arch. | Delivery | Business Owner |
|---|---|---|---|---|---|---|---|
| Set EA strategy and principles | | | | | | | |
| Approve technology standards | | | | | | | |
| Approve Tier-1 design | | | | | | | |
| Approve Tier-2 design | | | | | | | |
| Grant a dispensation | | | | | | | |
| Retire or replace an application | | | | | | | |
| Approve AI use case and risk tier | | | | | | | |
| Approve model or provider | | | | | | | |
| Raise AI autonomy level | | | | | | | |
| Suspend an AI system | | | | | | | |

## 6. Review and Approval Workflow

Intake → triage → self-assess → review by tier → decide → track and verify (go-live and 90 days).

| Tier | Triggers (cost, sensitivity, novelty, AI tier) | Route | SLA | Evidence required |
|---|---|---|---|---|
| 1 | | ARB | 10 days | |
| 2 | | Domain forum | 5 days | |
| 3 | | Auto-approved by guardrails | Same day | |
| AI Tier 0 | | Reject at intake | – | |

Artefacts: request and risk score, compliance checklist (+ AI checklist), ADR log, dispensation register, architecture contracts.

## 7. Principles and Enforcement

| # | Name | Statement | Rationale | Implications | Owner | Check | Enforcement (1–5) | Review date |
|---|---|---|---|---|---|---|---|---|

8–12 principles; critical ones automated (policy-as-code, CI fitness checks, cloud guardrails, LLM gateway, eval gates) or funding-gated.

## 8. Repository, Tools and Registers

Top 5 use cases · tool choice and rationale · feeds (CMDB, cloud, SaaS discovery, LLM gateway) · application inventory · AI register (fields and links) · decision log · dispensation register.

## 9. Maturity Assessment

| Dimension | Now | Evidence | Target | Gap × impact | Actions |
|---|---|---|---|---|---|
| Governance and decision rights | | | | | |
| Review and approval process | | | | | |
| Principles and enforcement | | | | | |
| Repository and EA tooling | | | | | |
| Value measurement | | | | | |
| Business engagement | | | | | |
| AI governance integration | | | | | |

## 10. KPI Scorecard and EA ROI

| KPI | Measure | Baseline | Target | Status |
|---|---|---|---|---|
| Review lead time | | | | |
| Compliance at go-live | | | | |
| Application rationalisation | | | | |
| End-of-life technology risk | | | | |
| Reuse of patterns | | | | |
| Strategic traceability | | | | |
| AI systems registered | | | | |
| AI releases passing eval gates | | | | |
| AI incidents / time to contain | | | | |

ROI = (benefits − EA cost) ÷ EA cost. Benefits: savings + cost avoided + risk reduced (likelihood × impact). Method agreed with Finance; label estimates.

## 11. Roadmap and Anti-pattern Check

| Phase | Months | Deliverables |
|---|---|---|
| Assess and design | 0–3 | |
| Stand up | 3–6 | |
| Tool and automate | 6–12 | |
| Measure and scale | 12–18 | |

Anti-patterns checked: ivory tower · ARB bottleneck · principles without teeth · tool first · measuring activity · parallel AI governance · approve-and-forget AI · AI blocked by default.

## 12. Assumptions and Hand-offs

| Input | Value | GIVEN / DERIVED / ASSUMED | Source | Confidence |
|---|---|---|---|---|

Regulatory alignment notes (EU AI Act, NIST AI RMF, ISO/IEC 42001, sector rules), to be confirmed with legal and compliance.
