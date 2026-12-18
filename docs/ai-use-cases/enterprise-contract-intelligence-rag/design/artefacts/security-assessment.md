# Security assessment: Enterprise Contract Intelligence (target design, planned controls)

## Control-once matrix

| Control | Status | Owner | Evidence auto | GDPR | HIPAA | SOC 2 (TSC) | ISO 27001:2022 | EU AI Act | NIST AI RMF 1.0 | ISO/IEC 42001 |
|---|---|---|---|---|---|---|---|---|---|---|
| ACCESS Access control & strong authentication | planned | IAM lead | no | Art. 32 | §164.312(a), (d) | CC6.1–CC6.3 | A.5.15, A.8.5 |  |  |  |
| ENCRYPT Encryption at rest and in transit | planned | Cloud platform lead | no | Art. 32(1)(a) | §164.312(a)(2)(iv), (e) | CC6.1, CC6.7 | A.8.24 |  |  |  |
| LOGGING Logging & monitoring | planned | SOC manager | no | Art. 5(2), Art. 32 | §164.312(b) | CC7.2 | A.8.15, A.8.16 |  |  |  |
| INCIDENT Incident response & breach notice | partial | CISO | no | Art. 33–34 (72 h) | §164.400–414 (60 days) | CC7.3–CC7.5 | A.5.24–A.5.26 |  |  |  |
| PRIVACY Data inventory & privacy rights | planned | Privacy officer | no | Art. 30, Art. 15–22 | §164.524 (access) | Privacy (P series) | A.5.12, A.5.34 |  |  |  |
| VENDOR Third-party / vendor risk | partial | Procurement risk | no | Art. 28 | BAAs, §164.308(b) | CC9.2 | A.5.19–A.5.22 |  |  |  |
| AI-REG AI system register and risk classification | planned | AI governance lead | no |  |  |  |  | Art. 5; Art. 6 + Annex III | GOVERN, MAP | AI inventory & impact (verify clause) |
| AI-RISK AI risk management across the lifecycle | planned | AI governance lead | no |  |  |  |  | Art. 9 | GOVERN, MAP, MEASURE, MANAGE | AI risk assessment & treatment (verify clause) |
| AI-DATA Data governance and quality for training/evaluation | planned | Legal operations | no | Art. 5, Art. 30 |  |  |  | Art. 10 | MAP, MEASURE | Data for AI systems (verify clause) |
| AI-DOC Technical documentation (model/system cards) | planned | AI platform lead | no |  |  |  |  | Art. 11 + Annex IV | GOVERN, MAP | AI system documentation (verify clause) |
| AI-LOG Decision logging with model/prompt/data versions | planned | AI platform lead | no |  |  |  |  | Art. 12 | MEASURE, MANAGE | (verify clause) |
| AI-TRANS Transparency to deployers and users | planned | Product owner | no | Art. 13–15 |  |  |  | Art. 13; Art. 50 | GOVERN, MAP | (verify clause) |
| AI-HIL Human oversight / approval | planned | Head of legal operations | no | Art. 22 |  |  |  | Art. 14 | MANAGE | (verify clause) |
| AI-ROBUST Accuracy, robustness and cybersecurity incl. adversarial testing | planned | AI platform lead | no |  |  |  |  | Art. 15 | MEASURE | (verify clause) |
| AI-PMM Post-market monitoring of AI systems | planned | AI platform lead | no |  |  |  |  | Art. 72 | MANAGE | Monitoring & continual improvement (verify clause) |
| AI-INC Serious AI incident reporting | planned | CISO | no |  |  |  |  | Art. 73 | MANAGE | (verify clause) |
| AI-VENDOR AI vendor / model provider risk | planned | Procurement risk | no |  |  |  |  | Value-chain obligations (verify article) | GOVERN | Supplier relationships (verify clause) |
| AI-IMPACT Impact assessment for affected people | planned | Privacy officer | no | Art. 35 (DPIA) |  |  |  | Art. 27 (FRIA, certain deployers) | MAP | AI impact assessment (verify clause) |

| Regime | Controls | Coverage | Gaps (missing / planned / partial) |
|---|---|---|---|
| GDPR | 10 | 10% | ACCESS, ENCRYPT, LOGGING, INCIDENT, PRIVACY, VENDOR, AI-DATA, AI-TRANS, AI-HIL, AI-IMPACT |
| HIPAA | 6 | 17% | ACCESS, ENCRYPT, LOGGING, INCIDENT, PRIVACY, VENDOR |
| SOC 2 (TSC) | 6 | 17% | ACCESS, ENCRYPT, LOGGING, INCIDENT, PRIVACY, VENDOR |
| ISO 27001:2022 | 6 | 17% | ACCESS, ENCRYPT, LOGGING, INCIDENT, PRIVACY, VENDOR |
| EU AI Act | 12 | 0% | AI-REG, AI-RISK, AI-DATA, AI-DOC, AI-LOG, AI-TRANS, AI-HIL, AI-ROBUST, AI-PMM, AI-INC, AI-VENDOR, AI-IMPACT |
| NIST AI RMF 1.0 | 12 | 0% | AI-REG, AI-RISK, AI-DATA, AI-DOC, AI-LOG, AI-TRANS, AI-HIL, AI-ROBUST, AI-PMM, AI-INC, AI-VENDOR, AI-IMPACT |
| ISO/IEC 42001 | 12 | 0% | AI-REG, AI-RISK, AI-DATA, AI-DOC, AI-LOG, AI-TRANS, AI-HIL, AI-ROBUST, AI-PMM, AI-INC, AI-VENDOR, AI-IMPACT |

Evidence automated for **0%** of implemented/partial controls.

## AI systems

### Contract Q&A assistant (RAG) (rag) — Tier 3 Low / minimal

Reason: internal, human uses the output.

Applicable OWASP LLM risks: LLM01 Prompt injection, LLM02 Sensitive information disclosure, LLM03 Supply chain, LLM04 Data and model poisoning, LLM07 System prompt leakage, LLM08 Vector and embedding weaknesses

Required controls: AI-ACL, AI-EVAL, AI-GW, AI-IG, AI-OG, AI-RED, AI-REG, AI-SPL, AI-SRC, AI-SUP
Missing controls: AI-ACL, AI-EVAL, AI-GW, AI-IG, AI-OG, AI-RED, AI-REG, AI-SPL, AI-SRC, AI-SUP
- Indirect prompt injection via ingested content is the default threat; minimise agency.

### Clause extraction service (genai) — Tier 3 Low / minimal

Reason: internal, human uses the output.

Applicable OWASP LLM risks: LLM01 Prompt injection, LLM02 Sensitive information disclosure, LLM03 Supply chain, LLM05 Improper output handling, LLM07 System prompt leakage

Required controls: AI-EVAL, AI-GW, AI-IG, AI-OG, AI-RED, AI-REG, AI-SPL, AI-SUP
Missing controls: AI-EVAL, AI-GW, AI-IG, AI-OG, AI-RED, AI-REG, AI-SPL, AI-SUP
- Indirect prompt injection via ingested content is the default threat; minimise agency.

Control IDs: see references/ai-security-best-practices.md §12.

## Warnings

- controls: AI regime clauses marked 'verify' must be checked against the current text; EU AI Act obligations depend on role (provider/deployer) and application dates
- ai_systems: tiers are provisional; confirm with AI risk / second line and the user's jurisdiction

