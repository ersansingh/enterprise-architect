# Data Platforms (Warehouse, Lake, Lakehouse) and Data Mesh

## 1. Warehouse vs lake vs lakehouse

| Criterion | Data warehouse | Data lake | Lakehouse |
|---|---|---|---|
| Data stored | Structured, modelled data | Any format, raw and unprocessed | Any format, on open table formats |
| Schema | On write: modelled before loading | On read: applied when queried | Both: raw on read, curated on write |
| Best for | Trusted BI and regulatory reporting | Data science and low-cost archives | BI and AI on one copy of data |
| Main risk | Costly and slow to change | Turns into a "data swamp" | Newer skills; tooling still maturing |
| Examples | Snowflake, Teradata, Redshift | Amazon S3 or ADLS with Spark | Delta Lake, Apache Iceberg, Hudi |

Choose by workload, not hype:

| Workload | Leaning |
|---|---|
| Regulatory and financial reporting, stable schemas | Warehouse (or lakehouse gold layer with strong modelling) |
| Raw clickstream, logs, IoT, documents, images | Lake or lakehouse |
| BI and ML/AI on the same data, avoiding copies | Lakehouse |
| Low-cost archive | Lake (object storage) |
| Unstructured content for RAG | Lake/lakehouse for files + governed vector index |

## 2. The medallion pattern (lakehouse in practice)

| Layer | Content | Governance | AI use |
|---|---|---|---|
| Bronze | Raw data, as ingested | Restricted; lineage starts here | Raw corpus for reprocessing; rarely used directly |
| Silver | Cleaned and conformed | Quality checks, MDM keys, PII tagged | Source for feature engineering and document chunking |
| Gold | Business-ready aggregates | Certified, catalogued, owned | Feature tables, curated training and evaluation sets, governed sources for vector indexes |

Vector indexes are derived data: build them from silver or gold content with lineage, carry the source's access-control metadata into the index, and rebuild or delete when the source changes.

## 3. Data mesh: domain-oriented ownership

Source: Zhamak Dehghani, *Data Mesh* (O'Reilly, 2022).

| Principle | Meaning |
|---|---|
| 1 Domain ownership | Teams closest to the data own it end to end |
| 2 Data as a product | Discoverable, addressable, trustworthy, secure and documented |
| 3 Self-serve platform | A platform team removes pipeline and infrastructure toil (storage, pipelines, catalog and access as a service) |
| 4 Federated computational governance | Global standards, local autonomy, automated policy checks (global rules enforced as code) |

Example: Sales (Orders, Customer 360), Supply chain (Inventory, Shipments), Finance (Revenue, Invoices). Each team owns quality and SLA.

**Data mesh is an ownership model, not a storage choice:** it can run on a warehouse, lake or lakehouse.

**Decision rule:** consider mesh only if 3+ domains score 3 or more on maturity, have data skills, and a self-serve platform exists.

**Pitfall:** mesh by rebranding, i.e. domains without platform or skills. **Fix:** build the platform and governance before scaling domains.

## 4. Data product contract (template)

| Field | Content |
|---|---|
| Name and domain | e.g. Claims · claims_settled_daily |
| Owner / steward | Named people |
| Purpose and consumers | BI, models, partners |
| Schema and semantics | Fields, types, glossary links, keys (golden IDs) |
| Quality SLOs | Per dimension, e.g. completeness ≥ 98%, freshness ≤ 4h |
| Availability and support | SLA, support route |
| Access and classification | Who may access; personal-data flags; **permitted AI uses** |
| Versioning and change policy | Semantic versions; deprecation notice |
| Lineage | Upstream sources; known downstream consumers (incl. models and indexes) |
| Retention and deletion | Periods; how erasure propagates |

AI data products: feature sets, curated training datasets, evaluation (golden) sets, document corpora for retrieval, and embedding indexes. They follow the same contract, plus datasheets and evaluation-leakage controls.

## 5. Self-check answers

**Q3. Raw clickstream and finance reports on one platform: which pattern?** A **lakehouse**: raw clickstream lands on read in bronze; finance reporting uses curated, schema-on-write gold tables on open table formats, with BI and AI on one copy of data. Expect to invest in skills, as tooling is still maturing.

**Q4. Two things that must exist before adopting data mesh?** Any two of: a **self-serve data platform**; **federated governance** with global standards enforced as code; **domains with data skills** and clear ownership; domains at **maturity level 3 or above** (3+ domains).
