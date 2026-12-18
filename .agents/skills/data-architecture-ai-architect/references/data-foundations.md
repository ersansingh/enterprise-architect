# Data Architecture Foundations

## 1. What the module covers, layer by layer

| Layer | Content |
|---|---|
| Consume | BI, AI/ML, apps and partners use trusted data |
| Govern and catalog | Policies, quality metrics, metadata, discovery |
| Store and integrate | Warehouse, lake, lakehouse and data mesh |
| Model and master | Data models and MDM golden records |

Where it sits: business architecture (capabilities, processes, value streams) → **data architecture (models, governance, MDM, platforms, metadata)** → application architecture → technology architecture; security, EA governance and standards across all domains. TOGAF ADM Phase C covers data and application architecture.

## 2. Five kinds of enterprise data

| Kind | Meaning | Examples | AI relevance |
|---|---|---|---|
| Master | Shared core entities | Customer, product, supplier, employee | Entity resolution quality drives features and personalisation |
| Reference | Controlled code lists | Country, currency, status codes | Consistent labels and categories for models |
| Transactional | Business events | Orders, payments, claims | Training signals and outcome labels |
| Analytical | Integrated history for decisions | KPIs, ML features | Feature tables, training sets |
| Metadata | Data about data | Definitions, owners, lineage | Datasheets, lineage to models, consent flags |

AI adds governed asset types (see `ai-data-practices.md` §2): unstructured content corpora, labelled training sets, evaluation (golden) sets, embeddings and vector indexes, prompts, and AI outputs.

## 3. Key terms, with analogies

| Term | Meaning | Analogy |
|---|---|---|
| Data domain | A business area that owns its data, e.g. Claims | A department owning its own files |
| Golden record | The single best version of an entity after merging duplicates | The signed master copy of a contract |
| Data product | Curated data served with an owner, contract and SLA | A packaged product with a label and warranty |
| Data lineage | The path data takes from source system to report (or to a model and its outputs) | A parcel's tracking history |

## 4. Enterprise data modelling: three levels

| Level | Audience | Shows | Example | House analogy |
|---|---|---|---|---|
| 1 Conceptual | Business leaders and architects | Key entities and relationships, no attributes | Customer places (1 to many) Order | The architect's sketch |
| 2 Logical | Data architects and analysts | Adds attributes, keys and rules; still technology-neutral | Customer: CustomerID (PK), Name, Email, SegmentCode (FK) | Floor plan with dimensions |
| 3 Physical | Data engineers and DBAs | Adds tables, data types and indexes for one platform | CUSTOMER_T: cust_id BIGINT PK, email VARCHAR(255), seg_cd CHAR(2) FK, INDEX ix_email | Construction drawings |

Common tools: erwin, ER/Studio, SqlDBM, Sparx EA. Notations: crow's foot ER, UML, ArchiMate.

Mermaid conceptual example:
```mermaid
erDiagram
    CUSTOMER ||--o{ POLICY : holds
    POLICY ||--o{ CLAIM : "is claimed under"
    CLAIM ||--o{ DOCUMENT : "is evidenced by"
    CLAIM ||--o| AI_RECOMMENDATION : "receives"
```

Modelling tips: model shared entities once (they become MDM candidates); put definitions in the glossary at the same time; mark CDEs and personal data at the logical level so classification and quality rules follow into the physical model.

## 5. Enterprise data reference architecture

| Sources | Ingest | Store | Serve | Consume |
|---|---|---|---|---|
| ERP and CRM; SaaS apps; files and logs; IoT and events | Batch ETL/ELT; streaming and CDC; APIs; quality checks | Data warehouse; data lake; lakehouse | Semantic layer; data products; query and APIs | BI dashboards; AI/ML; apps and partners |

Three bands span all five layers:
- **Master data management**: golden records for customer, product and supplier, shared with every layer.
- **Metadata and data catalog**: definitions, lineage and owners for every dataset; search and discovery.
- **Governance and security**: policies, quality rules, access control, privacy and retention.

AI additions inside the same architecture (not a separate silo):
- Ingest: document and content pipelines (parsing, OCR, chunking) with quality checks.
- Store: feature store; vector store or index built from governed content; dataset and model registries.
- Serve: feature serving, retrieval APIs that enforce source access controls, evaluation datasets as data products.
- Consume: training, fine-tuning, RAG, agents, monitoring.
- Bands: lineage extended to models and outputs; AI data-use policy; consent and erasure propagation.
