# Zachman Framework: Coverage Check with AI Examples

Zachman is a **classification grid (an ontology)**: six perspectives (rows) × six interrogatives (columns). It has **no process**. It tells you what kinds of description exist and which are missing, never what to do next. Use it as a completeness check, not a work plan.

## 1. The grid

| Perspective \ Interrogative | What (Inventory) | How (Process) | Where (Network) | Who (People) | When (Timing) | Why (Motivation) |
|---|---|---|---|---|---|---|
| **Executive** (Planner) | List of key things | List of processes | List of locations | List of org units | List of events | List of goals |
| **Business Mgmt** (Owner) | Business entity model | Business process model | Business logistics | Workflow model | Master schedule | Business plan |
| **Architect** (Designer) | Logical data model | Application architecture | Distributed system design | Human interface design | Processing structure | Business rule model |
| **Engineer** (Builder) | Physical data model | System design | Technology architecture | Presentation design | Control structure | Rule design |
| **Technician** (Implementer) | Data definitions | Program code | Network configuration | Security settings | Timing definitions | Rule specifications |
| **Enterprise** (User) | Actual data | Working functions | Actual network | Actual organisation | Actual schedule | Actual strategy |

How to read it:
- **Read a row**: one stakeholder's complete view across all six questions.
- **Read a column**: one question traced from intent down to running reality.
- **Read a cell**: one perspective × one abstraction gives a single, focused artefact.

## 2. AI examples per cell

Use these to recognise AI artefacts in the grid. They are not a to-do list.

| Perspective | What | How | Where | Who | When | Why |
|---|---|---|---|---|---|---|
| Executive | AI use-case inventory; key data assets | AI-touched value streams | Jurisdictions where AI operates | Accountable owners per AI system | Regulatory deadlines; model renewal dates | AI ambition, risk appetite |
| Business Mgmt | Business objects AI reads/creates (claim, decision, explanation) | Process with AI and HITL steps | Where decisions take effect (branches, channels) | Decision-rights RACI; reviewer roles | Service levels; review turnaround | Value hypothesis, KPIs, kill criteria |
| Architect | Logical model of features, embeddings, prompts, outputs | AI application architecture (RAG/agent/ML pipeline) | Data residency and model-hosting topology | HITL interface design; explanation UX | Inference vs batch vs retrain cadence | AI policies as rules (thresholds, escalation, refusal) |
| Engineer | Physical schemas, vector index design | System design incl. gateway, guardrails, fallback | Deployment architecture (regions, GPU pools, private endpoints) | Reviewer console design | Orchestration, retries, timeouts, circuit breakers | Guardrail and policy design |
| Technician | Dataset versions, prompt templates, model artefacts | Code, pipelines, IaC | Network and endpoint config | IAM roles, secrets, access policies | Schedules, cron, SLA timers | Policy-as-code, eval thresholds in config |
| Enterprise | Production data, inference logs, eval results | Running AI service | Live endpoints and traffic | Real users and reviewers | Actual latency, drift timeline | Realised outcomes vs KPIs |

## 3. Coverage-check procedure

1. List every artefact planned in the tailored ADM plan.
2. Map each to one primary cell (perspective, interrogative). An artefact can touch more than one cell; record its primary cell only.
3. Run `scripts/ea_assess.py` with the `artefacts` list (or tally by hand) to see empty cells.
4. For each empty cell in rows Executive → Engineer:
   - Does a stakeholder concern from the concern map need it? → **Address**: add the smallest artefact that answers it.
   - No stakeholder needs it now? → **Note** and move on. Record why.
5. Technician and Enterprise rows are normally owned by delivery and operations. Reference their sources (repos, registries, dashboards) rather than re-documenting them.
6. AI-specific red flags: an empty **Who** column (no accountable owner or HITL design), an empty **Why** column at Architect/Engineer level (no encoded AI policy or thresholds), and no **When** at Architect level (no retrain or eval cadence).

## 4. Where Zachman stops

- It does not sequence work, prioritise, govern or measure value. Pair it with a method (ADM, CPM, Gartner cadence).
- Filling every cell is a classic anti-pattern: dozens of artefacts nobody reads.
- When a CIO asks for "a complete picture", Zachman helps you **show what exists and what is missing**, so they can choose which gaps matter. It cannot tell them which ones to fill.
