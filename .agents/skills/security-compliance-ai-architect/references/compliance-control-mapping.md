# Compliance Architecture: Control Once, Comply Many

## Contents
1. How it works
2. Core control matrix (from the module)
3. AI regulation and standards matrix
4. Other regimes to check
5. Evidence automation and GRC
6. Compliance pitfalls

Clause references below are as given in the course material or widely published structure. **Verify against the current official text and applicable dates before an audit**, and never invent a clause number that is not listed here.

---

## 1. How it works

**Obligations** (laws, contracts, standards) → **unified control set** (one framework, mapped) → **architecture controls** (IAM, encryption, logging) → **automated evidence** (GRC tool pulls proof) → **continuous audit** (dashboards, alerts).

Build each control once, and one set of evidence serves every audit. Design risk-based controls first; audit evidence is a by-product. Compliance as a checkbox (pass the audit, stay exposed) is a pitfall.

Each control in the unified set has: ID, statement, owner, architecture implementation, regimes and clauses it satisfies, evidence source, evidence frequency, automated (yes/no), status.

## 2. Core control matrix (from the module)

| Common control | GDPR | HIPAA | SOC 2 (TSC) | ISO 27001:2022 |
|---|---|---|---|---|
| Access control & strong authentication | Art. 32 | §164.312(a), (d) | CC6.1–CC6.3 | A.5.15, A.8.5 |
| Encryption at rest and in transit | Art. 32(1)(a) | §164.312(a)(2)(iv), (e) | CC6.1, CC6.7 | A.8.24 |
| Logging & monitoring | Art. 5(2), Art. 32 | §164.312(b) | CC7.2 | A.8.15, A.8.16 |
| Incident response & breach notice | Art. 33–34 (72 h) | §164.400–414 (60 days) | CC7.3–CC7.5 | A.5.24–A.5.26 |
| Data inventory & privacy rights | Art. 30, Art. 15–22 | §164.524 (access) | Privacy (P series) | A.5.12, A.5.34 |
| Third-party / vendor risk | Art. 28 | BAAs, §164.308(b) | CC9.2 | A.5.19–A.5.22 |

Each cell shows where that regulation or standard expects the control.

## 3. AI regulation and standards matrix

Add these controls to the same unified set when AI is in scope. They map onto the core controls where they overlap (logging, access, vendor risk) so evidence is still collected once.

| AI control | EU AI Act (high-risk systems unless noted) | NIST AI RMF 1.0 | ISO/IEC 42001 | Also satisfies (core) |
|---|---|---|---|---|
| AI system register and risk classification | Art. 5 (prohibited practices), Art. 6 + Annex III (high-risk classification) | GOVERN, MAP | AI system inventory and impact assessment (verify clause) | Data inventory |
| AI risk management across the lifecycle | Art. 9 | GOVERN, MAP, MEASURE, MANAGE | AI risk assessment and treatment (verify clause) | — |
| Data governance and quality for training/eval | Art. 10 | MAP, MEASURE | Data for AI systems (verify clause) | GDPR Art. 5, 30 |
| Technical documentation (model/system cards) | Art. 11 + Annex IV | GOVERN, MAP | AI system documentation (verify clause) | — |
| Record-keeping / decision logging | Art. 12 | MEASURE, MANAGE | (verify clause) | Logging & monitoring |
| Transparency to deployers and users | Art. 13; Art. 50 (chatbots, synthetic content – limited-risk obligations) | GOVERN, MAP | (verify clause) | GDPR Art. 13–15 |
| Human oversight | Art. 14 | MANAGE | (verify clause) | GDPR Art. 22 (automated decisions) |
| Accuracy, robustness and cybersecurity (incl. adversarial testing) | Art. 15 | MEASURE | (verify clause) | Access control, encryption |
| Post-market monitoring | Art. 72 | MANAGE | Monitoring and continual improvement (verify clause) | Logging & monitoring |
| Serious incident reporting | Art. 73 | MANAGE | (verify clause) | Incident response |
| AI vendor / model provider risk | Obligations along the value chain (verify article) | GOVERN | Third-party and supplier relationships (verify clause) | Third-party / vendor risk |
| Impact assessment for people | Art. 27 (fundamental rights impact assessment, certain deployers) | MAP | AI system impact assessment (verify clause) | GDPR Art. 35 (DPIA) |

Notes:
- The EU AI Act applies in phases; check which obligations apply on what date to the user's systems and role (provider vs deployer). General-purpose AI model obligations are separate.
- NIST AI RMF is voluntary; its Generative AI Profile (NIST AI 600-1) lists GenAI-specific risks and actions.
- ISO/IEC 42001 is a certifiable AI management system standard and fits alongside an ISO 27001 ISMS (shared management-system clauses); ISO/IEC 23894 gives AI risk-management guidance.
- GDPR still applies to personal data in prompts, training data, logs and outputs: lawful basis, minimisation, DPIA for high-risk processing, Art. 22 on solely automated decisions with legal or similarly significant effects.

## 4. Other regimes to check (map the same way)

PCI DSS (card data), NIS2 (EU essential/important entities), DORA (EU financial ICT resilience and third-party risk), SOX ITGC, sector health and finance rules, national AI and privacy laws, customer contracts and security questionnaires. Add columns to the matrix; reuse the controls.

## 5. Evidence automation and GRC

- GRC tool (e.g. ServiceNow GRC, Vanta, Drata) connects to IdP, cloud accounts, CSPM, ticketing, HR and CI/CD to **pull evidence continuously** (MFA coverage, encryption settings, access reviews, pipeline gate results, vulnerability SLAs).
- Evidence types: configuration snapshots, logs, tickets, review attestations, test reports, red-team reports, model cards.
- For AI: evaluation and red-team reports per release, gateway logs, AI register exports, model cards and impact assessments as evidence artefacts, versioned with the release.
- **Continuous audit**: dashboards and alerts on control drift; audit becomes a review of evidence already gathered (MedNova cut evidence prep from 6 weeks to 4 days).

`scripts/sec_assess.py` `controls` section builds the matrix for the regimes in scope from a built-in library of the controls above, reports coverage gaps per regime and the evidence automation %, and `--csv` exports the matrix.

Library control IDs (regime keys: `gdpr`, `hipaa`, `soc2`, `iso27001`, `eu_ai_act`, `nist_ai_rmf`, `iso42001`):
- §2 rows: `ACCESS`, `ENCRYPT`, `LOGGING`, `INCIDENT`, `PRIVACY`, `VENDOR`.
- §3 rows, in table order: `AI-REG`, `AI-RISK`, `AI-DATA`, `AI-DOC`, `AI-LOG`, `AI-TRANS`, `AI-HIL`, `AI-ROBUST`, `AI-PMM`, `AI-INC`, `AI-VENDOR`, `AI-IMPACT`.
- Statuses: `implemented`, `partial`, `planned`, `missing`. Other regimes (PCI DSS, NIS2, DORA…) go in `custom_controls` with their own `mapping`.

## 6. Compliance pitfalls

| Anti-pattern | Fix |
|---|---|
| Compliance as a checkbox: pass the audit, stay exposed | Risk-based controls; evidence as a by-product |
| One project per audit, evidence gathered by hand each time | Unified control set, mapped once, automated evidence |
| AI governance kept in a separate silo from security compliance | AI controls in the same matrix, sharing logging, access and vendor evidence |
| Citing clauses from memory | Use the matrix; verify current text before audits |
