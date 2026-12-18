# AI Infrastructure Best Practices: the Technology Architecture View

What a technology architect must decide, provide and govern so that AI, ML, GenAI and agent workloads run safely, affordably and portably. Scale depth to the risk tier (§1).

## Contents
1. Risk tier → infrastructure controls
2. AI workload types and placement
3. Model access patterns: API, managed platform, self-hosted
4. GPU and accelerator strategy
5. Model serving
6. The LLM / model gateway
7. Data, storage and network for AI
8. MLOps / LLMOps as code
9. AI observability
10. AI security on the infrastructure
11. Resilience, fallback and exit
12. AI FinOps and the self-host break-even
13. AI platform services in the TRM (ABB catalogue)
14. Sustainability
15. Design-review checklist and contract clauses for AI infrastructure
16. AI infrastructure pitfalls

---

## 1. Risk tier → infrastructure controls

Classify every AI system before choosing its infrastructure (tiering procedure: `ea-frameworks-ai-architect`, or the summary below). The tier changes the controls, and the controls change placement and cost.

| Tier | Typical trigger | Infrastructure controls (minimum) |
|---|---|---|
| **0 Prohibited** | Practices banned by law or policy (e.g. some EU AI Act prohibited practices) | No infrastructure; reject at intake. |
| **1 High** | Consequential decisions about people (credit, hiring, insurance claims, health), safety components, critical infrastructure | In-jurisdiction processing; private connectivity only; provider zero-data-retention or self-hosted; isolated environment or cluster; immutable decision logs with model/prompt/data versions, retained per regulation; human review workbench; tested kill switch and deterministic fallback; reproducible environments (pinned images, weights, libraries); second-line access to logs. |
| **2 Medium / transparency** | Customer-facing GenAI, chatbots, decision support with material influence | Gateway-enforced guardrails and redaction; private connectivity preferred; disclosure; groundedness sampling; red-team before launch; fallback path; logs with versions. |
| **3 Low / minimal** | Internal productivity, low impact | Approved providers via gateway; standard security; basic telemetry and cost tags. |

Check current regulatory dates and guidance for the user's jurisdiction (EU AI Act, NIST AI RMF, ISO/IEC 42001, sector rules) rather than assuming.

## 2. AI workload types and placement

| Workload | Profile | Default placement | Move it when |
|---|---|---|---|
| **Pre-training / large fine-tuning** | Bursty, huge GPU, high-throughput storage, tolerant of restarts with checkpointing | Central cloud region with GPU capacity, or specialised GPU cloud under contract | Sovereign data + steady utilization → private DC GPU pool |
| **Light fine-tuning (LoRA/PEFT)** | Hours of a few GPUs | Managed ML platform in the primary cloud | Data cannot leave country → in-country region or private DC |
| **Batch inference** (scoring, document processing) | Throughput, not latency; schedulable | Cloud with spot/pre-emptible GPUs or provider batch APIs | Data residency |
| **Real-time inference** (APIs, chat) | Latency SLO, autoscaling, HA | Same region as the calling app and its data | Latency/offline/residency → edge or in-country |
| **RAG retrieval** (embedding, vector search) | Next to the source data and its access-control system | Same region/platform as the data; vector search in an existing data platform if it meets needs | Index size/latency demands a dedicated vector store |
| **Agents with tools** | Many model calls per task; calls into enterprise systems | Near the systems they act on, behind the gateway, with sandboxed execution | — |
| **Edge inference** (vision, anomaly detection) | Low latency, offline, privacy | Edge node with accelerator; models via fleet GitOps | — (see `edge-architecture.md` §5) |
| **Experimentation / notebooks** | Spiky, shared | Shared GPU pool with quotas, auto-shutdown | — |

Principles: **compute goes to the data** for large data; **inference goes to the user or process** for latency; **residency rules override both**. Check that the model, GPU type and managed service actually exist in the required region (flag "verify availability").

## 3. Model access patterns: API, managed platform, self-hosted

| Pattern | Pros | Cons | Fits |
|---|---|---|---|
| **External API provider** (direct) | Frontier capability, no infra, fast | Data terms, residency, version changes outside your control, per-token cost at scale | Tier 2–3, low/medium volume, prototypes |
| **Managed model service in your cloud** (e.g. Bedrock, Azure OpenAI/AI Foundry, Vertex AI) | Private endpoints, cloud contract and region, IAM integration | Model availability varies by region; still per-token cost | Most enterprise production use |
| **Self-hosted open-weight model** (vLLM/TGI/Triton on K8s or VMs) | Full control of data and versions, predictable at high steady volume, can run on-prem/edge | GPU capacity, ops skills, you own security and upgrades; capability gap vs frontier models | Sovereign data, very high steady volume, edge, specialised small models |
| **Hybrid routing** | Right model per request via the gateway | Needs evaluation per route | Mature estates |

