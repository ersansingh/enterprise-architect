# [Organisation]: Data Architecture & AI Data Readiness Blueprint

| Field | Value |
|---|---|
| Sponsor / data owner(s) | |
| Prepared by | |
| Date / version / next review | |
| Evidence status | Measured, or Provisional (see §12) |

---

## 1. Executive Data Card

| Item | Value |
|---|---|
| Painful KPI (baseline → target, date) | e.g. month-end 10 → 1 day by … |
| Priority domains (3–5) | |
| Data maturity (now → target) | n → 3 |
| Platform pattern | |
| MDM style and entities | |
| Top quality gaps | |
| AI use cases and data readiness | Use case · Ready / With conditions / Not ready |
| Decisions needed | |

## 2. Context and Scope

Drivers, regulation (privacy, sector, AI), landscape summary, priority domains and why, critical data elements (CDEs).

## 3. Data Models

### 3.1 Conceptual model (priority domains)
```mermaid
erDiagram
```
### 3.2 Logical model highlights (CDEs, keys, reference data, personal-data flags)
### 3.3 Physical model scope (platform-specific, only what is being built)

Data kinds: master · reference · transactional · analytical · metadata · AI assets (training, evaluation, features, embeddings, prompts, AI outputs).

## 4. Reference Architecture (current → target)

| Layer | Current | Target | AI additions |
|---|---|---|---|
| Sources | | | |
| Ingest | | | |
| Store | | | |
| Serve | | | |
| Consume | | | |
| MDM band | | | |
| Metadata / catalog band | | | |
| Governance / security band | | | |

Platform decision (warehouse / lake / lakehouse) and rationale by workload; medallion layer responsibilities.

## 5. Governance Operating Model

Council · owners · stewards · custodians (with AI responsibilities). Domain ownership matrix (RACI):

| Domain / dataset | Council | Owner (A) | Steward (R) | Custodian | Consumers (incl. AI) |
|---|---|---|---|---|---|

Policies: classification · access and privacy · retention · quality standards · AI data use. How each is enforced in tools and pipelines:

## 6. Data Quality

| Domain | CDE | Dimension | Metric | Target | Current | Owner | Automated check |
|---|---|---|---|---|---|---|---|

AI dimensions for AI datasets: representativeness · bias indicators · label quality · corpus freshness · provenance · leakage.

## 7. Master Data Management

Entities · style (registry / consolidation / coexistence / centralised) and path · match and survivorship rules · business owner · outcome measures.

## 8. Metadata and Catalog

Tool · scope · roadmap stages with dates · catalog definition of done · glossary priorities · AI metadata (datasheets, permitted AI uses, lineage to models and indexes).

## 9. Data Mesh Assessment

Decision-rule result, qualifying domains, blockers, recommendation, and data product contracts for the first products.

## 10. AI Data Readiness

| AI use case | Dataset | Usage (training / eval / retrieval / inference) | Verdict | Blockers | Conditions and dates |
|---|---|---|---|---|---|

Lineage source → dataset → model / index → output · privacy (lawful basis, minimisation, provider rules, erasure path) · RAG access control and freshness · AI output provenance.

## 11. Roadmap, Maturity and KPIs

| Phase | Months | Deliverables | AI use cases unblocked |
|---|---|---|---|
| Govern and model | | | |
| Master and platform | | | |
| Catalog and products | | | |

| KPI | Baseline | Target | Owner |
|---|---|---|---|
| % critical data with named owner | | | |
| Quality score per domain | | | |
| Duplicate rate in master data | | | |
| Catalog monthly active users | | | |
| % AI datasets catalogued with owner, lawful basis, lineage | | | |

Pitfall check: boiling the ocean · paper governance · data swamp · MDM without business owner · mesh by rebranding · AI: unreadied data, unsecured RAG, eval leakage, erasure gaps.

## 12. Assumptions and Hand-offs

| Input | Value | GIVEN / DERIVED / ASSUMED | Source | Confidence |
|---|---|---|---|---|

Hand-offs: application architecture (systems of record, integration) · technology (platform build) · AI system design (data lineage and privacy view) · AI governance.
