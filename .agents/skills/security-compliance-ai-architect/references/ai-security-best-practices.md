# AI Security Best Practices: the Security Architecture View

What a security architect must make sure exists, decided and governed for any AI, ML, GenAI, RAG or agent system. Scale depth to the risk tier (§1).

## Contents
1. Risk tiers and minimum security controls
2. Threat catalogues: OWASP LLM Top 10 (2025) and MITRE ATLAS
3. AI security reference architecture
4. Prompt injection: defence in depth
5. Agents and tools: bounding agency
6. RAG and vector store security
7. Data protection and privacy for AI
8. Model and data supply chain
9. AI red-teaming and security evaluation
10. Monitoring, detection and AI incident response
11. AI governance for security
12. AI controls catalogue (IDs used by the script)
13. AI security pitfalls

---

## 1. Risk tiers and minimum security controls

Classify at intake; re-classify when scope, autonomy, data or audience changes.

| Tier | Typical trigger | Minimum security and compliance controls |
|---|---|---|
| **0 Prohibited** | Practices banned by law or policy (e.g. EU AI Act Art. 5 practices such as social scoring) | Reject at intake; record in the AI register |
| **1 High** | Consequential decisions about people (credit, employment, insurance, health, education, essential services), safety components, critical infrastructure | Everything in Tier 2, plus: impact assessment (DPIA/FRIA as applicable); second-line validation; human oversight with authority to override; immutable decision logs with model/prompt/data versions; fairness and robustness testing; isolated environment; in-jurisdiction processing; post-market monitoring; Architecture Board approval |
| **2 Medium / transparency** | Customer- or public-facing GenAI, chatbots, synthetic content, decision support with material influence, agents with write tools | Gateway with guardrails and redaction; user disclosure; red-team before launch and on change; injection test suite in CI; output validation; RAG ACL enforcement; human approval for state-changing actions; logging; kill switch |
| **3 Low / minimal** | Internal productivity, human uses the output | Approved providers via gateway; acceptable-use policy; register entry; standard security; basic telemetry |

## 2. Threat catalogues

### OWASP Top 10 for LLM Applications (2025)

| ID | Risk | What goes wrong | Key controls |
|---|---|---|---|
| LLM01 | Prompt injection | Direct or indirect (via documents, web pages, emails, tool results) instructions change model behaviour | Treat content as data; delimit and label untrusted input; input/output guardrails; least-privilege tools; approval for consequential actions; injection test suite |
| LLM02 | Sensitive information disclosure | Model reveals PII, secrets, confidential or other users' data | Data minimisation; redaction at the gateway; RAG ACLs; no secrets in prompts; output DLP; tenant isolation |
| LLM03 | Supply chain | Compromised models, datasets, plugins, packages | Approved-model list; provenance and licence; scanning; signing; ML-BOM; pinned versions |
| LLM04 | Data and model poisoning | Manipulated training, fine-tuning or RAG data creates backdoors or bias | Source allow-lists; provenance; anomaly checks; eval on golden and adversarial sets; separate eval data |
| LLM05 | Improper output handling | Model output passed unvalidated into SQL, shell, HTML, APIs | Treat output as untrusted user input; schema validation; encoding; parameterised calls; no direct execution |
| LLM06 | Excessive agency | Agents with too many tools, permissions or autonomy | Minimal tools; narrow scopes; delegated user-capped tokens; human approval; sandbox; budgets and step limits |
| LLM07 | System prompt leakage | Secrets or security logic in system prompts get exposed | Assume the system prompt is public; no secrets or authZ logic in prompts; enforce controls outside the model |
| LLM08 | Vector and embedding weaknesses | Cross-tenant leakage, unauthorised retrieval, embedding inversion, poisoned indexes | Permission-aware retrieval; per-tenant partitions; source validation; encryption; access logging |
| LLM09 | Misinformation | Hallucinated or wrong outputs relied upon | Grounding with citations; groundedness checks; confidence routing to humans; user disclosure; evaluation |
| LLM10 | Unbounded consumption | Cost or capacity exhaustion, model extraction via heavy querying | Quotas, rate limits, max tokens, budgets per app/user at the gateway; anomaly alerts |

### MITRE ATLAS

Use MITRE ATLAS (Adversarial Threat Landscape for AI Systems) to describe adversary tactics and techniques against AI (reconnaissance of models, ML supply-chain compromise, evasion, poisoning, model extraction/inversion, prompt injection, exfiltration via inference). It complements ATT&CK in threat models, red-team plans and detection engineering.

Also: NIST AI 600-1 (Generative AI Profile) for GenAI risk categories, and NIST's adversarial ML taxonomy for attack terminology.

## 3. AI security reference architecture

