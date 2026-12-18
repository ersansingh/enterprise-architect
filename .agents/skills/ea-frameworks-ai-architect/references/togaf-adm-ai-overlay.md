# TOGAF 10 ADM with an AI Overlay

The ADM is a repeatable, tailorable method that moves you from today's architecture to a governed target. Requirements Management sits at the centre and feeds every phase.

## Contents
1. Standard phase outputs
2. AI overlay per phase (activities, artefacts, gate)
3. Tailoring checklist
4. Iteration patterns and right-sizing by maturity
5. Common phase-level mistakes in AI programmes

---

## 1. Standard phase outputs

| Phase | Purpose | Typical output |
|---|---|---|
| Preliminary | Set up the EA capability | Principles, tailored framework, EA team and tools |
| A Architecture Vision | Scope, stakeholders, value, approval to proceed | Vision, stakeholder map, Statement of Architecture Work |
| B Business Architecture | How the business must work | Capability, value-stream and process models; gaps |
| C Information Systems (Data & Applications) | What data and applications support it | Data and application models; gaps |
| D Technology Architecture | What platforms run it | Technology standards and platform models; gaps |
| E Opportunities & Solutions | Package the change | Work packages and transition architectures |
| F Migration Planning | Sequence the change | Prioritised migration plan (roadmap) |
| G Implementation Governance | Keep delivery conformant | Compliance reviews, Architecture Contracts |
| H Architecture Change Management | Decide when to change the architecture | Change requests; trigger for the next cycle |
| Requirements Management | Keep requirements flowing | Requirements repository, impact assessments |

---

## 2. AI overlay per phase

Use these as additions to the standard outputs, scaled to the risk tier. Tier 3 (minimal) systems need only the **bold** items. Tier 1 (high-risk) systems need all of them.

### Preliminary: set up the capability to architect AI
- **AI architecture principles** (see `ai-project-best-practices.md` §9) added to the principles catalogue.
- **AI risk-tiering procedure** and risk appetite statement agreed with risk/compliance.
- **AI use-case intake** route into the EA process: one front door, so shadow AI becomes visible.
- Repository conventions: how models, prompts, datasets, eval results and model cards are recorded or linked.
- Architecture Board terms of reference that include model risk / AI ethics representation.
- Tool decision: ArchiMate tool + model registry + data catalogue integration.
- **Gate:** principles and tiering procedure approved by sponsor and risk owner.

### Phase A: Architecture Vision
- **Business question, outcome KPIs, measurable baseline** (current cost, cycle time, error rate). Without a baseline, value can never be proven.
- **Provisional AI risk tier** and autonomy level (assist / recommend / act with approval / act autonomously).
- **Value hypothesis and kill criteria**: what result by when would stop the initiative.
- Stakeholder map including affected parties (customers, employees whose work changes, regulators).
- Statement of Architecture Work naming **evaluation acceptance criteria** and the human-oversight model.
- Feasibility spike (time-boxed prototype on real data) where AI feasibility is uncertain. A demo on synthetic data is not evidence.
- **Gate:** sponsor approves vision, tier, KPIs and kill criteria.

### Phase B: Business Architecture
- **Capability map** with AI-augmented capabilities highlighted (heatmap: value × AI suitability × risk).
- Value streams and processes showing where AI acts, **where humans decide**, and the escalation path.
- Decision-rights matrix (RACI) for AI-influenced decisions; accountability stays with a named human role.
- Operating-model impacts: roles changed, skills needed, change management (ADKAR) and literacy needs.
- Gaps: process, organisation, policy.

### Phase C: Data Architecture
- **Data sources, lineage and ownership** for training, evaluation and inference data.
- Lawful basis / consent, purpose limitation, residency, retention, right-to-erasure handling (including in embeddings and fine-tuned weights).
- Data quality and representativeness assessment; labelling strategy; bias checks on protected attributes where relevant.
- Separation of training data, evaluation (golden) sets and production data; evaluation sets never leak into training.
- Knowledge corpus design for RAG: chunking, metadata, access-control propagation, freshness.

### Phase C: Application Architecture
- **AI pattern selection** with rationale (rules, predictive ML, RAG, fine-tune, agent, hybrid). Choose the simplest pattern that meets the KPI.
- Logical components: orchestration, model access through an **LLM/model gateway**, prompt and policy registry, guardrail layer (input and output), retrieval, tool registry for agents, **evaluation service**, feedback capture, **deterministic fallback**.
- Integration with systems of record: AI writes through governed APIs, never directly into the ledger or record.
- ABB list (product-neutral), with candidate SBBs noted but not chosen yet.

