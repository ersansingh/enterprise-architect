# SaaS/PaaS Sourcing and Vendor Management

## 1. Sourcing decision tree

1. Is it a **commodity capability** (payroll, CRM, ITSM)? → Yes: **SaaS: configure, don't customise.**
2. No → Is it a **core differentiator needing unique IP**? → Yes: **custom build (cloud-native).**
3. No → **PaaS / low-code platform.**

Link this to the business heat map: commodity usually means a Tolerate/Maintain capability; differentiators are Invest capabilities.

**For AI:**
1. Is the AI need commodity (meeting notes, generic writing help, ITSM ticket summaries)? → Use **embedded AI in existing SaaS** or an approved AI SaaS. Configure, review data terms, register it.
2. Is it a differentiator built on proprietary data or process (underwriting insight, claims triage)? → **Build on the enterprise AI platform** (LLM gateway, retrieval, evaluation), using foundation models through APIs. Fine-tune only with evidence.
3. Otherwise → a **specialised AI product** or low-code AI platform, behind your gateway where possible.

## 2. Weighted vendor scorecard (scores 1–5)

| Criterion | Weight | Vendor A | Vendor B |
|---|---|---|---|
| Functional fit | 25% | 4 | 3 |
| Security and compliance (SOC 2, ISO 27001) | 20% | 5 | 4 |
| Integration and APIs | 15% | 3 | 5 |
| 3-year TCO | 20% | 3 | 4 |
| Lock-in and exit terms | 10% | 2 | 4 |
| Vendor viability | 10% | 4 | 3 |
| **Weighted total** | 100% | **3.65** | **3.80** |

Vendor B wins on security, integration and exit terms despite weaker feature fit.

Rules:
- Agree criteria and weights **before** scoring, with the stakeholders who decide.
- Score with evidence: demos on your scenarios, reference calls, security questionnaires, a proof of concept for top risks.
- Run a **sensitivity check**: shift weights by ±5 points. If the winner flips, the totals are too close to decide on arithmetic alone; decide on the criteria that are hardest to fix later (security, integration, exit), and record why.
- Never change weights after seeing scores to get a preferred answer.

## 3. Vendor lifecycle

Select → Contract and SLA → Onboard → Monitor (usage, spend) → Renew or exit.

**Pitfall:** customising SaaS so heavily that every vendor upgrade breaks. **Fix:** adopt the vendor's standard process; extend through APIs; agree data-exit clauses up front.

Monitor: licence utilisation (shelfware), spend vs contract, SLA performance, security posture changes, roadmap changes (including AI features the vendor switches on by default).

## 4. AI vendor due diligence (add to the scorecard)

Add these as criteria, or as pass/fail gates for Tier 1–2 use:

| Criterion | What good looks like |
|---|---|
| Data use and training rights | Your data and outputs are not used to train vendor models without explicit opt-in; contractual |
| Retention and deletion | Zero or short retention for prompts and outputs; deletion on request and at exit |
| Residency | Processing and storage in required regions; sub-processors listed |
| Model versioning and deprecation | Pinned versions available; advance notice (e.g. ≥ 6 months) before deprecation or behaviour changes |
| Evaluation evidence | Vendor shares evaluation methods and results; you can run your own evaluation set in a trial |
| Security for AI | Prompt-injection and data-leakage defences; tenant isolation; SSO; audit logs |
| Regulatory support | Documentation to meet your obligations (e.g. EU AI Act transparency, technical documentation for high-risk use); ISO/IEC 42001 or equivalent where relevant |
| Transparency and control | Admin controls to enable or disable AI features; logging of AI interactions |
| IP and indemnity | Output IP terms; indemnity for third-party IP claims |
| Pricing model | Predictable unit pricing (per user, per call or per token); spend caps; price-change notice |
| Portability and exit | Export of data, prompts, configurations, fine-tuned assets; works behind your LLM gateway; no proprietary lock on embeddings or indexes |

Suggested AI-weighted scorecard (adjust and agree): functional fit 20%, security and compliance 15%, **AI data terms and residency 15%**, integration and APIs 10%, 3-year TCO 15%, lock-in and exit 10%, vendor viability 5%, **evaluation results on your data 10%**.

## 5. Embedded AI in existing SaaS

Vendors increasingly switch on AI features in products you already own. Treat each one as a change:
- Review data terms, residency and admin controls before enabling.
- Register the feature in the AI register (application + feature), with owner and risk tier.
- Decide on enablement per user group; communicate acceptable use.
- Re-check at renewal: are you paying for AI add-ons nobody uses?