```
User / app / agent ──► Identity (IdP, workload identity, delegated tokens)
        │
        ▼
LLM / model gateway  (= Zero Trust PEP for model resources)
  authN/Z per app & user · quotas & budgets · input guardrails (injection, PII, policy)
  · routing to approved models only · output guardrails (schema, PII, toxicity, groundedness)
  · logging with versions · provider keys held here only
        │                      │                         │
        ▼                      ▼                         ▼
 Model providers /       Retrieval service         Agent runtime
 self-hosted serving     (permission-aware,        (tool registry, scoped creds from vault,
 (private endpoints)      per-tenant indexes)       approvals, sandbox, egress allow-list)
        │
        ▼
Telemetry → SIEM/SOAR (injection detections, tool anomalies, token spikes) → kill switch
Governance: AI register · model registry (signed artefacts) · eval & red-team reports · GRC evidence
```

Principles: controls are enforced **outside the model** (the model is not a security boundary); every model call passes the gateway; every tool call is separately authorised; every AI output is validated before it reaches a system or a person who will rely on it.

## 4. Prompt injection: defence in depth

No single control stops prompt injection. Layer them:
1. **Architecture**: minimise what a successful injection can do (least-privilege tools, no secrets in context, approvals for consequential actions, read-only by default). This is the most important layer.
2. **Separation**: system instructions separate from untrusted content; untrusted content clearly delimited and labelled as data; never concatenate retrieved content into instruction positions.
3. **Input guardrails**: injection classifiers, content policy, size limits, stripping hidden text and active markup from documents.
4. **Output guardrails**: schema validation, policy checks, URL/markdown sanitisation (prevent data exfiltration via rendered links/images).
5. **Detection**: log and alert on injection detections and anomalous tool use; feed signals to the SIEM.
6. **Testing**: direct and indirect injection suites in CI and in red-team exercises; 0 violations target for tool misuse.

## 5. Agents and tools: bounding agency

| Control | Detail |
|---|---|
| Agent identity | Registered workload identity with owner, purpose, tier |
| Delegation | User-capped delegated tokens; downstream sees user + agent |
| Tool allow-list | Only tools the task needs; descriptions reviewed; third-party tool servers authenticated |
| Scoped, short-lived credentials | Per tool, from a vault at call time; read and write separated |
| Human approval | Required for state-changing, financial, external-communication or irreversible actions; approver logged |
| Sandbox | Code execution in isolated sandboxes (gVisor/Kata/microVM-style); no host or network access by default |
| Egress allow-list | Agents reach only approved domains/APIs |
| Budgets and limits | Step limits, token and cost budgets, timeouts, loop detection |
| Audit | Every plan step, tool call, input hash and outcome logged with versions |
| Autonomy levels | Raise autonomy (assist → recommend → act with approval → act) only on evidence; adverse decisions about people stay human for Tier 1 |

## 6. RAG and vector store security

- **Permission-aware retrieval**: enforce the requesting user's entitlements at query time (ACL metadata on chunks, filter by user groups/attributes); test with users of different permissions.
- **Ingestion controls**: authoritative source allow-list; malware and hidden-text stripping; classification labels carried into chunk metadata; provenance per chunk.
- **Tenant isolation**: per-tenant indexes or enforced partition filters for multi-tenant systems.
- **Deletion and freshness**: deletions and permission changes propagate to the index within an agreed SLA.
- **Protect embeddings** as sensitive derived data: encryption, access logging; embeddings can leak source content.
- **Citations**: show sources so users can verify; groundedness checks on outputs.

## 7. Data protection and privacy for AI

- Classify data before it reaches prompts, training or indexes; minimise personal data.
- Redact PII/PHI at the gateway where not needed; tokenise where reversible use is required.
- Provider terms: zero data retention or no training on your data; in-region processing; contractual commitments recorded in vendor risk.
- Lawful basis and purpose for training data; DPIA for high-risk processing; Art. 22 considerations for automated decisions.
- Right to erasure: plan for logs, caches, indexes and fine-tuned weights (or keep personal data out of training).
- Retention of prompts and outputs: long enough for audit, short enough for privacy; logs access-controlled.

## 8. Model and data supply chain

- **Approved-model list** maintained by the AI platform/security team; new models enter via a review (radar Trial).
- Provenance, licence and model card for every model; prefer known publishers; pin versions and hashes.
- **Safe formats** (e.g. safetensors) instead of executable serialisation; scan artefacts for malicious code.
- **Sign** models and images; verify at load/deploy; keep an ML-BOM (models, datasets, versions, sources).
- Datasets: provenance, licence, PII scan, poisoning checks; keep eval sets separate and protected.
- Third-party AI vendors and embedded AI in SaaS: vendor risk assessment covering data use, retention, region, security certifications (SOC 2, ISO 27001, ISO 42001), sub-processors, incident notification, model change notices.

## 9. AI red-teaming and security evaluation

