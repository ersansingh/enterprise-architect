# Application Architecture Foundations

## 1. Where application architecture fits

Business architecture (capabilities, processes, organisation) → data architecture (information, ownership, flows) → **application architecture (portfolio, patterns, integration)** → technology architecture (platforms, cloud, infrastructure). Security and EA governance cut across all domains.

Application architecture links business capabilities to technology platforms. In TOGAF it sits in **Phase C**, alongside data architecture.

## 2. Portfolio terms

| Term | Definition | Analogy |
|---|---|---|
| Application | Software that delivers a business capability to users or other systems | A tool in the company toolbox |
| Application portfolio | Every application the enterprise owns, runs or subscribes to | An investment portfolio of assets |
| APM | Application Portfolio Management: ongoing tracking, scoring and deciding | Gardening: plant, prune, remove |
| Value vs technical fit | How much an app helps the business, and how healthy it is | A car: useful, and reliable? |
| TCO | Total cost of ownership: licences, infrastructure, support, people, change | Fuel and servicing, not just price |
| Application lifecycle | Stages from plan and build, through run and evolve, to retire | Birth to retirement, with check-ups |
| Technical debt | The future cost of shortcuts taken today, repaid as slower, riskier change | Above the waterline leaders see slow releases and outages; below it sit outdated libraries, no automated tests, hard-coded links, missing docs |

**AI applications in the portfolio:** count bespoke AI applications, AI SaaS subscriptions, and AI features embedded in existing SaaS (copilots in CRM, office suites, ITSM). All three handle data and influence work, so all three need an owner and a register entry.

## 3. Architecture and integration terms

| Term | Definition |
|---|---|
| Monolith | One deployable unit holding all features, with one shared database |
| Modular monolith | One deployment, but code split into clearly bounded modules |
| Microservice | Small, independently deployable service owning one capability and its data |
| API | A published contract that lets one system use another's functions or data |
| API-first | Designing and agreeing the API contract before writing any code |
| ESB | Enterprise Service Bus: central hub that routes and transforms messages |
| API gateway | Single managed entry point that secures, throttles and routes API calls |
| Event broker | Middleware that delivers published events to all interested subscribers |
| **LLM / model gateway** | An API gateway specialised for model calls: authentication, routing across models and providers, quotas, cost attribution, logging, redaction, guardrails and failover |

## 4. Shared responsibility: who manages what?

| Layer | On-prem | IaaS | PaaS | SaaS |
|---|---|---|---|---|
| Applications | You | You | You | Provider |
| Data | You | You | You | Provider |
| Runtime and middleware | You | You | Provider | Provider |
| Operating system | You | You | Provider | Provider |
| Virtualisation | You | Provider | Provider | Provider |
| Hardware and network | You | Provider | Provider | Provider |

Even in SaaS, you still own your data, your users and access, and how the service is configured. **For AI SaaS and model APIs**, you also own what data you send, whether the provider may use it for training, how outputs are used in decisions, evaluation of quality for your use case, and the human oversight around it.

## 5. Reference application and integration architecture

| Layer | Contents |
|---|---|
| Channels and experience | Web, mobile app, partner portal, agent desktop (+ conversational and AI assistant channels) |
| API management | API gateway (security, throttling, routing), developer portal (+ LLM/model gateway for AI calls) |
| Integration | ESB/iPaaS (orchestration and transformation); event backbone (Kafka / pub-sub) |
| Applications (pace layers) | Systems of innovation · systems of differentiation · systems of record |
| SaaS platforms | CRM, HR (HCM), ITSM, finance |
| Data | Operational databases, data lake/warehouse, master data (MDM) (+ vector stores and feature stores for AI) |

**Pace layers:** systems of record change slowly; systems of innovation change weekly. Govern each differently. Most AI experiments start as systems of innovation. Promote them to differentiation (with stronger governance) only after they prove value, and never let an experiment quietly become a system of record.

## 6. TOGAF Phase C artefacts and ArchiMate

- **Application Portfolio Catalog**: every application with attributes (owner, cost, lifecycle, TIME, AI attributes).
- **Application/Function Matrix**: applications × business capabilities or functions. Shows duplicates and gaps.
- **Application Communication Diagram**: applications and their interfaces and data flows.
- **ArchiMate application layer**: model with Application Components, Application Interfaces, Application Services and Data Objects. AI components can be specialised as «AI Model», «LLM Gateway», «Agent», «Guardrail» or «Evaluation Service».