### Phase D: Technology Architecture
- **Model hosting decision**: provider API, cloud-managed, or self-hosted, with residency, cost and lock-in trade-offs.
- Accelerator/GPU strategy where self-hosting; capacity and quota planning.
- Vector store, feature store, model registry, experiment tracking, observability stack (traces covering prompt → retrieval → model → tool).
- **Resilience**: multi-provider or multi-region fallback, rate-limit handling, circuit breakers, kill switch.
- Security: network isolation, private endpoints, secrets, key management, zero-data-retention terms with providers.
- Technology standards: approved models list, versions, deprecation policy.

### Phase E: Opportunities & Solutions
- Work packages grouped into **transition architectures that raise autonomy step by step**: for example T1 assist (human does everything, AI suggests), T2 recommend (AI drafts, human approves all), T3 act with approval on low-risk segment, T4 straight-through on proven segment.
- Build/buy/partner per ABB → SBB, with an exit plan for each external model or provider.
- **Unit economics per transition** (cost per transaction vs manual baseline). Flag any transition where AI costs more than the current process.

### Phase F: Migration Planning
- **Prioritised roadmap** fed by: gap analyses from B–D, Phase E work packages and transitions, business value and priorities, risk, dependencies, resource and implementation constraints.
- Evaluation gates between transitions: autonomy rises only when the previous level's metrics hold in production.
- First visible value in about 90 days. Link funding tranches to gates (stage-gate).

### Phase G: Implementation Governance
- **Architecture Contracts with AI clauses** (`ai-project-best-practices.md` §11): evaluation thresholds, monitoring, human oversight, logging and audit, rollback/kill switch, documentation (model card, data sheet), provider terms.
- **Compliance reviews at each release**, not only at the end. Review evidence such as eval reports, red-team results and the monitoring dashboard, not slideware.
- Dispensations recorded with expiry dates.

### Phase H: Architecture Change Management
- **AI-specific change triggers**: drift or degradation beyond threshold, serious incident, new regulation or guidance, model/provider deprecation or major new version, material cost change, new use of the system beyond its approved purpose.
- Re-tiering when scope or autonomy changes.
- Decommissioning criteria and procedure (including data and model retirement).

### Requirements Management
- Keep AI requirements traceable: business KPI → evaluation metric → threshold → test → monitoring alert.
- Non-functional requirements for AI: latency per call, cost per call, groundedness/accuracy, fairness bounds, explainability, availability of fallback.

---

## 3. ADM tailoring checklist

Confirm each item before starting Phase A:

- [ ] Scope, sponsor and stakeholders agreed
- [ ] Phases and iterations chosen (which are in, merged, light, skipped, and why)
- [ ] Minimum artefacts per phase set (each with a named consumer)
- [ ] ArchiMate and repository standard set (tool, style guide, naming, folders)
- [ ] Review gates and cadence agreed
- [ ] **AI:** risk-tiering procedure, evaluation acceptance criteria and AI clauses in contracts agreed
- [ ] **AI:** links to model registry / data catalogue / eval results defined

## 4. Iteration patterns and right-sizing

Typical iteration cycles:
1. **Architecture Context**: Preliminary + A
2. **Architecture Definition**: B, C, D (iterate across them; often 2–3 passes)
3. **Transition Planning**: E + F
4. **Architecture Governance**: G + H

Right-size by maturity:

| EA maturity | Do this | Avoid |
|---|---|---|
| 1 Initial | Prelim-lite + A; one value stream thin through B–F; 5–7 starter artefacts | Full ADM, enterprise-wide baseline |
| 2 Under development | Full A; B–D for priority capabilities only; first contracts | Modelling the whole estate |
| 3 Defined | Full ADM for programmes; reuse repository; segment architectures | Re-doing Preliminary every cycle |
| 4 Managed | Gates enforced; KPIs drive cycles; AI controls as standard contracts | Gates that delay without adding evidence |
| 5 Measured | Continuous ADM cycles linked to portfolio and value metrics | Process for its own sake |

Agile delivery: run ADM at the **portfolio/programme cadence** (quarterly), and let delivery teams work in sprints within the transition architecture and contracts. Architects join PI/quarterly planning and key sprint reviews.

## 5. Common phase-level mistakes in AI programmes

- Skipping Phase A value baseline: the project "works" but nobody can show it paid off.
- Treating the model as the architecture: Phase C has a model but no fallback, guardrail, evaluation or feedback components.
- Data architecture done after model choice: the model is chosen before anyone checks whether the data can legally and practically support it.
- One big-bang transition straight to autonomy: no evidence-building transitions in between.
- Phase G reviews only at go-live: drift and incidents arrive later, so Phase H has no triggers.
