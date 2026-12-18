# Architecture Styles, API Strategy and Integration Patterns

## 1. Monolith vs modular monolith vs microservices

| Style | Shape |
|---|---|
| Monolith | One deploy, one shared database (UI · Orders · Billing · Customer together) |
| Modular monolith | One deploy, enforced module boundaries |
| Microservices | Independent deploys, database per service |

| Criterion | Favour monolith / modular | Favour microservices |
|---|---|---|
| Domain complexity | Simple or still evolving | Large, well-understood bounded contexts |
| Team structure | One or two teams | Many autonomous product teams |
| Scaling needs | Load is fairly uniform | Parts scale very differently |
| Release frequency | Coordinated releases are fine | Teams must release independently |
| Ops maturity | Limited CI/CD and monitoring | Strong DevOps, containers, observability |

**Pitfall:** splitting into microservices before domains and DevOps are ready creates a distributed monolith. **Fix:** start modular; extract services along bounded contexts only when there is a clear need.

Questions to ask before a split: What problem are we solving (release speed, scaling, team autonomy)? Are bounded contexts clear and stable? How many people will own each service (a rough rule is no more services than a team can own end to end)? Do we have CI/CD, containers, observability, on-call? Which data must be split, and how do we handle consistency?

**AI components:** AI services (inference, retrieval, agent runtime) often scale and change very differently from the business application (GPU or per-token cost, frequent model and prompt releases). That is a legitimate reason to separate them as their own service behind a stable API, even when the rest stays a modular monolith.

## 2. Strangler Fig migration path

1. **Stage 1**: put a facade or gateway in front of the monolith; all traffic passes through it.
2. **Stage 2**: build Service A for one bounded context; route its traffic to the new service; the monolith keeps the rest.
3. **Stage 3**: extract Services B, C…; retire the monolith when nothing routes to it.

Practices: pick the first slice for value and low coupling; keep data synchronisation explicit (change data capture or events); measure each stage; fund the final retirement. AI-assisted code comprehension can speed up discovery of bounded contexts and dependencies, but humans validate the boundaries (see `ai-application-practices.md` §8).

## 3. API strategy and API-first design

**Lifecycle:** 1 define contract (OpenAPI) → 2 mock → 3 review → 4 build → 5 test → 6 publish to portal → 7 version → 8 deprecate and retire. Consumers build against the mock from step 2, so front-end, partner and back-end work runs in parallel.

**API-led connectivity:**

| Layer | Purpose | Examples |
|---|---|---|
| Experience APIs | Shape data for a channel | Mobile, web, partner, AI assistant |
| Process APIs | Orchestrate a business process | Get quote, submit claim, onboard |
| System APIs | Unlock core systems | CRM, policy admin, billing |

**Design principles:**
- Contract first: agree the OpenAPI spec before coding.
- Consistent: shared naming, error and paging standards.
- Versioned: never break consumers; deprecate with notice.
- Secure by default: OAuth 2.0, least privilege, rate limits.
- Discoverable: every API listed in a catalogue or portal.
- Product mindset: each API has an owner, roadmap and SLA.

**Pitfall:** exposing raw database tables as "APIs" with no design review. **Fix:** design contracts around consumer needs and enforce standards with linting and a light review.

**APIs for AI consumers (agents and assistants):**
- Agents call **process or system APIs as tools**. Publish tool descriptions (e.g. through an MCP server or tool registry) from the same catalogue, with owners and versions.
- Give each agent its own credentials with least-privilege scopes; read-only by default; state-changing operations require explicit approval or a business rule allow-list.
- Make write APIs idempotent, with clear error semantics, so agent retries are safe.
- Rate-limit per agent and per user; log tool calls with correlation IDs.
- Never let model output construct raw queries against systems of record; go through typed APIs with validation.

## 4. Integration patterns compared

| Criterion | Point-to-point | ESB | API gateway | Event-driven |
|---|---|---|---|---|
| Coupling | Tight: each pair wired directly | Medium: via central bus | Loose: published contracts | Very loose: producers don't know consumers |
| Scalability | Poor: links grow as n(n−1)/2 | Moderate: bus can bottleneck | High: scales horizontally | Very high: many consumers |
| Latency | Low | Medium | Low (synchronous) | Near real-time (asynchronous) |
| Governance | Weak: no central view | Strong central control | Strong policy at the edge | Needs event catalogue and schema registry |
| Typical tools | Custom code, file transfer | MuleSoft, IBM ACE, TIBCO | Apigee, Kong, Azure APIM | Kafka, Confluent, AWS EventBridge |
| Best used when | Two systems, tactical need | Orchestrating legacy and packaged apps | Exposing services to channels, partners | Real-time reactions, decoupled teams |

**Pitfall:** putting business logic inside the ESB until it becomes a new monolith. **Fix:** keep pipes thin ("smart endpoints, dumb pipes") and keep business logic in services.

## 5. AI integration patterns

| Need | Pattern |
|---|---|
| Interactive AI (chat, copilot, real-time scoring) | Synchronous call: channel → experience/process API → **LLM/model gateway** → model; strict timeouts and fallback |
| High-volume document or batch inference | Event-driven: "document received" event → AI consumer → result event → system of record updated via its API; idempotent, replayable |
| Keep RAG indexes fresh | Change data capture or content events → ingestion pipeline → vector index; deletions propagate |
| AI result feeds a business decision | AI writes a recommendation object; the business application (and human) decides and commits through its own API |
| Agents acting across systems | Agent runtime → tool registry → process/system APIs through the API gateway, with approvals for state changes |
| Many teams calling many models | Central LLM gateway: provider abstraction, quotas, cost attribution, logging, redaction, failover |

Anti-patterns: each application calling model providers directly with its own keys (point-to-point to AI providers); prompts and business thresholds hard-coded across services; AI writing directly into databases of record; AI logic embedded in the ESB.
