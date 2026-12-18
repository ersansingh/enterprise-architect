# AI Project Best Practices: the EA View

What an enterprise architect must make sure exists, decided and governed, for any AI initiative. Scale the depth to the risk tier (§2).

## Contents
1. Problem framing and pattern selection
2. Risk tiering and regulatory alignment
3. Data readiness and governance
4. Evaluation (before, during, after build)
5. Guardrails, security and privacy
6. Human oversight and autonomy levels
7. MLOps / LLMOps lifecycle
8. Observability, resilience and FinOps
9. AI architecture principles catalogue
10. AI Architecture Building Block (ABB) catalogue
11. AI clauses for Architecture Contracts
12. Operating model, roles and literacy
13. Documentation set per AI system

---

## 1. Problem framing and pattern selection

- **Start with the decision or task, not the model.** Write down who uses the output, what they do with it, and what a wrong output costs.
- **Measure the baseline first**: current cycle time, cost per transaction, error rate, backlog. No baseline means no provable value.
- **Pick the simplest pattern that hits the KPI**, in this order of preference: rules or deterministic automation → classical/predictive ML → LLM with retrieval (RAG) → fine-tuned model → agent with tools. Each step right adds capability and adds risk, cost and operational burden.
- **Classify the problem**: predictive (classify/forecast/detect), generative (draft/summarise), knowledge retrieval (Q&A), conversational, document intelligence (extract), decision automation / agentic.
- **Feasibility spike before commitment**: time-boxed (2–4 weeks), on representative real data, measured against the eval set. Record the result as an Assessment in the repository.
- **Define kill criteria** up front: the eval scores, adoption or unit cost that would stop or pivot the initiative.

## 2. Risk tiering and regulatory alignment

Classify every AI system at intake (Phase A) and re-classify when scope, autonomy or data change (Phase H).

| Tier | Typical trigger | Minimum controls |
|---|---|---|
| **Tier 0 Prohibited** | Practices banned by law or policy (e.g. social scoring, manipulative techniques, certain biometric uses under the EU AI Act) | Reject at intake |
| **Tier 1 High** | Consequential decisions about people (credit, employment, insurance pricing/claims denial, health, education, legal, essential services), safety components, critical infrastructure | Full model risk management; impact assessment; documented data governance; pre-deployment validation incl. fairness and robustness; human oversight with authority to override; logging and traceability; post-market monitoring; Architecture Board approval |
| **Tier 2 Medium / transparency** | Customer- or public-facing GenAI, chatbots, synthetic content, internal decision support with material influence | Disclosure to users; guardrails; PII handling; hallucination/groundedness monitoring; red-team before launch; human escalation path |
| **Tier 3 Low / minimal** | Internal productivity, low-impact assistance with human use of output | Acceptable-use policy; register entry; basic telemetry; standard security |

Reference models to map controls against (use as content in the ADM, not as a separate method):
- **EU AI Act**: risk classes (unacceptable, high, limited/transparency, minimal) plus obligations for general-purpose AI models. High-risk obligations include risk management, data governance, technical documentation, record-keeping, transparency, human oversight, accuracy/robustness/cybersecurity, and post-market monitoring. Check current application dates and guidance for the user's jurisdiction; do not assume.
- **NIST AI RMF 1.0**: GOVERN, MAP, MEASURE, MANAGE functions, plus the Generative AI profile.
- **ISO/IEC 42001**: AI management system (AIMS), certifiable; ISO/IEC 23894 for AI risk management.
- Sector rules: e.g. model risk management guidance in banking (SR 11-7 style), HIPAA for PHI, GDPR/UK GDPR automated decision-making rules.

## 3. Data readiness and governance

- **Lineage and ownership** for every data set used in training, evaluation, retrieval and inference. Each has a named owner.
- **Lawful basis and purpose**: data collected for one purpose is not automatically usable for training. Record consent, contracts and licences (including for third-party and scraped content).
- **Residency and transfer**: where data is stored, processed and sent (including to model providers). Prefer zero-data-retention terms and in-region inference where required.
- **Quality and representativeness**: completeness, accuracy, timeliness, coverage of edge cases and sub-populations; bias analysis on protected attributes where decisions affect people.
- **Separation**: training, validation, evaluation (golden) and production data kept separate; evaluation data never leaks into training or few-shot prompts.
- **RAG corpus hygiene**: authoritative sources only; chunking and metadata standards; **access-control propagation** (users only retrieve what they may see); freshness and re-indexing schedule; deletion propagates to the index.
- **Right to erasure**: plan how deletions reach embeddings, caches, logs and (where relevant) fine-tuned weights, or avoid personal data in training.
- **Retention** for prompts, outputs and logs: long enough for audit, short enough for privacy.

## 4. Evaluation (before, during, after build)

Evaluation is the AI equivalent of acceptance testing and must be designed in Phase A/C, not after build.