- **Before launch and on significant change** (Tier 1–2): structured red-team covering OWASP LLM Top 10 and ATLAS techniques relevant to the system: direct/indirect injection, jailbreaks, data exfiltration, system-prompt extraction, tool misuse, privilege escalation via agents, harmful content, unbounded consumption.
- **Automated adversarial suites in CI** for regressions; human red-team for novel attacks.
- Findings rated, owned and closed (or risk-accepted) before launch; retest on fix.
- Record results as evidence (EU AI Act Art. 15 robustness/cybersecurity; SOC 2/ISO testing evidence).

## 10. Monitoring, detection and AI incident response

- **Telemetry**: gateway logs (who, which model/version, guardrail outcomes, tokens, cost), tool-call logs, retrieval logs, injection detections, refusal and override rates — with PII redacted.
- **Detections in the SIEM**: injection spikes, unusual tool sequences, data-volume anomalies in outputs, token/cost spikes, access to sensitive indexes, new or unapproved model endpoints (AI-SPM).
- **AI incident types**: prompt-injection compromise, data leakage via model, harmful or wrong outputs at scale, model or data poisoning, provider compromise or unannounced model change, cost runaway.
- **Playbooks**: kill switch (drop to review-only or deterministic fallback), revoke agent credentials, roll back model/prompt/policy/index version, purge poisoned documents and rebuild index, notify per obligations (GDPR 72 h, HIPAA, EU AI Act serious incidents), post-incident eval and red-team.
- Test the kill switch and rollback regularly.

## 11. AI governance for security

- **AI register**: every AI system including bought and embedded AI, with owner, purpose, tier, data classes, models, status.
- **Acceptable-use policy**: no confidential data in unapproved AI tools; provide approved alternatives (gateway, enterprise assistants) to defeat shadow AI.
- **Three lines of defence**: delivery teams (first), AI risk / model risk / security / privacy (second, independent validation and release sign-off for Tier 1), internal audit (third).
- **Design review gate** for AI systems: threat model, tier, controls, red-team plan, evidence plan.
- **Change triggers** for re-review: new model or provider, new tool for an agent, new data source, autonomy increase, new audience, incidents.
- **Literacy**: staff trained on safe AI use and verifying outputs; engineers on AI threats; champions per team.

## 12. AI controls catalogue (IDs used by the script)

| ID | Control | Addresses |
|---|---|---|
| AI-GW | All model calls via enterprise gateway; provider keys only there; quotas and budgets | LLM02, LLM10, shadow AI |
| AI-IG | Input guardrails: injection detection, content policy, size limits, hidden-text stripping | LLM01 |
| AI-OG | Output validation: schema, encoding, PII, toxicity, URL sanitisation; output treated as untrusted | LLM05, LLM02 |
| AI-RED | PII/PHI redaction and data minimisation in prompts and logs | LLM02 |
| AI-ACL | Permission-aware retrieval; tenant isolation; deletion propagation | LLM08, LLM02 |
| AI-SRC | Ingestion source allow-list, provenance, poisoning checks | LLM04, LLM01 (indirect) |
| AI-AGT | Agent identity, delegated tokens, per-tool scopes, egress allow-list, budgets | LLM06 |
| AI-HIL | Human approval for consequential actions; human oversight for Tier 1 decisions | LLM06, LLM09 |
| AI-SBX | Sandboxed code/tool execution | LLM06, LLM05 |
| AI-SUP | Approved models, provenance, safe formats, scanning, signing, ML-BOM, pinned versions | LLM03, LLM04 |
| AI-SPL | No secrets or authZ logic in system prompts | LLM07 |
| AI-GRD | Grounding with citations, groundedness checks, confidence routing, disclosure | LLM09 |
| AI-EVAL | Eval + injection/adversarial suites gate every behaviour-changing release | LLM01, LLM04, LLM09 |
| AI-RT | Red-team before launch and on significant change | all |
| AI-MON | AI telemetry to SIEM; detections; AI-SPM | all |
| AI-IR | AI incident playbooks; tested kill switch and rollback | all |
| AI-REG | AI register, risk tiering, acceptable use, vendor AI risk | governance |
| AI-LOG | Decision logging with model/prompt/data versions, retention | traceability, EU AI Act Art. 12 |

## 13. AI security pitfalls

| Anti-pattern | Fix |
|---|---|
| Relying on the system prompt ("never reveal…") as the control | Enforce controls outside the model; assume the prompt leaks |
| Agents with a shared admin API key | Agent identity, delegated user-capped tokens, per-tool scopes, approvals |
| RAG index built from SharePoint without permissions | Permission-aware retrieval tested per role |
| Blocking ChatGPT-style tools without an alternative | Approved gateway and tools first, then block via SSE/CASB |
| Downloading open-weight models from anywhere | Approved list, safe formats, scanning, signing |
| Model output rendered as HTML or executed | Treat output as untrusted; validate and encode |
| No AI scenarios in the incident response plan | AI playbooks, kill switch, rollback, notification paths |
| Red-team once at launch | Automated suites in CI + red-team on change |
