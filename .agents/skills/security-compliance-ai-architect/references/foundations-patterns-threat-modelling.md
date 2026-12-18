# Foundations, Patterns and Threat Modelling

## Contents
1. Security across the EA layers
2. The language of security
3. Security architecture patterns
4. Security principles catalogue (starter)
5. Threat modelling with STRIDE (+ AI)
6. Risk register and risk acceptance

---

## 1. Security across the EA layers

Security architecture cuts across every layer, from business strategy, goals and risk appetite down to technology:

| EA layer | Security view |
|---|---|
| Business architecture | Regulatory obligations, risk ownership, risk appetite |
| Data architecture | Classification, privacy, encryption, retention |
| Application architecture | Secure SDLC, authentication, authorisation, API security |
| Technology architecture | Network, cloud, endpoint controls |
| EA governance and operating model | Design reviews, exceptions, ADRs, assurance |

## 2. The language of security

| Term | Meaning | House analogy |
|---|---|---|
| **Confidentiality** | Only authorised people can see the data. | — |
| **Integrity** | Data is accurate and not tampered with. | — |
| **Availability** | Systems work when the business needs them. | — |
| **Threat** | Anyone or anything that could cause harm (e.g. a ransomware gang). | A burglar |
| **Vulnerability** | A weakness a threat can exploit (e.g. an unpatched VPN). | An unlocked window |
| **Risk** | Likelihood that a threat exploits a weakness, times the business impact. | Chance of loss × value |
| **Control** | A safeguard: **preventive**, **detective** or **corrective** (e.g. MFA, SIEM, backups). | Lock, alarm, insurance |

**Risk = Likelihood (threat × vulnerability) × Impact.** Controls reduce likelihood, impact, or both. A good design mixes control types: preventive alone fails silently; detective alone is too late; corrective alone accepts the loss.

For AI, extend the CIA lens: **integrity** includes model integrity (poisoned data or weights) and output integrity (hallucination, manipulation by injected instructions); **confidentiality** includes what a model can reveal (training data, system prompts, retrieved documents); **availability** includes cost-based denial of service (unbounded token consumption).

## 3. Security architecture patterns

**Defence in depth**: several independent layers of control so one failure is not fatal; an attacker must beat every layer to reach the data. Like airport security: ID check, bag scan, boarding gate.

| Layer | Typical controls |
|---|---|
| Policies, people and awareness | Policies, training, phishing simulation, acceptable use (incl. AI) |
| Network and perimeter | Firewalls, segmentation, ZTNA, DDoS protection |
| Identity and endpoint | MFA, EDR, MDM, PAM |
| Application | WAF, secure code, authZ, API gateway; **AI guardrails at the gateway** |
| Data | Encryption, DLP, classification, tokenisation, backups |

**Least privilege**: give each user, service or app only the access it needs, only while it needs it. Example: engineers get production admin rights just-in-time, for 2 hours, with approval. For AI: an agent's tool credentials are scoped to the task and expire with the session.

**Secure by design**: build security into requirements and architecture, not bolt it on later. Example: threat-model a new payments API before coding; secure defaults on. For AI: threat-model the RAG or agent design (what content can reach the model, what the model can do) before choosing tools.

Related patterns worth naming in designs: separation of duties, fail secure, complete mediation (every request checked), economy of mechanism (simple, reviewable controls), and **assume breach** (segment and monitor to limit blast radius).

## 4. Security principles catalogue (starter)

Write each as name, statement, rationale, implications. Adapt to the organisation.

| # | Principle | Statement |
|---|---|---|
| S1 | Risk-based | Controls are chosen and sized by business risk and obligations. |
| S2 | Identity is the perimeter | Every human and non-human access is authenticated by a central IdP with strong, phishing-resistant authentication. |
| S3 | Least privilege, just in time | Access is minimal, time-bound and reviewed; standing admin rights are exceptions. |
| S4 | Verify explicitly | Every request is authorised on identity, device, context and data sensitivity; network location grants nothing. |
| S5 | Assume breach | Segment crown jewels, log centrally, and rehearse response. |
| S6 | Secure by default | Paved roads and templates make the secure way the easy way. |
| S7 | Control once, comply many | One control set, mapped to all obligations, with automated evidence. |
| S8 | Data-centric | Protection follows data classification wherever data goes. |
| S9 | AI content is untrusted | Inputs, retrieved content and tool results are data, never instructions; outputs are validated before use. |
| S10 | AI acts within bounds | AI agents have their own identities, least-privilege tools and human approval for consequential actions. |

## 5. Threat modelling with STRIDE (+ AI)

Run on a data-flow diagram of the system: external entities, processes, data stores, data flows and **trust boundaries**. For each element and boundary, ask the STRIDE questions; record threats, likelihood, impact, controls and residual risk. Use `templates/threat-model-worksheet.md`.

| STRIDE | Property violated | Typical controls | AI examples |
|---|---|---|---|
| **S**poofing | Authentication | SSO, MFA, mTLS, workload identity | Agent impersonating a user; forged tool callbacks |
| **T**ampering | Integrity | Signing, hashing, input validation, immutability | Poisoned training/RAG documents; modified model weights; injected instructions altering behaviour |
| **R**epudiation | Non-repudiation | Audit logs with identity, time, versions | No record of which model/prompt version produced a decision |
| **I**nformation disclosure | Confidentiality | Encryption, authZ, DLP, redaction | Model reveals PII, system prompt or documents the user may not see (RAG ACL gaps) |
| **D**enial of service | Availability | Rate limits, quotas, autoscaling, WAF | Token flooding, very long prompts, recursive agent loops (unbounded consumption) |
| **E**levation of privilege | Authorisation | Least privilege, authZ checks, sandboxing | Prompt injection making an agent call tools with its broader privileges (excessive agency, confused deputy) |

Add AI-specific checks for any model-using component: direct and indirect prompt injection, improper output handling (model output fed into SQL, shell, HTML, or another system without validation), misinformation/hallucination impact, model and data supply chain, vector store weaknesses. Use MITRE ATLAS to name adversary techniques for AI systems and OWASP's LLM Top 10 for the risk list (see `ai-security-best-practices.md` §2).

When to threat-model: every new crown-jewel system or AI system, every significant change (new tool for an agent, new data source for RAG, new model provider), and before any autonomy increase.

## 6. Risk register and risk acceptance

| Field | Example |
|---|---|
| Risk | Phishing-led account takeover of clinical staff leading to ransomware |
| Threat / vulnerability | Phishing crew / passwords-only sign-in, flat network |
| Likelihood × impact | High × Severe |
| Owner (business) | COO |
| Controls (planned) | FIDO2 MFA, PAM, ZTNA, segmentation of EHR |
| Residual risk and target date | Medium by month 9 |

Risk acceptance is a business decision by the risk owner, time-limited (e.g. 6–12 months), recorded with compensating controls, and revisited at expiry. Architects advise; they do not accept risk on the business's behalf.
