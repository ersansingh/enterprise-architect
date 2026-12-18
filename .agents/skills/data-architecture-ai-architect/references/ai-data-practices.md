# AI Data Best Practices

Most AI programmes succeed or fail on data. This file covers what the data architect must put in place for ML, RAG, GenAI and agents.

## Contents
1. AI data readiness assessment
2. AI data assets to govern
3. Lineage from source to model output
4. Privacy, lawful basis and erasure
5. Training and evaluation data management
6. Retrieval (RAG) data architecture
7. Feature stores and AI data products
8. Synthetic data and AI-generated data
9. Using AI for data management
10. Regulatory anchors
11. AI data pitfalls

---

## 1. AI data readiness assessment

For each AI use case, list the datasets it needs (training, evaluation, retrieval, inference inputs) and check:

| Check | Ready when |
|---|---|
| Owner and steward | Named, and the owner has approved this AI use |
| Classification | Set; personal and special-category data flagged |
| Lawful basis and purpose | Documented; compatible with the original collection purpose, or a new basis obtained |
| Residency and provider | Data may go to the chosen model provider and region; zero-retention terms where required |
| Quality | CDE scores meet targets; AI dimensions (representativeness, label quality, freshness) measured |
| Volume and history | Enough examples, including edge cases and recent periods |
| Labels | Available or obtainable, with labelling guidelines and quality checks |
| Versioning | Dataset snapshots versioned and reproducible |
| Train/eval separation | Evaluation set held out; leakage checked |
| Lineage | Source to dataset to model or index recorded in the catalog |
| Access control (retrieval) | Source permissions carried into the index and enforced at query time |
| Retention and deletion | Retention set; erasure propagates to features, embeddings, indexes and (where feasible) training sets |

**Verdict:** **Ready** (all checks pass) · **Ready with conditions** (gaps with a dated plan, none blocking lawful use) · **Not ready** (missing owner approval, lawful basis, residency clearance or access control for retrieval, or quality far below target). `scripts/data_assess.py` applies these rules to an `ai_datasets` list.

## 2. AI data assets to govern

| Asset | Treat as | Notes |
|---|---|---|
| Unstructured corpora (documents, emails, transcripts) | Governed dataset with owner and classification | Often the least governed data in the enterprise |
| Training datasets | Versioned data product with datasheet | Record composition, collection, labelling, limitations |
| Evaluation (golden) sets | Versioned data product, access-restricted | Never mixed into training or few-shot prompts |
| Features | Feature store entries with definitions and owners | Same definition offline (training) and online (serving) |
| Embeddings and vector indexes | Derived data with lineage to sources | Carry source access controls; rebuild on source change or deletion |
| Prompts and policies | Configuration data, versioned | Often contain business rules: steward review |
| AI outputs (recommendations, summaries, generated content) | New data with provenance | Mark as AI-generated; record model, prompt and data versions |
| Interaction logs | Sensitive operational data | Retention limits; used for evaluation and improvement only under policy |

## 3. Lineage from source to model output