Decide with: data classification and residency, risk tier, volume (run the break-even, §12), latency, required capability (eval scores on your golden set, not leaderboards), skills, and **exit path** (§11). Pin model versions in every pattern.

## 4. GPU and accelerator strategy

- **Capacity model**: on-demand for experiments and early production; **reservations/commitments only after measured steady utilization** (e.g. > 60% for 3 months); spot/pre-emptible for training and batch **with checkpointing**; capacity blocks for planned large training runs.
- **Quotas and supply**: GPU quotas are per region and per type; request them early; keep a second region with quota for DR of critical inference.
- **Sharing**: MIG (hardware partitioning), time-slicing or MPS for small models and notebooks; dedicated GPUs for latency-critical serving.
- **Kubernetes**: GPU operator/device plugin; dedicated GPU node pools with taints; GPU quotas per namespace; batch queueing (Kueue/Volcano-style) with priority classes so production inference pre-empts experiments; node autoscaling with scale-to-zero for non-production.
- **Right-size the model before the GPU**: quantization (8-bit/4-bit), smaller or distilled models, batching and KV-cache-aware serving often cut GPU needs more than any purchasing decision.
- **Utilization targets** tracked as KPIs (allocated vs actually used); auto-shutdown idle notebooks and dev endpoints.
- **Private DC GPUs**: power density (often far above standard racks) and cooling (possibly liquid) must be confirmed with facilities before purchase; plan hardware refresh cycles (fast obsolescence) and include them in TCO.
- **Accelerator diversity**: alternative accelerators (cloud-specific chips, other vendors) can cut cost but add a portability constraint; score them on the radar.

## 5. Model serving

- **Standard serving runtime** per tier (radar-governed), exposed as a "model serving" platform service.
- **Separate model artefacts from container images**: images carry the runtime; weights come from the model registry/object storage with a local cache. Pre-pull and pre-warm to cut cold starts (multi-GB weights).
- **Autoscale on the right signal**: queue depth, concurrent requests or tokens/second, not CPU. Keep a minimum of 2 replicas across zones for Tier 1–2 real-time services.
- **Release** by model version: shadow → canary → full, with evaluation and latency gates and one-step rollback to the previous version pointer.
- **SLOs**: p95 latency / time to first token, error rate, availability; quality SLO via sampled evaluation.

## 6. The LLM / model gateway

The AI version of "one control plane". All model calls, internal or external, go through it.

| Function | Why |
|---|---|
| AuthN/Z per app and user | Know who called what; enforce entitlements |
| Quotas, rate limits, budgets per app/tenant | Cost control, fairness, abuse prevention |
| Routing and failover (model tiering, multi-provider, multi-region) | Cost and resilience; exit leverage |
| Input/output guardrails, PII redaction | Consistent safety and privacy controls |
| Logging with model/prompt/policy versions | Traceability and audit |
| Cost attribution (tags per call) | Showback/chargeback, unit economics |
| Caching (exact and semantic) | Cost and latency |
| Provider keys held only here | No secrets in apps; kills shadow AI |

Deploy it as a highly available platform service in each region where AI runs; private connectivity to providers (PrivateLink / Private Endpoint / Private Service Connect).

## 7. Data, storage and network for AI

- **Data gravity**: training data sets are large; move compute to them or move them once in bulk. Model egress costs in placement decisions.
- **Storage tiers**: object storage for data lake and model artefacts (versioned, immutable for released models); high-throughput file system for training (parallel FS / managed Lustre-style) where needed; fast local NVMe for caching weights.
- **Vector stores**: near the source data; **access-control propagation** so users retrieve only what they may see; deletion propagates to the index; rebuildable from source (index as derived data).
- **Network**: private endpoints for all model and data services; no public model endpoints; egress allow-lists (agents especially); bandwidth for distributing large models to regions and edge.
- **Residency**: map where prompts, retrieved context, outputs, logs and fine-tuning data are stored and processed, including at the provider. Prefer in-region processing and zero-data-retention terms for sensitive data.
- **Separation**: training, evaluation (golden) and production data in separate stores with separate access; evaluation data never leaks into training or prompts.