- **Metrics linked to the business KPI**: e.g. extraction field accuracy, classification precision/recall at the operating threshold, answer groundedness/faithfulness, task success rate, refusal correctness, latency, cost per call.
- **Golden evaluation set**: representative, versioned, labelled by domain experts, includes edge cases and adversarial cases; refreshed on a schedule.
- **Thresholds and sign-off**: agreed pass/fail thresholds and who signs off (business owner + model risk for Tier 1).
- **Gate every change**: model version, prompt, retrieval config, policy or tool change re-runs the eval suite in CI. No silent changes.
- **Fairness and robustness tests** for Tier 1: subgroup performance, perturbation, distribution shift.
- **Red-teaming** for GenAI and agents: prompt injection (direct and indirect via retrieved content), jailbreaks, data exfiltration, harmful content, tool misuse.
- **LLM-as-judge** is useful for scale but must be calibrated against human labels and periodically re-checked; never the only oracle for Tier 1.
- **Online evaluation**: sample production traffic for human review; track override rate, user feedback and drift.
- Label results **REAL** (production-like data) vs **SYNTHETIC**. Gates close only on REAL evidence.

## 5. Guardrails, security and privacy

- **Input controls**: authentication and authorisation, rate limits, input size limits, PII detection and redaction, prompt-injection detection, content policy.
- **Treat retrieved and user content as data, never instructions**: delimit it, and never let it change tool permissions or system policy.
- **Output controls**: schema validation for structured outputs, groundedness/citation checks, toxicity and policy filters, PII leakage checks, confidence thresholds that route to humans.
- **Agents and tools**: allow-list of tools; least-privilege credentials per tool; **approval before any state-changing or irreversible action**; sandboxed code execution; per-session budgets and step limits.
- **Model access through a gateway**: central place for authentication, routing, quotas, logging, redaction, provider failover, and cost attribution. It also kills shadow AI.
- **Secrets and keys**: never in prompts, code or logs; managed secrets; private endpoints.
- **Supply chain**: approved-model list; provenance and licence of open-weight models; scan model artefacts; pin versions.
- **Logging**: enough to reconstruct a decision (inputs, retrieved context IDs, model/prompt/policy versions, output, reviewer action) without storing more personal data than needed.

## 6. Human oversight and autonomy levels

| Level | Description | Typical evidence to move up |
|---|---|---|
| L0 Assist | AI suggests; human does the work | Usage and usefulness data |
| L1 Recommend | AI drafts; human approves every output | Override rate low and stable; eval thresholds met on REAL data |
| L2 Act with approval | AI acts on a defined low-risk segment after approval rules; humans review exceptions | Error cost measured; sampling shows quality holds |
| L3 Act autonomously | Straight-through on a proven segment; humans audit samples | Sustained production metrics; kill switch tested; regulator/policy allows |

- Humans must have the **information, time and authority** to override. A rubber-stamp review is not oversight.
- Adverse decisions about people (denials, rejections) normally stay at L1 for Tier 1 systems.
- Design the **review UI** and reviewer capacity as part of the architecture (Zachman Who column).
- Capture reviewer decisions as labelled feedback for evaluation and improvement.

## 7. MLOps / LLMOps lifecycle

- **Version everything that changes behaviour**: data sets, features, model weights, prompts, retrieval config, policies and thresholds, tool definitions. Store them as configuration/data with change control, not buried in code.
- **Registries**: model registry with stages (experimental → staging → production → retired), prompt/policy registry, dataset catalogue.
- **CI/CD with eval gates**: build → unit tests → eval suite → security scans → staged rollout (shadow/canary/blue-green) → monitoring → automatic rollback on breach.
- **Reproducibility**: any production output can be traced to the exact versions that produced it.
- **Retraining and re-indexing**: triggers (drift, schedule, data volume, incidents), with the same eval gate as a new release.
- **Provider change management**: model deprecations and silent provider updates are change events. Pin model versions where possible and re-run evals on any change.
- **Decommissioning**: retire models, data, indexes and access cleanly; update the register.

## 8. Observability, resilience and FinOps

**Observability**
- Traces across request → guardrail → retrieval → model → tool → response, with versions as attributes.
- Metrics: latency (p50/p95), error rate, token usage, cost, guardrail triggers, refusal rate, groundedness score on samples, override rate, drift indicators.
- SLOs for the AI service and alerts linked to runbooks. AI-quality alerts are Phase H triggers.

**Resilience**
- Deterministic fallback (rules, queue to human, cached answer) when the model is unavailable or confidence is low.
- Multi-provider or multi-region routing for critical paths; timeouts, retries with jitter, circuit breakers, rate-limit queues.
- **Kill switch**: one control that drops the system to review-only or fallback mode, tested regularly.

**FinOps**
- **Unit economics**: cost per transaction (model + retrieval + infra + human review) vs the manual baseline, per transition.
- Levers: model tiering/routing (small model first, escalate to a frontier model), prompt and context trimming, prompt/semantic caching, batch processing for non-interactive work, right-sized self-hosting only at proven volume.
- Budgets and quotas per application/tenant at the gateway; cost anomaly alerts.

## 9. AI architecture principles catalogue (starter set)

Write each as name, statement, rationale, implications. Adapt to the organisation.

