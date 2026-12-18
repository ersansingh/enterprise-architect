# Threat Model Worksheet: <System name>

> Version <x.y> · <date> · Facilitator <name> · Participants <roles> · Risk tier <0–3 / n.a.>

## 1. Scope

- Purpose and users of the system; business owner.
- Data classes handled (e.g. PII, PHI, card data, confidential IP).
- AI components (if any): pattern (predictive / RAG / fine-tuned / agent), models and providers, tools the model can call, content it ingests.
- In / out of scope.

## 2. Data-flow diagram

List elements and mark trust boundaries (user ↔ app, app ↔ gateway, gateway ↔ provider, agent ↔ tool, ingestion ↔ index, tenant ↔ tenant).

| # | Element | Type (entity / process / store / flow) | Trust boundary crossed |
|---|---|---|---|

## 3. Threats (STRIDE + AI)

For each element/boundary, ask each STRIDE question; for model-using elements also check the AI threats (OWASP LLM01–LLM10, see `references/ai-security-best-practices.md` §2).

| ID | Element | Category (STRIDE / LLMxx) | Threat scenario | Likelihood (L/M/H) | Impact (L/M/H) | Existing controls | Planned controls (control IDs) | Residual risk | Owner |
|---|---|---|---|---|---|---|---|---|---|
| T1 | | | | | | | | | |

AI prompts to ask:
- What untrusted content can reach the model (users, documents, web, email, tool results)? What could injected instructions make it do?
- What can the model or agent change in the world? Which actions need human approval?
- What could the model reveal (PII, other users' data, system prompt, retrieved docs the user may not see)?
- Where does model output go next (UI, SQL, shell, API, another agent)? Is it validated?
- Where do models, datasets and tools come from? Are they verified?
- How could someone run up cost or exhaust capacity?

## 4. Decisions and follow-ups

| Decision / action | Owner | Due | Tracked in |
|---|---|---|---|

## 5. Sign-off

Business owner · Security architect · (Tier 1: second-line validation) · Re-review triggers: new tool, new data source, new model/provider, autonomy increase, new audience.
