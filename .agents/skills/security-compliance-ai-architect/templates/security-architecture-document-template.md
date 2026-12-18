# Security Architecture & Compliance Plan: <Organisation / Programme>

> Version <x.y> · <date> · Author <name/role> · Status <Draft / For review / Approved>
> Inputs labelled **GIVEN**, **DERIVED** or **ASSUMED** (see §14).

---

## Executive Decision Card

| Item | Decision / value |
|---|---|
| Target posture in one line | e.g. Zero Trust by protect surface: one IdP + FIDO2 + PAM, ZTNA via SSE, CNAPP, control-once evidence, LLM gateway for all AI |
| Maturity now → 12-month target | e.g. 5/18 Traditional → 11/18 Advanced (AI add-on 3 → 10) |
| Top 3 risks | with owner |
| Obligations and audit dates | e.g. SOC 2 Type II by month 15; HIPAA; GDPR; EU AI Act (verify applicability) |
| AI systems and tiers | e.g. 1 × Tier 1, 2 × Tier 2 |
| First 90 days | 3–5 deliverables |
| Decisions needed from sponsor | risk acceptance, budget, policy approvals, with dates |

---

## 1. Business context, risk appetite and outcomes

Business question; outcomes and KPIs with baselines and targets; risk appetite statement; stakeholders (board, CISO, CIO, DPO, risk, audit, delivery).

## 2. Protect surfaces and risk register

| Protect surface (DAAS) | Owner | Classification | CIA priority | Key flows |
|---|---|---|---|---|

Top risks: risk, threat/vulnerability, likelihood × impact, owner, planned controls, residual target.

## 3. Obligations

Regimes in scope, jurisdictions, contracts; provider vs deployer role for AI regulation.

## 4. Current-state assessment

- Six-question checklist (0–18) and stage; AI add-on score.
- CISA ZTMM stage per pillar.
- KPI baseline vs targets.
(From `scripts/sec_assess.py`.)

## 5. Security principles

Name, statement, rationale, implications (incl. AI principles).

## 6. Target security architecture

- Defence in depth by layer.
- Zero Trust reference architecture: signals, policy engine/administrator, enforcement points per protect surface.
- IAM reference architecture: HR → IGA → IdP (SSO, MFA) → apps; PAM; RBAC + ABAC; workload identities; agent identities.
- Network and cloud security: segmentation, ZTNA/SSE/SASE, CNAPP (CSPM, CWPP, CIEM), CASB.
- Data security: classification, encryption, DLP, key management.
- Detection and response: SIEM, SOAR, playbooks.

## 7. AI security architecture (if AI is in scope)

- AI register summary: system, pattern, tier, data classes, models, owner.
- Per system: applicable OWASP LLM risks and controls (from the `ai_systems` section), threat model reference.
- Gateway as PEP; guardrails; RAG permission model; agent identities, tools, approvals, sandbox; model supply chain; red-team plan; AI telemetry and incident playbooks; kill switch.

## 8. Compliance architecture

- Control-once matrix (embed or link `control-matrix.csv`): controls × regimes with clauses, owner, implementation, evidence source, automated?
- Coverage gaps per regime and plan to close.
- GRC integration and continuous audit.

## 9. DevSecOps

Gates per stage, block thresholds, exceptions process; paved roads and champions; supply chain (SBOM, signing, OIDC); MLSecOps gates for models, prompts, data, tools.

## 10. Roadmap by pillar

| Pillar | Foundations (0–6 mo) | Expand (6–18 mo) | Optimise (18–36 mo) |
|---|---|---|---|
| Identity | | | |
| Devices | | | |
| Networks | | | |
| Apps & workloads | | | |
| Data | | | |
| Visibility, automation, governance | | | |
| AI | | | |

First protect surfaces and the first-90-day plan; dependencies.

## 11. Governance

Design-review gates, security ADRs, risk acceptance and exceptions (owner, expiry), 3 lines of defence, Zero Trust steering board, AI governance (register, AUP, second-line validation, change triggers).

## 12. KPIs

KPI, baseline, target, owner, data source (including AI KPIs).

## 13. Pitfall check

Confirm each anti-pattern in `references/maturity-kpis-pitfalls.md` §6 is avoided, or record the risk.

## 14. Assumptions register

| # | Assumption | Label | Effect if wrong | Owner to confirm |
|---|---|---|---|---|

## 15. Architecture decision records

| ADR | Decision | Options | Reason | Consequences |
|---|---|---|---|---|

## Appendices

A. Script input (`security-assessment.json`) and report · B. Control matrix CSV · C. Threat models · D. Hand-offs (delivery, SOC, GRC, AI platform teams).