## 8. MLOps / LLMOps as code

Extend IaC and GitOps (see `iac-gitops-platforms.md`) to everything that changes AI behaviour:

- **In Git and promoted through environments**: GPU node pools, serving deployments, gateway routes and quotas, guardrail policies, prompts and prompt templates, retrieval configuration, evaluation thresholds, model version pointers.
- **Model registry** with stages (experimental → staging → production → retired) and lineage to data and code; GitOps promotes the **pointer**, not a copy.
- **Evaluation gates in CI/CD**: any change to model, prompt, retrieval config, policy or tool re-runs the eval suite; failures block merge or promotion. Gate on real, production-like data.
- **Policy as code for AI**: deny public model endpoints; deny unapproved models, providers and regions; require tags (`ai_risk_tier`, `data_class`, `owner`, `cost_center`); deny GPU types outside the approved list; require private endpoints.
- **Supply chain**: approved-model list; provenance and licence for open-weight models; prefer safe weight formats (e.g. safetensors) over executable serialisation; scan artefacts; **sign models and images** and verify at load; keep an ML bill of materials.
- **Reproducibility**: pinned images, libraries, weights and drivers so a production output can be reproduced.
- **Drift**: infrastructure drift (GitOps) and model drift (data/prediction distribution) both alert; model drift is a retraining/re-evaluation trigger.

## 9. AI observability

- **One telemetry standard** (OpenTelemetry), including generative-AI semantic conventions (model, provider, token usage, latency, time to first token), into the central observability stack. Detailed design: `ai-ml-observability-architect`.
- **Traces** across request → gateway → guardrail → retrieval → model → tool → response, with model/prompt/policy versions as attributes.
- **Infrastructure metrics**: GPU utilization, memory, temperature, power (DCGM-style exporters); queue depth; replica count; cold starts.
- **AI metrics**: tokens and cost per app, guardrail triggers, refusal rate, groundedness/accuracy on samples, override rate, drift indicators.
- **Privacy**: redact PII before telemetry leaves the trust boundary; never log secrets; log content only where policy allows and retention is defined.
- SLO → alert → runbook for every AI service, including provider outage, throttling, cost spike and quality regression.

## 10. AI security on the infrastructure

- Private connectivity for model, vector and data services; no public endpoints.
- Workload identity everywhere; no static keys; provider keys only in the gateway's secret store.
- **Agents**: least-privilege credentials per tool; egress allow-list; sandboxed code execution (gVisor/Kata/microVM-style isolation); approval for state-changing actions; per-session budgets and step limits.
- Treat retrieved and user content as data, never instructions; enforce at the gateway/guardrail layer.
- Tenant isolation in shared serving and vector stores (namespaces, RLS, per-tenant indexes for high sensitivity).
- Protect model weights as sensitive assets (encryption at rest, access logs), especially fine-tuned weights that may memorise training data.
- Red-team AI endpoints before launch (prompt injection incl. indirect, data exfiltration, tool misuse).

## 11. Resilience, fallback and exit

- **Fallback ladder**: primary model → secondary provider/region → smaller self-hosted model → deterministic fallback (rules, cached answer, queue to human).
- **Kill switch**: one control (gateway flag) drops the system to review-only or fallback mode; tested regularly.
- Timeouts, retries with jitter, circuit breakers and rate-limit queues at the gateway.
- **DR**: model artefacts and registries replicated; vector indexes rebuildable (state the rebuild time against the RTO) or backed up; GPU quota in the DR region.
- **Provider change management**: model deprecations and silent updates are change events; pin versions; re-run evals on any change.
- **Exit plan per external model**: alternative model scored on your golden set, prompt portability, data-export terms, and the effort to switch. The gateway makes exit a routing change rather than a rewrite.

## 12. AI FinOps and the self-host break-even

