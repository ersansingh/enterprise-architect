# Operating Model Design and its AI Implications

Two axes: **business process integration** (how much units share customers, products, suppliers and data) and **business process standardisation** (how much units must run processes the same way).

| | Low standardisation | High standardisation |
|---|---|---|
| **High integration** | **Coordination** | **Unification** |
| **Low integration** | **Diversification** | **Replication** |

## 1. The four models

| Model | Shares | EA focus | Use when |
|---|---|---|---|
| **Diversification** | Little shared; units largely independent | Shared infrastructure and services only | Conglomerates with different customers and markets |
| **Coordination** | Shared customer, product and supplier data; units keep their own processes | Integrated data, single customer view, APIs | Units serve the same customers with different products |
| **Replication** | Standard processes, but local customer data | A reusable platform "template" per unit | Franchises or branches doing the same work |
| **Unification** | Standard processes and shared data across the enterprise | One core platform (e.g. ERP), enterprise data | One integrated business where efficiency is key |

## 2. How to choose

- Do units share customers, products or suppliers? That sets the **integration** need.
- Must units run processes the same way? That sets the **standardisation** need.
- **Choose the model first; then the core data, processes and platforms.** Different parts of a large enterprise may sit in different quadrants; say so explicitly.

## 3. Warning signs of a mismatch

- One ERP forced on units with very different businesses (unification imposed on diversification).
- No single customer view, though units share customers (coordination needed but missing).
- Branches reinvent processes that should be identical (replication needed but missing).

## 4. AI implications of each model

| Model | What to share for AI | AI organisation | Typical AI use cases | Watch out for |
|---|---|---|---|---|
| **Diversification** | Platform services only: LLM/model gateway, security guardrails, MLOps tooling, AI policy minimums | Federated: units own use cases; a thin central team runs the platform and minimum standards | Unit-specific use cases | Each unit buying overlapping AI tools; inconsistent risk controls. Keep the AI register and minimum policies enterprise-wide |
| **Coordination** | Enterprise data products (customer, product), shared AI services behind APIs (e.g. customer-360 insights, next best action) | Hub-and-spoke CoE: central data and AI services, spokes in units | Cross-sell, service copilots on the shared customer view, enterprise search | AI built on fragmented customer data; the single customer view is the prerequisite |
| **Replication** | A standard AI solution template (models, prompts, playbooks) deployed per unit or branch, with local data | Central build team with a playbook; local adoption leads | Same branch process augmented everywhere (e.g. loan document checks in every branch) | Local variants drifting from the template; per-unit data rights and residency |
| **Unification** | Enterprise AI platform embedded in the core platform and enterprise data; end-to-end process automation | Centralised CoE, moving to platform-as-a-product as maturity grows | End-to-end straight-through processing, enterprise forecasting, embedded ERP AI | Single point of failure; vendor lock-in through the core platform's AI; change saturation |

Rule: the AI operating model follows the business operating model. Imposing a centralised AI factory on a diversified conglomerate, or letting every unit pick its own models in a unified business, recreates the mismatch problems above.

## 5. Self-check answer: Q1

Units sell **different products to the same customers** → high integration (shared customers), low standardisation (different products and processes) → **Coordination**. EA focus: integrated customer data, single customer view, APIs; each unit keeps its own processes. AI focus: shared customer data products and API-based AI services reused across units.