| # | Principle | Statement |
|---|---|---|
| AI-1 | Outcome before model | AI is adopted only against a measured business outcome with a baseline and kill criteria. |
| AI-2 | Simplest effective pattern | Use the least complex technique (rules → ML → RAG → fine-tune → agent) that meets the KPI. |
| AI-3 | Humans accountable | Every AI system has a named accountable owner; humans decide adverse outcomes about people. |
| AI-4 | Evaluate before and after release | No AI change reaches production without passing agreed evaluation thresholds; production quality is monitored. |
| AI-5 | Data is governed at the source | AI uses only data with known lineage, lawful basis, quality and residency. |
| AI-6 | Secure by design | Untrusted content is data, not instructions; tools are least-privilege; state-changing actions need approval. |
| AI-7 | Provider-neutral by design | Models are accessed through an enterprise gateway against ABBs; every external model has an exit plan. |
| AI-8 | Traceable and explainable | Every output can be traced to the data, model, prompt and policy versions that produced it, with an explanation suited to the audience. |
| AI-9 | Fail safe | Every AI service has a deterministic fallback and a tested kill switch. |
| AI-10 | Cost-aware | Unit cost is measured and must beat the baseline at each transition. |
| AI-11 | Register everything | All AI systems, including bought and embedded AI, are in the AI register with risk tier and owner. |

## 10. AI Architecture Building Block (ABB) catalogue

Product-neutral ABBs; choose SBBs in Phase E.

| Domain | ABB | Purpose |
|---|---|---|
| Access | Model / LLM gateway | Routing, auth, quotas, logging, redaction, failover, cost attribution |
| Orchestration | Prompt and workflow orchestrator | Assemble context, call models and tools, manage state |
| Orchestration | Agent runtime + tool registry | Plan/act loops with allow-listed tools and approval hooks |
| Knowledge | Document ingestion and chunking | Parse, clean, chunk, enrich metadata |
| Knowledge | Embedding service + vector index | Semantic retrieval with access-control filters |
| Model | Model serving / provider access | Host or call models with versioning |
| Model | Model registry | Versions, stages, lineage, approvals |
| Model | Feature store (predictive ML) | Consistent features for training and serving |
| Control | Prompt and policy registry | Versioned prompts, thresholds, business rules as data |
| Control | Input/output guardrails | Injection, PII, toxicity, schema and groundedness checks |
| Control | Human review workbench | Queue, context, decision capture, SLA tracking |
| Quality | Evaluation service | Golden sets, offline/online eval, LLM-as-judge calibration, reports |
| Quality | Feedback capture | User and reviewer feedback as labelled data |
| Operations | AI observability | Traces, metrics, quality monitors, drift, cost |
| Operations | Fallback and kill switch | Deterministic alternative and global disable |
| Governance | AI system register | Inventory, owner, tier, status, documents |
| Governance | Model and data documentation | Model cards, data sheets, impact assessments |

## 11. AI clauses for Architecture Contracts (Phase G)

Add these to the contract between architecture and the delivery team, scaled by tier:

1. **Scope and purpose**: approved use, out-of-scope uses, autonomy level, risk tier.
2. **Evaluation**: metrics, golden set version, thresholds, sign-off roles; re-run on every behaviour-changing release.
3. **Human oversight**: where humans review, their authority, capacity and SLA; adverse decisions policy.
4. **Data**: approved sources, lawful basis, residency, retention, deletion propagation.
5. **Security**: guardrails required, tool permissions, red-team before launch, secrets handling.
6. **Traceability**: what is logged, how long, who can access; reproducibility of decisions.
7. **Monitoring**: production quality metrics, drift and cost alerts, dashboards, owners.
8. **Resilience**: fallback behaviour, kill switch, tested restore and rollback.
9. **Cost**: unit cost target, budgets, quotas.
10. **Provider terms**: data use and retention, region, version pinning, deprecation notice, exit plan.
11. **Documentation**: model card, data sheet, impact assessment, runbook, register entry kept current.
12. **Change triggers**: which changes require architecture re-review (Phase H).

## 12. Operating model, roles and literacy

- Choose an AI operating model that fits maturity: centralised CoE (early), federated hub-and-spoke (scaling), platform-as-a-product (high maturity).
- Roles to name: business owner (accountable), product owner, AI/ML engineers, data owner/steward, model risk/validation (second line), security, privacy/DPO, architects, reviewers (HITL).
- Three lines of defence: delivery teams (first), risk/compliance/model validation (second), internal audit (third).
- Literacy by persona: executives (risk appetite, value), managers (use-case qualification, oversight), all staff (safe use, verifying outputs), engineers (evaluation, security, LLMOps).
- Change management (e.g. ADKAR) for the people whose work changes. Adoption is part of value realisation.

## 13. Documentation set per AI system

Minimum for any tier: register entry (owner, purpose, tier, status), architecture view, evaluation report.
Add for Tier 2: model/system card, guardrail and red-team summary, user disclosure text, runbook.
Add for Tier 1: impact assessment (algorithmic/fundamental rights/DPIA as applicable), data sheet, validation report from second line, human oversight design, post-market monitoring plan, technical documentation suitable for regulators.