Extend lineage beyond reports: source system → bronze/silver/gold → feature table, training set or chunked corpus → model version or vector index → AI system → output → decision or record. Lineage enables:
- impact analysis when a source changes (which models and indexes need re-evaluation);
- erasure and incident response (what holds this person's data?);
- audit and explanation (which data informed this output?).

Capture lineage automatically from pipelines (OpenLineage-style events) and link model registry and AI register entries to catalog datasets.

## 4. Privacy, lawful basis and erasure

- **Purpose compatibility**: data collected for service delivery is not automatically usable for training. Assess compatibility, update notices, or use a different basis; involve the DPO.
- **Minimisation**: use the least personal data that works (aggregation, pseudonymisation, removing direct identifiers before training or indexing).
- **Prompts to external providers**: only data classes the policy allows; redaction at the LLM gateway; zero-retention and no-training terms.
- **Erasure**: delete from sources, features and indexes (and rebuild indexes); for trained models, prefer designs that avoid memorising personal data (don't train on raw personal data where avoidable; use retrieval for personal facts so deletion works).
- **Special-category data** (health, biometrics and so on): stronger basis, DPIA, tighter access.
- **Children's data, employee data, and cross-border transfers** need specific review.

## 5. Training and evaluation data management

- Datasheet for each training dataset: motivation, composition, collection, preprocessing, labelling, uses and prohibited uses, distribution, maintenance.
- Labelling: written guidelines, trained annotators, agreement metrics, audits, and an adjudication path. Label errors are quality defects.
- Representativeness: compare dataset distribution to the population served (segments, regions, channels, protected attributes where lawful).
- Bias checks on outcome labels: historical decisions may encode bias. Decide with the business and risk owner whether to correct or exclude.
- Versioning: immutable snapshots with IDs referenced by model versions; reproducible splits.
- Evaluation sets: stratified, expert-labelled, refreshed on a schedule, access-restricted, leakage-checked.

## 6. Retrieval (RAG) data architecture

- **Source selection**: authoritative, owned, current documents only; exclude drafts and duplicates; certify corpora in the catalog.
- **Processing**: parsing and OCR quality checks; chunking standards; metadata (source ID, owner, version, effective date, classification, access groups).
- **Access control**: store permissions with each chunk; filter at query time by the user's entitlements. Never rely on the model to withhold information.
- **Freshness**: change events or CDC trigger re-indexing; measure re-index lag; expire superseded versions.
- **Deletion**: source deletion removes chunks and embeddings.
- **Quality**: retrieval evaluation (recall and precision on a question set) is a data-quality metric for the corpus.
- **Embedding model changes** require re-embedding and re-evaluation: plan them as migrations.

## 7. Feature stores and AI data products

- Feature store: governed feature definitions, consistent offline/online values, point-in-time correctness (no future leakage), owners and documentation.
- AI data products (feature sets, training sets, evaluation sets, corpora, indexes) follow the data product contract with permitted AI uses, plus datasheets.
- In a mesh, domains publish AI-ready data products; a central platform provides feature store, vector store and lineage as self-serve services.

## 8. Synthetic data and AI-generated data

- **Synthetic data** helps with testing, privacy-preserving development and rare-case augmentation. Validate fidelity (statistical similarity) and privacy (re-identification risk), label it as synthetic, and don't use it alone to prove production readiness.
- **AI-generated data** (summaries, extracted fields, classifications) entering systems of record: mark provenance (AI-generated, model and version, confidence, human-reviewed yes/no) so downstream users and future training can tell it apart. Avoid feedback loops where models train on their own unreviewed outputs.

## 9. Using AI for data management

| Task | AI assist | Control |
|---|---|---|
| Classification and PII discovery | Auto-tag columns and documents | Steward confirms; measure precision and recall |
| Glossary and descriptions | Draft definitions from usage and docs | Steward approves before certification |
| Matching in MDM | ML-based entity resolution | Thresholds, steward review in the grey zone, evaluation on labelled pairs |
| Quality rules | Suggest rules from data profiles | Owner approves thresholds |
| Lineage from code | Parse SQL and pipelines | Validate on critical paths |
| Natural-language query | Semantic layer + LLM | Answers use certified metrics; access control enforced |

AI that manages data is an AI system: register it, evaluate it, and keep humans accountable for certified outcomes.

## 10. Regulatory anchors

- GDPR and equivalents: lawful basis, purpose limitation, minimisation, DPIA, data subject rights (including erasure and objection to automated decisions), transfers.
- EU AI Act (for high-risk systems): data and data-governance requirements for training, validation and testing data (relevance, representativeness, error and bias examination), record-keeping and technical documentation. Confirm current text and dates with compliance.
- Sector rules (e.g. BCBS 239 data aggregation for banks, IFRS 17 data for insurers, HIPAA for health data).

## 11. AI data pitfalls

| Pitfall | Fix |
|---|---|
| "We have lots of data" without checking quality, rights or labels | Run the readiness assessment per use case before committing |
| Indexing a shared drive for RAG | Certified corpora only; access control per chunk |
| Evaluation set leaks into training or prompts | Separate, access-restricted, leakage checks |
| Training on raw personal data, then unable to honour erasure | Minimise; use retrieval for personal facts; plan deletion paths |
| Model trained on historical decisions that encode bias | Bias analysis on labels; business and risk decision on corrections |
| AI outputs written into records without provenance | Mark AI-generated fields with model version and review status |
| Data team excluded from AI projects until late | Data readiness is a gate at AI intake |