- **Unit economics**: cost per inference and per business transaction (model + retrieval + infra + human review) vs the manual baseline, tracked per plateau.
- **Levers**: model tiering/routing (small model first), prompt and context trimming, caching, batch APIs for non-interactive work, quantization, GPU sharing, scale-to-zero for non-production, spot for training, commitments only at steady state.
- **Showback**: every GPU pool, endpoint and gateway call tagged to an owner and cost center.
- **Break-even (self-host vs API)**, used by the `ai_capacity` section of `scripts/tech_assess.py`:
  - API monthly cost = input tokens/1M × input price + output tokens/1M × output price.
  - Self-host replicas = max(min HA replicas, ceil(monthly tokens / (tokens/sec per replica × 3600 × 730 × target utilization))).
  - Self-host monthly cost = replicas × GPUs per replica × GPU hourly cost × 730 + monthly operations cost.
  - Break-even monthly tokens ≈ the volume where both are equal (computed numerically).
  - **All prices and throughputs are inputs**; mark them "verify current pricing" and measure throughput with your model, hardware and prompt lengths. Also compare quality on the golden set: a cheaper model that fails the eval is not cheaper.

## 13. AI platform services in the TRM (ABB catalogue)

Product-neutral services; choose SBBs via the radar.

| TRM layer | ABB | Purpose |
|---|---|---|
| Platform | LLM / model gateway | Access control, routing, quotas, redaction, logging, cost attribution |
| Platform | Model serving | Host models with autoscaling and versioned rollout |
| Platform | Managed model access | Provider models via private endpoints |
| Platform | Vector search | Retrieval with access-control filters |
| Platform | Feature store | Consistent features for training and serving (predictive ML) |
| Platform | Model registry | Versions, stages, lineage, approvals |
| Platform | Prompt and policy registry | Versioned prompts, thresholds, guardrail policies |
| Platform | Evaluation service | Golden sets, offline/online evaluation, CI gates |
| Platform | ML pipeline / training orchestration | Repeatable training and fine-tuning jobs |
| Platform | Agent runtime and sandbox | Tool execution with isolation and approvals |
| Infrastructure | GPU / accelerator pool | Shared, quota-managed accelerator capacity |
| Infrastructure | High-throughput storage | Training data and checkpoints |
| Cross-cutting | AI guardrails | Injection, PII, toxicity, schema, groundedness checks |
| Cross-cutting | AI observability | Traces, GPU and token metrics, quality and drift |
| Cross-cutting | Model supply-chain security | Signing, scanning, provenance, approved list |
| Cross-cutting | AI FinOps | Unit cost, budgets, showback |

## 14. Sustainability

GPU workloads are energy-intensive. Where it does not conflict with residency or latency: prefer regions with lower carbon intensity for training and batch, schedule flexible jobs at greener times, report energy per workload where providers expose it, and favour smaller models that meet the eval threshold.

## 15. Design-review checklist and contract clauses for AI infrastructure

Add to the design review and the Architecture Contract, scaled by tier:

1. Risk tier stated and infrastructure controls from §1 present.
2. Placement justified (§2) with residency map for prompts, context, outputs, logs, training data.
3. Model access pattern and **pinned versions**; exit path documented.
4. All model calls through the gateway; no provider keys in apps.
5. GPU plan: type, quantity, region quota confirmed, sharing model, utilization target, scale-to-zero for non-prod.
6. Serving SLOs, autoscaling signal, min replicas across zones.
7. Everything that changes behaviour is in Git and promoted with eval gates.
8. Policy-as-code rules for AI applied; models and images signed and verified.
9. Observability: traces with versions, GPU and token metrics, quality sampling, alerts with runbooks.
10. Fallback ladder and kill switch tested; DR including GPU quota and index rebuild time.
11. Unit cost target vs baseline; budgets at the gateway; tags.
12. Change triggers for re-review: new model or provider, new region, autonomy increase, data class change, cost or quality breach.

## 16. AI infrastructure pitfalls

| Anti-pattern | Fix |
|---|---|
| GPUs reserved for a pilot that never reaches production. | On-demand or managed APIs until demand is proven; commit at measured steady utilization. |
| Each team runs its own serving stack and GPU VMs. | One model-serving platform service with GPU pools and quotas. |
| Direct provider keys in apps; no view of AI spend. | Gateway with keys, quotas and cost attribution. |
| Model weights baked into images; slow, huge deployments. | Weights from the registry with caching; images hold runtime only. |
| Autoscaling on CPU for GPU inference. | Scale on queue depth or tokens/second. |
| Training data copied across borders for convenience. | Placement principles with residency; compute to the data. |
| Provider silently updates the model; quality changes. | Pin versions; re-run evals on any provider change. |
| Vector index exposes documents users may not see. | Access-control propagation in retrieval; tested. |
| Agents with broad network egress and admin credentials. | Egress allow-list, least-privilege tool credentials, sandbox, approvals. |
