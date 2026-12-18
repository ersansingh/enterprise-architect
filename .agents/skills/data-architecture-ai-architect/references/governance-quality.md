# Data Governance: Roles, Policies, Quality

Framework anchor: DAMA-DMBOK.

## 1. Governance operating model

| Role | Responsibility | AI responsibilities |
|---|---|---|
| Governance council | Strategy, policy, disputes | Approves AI data-use policy; resolves conflicts over using data for AI |
| Data owners | Accountable for a domain's data | Approve AI use of their data (purpose, provider, residency); accept data quality for AI |
| Data stewards | Define terms and rules; fix issues | Define labelling guidelines, AI dataset datasheets, quality rules for training and retrieval data |
| Data custodians (IT) | Run storage, security and access | Run feature and vector stores, enforce access controls in retrieval, deletion propagation |

**Domain ownership matrix (RACI)**: rows = domains or datasets; columns = council, owner, steward, custodian, consumers (BI, AI teams). One A per row.

## 2. Core policies

| Policy | Must cover | AI additions |
|---|---|---|
| Data classification | Public, internal, confidential, restricted; personal and special-category flags | Which classes may go to external model providers; which may be used for training |
| Access and privacy | Least privilege, purpose limitation, lawful basis, consent, DPIA triggers | Purpose compatibility for AI training; retrieval must respect source permissions; no personal data in prompts to unapproved providers |
| Retention | Periods per data class; deletion and archiving | Retention for prompts, outputs, logs, embeddings and training snapshots; erasure propagation |
| Quality standards | CDEs, dimensions, targets, issue management | Representativeness, label quality and corpus freshness for AI datasets |
| AI data use (new) | Permitted uses of data for AI, approval routes, provider rules, provenance of AI outputs | Links to the AI risk tiering and register |

**Pitfall:** paper governance, meaning policies that nobody follows. **Fix:** embed rules in pipelines and tools, and track adoption.

## 3. Six data-quality dimensions

| Dimension | Example metric | Example target |
|---|---|---|
| Completeness | Customer records with an email | 98% |
| Accuracy | Addresses verified against postal data | 95% |
| Consistency | Customers matching across CRM and ERP | 97% |
| Timeliness | Source change to report | 4h (lower is better) |
| Uniqueness | Duplicate customer rate | 1% (lower is better) |
| Validity | Values passing format rules | 99% |

Targets are examples; set them per critical data element.

**AI quality dimensions (add for AI datasets):**

| Dimension | Example metric | Why |
|---|---|---|
| Representativeness | Share of each segment, region or channel vs the population the model serves | Models underperform on under-represented groups |
| Bias indicators | Outcome rates by protected attribute (where lawful to measure) | Fairness obligations for decisions about people |
| Label quality | Inter-annotator agreement; audited label error rate | Wrong labels teach wrong behaviour |
| Corpus freshness (RAG) | % of indexed documents current vs source; re-index lag | Stale answers |
| Provenance coverage | % of records with known source and consent basis | Lawful use and audit |
| Leakage | Overlap between evaluation and training sets | Inflated evaluation scores |

## 4. Critical data elements (CDEs)

A CDE is an attribute whose quality materially affects a key KPI, a regulatory report, a customer outcome or an AI feature or decision. For each CDE record: definition, owner, steward, source of record, quality rules per dimension, targets, current score, and consumers (reports, models).

## 5. Quality gates (checklists)

**New dataset onboarding**
- [ ] Owner, steward and classification set
- [ ] Catalog entry meets the definition of done
- [ ] Quality rules defined for CDEs and automated in the pipeline
- [ ] Lineage captured; retention set
- [ ] For AI use: permitted uses, lawful basis, training-eligible flag, datasheet

**Data quality rule review**
- [ ] Rule maps to a CDE and dimension
- [ ] Threshold justified by business impact
- [ ] Failure action defined (block, quarantine, alert)
- [ ] Owner agrees

**Change quality gate (each pipeline or model-data change)**
- [ ] Data contract compatibility checked (schema, semantics, SLA)
- [ ] Downstream consumers (reports, models, indexes) identified via lineage
- [ ] Quality checks pass; for AI, evaluation re-run if training or retrieval data changed

## 6. KPIs (report to the council monthly)

- % critical data with a named owner
- Quality score per domain
- Duplicate rate in master data
- Catalog monthly active users
- AI: % of AI datasets catalogued with owner, lawful basis and lineage; AI use cases blocked by data gaps; time to approve data for an AI use case

## 7. Tools by job

Modelling: erwin, SqlDBM · Quality: Great Expectations, Soda · MDM: Informatica, Reltio · Catalog: Collibra, Purview, DataHub.
