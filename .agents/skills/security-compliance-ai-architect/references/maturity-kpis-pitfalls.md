# Maturity, KPIs, Toolkit and Pitfalls

## Contents
1. Zero Trust maturity stages (CISA ZTMM 2.0)
2. Self-assessment checklist (0–18)
3. AI security add-on checklist
4. KPIs and targets
5. Toolkit: artefacts and tool categories
6. Pitfalls and fixes

---

## 1. Zero Trust maturity stages (CISA ZTMM 2.0)

| Stage | Description |
|---|---|
| 1 Traditional | Manual set-up, static policies, perimeter trust, siloed tools |
| 2 Initial | Some automation; MFA rolling out; basic visibility |
| 3 Advanced | Central identity; device-aware access; cross-pillar policy |
| 4 Optimal | Fully automated, just-in-time access; continuous monitoring |

More automated, dynamic and integrated at each stage.

## 2. Self-assessment checklist (0–18)

Score each 0 = none, 1 = partial, 2 = mostly, 3 = fully automated.

| # | Question |
|---|---|
| 1 | One identity source with MFA for every user and admin? |
| 2 | Access decisions use device posture and risk signals? |
| 3 | Crown-jewel systems segmented and reached only via ZTNA? |
| 4 | Controls mapped once to all regulations, evidence automated? |
| 5 | Every production pipeline enforces security gates? |
| 6 | Cloud posture monitored continuously, with owners and SLAs? |

Total → stage: **0–5 Traditional · 6–10 Initial · 11–15 Advanced · 16–18 Optimal.**

Improve the lowest-scoring questions first; aim for one stage higher in 12 months.

## 3. AI security add-on checklist (score separately, 0–18)

Keep it separate so the core score stays comparable with the module benchmark.

| # | Question |
|---|---|
| A1 | All AI systems (including bought/embedded AI) in a register with owner and risk tier? |
| A2 | All model calls go through an enterprise gateway with authN/Z, quotas and logging; no provider keys in apps? |
| A3 | Input/output guardrails and PII redaction enforced at the gateway? |
| A4 | Agents have their own identities, scoped tools and approval for consequential actions? |
| A5 | RAG retrieval enforces user permissions, tested per role? |
| A6 | Models and prompts go through pipeline gates (eval, injection suite, scanning, signing) and red-team before launch? |

Same bands: 0–5 Traditional, 6–10 Initial, 11–15 Advanced, 16–18 Optimal.

## 4. KPIs and targets

| KPI | Example target |
|---|---|
| MFA coverage (phishing-resistant) | 100% admins, > 95% users |
| Privileged accounts in PAM | 100% |
| Critical vulns fixed in SLA | > 95% within 15 days |
| Mean time to detect / respond | Falling each quarter |
| Critical cloud misconfigs | None open > 7 days |
| Prod pipelines with security gates | 100% |
| Audit findings closed on time | > 90% |
| **AI:** model calls via the gateway | 100% |
| **AI:** AI systems registered with tier and owner | 100% |
| **AI:** red-team findings (high/critical) closed before launch | 100% |
| **AI:** prompt-injection suite violations at release | 0 |
| **AI:** agent state-changing actions with required approval | 100% |
| **AI:** time to activate kill switch (tested) | Minutes, tested quarterly |

`scripts/sec_assess.py` `kpis` section compares actual values with these targets.

## 5. Toolkit: artefacts and tool categories

Artefacts: security architecture principles catalogue · STRIDE threat-model worksheet (+ AI threats) · control mapping matrix (control once, comply many) · Zero Trust roadmap by pillar · security architecture decision records (ADRs) · cloud security reference architecture · **AI security reference architecture and AI register**.

Tool categories (examples, verify fit): IdP/SSO: Microsoft Entra ID, Okta · PAM: CyberArk, BeyondTrust · CNAPP/CSPM: Wiz, Prisma Cloud, Defender for Cloud · SASE/SSE: Zscaler, Netskope, Prisma Access · AppSec: Snyk, SonarQube, Trivy, Checkov · GRC: ServiceNow GRC, Vanta, Drata · **AI**: LLM gateways, guardrail frameworks, AI red-team tooling, AI-SPM modules.

## 6. Pitfalls and fixes

| Anti-pattern | Fix / best practice |
|---|---|
| Buying a "Zero Trust product" and calling it done | Treat Zero Trust as a strategy: protect surfaces, pillars, phased roadmap |
| Compliance as a checkbox: pass the audit, stay exposed | Design risk-based controls; let audit evidence be a by-product |
| MFA for staff, but not admins, legacy apps or service accounts | Phishing-resistant MFA, PAM for admins, managed workload identities |
| Security review only at the end, just before release | Automate checks in the pipeline with fast, clear feedback |
| Tool sprawl: overlapping cloud tools that share no data | Reference architecture first; consolidate (CNAPP, SSE) and integrate |
| AI: shadow AI with confidential data | Approved gateway and tools, AUP, SSE/CASB discovery |
| AI: security enforced by prompt wording | Controls outside the model; gateway, scopes, approvals |
| AI: agents with broad standing credentials | Agent identity, delegated scoped tokens, approvals, sandbox |
| AI: RAG ignores document permissions | Permission-aware retrieval |
| AI: AI governance separate from security compliance | One control matrix, shared evidence |
