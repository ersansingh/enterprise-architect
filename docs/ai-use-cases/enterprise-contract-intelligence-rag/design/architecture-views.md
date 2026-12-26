# ArchiMate views: Enterprise Contract Intelligence - target architecture

124 elements · 215 relationships · 15 views. Import `model.xml` into Archi via *File > Import > Open Exchange XML Model*.

| Layer | Elements |
|---|---|
| Motivation | 31 |
| Strategy | 6 |
| Business | 18 |
| Application | 37 |
| Technology | 17 |
| Physical | 0 |
| Implementation | 14 |
| Other | 1 |

## AI governance view (model risk and ARB) (Layered viewpoint)

```mermaid
flowchart TB
  subgraph L_Motivation["Motivation"]
    n_goal_trust["<b>Trustworthy answers with verifiable citations (G-3, G-4)</b><br/><i>Goal</i>"]
    n_pr_cite["<b>No answer without a verbatim citation</b><br/><i>Principle</i>"]
    n_pr_human["<b>Humans verify the clauses the business relies on</b><br/><i>Principle</i>"]
    n_req_eval["«AI Requirement»<br/><b>Release gate: faithfulness 0.94, recall 0.92, extraction 95%</b><br/><i>Requirement</i>"]
    n_req_hitl["«AI Requirement»<br/><b>Verify liability cap and indemnity before reliance</b><br/><i>Requirement</i>"]
    n_req_cite["«AI Requirement»<br/><b>Check every citation verbatim before display</b><br/><i>Requirement</i>"]
    n_req_notfound["«AI Requirement»<br/><b>Answer 'not found' when sources do not support an answer</b><br/><i>Requirement</i>"]
    n_req_ttft["<b>Time to first token under 800 ms p95</b><br/><i>Requirement</i>"]
    n_con_aiact["«Regulation»<br/><b>EU AI Act transparency obligations</b><br/><i>Constraint</i>"]
  end
  subgraph L_Business["Business"]
    n_ba_legal["<b>Legal department</b><br/><i>BusinessActor</i>"]
    n_br_para["«HITL Reviewer»<br/><b>Paralegal verifier</b><br/><i>BusinessRole</i>"]
    n_bp_intake["<b>Register contract</b><br/><i>BusinessProcess</i>"]
    n_bp_review["<b>Review contract</b><br/><i>BusinessProcess</i>"]
    n_bp_verify["<b>Verify critical clauses</b><br/><i>BusinessProcess</i>"]
    n_bp_ask["<b>Ask contract question</b><br/><i>BusinessProcess</i>"]
    n_bo_clause["«AI Decision»<br/><b>Clause summary</b><br/><i>BusinessObject</i>"]
    n_bo_answer["«AI Decision»<br/><b>Cited answer</b><br/><i>BusinessObject</i>"]
  end
  subgraph L_Application["Application"]
    n_ac_apigw["«API Gateway»<br/><b>API gateway</b><br/><i>ApplicationComponent</i>"]
    n_ac_ingest["<b>Ingestion, OCR and layout pipeline</b><br/><i>ApplicationComponent</i>"]
    n_ac_extract["<b>Clause extraction service</b><br/><i>ApplicationComponent</i>"]
    n_ac_orch["«LLM Gateway»<br/><b>Q&A orchestrator and LLM gateway</b><br/><i>ApplicationComponent</i>"]
    n_ac_llm["«AI Model»<br/><b>Legal LLM (open-weight, self-hosted)</b><br/><i>ApplicationComponent</i>"]
    n_ac_emb["«AI Model»<br/><b>Embedding and reranker models</b><br/><i>ApplicationComponent</i>"]
    n_ac_eval["«Evaluation Service»<br/><b>Evaluation harness</b><br/><i>ApplicationComponent</i>"]
    n_af_retrieve["<b>Permission-aware hybrid retrieval and reranking</b><br/><i>ApplicationFunction</i>"]
    n_af_guard["«Guardrail»<br/><b>Input/output guardrails, injection and PII filters</b><br/><i>ApplicationFunction</i>"]
    n_af_cite["«Guardrail»<br/><b>Citation verifier</b><br/><i>ApplicationFunction</i>"]
    n_af_schema["«Guardrail»<br/><b>JSON schema validation of extractions</b><br/><i>ApplicationFunction</i>"]
    n_as_qa["<b>Grounded Q&A service</b><br/><i>ApplicationService</i>"]
    n_do_index["«Embedding Index»<br/><b>Dense vector index</b><br/><i>DataObject</i>"]
    n_do_clause["<b>Clause extraction records (JSON schema v1)</b><br/><i>DataObject</i>"]
    n_do_golden["«Evaluation Set»<br/><b>Golden set: 500 Q&A pairs, 300 annotated contracts</b><br/><i>DataObject</i>"]
    n_do_prompt["«Prompt»<br/><b>Versioned prompt templates</b><br/><i>DataObject</i>"]
    n_do_log["<b>Query, citation and audit log</b><br/><i>DataObject</i>"]
  end
  subgraph L_Technology["Technology"]
    n_nd_vpc["<b>Private VPC landing zone (no internet egress)</b><br/><i>Node</i>"]
    n_nd_k8s["<b>Managed Kubernetes cluster</b><br/><i>Node</i>"]
    n_nd_gpu["«GPU Pool»<br/><b>GPU node pool for inference</b><br/><i>Node</i>"]
    n_ss_vllm["<b>vLLM inference server</b><br/><i>SystemSoftware</i>"]
    n_ss_vec["«Vector Store»<br/><b>Vector database</b><br/><i>SystemSoftware</i>"]
    n_ss_search["<b>Search engine (BM25)</b><br/><i>SystemSoftware</i>"]
    n_ss_reg["«Model Registry»<br/><b>Model registry</b><br/><i>SystemSoftware</i>"]
    n_art_weights["«Model Artifact»<br/><b>Approved open-weight LLM weights (pinned version)</b><br/><i>Artifact</i>"]
    n_ts_runtime["<b>Container runtime</b><br/><i>TechnologyService</i>"]
    n_ts_ocr["<b>OCR and layout service (in-tenant)</b><br/><i>TechnologyService</i>"]
    n_ts_vault["«Key Management»<br/><b>Key vault with customer-managed keys</b><br/><i>TechnologyService</i>"]
    n_ts_aiobs["«AI Observability»<br/><b>LLM tracing, quality and cost monitoring</b><br/><i>TechnologyService</i>"]
  end
  subgraph L_Implementation["Implementation"]
    n_pl_pilot["<b>Plateau 1: Pilot (10k contracts, 8 clause types, months 1-3)</b><br/><i>Plateau</i>"]
  end
  n_pr_cite -.->|"realises"| n_goal_trust
  n_pr_human -.->|"realises"| n_goal_trust
  n_req_cite -.->|"realises"| n_pr_cite
  n_req_notfound -.->|"realises"| n_pr_cite
  n_req_hitl -.->|"realises"| n_pr_human
  n_req_eval -.->|"realises"| n_goal_trust
  n_con_aiact -.->|"influences"| n_req_hitl
  n_con_aiact -.->|"influences"| n_req_notfound
  n_ba_legal -->|"assigned to"| n_br_para
  n_br_para -->|"assigned to"| n_bp_verify
  n_br_para -->|"assigned to"| n_bp_intake
  n_bp_intake ==>|"triggers"| n_bp_review
  n_bp_review ==>|"triggers: critical clause or low confidence"| n_bp_verify
  n_bp_review ==>|"triggers: question"| n_bp_ask
  n_bp_verify -.->|"realises"| n_req_hitl
  n_bp_review -.->|"reads"| n_bo_clause
  n_bp_verify -.->|"reads/writes"| n_bo_clause
  n_bp_ask -.->|"reads"| n_bo_answer
  n_ac_orch -.->|"realises"| n_as_qa
  n_as_qa -->|"serves"| n_bp_ask
  n_ac_orch -->|"assigned to"| n_af_retrieve
  n_ac_orch -->|"assigned to"| n_af_guard
  n_ac_orch -->|"assigned to"| n_af_cite
  n_ac_extract -->|"assigned to"| n_af_schema
  n_af_cite -.->|"realises"| n_req_cite
  n_ac_orch -.->|"realises"| n_req_notfound
  n_ac_eval -.->|"realises"| n_req_eval
  n_ac_orch -.->|"realises"| n_req_ttft
  n_ac_ingest ==>|"flow: clause-aware chunks"| n_ac_extract
  n_ac_ingest ==>|"flow: chunks to embed"| n_ac_emb
  n_ac_apigw ==>|"flow: questions"| n_ac_orch
  n_ac_orch ==>|"flow: redacted prompt and context"| n_ac_llm
  n_ac_extract ==>|"flow: extraction prompts"| n_ac_llm
  n_ac_emb -->|"serves: embeddings and reranking"| n_ac_orch
  n_ac_eval -->|"serves: release gate"| n_ac_orch
  n_ac_eval -->|"serves: release gate"| n_ac_extract
  n_do_clause -.->|"realises"| n_bo_clause
  n_do_log -.->|"realises"| n_bo_answer
  n_ac_ingest -.->|"writes"| n_do_index
  n_af_retrieve -.->|"reads"| n_do_index
  n_ac_extract -.->|"writes"| n_do_clause
  n_ac_extract -.->|"reads"| n_do_prompt
  n_ac_orch -.->|"reads"| n_do_prompt
  n_ac_orch -.->|"writes"| n_do_log
  n_ac_eval -.->|"reads"| n_do_golden
  n_nd_vpc -->|"composed of"| n_nd_k8s
  n_nd_vpc -->|"composed of"| n_nd_gpu
  n_nd_gpu -->|"assigned to"| n_ss_vllm
  n_nd_gpu -->|"assigned to"| n_art_weights
  n_art_weights -.->|"realises"| n_ac_llm
  n_nd_k8s -->|"assigned to"| n_ss_vec
  n_nd_k8s -->|"assigned to"| n_ss_search
  n_nd_k8s -->|"assigned to"| n_ss_reg
  n_nd_k8s -.->|"realises"| n_ts_runtime
  n_nd_gpu -.->|"realises"| n_ts_ocr
  n_nd_vpc -.->|"realises"| n_ts_vault
  n_nd_vpc -.->|"realises"| n_ts_aiobs
  n_nd_gpu -.->|"realises"| n_req_ttft
  n_ss_vllm -->|"serves"| n_ac_llm
  n_ss_vllm -->|"serves"| n_ac_emb
  n_ss_reg -->|"serves"| n_ac_llm
  n_ts_runtime -->|"serves"| n_ac_apigw
  n_ts_runtime -->|"serves"| n_ac_ingest
  n_ts_runtime -->|"serves"| n_ac_extract
  n_ts_runtime -->|"serves"| n_ac_orch
  n_ts_runtime -->|"serves"| n_ac_eval
  n_ss_vec -->|"serves"| n_ac_orch
  n_ss_search -->|"serves"| n_ac_orch
  n_ts_ocr -->|"serves"| n_ac_ingest
  n_ts_vault -->|"serves"| n_ac_orch
  n_ts_aiobs -->|"serves"| n_ac_orch
  n_pl_pilot -->|"aggregates"| n_ac_apigw
  n_pl_pilot -->|"aggregates"| n_ac_ingest
  n_pl_pilot -->|"aggregates"| n_ac_extract
  n_pl_pilot -->|"aggregates"| n_ac_orch
  n_pl_pilot -->|"aggregates"| n_ac_llm
  n_pl_pilot -->|"aggregates"| n_ac_emb
  n_pl_pilot -->|"aggregates"| n_ac_eval
  n_pl_pilot -->|"aggregates"| n_nd_gpu
  classDef c_Motivation fill:#ccccff,stroke:#555,color:#000
  class n_goal_trust,n_pr_cite,n_pr_human,n_req_eval,n_req_hitl,n_req_cite,n_req_notfound,n_req_ttft,n_con_aiact c_Motivation
  classDef c_Business fill:#ffffb5,stroke:#555,color:#000
  class n_ba_legal,n_br_para,n_bp_intake,n_bp_review,n_bp_verify,n_bp_ask,n_bo_clause,n_bo_answer c_Business
  classDef c_Application fill:#b5ffff,stroke:#555,color:#000
  class n_ac_apigw,n_ac_ingest,n_ac_extract,n_ac_orch,n_ac_llm,n_ac_emb,n_ac_eval,n_af_retrieve,n_af_guard,n_af_cite,n_af_schema,n_as_qa,n_do_index,n_do_clause,n_do_golden,n_do_prompt,n_do_log c_Application
  classDef c_Technology fill:#c9e7b7,stroke:#555,color:#000
  class n_nd_vpc,n_nd_k8s,n_nd_gpu,n_ss_vllm,n_ss_vec,n_ss_search,n_ss_reg,n_art_weights,n_ts_runtime,n_ts_ocr,n_ts_vault,n_ts_aiobs c_Technology
  classDef c_Implementation fill:#ffe0e0,stroke:#555,color:#000
  class n_pl_pilot c_Implementation
```

## Grounded Q&A request path (Application Cooperation viewpoint)

```mermaid
flowchart TB
  subgraph L_Motivation["Motivation"]
    n_req_cite["«AI Requirement»<br/><b>Check every citation verbatim before display</b><br/><i>Requirement</i>"]
    n_req_notfound["«AI Requirement»<br/><b>Answer 'not found' when sources do not support an answer</b><br/><i>Requirement</i>"]
    n_req_acl["«Security Requirement»<br/><b>Filter by document permissions before retrieval</b><br/><i>Requirement</i>"]
  end
  subgraph L_Business["Business"]
    n_br_counsel["<b>Legal counsel</b><br/><i>BusinessRole</i>"]
    n_bp_ask["<b>Ask contract question</b><br/><i>BusinessProcess</i>"]
  end
  subgraph L_Application["Application"]
    n_ac_ui["<b>Contract Intelligence workspace (web)</b><br/><i>ApplicationComponent</i>"]
    n_ac_apigw["«API Gateway»<br/><b>API gateway</b><br/><i>ApplicationComponent</i>"]
    n_ac_idp["«Identity Provider»<br/><b>Enterprise identity provider (SSO, MFA)</b><br/><i>ApplicationComponent</i>"]
    n_ac_orch["«LLM Gateway»<br/><b>Q&A orchestrator and LLM gateway</b><br/><i>ApplicationComponent</i>"]
    n_ac_llm["«AI Model»<br/><b>Legal LLM (open-weight, self-hosted)</b><br/><i>ApplicationComponent</i>"]
    n_ac_emb["«AI Model»<br/><b>Embedding and reranker models</b><br/><i>ApplicationComponent</i>"]
    n_af_retrieve["<b>Permission-aware hybrid retrieval and reranking</b><br/><i>ApplicationFunction</i>"]
    n_af_guard["«Guardrail»<br/><b>Input/output guardrails, injection and PII filters</b><br/><i>ApplicationFunction</i>"]
    n_af_cite["«Guardrail»<br/><b>Citation verifier</b><br/><i>ApplicationFunction</i>"]
    n_as_qa["<b>Grounded Q&A service</b><br/><i>ApplicationService</i>"]
    n_as_auth["<b>Authentication and authorisation</b><br/><i>ApplicationService</i>"]
    n_do_chunk["<b>Clause-aware chunks with ACL</b><br/><i>DataObject</i>"]
    n_do_index["«Embedding Index»<br/><b>Dense vector index</b><br/><i>DataObject</i>"]
    n_do_bm25["<b>Keyword (BM25) index</b><br/><i>DataObject</i>"]
    n_do_prompt["«Prompt»<br/><b>Versioned prompt templates</b><br/><i>DataObject</i>"]
    n_do_log["<b>Query, citation and audit log</b><br/><i>DataObject</i>"]
  end
  n_br_counsel -->|"assigned to"| n_bp_ask
  n_ac_orch -.->|"realises"| n_as_qa
  n_ac_idp -.->|"realises"| n_as_auth
  n_as_qa -->|"serves"| n_bp_ask
  n_as_auth -->|"serves"| n_ac_ui
  n_as_auth -->|"serves"| n_ac_apigw
  n_ac_orch -->|"assigned to"| n_af_retrieve
  n_ac_orch -->|"assigned to"| n_af_guard
  n_ac_orch -->|"assigned to"| n_af_cite
  n_af_cite -.->|"realises"| n_req_cite
  n_af_retrieve -.->|"realises"| n_req_acl
  n_ac_orch -.->|"realises"| n_req_notfound
  n_ac_ui ==>|"flow: requests"| n_ac_apigw
  n_ac_apigw ==>|"flow: questions"| n_ac_orch
  n_ac_orch ==>|"flow: redacted prompt and context"| n_ac_llm
  n_ac_emb -->|"serves: embeddings and reranking"| n_ac_orch
  n_af_retrieve -.->|"reads"| n_do_index
  n_af_retrieve -.->|"reads"| n_do_bm25
  n_af_retrieve -.->|"reads"| n_do_chunk
  n_ac_orch -.->|"reads"| n_do_prompt
  n_ac_orch -.->|"writes"| n_do_log
  classDef c_Motivation fill:#ccccff,stroke:#555,color:#000
  class n_req_cite,n_req_notfound,n_req_acl c_Motivation
  classDef c_Business fill:#ffffb5,stroke:#555,color:#000
  class n_br_counsel,n_bp_ask c_Business
  classDef c_Application fill:#b5ffff,stroke:#555,color:#000
  class n_ac_ui,n_ac_apigw,n_ac_idp,n_ac_orch,n_ac_llm,n_ac_emb,n_af_retrieve,n_af_guard,n_af_cite,n_as_qa,n_as_auth,n_do_chunk,n_do_index,n_do_bm25,n_do_prompt,n_do_log c_Application
```

## Clause extraction and verification flow (Layered viewpoint)

```mermaid
flowchart TB
  subgraph L_Motivation["Motivation"]
    n_req_hitl["«AI Requirement»<br/><b>Verify liability cap and indemnity before reliance</b><br/><i>Requirement</i>"]
  end
  subgraph L_Business["Business"]
    n_br_counsel["<b>Legal counsel</b><br/><i>BusinessRole</i>"]
    n_br_para["«HITL Reviewer»<br/><b>Paralegal verifier</b><br/><i>BusinessRole</i>"]
    n_bp_review["<b>Review contract</b><br/><i>BusinessProcess</i>"]
    n_bp_verify["<b>Verify critical clauses</b><br/><i>BusinessProcess</i>"]
    n_bp_dev["<b>Decide on playbook deviations</b><br/><i>BusinessProcess</i>"]
  end
  subgraph L_Application["Application"]
    n_ac_ingest["<b>Ingestion, OCR and layout pipeline</b><br/><i>ApplicationComponent</i>"]
    n_ac_extract["<b>Clause extraction service</b><br/><i>ApplicationComponent</i>"]
    n_ac_llm["«AI Model»<br/><b>Legal LLM (open-weight, self-hosted)</b><br/><i>ApplicationComponent</i>"]
    n_ac_verify["<b>Verification workbench</b><br/><i>ApplicationComponent</i>"]
    n_ac_playbook["<b>Playbook engine</b><br/><i>ApplicationComponent</i>"]
    n_ac_oblig["<b>Key-date and obligation register</b><br/><i>ApplicationComponent</i>"]
    n_af_schema["«Guardrail»<br/><b>JSON schema validation of extractions</b><br/><i>ApplicationFunction</i>"]
    n_as_extract["<b>Clause summary service</b><br/><i>ApplicationService</i>"]
    n_as_verify["<b>Clause verification service</b><br/><i>ApplicationService</i>"]
    n_as_dev["<b>Playbook comparison service</b><br/><i>ApplicationService</i>"]
    n_do_clause["<b>Clause extraction records (JSON schema v1)</b><br/><i>DataObject</i>"]
    n_do_verif["<b>Verification records</b><br/><i>DataObject</i>"]
    n_do_dev["<b>Deviation decisions</b><br/><i>DataObject</i>"]
    n_do_playbook["<b>Playbook rules (versioned)</b><br/><i>DataObject</i>"]
    n_do_keydate["<b>Key dates and obligations</b><br/><i>DataObject</i>"]
  end
  n_br_counsel -->|"assigned to"| n_bp_review
  n_br_counsel -->|"assigned to"| n_bp_dev
  n_br_para -->|"assigned to"| n_bp_verify
  n_bp_review ==>|"triggers: critical clause or low confidence"| n_bp_verify
  n_bp_verify ==>|"triggers"| n_bp_dev
  n_bp_verify -.->|"realises"| n_req_hitl
  n_ac_extract -.->|"realises"| n_as_extract
  n_ac_verify -.->|"realises"| n_as_verify
  n_ac_playbook -.->|"realises"| n_as_dev
  n_as_extract -->|"serves"| n_bp_review
  n_as_verify -->|"serves"| n_bp_verify
  n_as_dev -->|"serves"| n_bp_dev
  n_ac_extract -->|"assigned to"| n_af_schema
  n_ac_ingest ==>|"flow: clause-aware chunks"| n_ac_extract
  n_ac_extract ==>|"flow: extraction prompts"| n_ac_llm
  n_ac_extract ==>|"flow: critical and low-confidence clauses"| n_ac_verify
  n_ac_verify ==>|"flow: verified clauses"| n_ac_playbook
  n_ac_extract ==>|"flow: key dates"| n_ac_oblig
  n_ac_extract -.->|"writes"| n_do_clause
  n_ac_verify -.->|"reads/writes"| n_do_clause
  n_ac_verify -.->|"writes"| n_do_verif
  n_ac_playbook -.->|"reads"| n_do_playbook
  n_ac_playbook -.->|"writes"| n_do_dev
  n_ac_oblig -.->|"writes"| n_do_keydate
  classDef c_Motivation fill:#ccccff,stroke:#555,color:#000
  class n_req_hitl c_Motivation
  classDef c_Business fill:#ffffb5,stroke:#555,color:#000
  class n_br_counsel,n_br_para,n_bp_review,n_bp_verify,n_bp_dev c_Business
  classDef c_Application fill:#b5ffff,stroke:#555,color:#000
  class n_ac_ingest,n_ac_extract,n_ac_llm,n_ac_verify,n_ac_playbook,n_ac_oblig,n_af_schema,n_as_extract,n_as_verify,n_as_dev,n_do_clause,n_do_verif,n_do_dev,n_do_playbook,n_do_keydate c_Application
```

## Capability realisation view (Capability Map viewpoint)

```mermaid
flowchart TB
  subgraph L_Motivation["Motivation"]
    n_out_review["<b>Median review time under 15 minutes</b><br/><i>Outcome</i>"]
    n_out_quality["<b>Faithfulness ›= 0.94, context recall ›= 0.92</b><br/><i>Outcome</i>"]
    n_out_renew["<b>Zero deadlines passed without a 90-day alert</b><br/><i>Outcome</i>"]
  end
  subgraph L_Strategy["Strategy"]
    n_cap_clm["<b>Contract management</b><br/><i>Capability</i>"]
    n_cap_review["<b>Contract review</b><br/><i>Capability</i>"]
    n_cap_clause["<b>Clause risk assessment</b><br/><i>Capability</i>"]
    n_cap_oblig["<b>Obligation and renewal management</b><br/><i>Capability</i>"]
    n_cap_know["<b>Legal knowledge retrieval</b><br/><i>Capability</i>"]
    n_vs_review["<b>Review and approve vendor contract</b><br/><i>ValueStream</i>"]
  end
  subgraph L_Business["Business"]
    n_bp_intake["<b>Register contract</b><br/><i>BusinessProcess</i>"]
    n_bp_review["<b>Review contract</b><br/><i>BusinessProcess</i>"]
    n_bp_verify["<b>Verify critical clauses</b><br/><i>BusinessProcess</i>"]
    n_bp_dev["<b>Decide on playbook deviations</b><br/><i>BusinessProcess</i>"]
    n_bp_ask["<b>Ask contract question</b><br/><i>BusinessProcess</i>"]
    n_bp_renew["<b>Act on renewal deadline</b><br/><i>BusinessProcess</i>"]
    n_bs_review["<b>Contract review and advice</b><br/><i>BusinessService</i>"]
  end
  n_cap_clm -->|"composed of"| n_cap_review
  n_cap_clm -->|"composed of"| n_cap_clause
  n_cap_clm -->|"composed of"| n_cap_oblig
  n_cap_clm -->|"composed of"| n_cap_know
  n_cap_review -->|"serves"| n_vs_review
  n_cap_clause -->|"serves"| n_vs_review
  n_vs_review -.->|"realises"| n_out_review
  n_cap_review -.->|"realises"| n_out_review
  n_cap_know -.->|"realises"| n_out_quality
  n_cap_oblig -.->|"realises"| n_out_renew
  n_bp_intake ==>|"triggers"| n_bp_review
  n_bp_review ==>|"triggers: critical clause or low confidence"| n_bp_verify
  n_bp_verify ==>|"triggers"| n_bp_dev
  n_bp_review ==>|"triggers: question"| n_bp_ask
  n_bp_review -.->|"realises"| n_bs_review
  n_bs_review -.->|"realises"| n_cap_clm
  n_bp_intake -.->|"realises"| n_cap_review
  n_bp_review -.->|"realises"| n_cap_review
  n_bp_verify -.->|"realises"| n_cap_clause
  n_bp_dev -.->|"realises"| n_cap_clause
  n_bp_ask -.->|"realises"| n_cap_know
  n_bp_renew -.->|"realises"| n_cap_oblig
  classDef c_Motivation fill:#ccccff,stroke:#555,color:#000
  class n_out_review,n_out_quality,n_out_renew c_Motivation
  classDef c_Strategy fill:#f5deaa,stroke:#555,color:#000
  class n_cap_clm,n_cap_review,n_cap_clause,n_cap_oblig,n_cap_know,n_vs_review c_Strategy
  classDef c_Business fill:#ffffb5,stroke:#555,color:#000
  class n_bp_intake,n_bp_review,n_bp_verify,n_bp_dev,n_bp_ask,n_bp_renew,n_bs_review c_Business
```

## Plateau content view (Migration viewpoint)

```mermaid
flowchart TB
  subgraph L_Application["Application"]
    n_ac_clm["<b>Contract repository (existing CLM)</b><br/><i>ApplicationComponent</i>"]
    n_ac_ui["<b>Contract Intelligence workspace (web)</b><br/><i>ApplicationComponent</i>"]
    n_ac_apigw["«API Gateway»<br/><b>API gateway</b><br/><i>ApplicationComponent</i>"]
    n_ac_ingest["<b>Ingestion, OCR and layout pipeline</b><br/><i>ApplicationComponent</i>"]
    n_ac_extract["<b>Clause extraction service</b><br/><i>ApplicationComponent</i>"]
    n_ac_orch["«LLM Gateway»<br/><b>Q&A orchestrator and LLM gateway</b><br/><i>ApplicationComponent</i>"]
    n_ac_llm["«AI Model»<br/><b>Legal LLM (open-weight, self-hosted)</b><br/><i>ApplicationComponent</i>"]
    n_ac_emb["«AI Model»<br/><b>Embedding and reranker models</b><br/><i>ApplicationComponent</i>"]
    n_ac_verify["<b>Verification workbench</b><br/><i>ApplicationComponent</i>"]
    n_ac_playbook["<b>Playbook engine</b><br/><i>ApplicationComponent</i>"]
    n_ac_oblig["<b>Key-date and obligation register</b><br/><i>ApplicationComponent</i>"]
    n_ac_notify["<b>Notification service</b><br/><i>ApplicationComponent</i>"]
    n_ac_eval["«Evaluation Service»<br/><b>Evaluation harness</b><br/><i>ApplicationComponent</i>"]
  end
  subgraph L_Technology["Technology"]
    n_nd_gpu["«GPU Pool»<br/><b>GPU node pool for inference</b><br/><i>Node</i>"]
  end
  subgraph L_Implementation["Implementation"]
    n_pl_base["<b>Baseline: manual review and spreadsheets</b><br/><i>Plateau</i>"]
    n_pl_pilot["<b>Plateau 1: Pilot (10k contracts, 8 clause types, months 1-3)</b><br/><i>Plateau</i>"]
    n_pl_r1["<b>Plateau 2: Release 1 (full estate, portfolio Q&A, alerts, months 4-6)</b><br/><i>Plateau</i>"]
    n_pl_r2["<b>Plateau 3: Release 2 (full playbook, CLM write-back, months 7-9)</b><br/><i>Plateau</i>"]
    n_gap_main["<b>No structured clause data, cited search or deadline alerts</b><br/><i>Gap</i>"]
  end
  n_ac_clm ==>|"flow: contracts and permissions"| n_ac_ingest
  n_ac_ingest ==>|"flow: clause-aware chunks"| n_ac_extract
  n_ac_ingest ==>|"flow: chunks to embed"| n_ac_emb
  n_ac_ui ==>|"flow: requests"| n_ac_apigw
  n_ac_apigw ==>|"flow: questions"| n_ac_orch
  n_ac_apigw ==>|"flow: verification actions"| n_ac_verify
  n_ac_orch ==>|"flow: redacted prompt and context"| n_ac_llm
  n_ac_extract ==>|"flow: extraction prompts"| n_ac_llm
  n_ac_extract ==>|"flow: critical and low-confidence clauses"| n_ac_verify
  n_ac_verify ==>|"flow: verified clauses"| n_ac_playbook
  n_ac_extract ==>|"flow: key dates"| n_ac_oblig
  n_ac_oblig ==>|"flow: deadline alerts"| n_ac_notify
  n_ac_verify ==>|"flow: verified metadata (Release 2)"| n_ac_clm
  n_ac_emb -->|"serves: embeddings and reranking"| n_ac_orch
  n_ac_eval -->|"serves: release gate"| n_ac_orch
  n_ac_eval -->|"serves: release gate"| n_ac_extract
  n_pl_base ==>|"triggers"| n_pl_pilot
  n_pl_pilot ==>|"triggers"| n_pl_r1
  n_pl_r1 ==>|"triggers"| n_pl_r2
  n_gap_main -->|"associated"| n_pl_base
  n_gap_main -->|"associated"| n_pl_r2
  n_pl_base -->|"aggregates"| n_ac_clm
  n_pl_pilot -->|"aggregates"| n_ac_ui
  n_pl_pilot -->|"aggregates"| n_ac_apigw
  n_pl_pilot -->|"aggregates"| n_ac_ingest
  n_pl_pilot -->|"aggregates"| n_ac_extract
  n_pl_pilot -->|"aggregates"| n_ac_orch
  n_pl_pilot -->|"aggregates"| n_ac_llm
  n_pl_pilot -->|"aggregates"| n_ac_emb
  n_pl_pilot -->|"aggregates"| n_ac_verify
  n_pl_pilot -->|"aggregates"| n_ac_eval
  n_pl_pilot -->|"aggregates"| n_nd_gpu
  n_pl_r1 -->|"aggregates"| n_ac_playbook
  n_pl_r1 -->|"aggregates"| n_ac_oblig
  n_pl_r1 -->|"aggregates"| n_ac_notify
  n_pl_r2 -->|"aggregates"| n_ac_clm
  classDef c_Application fill:#b5ffff,stroke:#555,color:#000
  class n_ac_clm,n_ac_ui,n_ac_apigw,n_ac_ingest,n_ac_extract,n_ac_orch,n_ac_llm,n_ac_emb,n_ac_verify,n_ac_playbook,n_ac_oblig,n_ac_notify,n_ac_eval c_Application
  classDef c_Technology fill:#c9e7b7,stroke:#555,color:#000
  class n_nd_gpu c_Technology
  classDef c_Implementation fill:#ffe0e0,stroke:#555,color:#000
  class n_pl_base,n_pl_pilot,n_pl_r1,n_pl_r2,n_gap_main c_Implementation
```

## Motivation view (Motivation viewpoint)

```mermaid
flowchart TB
  subgraph L_Motivation["Motivation"]
    n_stk_gc["<b>General Counsel (sponsor)</b><br/><i>Stakeholder</i>"]
    n_stk_counsel["<b>Legal counsel and paralegals</b><br/><i>Stakeholder</i>"]
    n_stk_ciso["<b>CISO and privacy officer</b><br/><i>Stakeholder</i>"]
    n_stk_proc["<b>Procurement and risk</b><br/><i>Stakeholder</i>"]
    n_drv_time["<b>4 hours of manual reading per contract</b><br/><i>Driver</i>"]
    n_drv_risk["<b>Unknown liability exposure across 250,000 contracts</b><br/><i>Driver</i>"]
    n_drv_renew["<b>Renewals tracked in spreadsheets</b><br/><i>Driver</i>"]
    n_asm_search["<b>Keyword search misses clause wording variations</b><br/><i>Assessment</i>"]
    n_goal_fast["<b>Review contracts 80% faster (G-1, G-2)</b><br/><i>Goal</i>"]
    n_goal_trust["<b>Trustworthy answers with verifiable citations (G-3, G-4)</b><br/><i>Goal</i>"]
    n_goal_renew["<b>No missed renewal or notice deadlines (G-7)</b><br/><i>Goal</i>"]
    n_goal_cost["<b>US$3.5M annual legal cost savings (G-6)</b><br/><i>Goal</i>"]
    n_out_review["<b>Median review time under 15 minutes</b><br/><i>Outcome</i>"]
    n_out_quality["<b>Faithfulness ›= 0.94, context recall ›= 0.92</b><br/><i>Outcome</i>"]
    n_out_renew["<b>Zero deadlines passed without a 90-day alert</b><br/><i>Outcome</i>"]
    n_pr_cite["<b>No answer without a verbatim citation</b><br/><i>Principle</i>"]
    n_pr_private["<b>Contract data never leaves the private tenant</b><br/><i>Principle</i>"]
    n_pr_human["<b>Humans verify the clauses the business relies on</b><br/><i>Principle</i>"]
    n_pr_secure["<b>Secure by design and Zero Trust</b><br/><i>Principle</i>"]
    n_req_eval["«AI Requirement»<br/><b>Release gate: faithfulness 0.94, recall 0.92, extraction 95%</b><br/><i>Requirement</i>"]
    n_req_hitl["«AI Requirement»<br/><b>Verify liability cap and indemnity before reliance</b><br/><i>Requirement</i>"]
    n_req_cite["«AI Requirement»<br/><b>Check every citation verbatim before display</b><br/><i>Requirement</i>"]
    n_req_notfound["«AI Requirement»<br/><b>Answer 'not found' when sources do not support an answer</b><br/><i>Requirement</i>"]
    n_req_ttft["<b>Time to first token under 800 ms p95</b><br/><i>Requirement</i>"]
    n_req_acl["«Security Requirement»<br/><b>Filter by document permissions before retrieval</b><br/><i>Requirement</i>"]
    n_req_sec["«Security Requirement»<br/><b>Authenticate and authorise every call</b><br/><i>Requirement</i>"]
    n_req_cmk["«Security Requirement»<br/><b>Encrypt with customer-managed keys</b><br/><i>Requirement</i>"]
    n_req_audit["«Security Requirement»<br/><b>Log every query, source and answer (7 years)</b><br/><i>Requirement</i>"]
    n_con_reg["«Regulation»<br/><b>GDPR, SOC 2, HIPAA</b><br/><i>Constraint</i>"]
    n_con_aiact["«Regulation»<br/><b>EU AI Act transparency obligations</b><br/><i>Constraint</i>"]
    n_con_private["<b>Private cloud, dedicated vLLM GPU inference, no public APIs</b><br/><i>Constraint</i>"]
  end
  n_stk_gc -->|"associated"| n_drv_time
  n_stk_gc -->|"associated"| n_drv_risk
  n_stk_counsel -->|"associated"| n_drv_time
  n_stk_proc -->|"associated"| n_drv_renew
  n_stk_ciso -->|"associated"| n_con_reg
  n_asm_search -->|"associated"| n_drv_time
  n_drv_time -.->|"influences"| n_goal_fast
  n_drv_time -.->|"influences"| n_goal_cost
  n_drv_risk -.->|"influences"| n_goal_trust
  n_drv_renew -.->|"influences"| n_goal_renew
  n_asm_search -.->|"influences"| n_goal_trust
  n_out_review -.->|"realises"| n_goal_fast
  n_out_review -.->|"realises"| n_goal_cost
  n_out_quality -.->|"realises"| n_goal_trust
  n_out_renew -.->|"realises"| n_goal_renew
  n_pr_cite -.->|"realises"| n_goal_trust
  n_pr_private -.->|"realises"| n_goal_trust
  n_pr_human -.->|"realises"| n_goal_trust
  n_pr_secure -.->|"realises"| n_goal_trust
  n_req_cite -.->|"realises"| n_pr_cite
  n_req_notfound -.->|"realises"| n_pr_cite
  n_req_hitl -.->|"realises"| n_pr_human
  n_req_acl -.->|"realises"| n_pr_secure
  n_req_sec -.->|"realises"| n_pr_secure
  n_req_cmk -.->|"realises"| n_pr_private
  n_req_audit -.->|"realises"| n_pr_secure
  n_req_eval -.->|"realises"| n_goal_trust
  n_req_ttft -.->|"realises"| n_goal_fast
  n_con_private -.->|"influences"| n_pr_private
  n_con_reg -.->|"influences"| n_req_acl
  n_con_reg -.->|"influences"| n_req_audit
  n_con_aiact -.->|"influences"| n_req_hitl
  n_con_aiact -.->|"influences"| n_req_notfound
  classDef c_Motivation fill:#ccccff,stroke:#555,color:#000
  class n_stk_gc,n_stk_counsel,n_stk_ciso,n_stk_proc,n_drv_time,n_drv_risk,n_drv_renew,n_asm_search,n_goal_fast,n_goal_trust,n_goal_renew,n_goal_cost,n_out_review,n_out_quality,n_out_renew,n_pr_cite,n_pr_private,n_pr_human,n_pr_secure,n_req_eval,n_req_hitl,n_req_cite,n_req_notfound,n_req_ttft,n_req_acl,n_req_sec,n_req_cmk,n_req_audit,n_con_reg,n_con_aiact,n_con_private c_Motivation
```

## Strategy and capability view (Capability Map viewpoint)

```mermaid
flowchart TB
  subgraph L_Motivation["Motivation"]
    n_goal_fast["<b>Review contracts 80% faster (G-1, G-2)</b><br/><i>Goal</i>"]
    n_goal_trust["<b>Trustworthy answers with verifiable citations (G-3, G-4)</b><br/><i>Goal</i>"]
    n_goal_renew["<b>No missed renewal or notice deadlines (G-7)</b><br/><i>Goal</i>"]
    n_goal_cost["<b>US$3.5M annual legal cost savings (G-6)</b><br/><i>Goal</i>"]
    n_out_review["<b>Median review time under 15 minutes</b><br/><i>Outcome</i>"]
    n_out_quality["<b>Faithfulness ›= 0.94, context recall ›= 0.92</b><br/><i>Outcome</i>"]
    n_out_renew["<b>Zero deadlines passed without a 90-day alert</b><br/><i>Outcome</i>"]
  end
  subgraph L_Strategy["Strategy"]
    n_cap_clm["<b>Contract management</b><br/><i>Capability</i>"]
    n_cap_review["<b>Contract review</b><br/><i>Capability</i>"]
    n_cap_clause["<b>Clause risk assessment</b><br/><i>Capability</i>"]
    n_cap_oblig["<b>Obligation and renewal management</b><br/><i>Capability</i>"]
    n_cap_know["<b>Legal knowledge retrieval</b><br/><i>Capability</i>"]
    n_vs_review["<b>Review and approve vendor contract</b><br/><i>ValueStream</i>"]
  end
  n_out_review -.->|"realises"| n_goal_fast
  n_out_review -.->|"realises"| n_goal_cost
  n_out_quality -.->|"realises"| n_goal_trust
  n_out_renew -.->|"realises"| n_goal_renew
  n_cap_clm -->|"composed of"| n_cap_review
  n_cap_clm -->|"composed of"| n_cap_clause
  n_cap_clm -->|"composed of"| n_cap_oblig
  n_cap_clm -->|"composed of"| n_cap_know
  n_cap_review -->|"serves"| n_vs_review
  n_cap_clause -->|"serves"| n_vs_review
  n_vs_review -.->|"realises"| n_out_review
  n_cap_review -.->|"realises"| n_out_review
  n_cap_know -.->|"realises"| n_out_quality
  n_cap_oblig -.->|"realises"| n_out_renew
  classDef c_Motivation fill:#ccccff,stroke:#555,color:#000
  class n_goal_fast,n_goal_trust,n_goal_renew,n_goal_cost,n_out_review,n_out_quality,n_out_renew c_Motivation
  classDef c_Strategy fill:#f5deaa,stroke:#555,color:#000
  class n_cap_clm,n_cap_review,n_cap_clause,n_cap_oblig,n_cap_know,n_vs_review c_Strategy
```

## Business process cooperation view (Business Process Cooperation viewpoint)

```mermaid
flowchart TB
  subgraph L_Business["Business"]
    n_ba_legal["<b>Legal department</b><br/><i>BusinessActor</i>"]
    n_br_counsel["<b>Legal counsel</b><br/><i>BusinessRole</i>"]
    n_br_para["«HITL Reviewer»<br/><b>Paralegal verifier</b><br/><i>BusinessRole</i>"]
    n_br_proc["<b>Procurement contract owner</b><br/><i>BusinessRole</i>"]
    n_br_risk["<b>Risk analyst</b><br/><i>BusinessRole</i>"]
    n_bp_intake["<b>Register contract</b><br/><i>BusinessProcess</i>"]
    n_bp_review["<b>Review contract</b><br/><i>BusinessProcess</i>"]
    n_bp_verify["<b>Verify critical clauses</b><br/><i>BusinessProcess</i>"]
    n_bp_dev["<b>Decide on playbook deviations</b><br/><i>BusinessProcess</i>"]
    n_bp_ask["<b>Ask contract question</b><br/><i>BusinessProcess</i>"]
    n_bp_renew["<b>Act on renewal deadline</b><br/><i>BusinessProcess</i>"]
    n_bs_review["<b>Contract review and advice</b><br/><i>BusinessService</i>"]
    n_bo_contract["<b>Contract</b><br/><i>BusinessObject</i>"]
    n_bo_clause["«AI Decision»<br/><b>Clause summary</b><br/><i>BusinessObject</i>"]
    n_bo_answer["«AI Decision»<br/><b>Cited answer</b><br/><i>BusinessObject</i>"]
    n_bo_dev["<b>Playbook deviation</b><br/><i>BusinessObject</i>"]
    n_bo_playbook["<b>Legal playbook</b><br/><i>BusinessObject</i>"]
    n_bo_keydate["<b>Key date and obligation</b><br/><i>BusinessObject</i>"]
  end
  n_ba_legal -->|"assigned to"| n_br_counsel
  n_ba_legal -->|"assigned to"| n_br_para
  n_br_counsel -->|"assigned to"| n_bp_review
  n_br_counsel -->|"assigned to"| n_bp_dev
  n_br_counsel -->|"assigned to"| n_bp_ask
  n_br_para -->|"assigned to"| n_bp_verify
  n_br_para -->|"assigned to"| n_bp_intake
  n_br_proc -->|"assigned to"| n_bp_renew
  n_br_risk -->|"assigned to"| n_bp_ask
  n_bp_intake ==>|"triggers"| n_bp_review
  n_bp_review ==>|"triggers: critical clause or low confidence"| n_bp_verify
  n_bp_verify ==>|"triggers"| n_bp_dev
  n_bp_review ==>|"triggers: question"| n_bp_ask
  n_bp_review -.->|"realises"| n_bs_review
  n_bs_review -->|"serves"| n_br_proc
  n_bp_intake -.->|"writes"| n_bo_contract
  n_bp_review -.->|"reads"| n_bo_clause
  n_bp_verify -.->|"reads/writes"| n_bo_clause
  n_bp_dev -.->|"reads/writes"| n_bo_dev
  n_bp_dev -.->|"reads"| n_bo_playbook
  n_bp_ask -.->|"reads"| n_bo_answer
  n_bp_renew -.->|"reads"| n_bo_keydate
  classDef c_Business fill:#ffffb5,stroke:#555,color:#000
  class n_ba_legal,n_br_counsel,n_br_para,n_br_proc,n_br_risk,n_bp_intake,n_bp_review,n_bp_verify,n_bp_dev,n_bp_ask,n_bp_renew,n_bs_review,n_bo_contract,n_bo_clause,n_bo_answer,n_bo_dev,n_bo_playbook,n_bo_keydate c_Business
```

## Information structure view (Information Structure viewpoint)

```mermaid
flowchart TB
  subgraph L_Business["Business"]
    n_bo_contract["<b>Contract</b><br/><i>BusinessObject</i>"]
    n_bo_clause["«AI Decision»<br/><b>Clause summary</b><br/><i>BusinessObject</i>"]
    n_bo_answer["«AI Decision»<br/><b>Cited answer</b><br/><i>BusinessObject</i>"]
    n_bo_dev["<b>Playbook deviation</b><br/><i>BusinessObject</i>"]
    n_bo_playbook["<b>Legal playbook</b><br/><i>BusinessObject</i>"]
    n_bo_keydate["<b>Key date and obligation</b><br/><i>BusinessObject</i>"]
  end
  subgraph L_Application["Application"]
    n_do_doc["<b>Contract file and OCR text with bounding boxes</b><br/><i>DataObject</i>"]
    n_do_chunk["<b>Clause-aware chunks with ACL</b><br/><i>DataObject</i>"]
    n_do_index["«Embedding Index»<br/><b>Dense vector index</b><br/><i>DataObject</i>"]
    n_do_bm25["<b>Keyword (BM25) index</b><br/><i>DataObject</i>"]
    n_do_clause["<b>Clause extraction records (JSON schema v1)</b><br/><i>DataObject</i>"]
    n_do_verif["<b>Verification records</b><br/><i>DataObject</i>"]
    n_do_dev["<b>Deviation decisions</b><br/><i>DataObject</i>"]
    n_do_playbook["<b>Playbook rules (versioned)</b><br/><i>DataObject</i>"]
    n_do_keydate["<b>Key dates and obligations</b><br/><i>DataObject</i>"]
    n_do_golden["«Evaluation Set»<br/><b>Golden set: 500 Q&A pairs, 300 annotated contracts</b><br/><i>DataObject</i>"]
    n_do_prompt["«Prompt»<br/><b>Versioned prompt templates</b><br/><i>DataObject</i>"]
    n_do_log["<b>Query, citation and audit log</b><br/><i>DataObject</i>"]
  end
  subgraph L_Technology["Technology"]
    n_art_weights["«Model Artifact»<br/><b>Approved open-weight LLM weights (pinned version)</b><br/><i>Artifact</i>"]
  end
  n_do_doc -.->|"realises"| n_bo_contract
  n_do_clause -.->|"realises"| n_bo_clause
  n_do_dev -.->|"realises"| n_bo_dev
  n_do_playbook -.->|"realises"| n_bo_playbook
  n_do_keydate -.->|"realises"| n_bo_keydate
  n_do_log -.->|"realises"| n_bo_answer
  classDef c_Business fill:#ffffb5,stroke:#555,color:#000
  class n_bo_contract,n_bo_clause,n_bo_answer,n_bo_dev,n_bo_playbook,n_bo_keydate c_Business
  classDef c_Application fill:#b5ffff,stroke:#555,color:#000
  class n_do_doc,n_do_chunk,n_do_index,n_do_bm25,n_do_clause,n_do_verif,n_do_dev,n_do_playbook,n_do_keydate,n_do_golden,n_do_prompt,n_do_log c_Application
  classDef c_Technology fill:#c9e7b7,stroke:#555,color:#000
  class n_art_weights c_Technology
```

## Application cooperation view (Application Cooperation viewpoint)

```mermaid
flowchart TB
  subgraph L_Application["Application"]
    n_ac_clm["<b>Contract repository (existing CLM)</b><br/><i>ApplicationComponent</i>"]
    n_ac_ui["<b>Contract Intelligence workspace (web)</b><br/><i>ApplicationComponent</i>"]
    n_ac_apigw["«API Gateway»<br/><b>API gateway</b><br/><i>ApplicationComponent</i>"]
    n_ac_idp["«Identity Provider»<br/><b>Enterprise identity provider (SSO, MFA)</b><br/><i>ApplicationComponent</i>"]
    n_ac_ingest["<b>Ingestion, OCR and layout pipeline</b><br/><i>ApplicationComponent</i>"]
    n_ac_extract["<b>Clause extraction service</b><br/><i>ApplicationComponent</i>"]
    n_ac_orch["«LLM Gateway»<br/><b>Q&A orchestrator and LLM gateway</b><br/><i>ApplicationComponent</i>"]
    n_ac_llm["«AI Model»<br/><b>Legal LLM (open-weight, self-hosted)</b><br/><i>ApplicationComponent</i>"]
    n_ac_emb["«AI Model»<br/><b>Embedding and reranker models</b><br/><i>ApplicationComponent</i>"]
    n_ac_verify["<b>Verification workbench</b><br/><i>ApplicationComponent</i>"]
    n_ac_playbook["<b>Playbook engine</b><br/><i>ApplicationComponent</i>"]
    n_ac_oblig["<b>Key-date and obligation register</b><br/><i>ApplicationComponent</i>"]
    n_ac_notify["<b>Notification service</b><br/><i>ApplicationComponent</i>"]
    n_ac_eval["«Evaluation Service»<br/><b>Evaluation harness</b><br/><i>ApplicationComponent</i>"]
    n_af_retrieve["<b>Permission-aware hybrid retrieval and reranking</b><br/><i>ApplicationFunction</i>"]
    n_af_guard["«Guardrail»<br/><b>Input/output guardrails, injection and PII filters</b><br/><i>ApplicationFunction</i>"]
    n_af_cite["«Guardrail»<br/><b>Citation verifier</b><br/><i>ApplicationFunction</i>"]
    n_af_schema["«Guardrail»<br/><b>JSON schema validation of extractions</b><br/><i>ApplicationFunction</i>"]
    n_as_ingest["<b>Contract ingestion service</b><br/><i>ApplicationService</i>"]
    n_as_extract["<b>Clause summary service</b><br/><i>ApplicationService</i>"]
    n_as_qa["<b>Grounded Q&A service</b><br/><i>ApplicationService</i>"]
    n_as_verify["<b>Clause verification service</b><br/><i>ApplicationService</i>"]
    n_as_dev["<b>Playbook comparison service</b><br/><i>ApplicationService</i>"]
    n_as_alert["<b>Deadline alerting service</b><br/><i>ApplicationService</i>"]
    n_as_auth["<b>Authentication and authorisation</b><br/><i>ApplicationService</i>"]
    n_do_doc["<b>Contract file and OCR text with bounding boxes</b><br/><i>DataObject</i>"]
    n_do_chunk["<b>Clause-aware chunks with ACL</b><br/><i>DataObject</i>"]
    n_do_index["«Embedding Index»<br/><b>Dense vector index</b><br/><i>DataObject</i>"]
    n_do_bm25["<b>Keyword (BM25) index</b><br/><i>DataObject</i>"]
    n_do_clause["<b>Clause extraction records (JSON schema v1)</b><br/><i>DataObject</i>"]
    n_do_verif["<b>Verification records</b><br/><i>DataObject</i>"]
    n_do_dev["<b>Deviation decisions</b><br/><i>DataObject</i>"]
    n_do_playbook["<b>Playbook rules (versioned)</b><br/><i>DataObject</i>"]
    n_do_keydate["<b>Key dates and obligations</b><br/><i>DataObject</i>"]
    n_do_golden["«Evaluation Set»<br/><b>Golden set: 500 Q&A pairs, 300 annotated contracts</b><br/><i>DataObject</i>"]
    n_do_prompt["«Prompt»<br/><b>Versioned prompt templates</b><br/><i>DataObject</i>"]
    n_do_log["<b>Query, citation and audit log</b><br/><i>DataObject</i>"]
  end
  n_ac_ingest -.->|"realises"| n_as_ingest
  n_ac_extract -.->|"realises"| n_as_extract
  n_ac_orch -.->|"realises"| n_as_qa
  n_ac_verify -.->|"realises"| n_as_verify
  n_ac_playbook -.->|"realises"| n_as_dev
  n_ac_oblig -.->|"realises"| n_as_alert
  n_ac_idp -.->|"realises"| n_as_auth
  n_as_auth -->|"serves"| n_ac_ui
  n_as_auth -->|"serves"| n_ac_apigw
  n_ac_orch -->|"assigned to"| n_af_retrieve
  n_ac_orch -->|"assigned to"| n_af_guard
  n_ac_orch -->|"assigned to"| n_af_cite
  n_ac_extract -->|"assigned to"| n_af_schema
  n_ac_clm ==>|"flow: contracts and permissions"| n_ac_ingest
  n_ac_ingest ==>|"flow: clause-aware chunks"| n_ac_extract
  n_ac_ingest ==>|"flow: chunks to embed"| n_ac_emb
  n_ac_ui ==>|"flow: requests"| n_ac_apigw
  n_ac_apigw ==>|"flow: questions"| n_ac_orch
  n_ac_apigw ==>|"flow: verification actions"| n_ac_verify
  n_ac_orch ==>|"flow: redacted prompt and context"| n_ac_llm
  n_ac_extract ==>|"flow: extraction prompts"| n_ac_llm
  n_ac_extract ==>|"flow: critical and low-confidence clauses"| n_ac_verify
  n_ac_verify ==>|"flow: verified clauses"| n_ac_playbook
  n_ac_extract ==>|"flow: key dates"| n_ac_oblig
  n_ac_oblig ==>|"flow: deadline alerts"| n_ac_notify
  n_ac_verify ==>|"flow: verified metadata (Release 2)"| n_ac_clm
  n_ac_emb -->|"serves: embeddings and reranking"| n_ac_orch
  n_ac_eval -->|"serves: release gate"| n_ac_orch
  n_ac_eval -->|"serves: release gate"| n_ac_extract
  n_ac_ingest -.->|"writes"| n_do_doc
  n_ac_ingest -.->|"writes"| n_do_chunk
  n_ac_ingest -.->|"writes"| n_do_index
  n_ac_ingest -.->|"writes"| n_do_bm25
  n_af_retrieve -.->|"reads"| n_do_index
  n_af_retrieve -.->|"reads"| n_do_bm25
  n_af_retrieve -.->|"reads"| n_do_chunk
  n_ac_extract -.->|"writes"| n_do_clause
  n_ac_extract -.->|"reads"| n_do_prompt
  n_ac_verify -.->|"reads/writes"| n_do_clause
  n_ac_verify -.->|"writes"| n_do_verif
  n_ac_playbook -.->|"reads"| n_do_playbook
  n_ac_playbook -.->|"writes"| n_do_dev
  n_ac_oblig -.->|"writes"| n_do_keydate
  n_ac_orch -.->|"reads"| n_do_prompt
  n_ac_orch -.->|"writes"| n_do_log
  n_ac_eval -.->|"reads"| n_do_golden
  classDef c_Application fill:#b5ffff,stroke:#555,color:#000
  class n_ac_clm,n_ac_ui,n_ac_apigw,n_ac_idp,n_ac_ingest,n_ac_extract,n_ac_orch,n_ac_llm,n_ac_emb,n_ac_verify,n_ac_playbook,n_ac_oblig,n_ac_notify,n_ac_eval,n_af_retrieve,n_af_guard,n_af_cite,n_af_schema,n_as_ingest,n_as_extract,n_as_qa,n_as_verify,n_as_dev,n_as_alert,n_as_auth,n_do_doc,n_do_chunk,n_do_index,n_do_bm25,n_do_clause,n_do_verif,n_do_dev,n_do_playbook,n_do_keydate,n_do_golden,n_do_prompt,n_do_log c_Application
```

## Technology and deployment view (Implementation and Deployment viewpoint)

```mermaid
flowchart TB
  subgraph L_Application["Application"]
    n_ac_clm["<b>Contract repository (existing CLM)</b><br/><i>ApplicationComponent</i>"]
    n_ac_ui["<b>Contract Intelligence workspace (web)</b><br/><i>ApplicationComponent</i>"]
    n_ac_apigw["«API Gateway»<br/><b>API gateway</b><br/><i>ApplicationComponent</i>"]
    n_ac_idp["«Identity Provider»<br/><b>Enterprise identity provider (SSO, MFA)</b><br/><i>ApplicationComponent</i>"]
    n_ac_ingest["<b>Ingestion, OCR and layout pipeline</b><br/><i>ApplicationComponent</i>"]
    n_ac_extract["<b>Clause extraction service</b><br/><i>ApplicationComponent</i>"]
    n_ac_orch["«LLM Gateway»<br/><b>Q&A orchestrator and LLM gateway</b><br/><i>ApplicationComponent</i>"]
    n_ac_llm["«AI Model»<br/><b>Legal LLM (open-weight, self-hosted)</b><br/><i>ApplicationComponent</i>"]
    n_ac_emb["«AI Model»<br/><b>Embedding and reranker models</b><br/><i>ApplicationComponent</i>"]
    n_ac_verify["<b>Verification workbench</b><br/><i>ApplicationComponent</i>"]
    n_ac_playbook["<b>Playbook engine</b><br/><i>ApplicationComponent</i>"]
    n_ac_oblig["<b>Key-date and obligation register</b><br/><i>ApplicationComponent</i>"]
    n_ac_notify["<b>Notification service</b><br/><i>ApplicationComponent</i>"]
    n_ac_eval["«Evaluation Service»<br/><b>Evaluation harness</b><br/><i>ApplicationComponent</i>"]
  end
  subgraph L_Technology["Technology"]
    n_nd_vpc["<b>Private VPC landing zone (no internet egress)</b><br/><i>Node</i>"]
    n_nd_k8s["<b>Managed Kubernetes cluster</b><br/><i>Node</i>"]
    n_nd_gpu["«GPU Pool»<br/><b>GPU node pool for inference</b><br/><i>Node</i>"]
    n_nd_clm["<b>Existing CLM hosting</b><br/><i>Node</i>"]
    n_net_priv["<b>Private network with private endpoints</b><br/><i>CommunicationNetwork</i>"]
    n_ss_vllm["<b>vLLM inference server</b><br/><i>SystemSoftware</i>"]
    n_ss_vec["«Vector Store»<br/><b>Vector database</b><br/><i>SystemSoftware</i>"]
    n_ss_search["<b>Search engine (BM25)</b><br/><i>SystemSoftware</i>"]
    n_ss_db["<b>Relational database</b><br/><i>SystemSoftware</i>"]
    n_ss_reg["«Model Registry»<br/><b>Model registry</b><br/><i>SystemSoftware</i>"]
    n_art_weights["«Model Artifact»<br/><b>Approved open-weight LLM weights (pinned version)</b><br/><i>Artifact</i>"]
    n_ts_runtime["<b>Container runtime</b><br/><i>TechnologyService</i>"]
    n_ts_obj["<b>Encrypted object storage</b><br/><i>TechnologyService</i>"]
    n_ts_ocr["<b>OCR and layout service (in-tenant)</b><br/><i>TechnologyService</i>"]
    n_ts_vault["«Key Management»<br/><b>Key vault with customer-managed keys</b><br/><i>TechnologyService</i>"]
    n_ts_obs["«SIEM»<br/><b>Logging and SIEM</b><br/><i>TechnologyService</i>"]
    n_ts_aiobs["«AI Observability»<br/><b>LLM tracing, quality and cost monitoring</b><br/><i>TechnologyService</i>"]
  end
  subgraph L_Other["Other"]
    n_loc_region["<b>Enterprise private cloud region (Azure or AWS)</b><br/><i>Location</i>"]
  end
  n_ac_clm ==>|"flow: contracts and permissions"| n_ac_ingest
  n_ac_ingest ==>|"flow: clause-aware chunks"| n_ac_extract
  n_ac_ingest ==>|"flow: chunks to embed"| n_ac_emb
  n_ac_ui ==>|"flow: requests"| n_ac_apigw
  n_ac_apigw ==>|"flow: questions"| n_ac_orch
  n_ac_apigw ==>|"flow: verification actions"| n_ac_verify
  n_ac_orch ==>|"flow: redacted prompt and context"| n_ac_llm
  n_ac_extract ==>|"flow: extraction prompts"| n_ac_llm
  n_ac_extract ==>|"flow: critical and low-confidence clauses"| n_ac_verify
  n_ac_verify ==>|"flow: verified clauses"| n_ac_playbook
  n_ac_extract ==>|"flow: key dates"| n_ac_oblig
  n_ac_oblig ==>|"flow: deadline alerts"| n_ac_notify
  n_ac_verify ==>|"flow: verified metadata (Release 2)"| n_ac_clm
  n_ac_emb -->|"serves: embeddings and reranking"| n_ac_orch
  n_ac_eval -->|"serves: release gate"| n_ac_orch
  n_ac_eval -->|"serves: release gate"| n_ac_extract
  n_loc_region -->|"aggregates"| n_nd_vpc
  n_nd_vpc -->|"composed of"| n_nd_k8s
  n_nd_vpc -->|"composed of"| n_nd_gpu
  n_net_priv -->|"associated"| n_nd_vpc
  n_nd_gpu -->|"assigned to"| n_ss_vllm
  n_nd_gpu -->|"assigned to"| n_art_weights
  n_art_weights -.->|"realises"| n_ac_llm
  n_nd_k8s -->|"assigned to"| n_ss_vec
  n_nd_k8s -->|"assigned to"| n_ss_search
  n_nd_k8s -->|"assigned to"| n_ss_db
  n_nd_k8s -->|"assigned to"| n_ss_reg
  n_nd_k8s -.->|"realises"| n_ts_runtime
  n_nd_vpc -.->|"realises"| n_ts_obj
  n_nd_gpu -.->|"realises"| n_ts_ocr
  n_nd_vpc -.->|"realises"| n_ts_vault
  n_nd_vpc -.->|"realises"| n_ts_obs
  n_nd_vpc -.->|"realises"| n_ts_aiobs
  n_ss_vllm -->|"serves"| n_ac_llm
  n_ss_vllm -->|"serves"| n_ac_emb
  n_ss_reg -->|"serves"| n_ac_llm
  n_ts_runtime -->|"serves"| n_ac_ui
  n_ts_runtime -->|"serves"| n_ac_apigw
  n_ts_runtime -->|"serves"| n_ac_ingest
  n_ts_runtime -->|"serves"| n_ac_extract
  n_ts_runtime -->|"serves"| n_ac_orch
  n_ts_runtime -->|"serves"| n_ac_verify
  n_ts_runtime -->|"serves"| n_ac_playbook
  n_ts_runtime -->|"serves"| n_ac_oblig
  n_ts_runtime -->|"serves"| n_ac_notify
  n_ts_runtime -->|"serves"| n_ac_eval
  n_ss_vec -->|"serves"| n_ac_orch
  n_ss_search -->|"serves"| n_ac_orch
  n_ss_db -->|"serves"| n_ac_verify
  n_ts_obj -->|"serves"| n_ac_ingest
  n_ts_ocr -->|"serves"| n_ac_ingest
  n_ts_vault -->|"serves"| n_ac_orch
  n_ts_obs -->|"serves"| n_ac_apigw
  n_ts_aiobs -->|"serves"| n_ac_orch
  n_nd_clm -->|"serves"| n_ac_clm
  n_nd_vpc -->|"serves"| n_ac_idp
  classDef c_Application fill:#b5ffff,stroke:#555,color:#000
  class n_ac_clm,n_ac_ui,n_ac_apigw,n_ac_idp,n_ac_ingest,n_ac_extract,n_ac_orch,n_ac_llm,n_ac_emb,n_ac_verify,n_ac_playbook,n_ac_oblig,n_ac_notify,n_ac_eval c_Application
  classDef c_Technology fill:#c9e7b7,stroke:#555,color:#000
  class n_nd_vpc,n_nd_k8s,n_nd_gpu,n_nd_clm,n_net_priv,n_ss_vllm,n_ss_vec,n_ss_search,n_ss_db,n_ss_reg,n_art_weights,n_ts_runtime,n_ts_obj,n_ts_ocr,n_ts_vault,n_ts_obs,n_ts_aiobs c_Technology
  classDef c_Other fill:#f0f0f0,stroke:#555,color:#000
  class n_loc_region c_Other
```

## Layered view (Layered viewpoint)

```mermaid
flowchart TB
  subgraph L_Business["Business"]
    n_ba_legal["<b>Legal department</b><br/><i>BusinessActor</i>"]
    n_br_counsel["<b>Legal counsel</b><br/><i>BusinessRole</i>"]
    n_br_para["«HITL Reviewer»<br/><b>Paralegal verifier</b><br/><i>BusinessRole</i>"]
    n_br_proc["<b>Procurement contract owner</b><br/><i>BusinessRole</i>"]
    n_br_risk["<b>Risk analyst</b><br/><i>BusinessRole</i>"]
    n_bp_intake["<b>Register contract</b><br/><i>BusinessProcess</i>"]
    n_bp_review["<b>Review contract</b><br/><i>BusinessProcess</i>"]
    n_bp_verify["<b>Verify critical clauses</b><br/><i>BusinessProcess</i>"]
    n_bp_dev["<b>Decide on playbook deviations</b><br/><i>BusinessProcess</i>"]
    n_bp_ask["<b>Ask contract question</b><br/><i>BusinessProcess</i>"]
    n_bp_renew["<b>Act on renewal deadline</b><br/><i>BusinessProcess</i>"]
    n_bs_review["<b>Contract review and advice</b><br/><i>BusinessService</i>"]
  end
  subgraph L_Application["Application"]
    n_ac_clm["<b>Contract repository (existing CLM)</b><br/><i>ApplicationComponent</i>"]
    n_ac_ui["<b>Contract Intelligence workspace (web)</b><br/><i>ApplicationComponent</i>"]
    n_ac_apigw["«API Gateway»<br/><b>API gateway</b><br/><i>ApplicationComponent</i>"]
    n_ac_idp["«Identity Provider»<br/><b>Enterprise identity provider (SSO, MFA)</b><br/><i>ApplicationComponent</i>"]
    n_ac_ingest["<b>Ingestion, OCR and layout pipeline</b><br/><i>ApplicationComponent</i>"]
    n_ac_extract["<b>Clause extraction service</b><br/><i>ApplicationComponent</i>"]
    n_ac_orch["«LLM Gateway»<br/><b>Q&A orchestrator and LLM gateway</b><br/><i>ApplicationComponent</i>"]
    n_ac_llm["«AI Model»<br/><b>Legal LLM (open-weight, self-hosted)</b><br/><i>ApplicationComponent</i>"]
    n_ac_emb["«AI Model»<br/><b>Embedding and reranker models</b><br/><i>ApplicationComponent</i>"]
    n_ac_verify["<b>Verification workbench</b><br/><i>ApplicationComponent</i>"]
    n_ac_playbook["<b>Playbook engine</b><br/><i>ApplicationComponent</i>"]
    n_ac_oblig["<b>Key-date and obligation register</b><br/><i>ApplicationComponent</i>"]
    n_ac_notify["<b>Notification service</b><br/><i>ApplicationComponent</i>"]
    n_ac_eval["«Evaluation Service»<br/><b>Evaluation harness</b><br/><i>ApplicationComponent</i>"]
    n_as_ingest["<b>Contract ingestion service</b><br/><i>ApplicationService</i>"]
    n_as_extract["<b>Clause summary service</b><br/><i>ApplicationService</i>"]
    n_as_qa["<b>Grounded Q&A service</b><br/><i>ApplicationService</i>"]
    n_as_verify["<b>Clause verification service</b><br/><i>ApplicationService</i>"]
    n_as_dev["<b>Playbook comparison service</b><br/><i>ApplicationService</i>"]
    n_as_alert["<b>Deadline alerting service</b><br/><i>ApplicationService</i>"]
    n_as_auth["<b>Authentication and authorisation</b><br/><i>ApplicationService</i>"]
  end
  subgraph L_Technology["Technology"]
    n_nd_vpc["<b>Private VPC landing zone (no internet egress)</b><br/><i>Node</i>"]
    n_nd_k8s["<b>Managed Kubernetes cluster</b><br/><i>Node</i>"]
    n_nd_gpu["«GPU Pool»<br/><b>GPU node pool for inference</b><br/><i>Node</i>"]
    n_nd_clm["<b>Existing CLM hosting</b><br/><i>Node</i>"]
    n_ss_vllm["<b>vLLM inference server</b><br/><i>SystemSoftware</i>"]
    n_ss_vec["«Vector Store»<br/><b>Vector database</b><br/><i>SystemSoftware</i>"]
    n_ss_search["<b>Search engine (BM25)</b><br/><i>SystemSoftware</i>"]
    n_ss_db["<b>Relational database</b><br/><i>SystemSoftware</i>"]
    n_ss_reg["«Model Registry»<br/><b>Model registry</b><br/><i>SystemSoftware</i>"]
    n_ts_runtime["<b>Container runtime</b><br/><i>TechnologyService</i>"]
    n_ts_obj["<b>Encrypted object storage</b><br/><i>TechnologyService</i>"]
    n_ts_ocr["<b>OCR and layout service (in-tenant)</b><br/><i>TechnologyService</i>"]
    n_ts_vault["«Key Management»<br/><b>Key vault with customer-managed keys</b><br/><i>TechnologyService</i>"]
    n_ts_obs["«SIEM»<br/><b>Logging and SIEM</b><br/><i>TechnologyService</i>"]
    n_ts_aiobs["«AI Observability»<br/><b>LLM tracing, quality and cost monitoring</b><br/><i>TechnologyService</i>"]
  end
  n_ba_legal -->|"assigned to"| n_br_counsel
  n_ba_legal -->|"assigned to"| n_br_para
  n_br_counsel -->|"assigned to"| n_bp_review
  n_br_counsel -->|"assigned to"| n_bp_dev
  n_br_counsel -->|"assigned to"| n_bp_ask
  n_br_para -->|"assigned to"| n_bp_verify
  n_br_para -->|"assigned to"| n_bp_intake
  n_br_proc -->|"assigned to"| n_bp_renew
  n_br_risk -->|"assigned to"| n_bp_ask
  n_bp_intake ==>|"triggers"| n_bp_review
  n_bp_review ==>|"triggers: critical clause or low confidence"| n_bp_verify
  n_bp_verify ==>|"triggers"| n_bp_dev
  n_bp_review ==>|"triggers: question"| n_bp_ask
  n_bp_review -.->|"realises"| n_bs_review
  n_bs_review -->|"serves"| n_br_proc
  n_ac_ingest -.->|"realises"| n_as_ingest
  n_ac_extract -.->|"realises"| n_as_extract
  n_ac_orch -.->|"realises"| n_as_qa
  n_ac_verify -.->|"realises"| n_as_verify
  n_ac_playbook -.->|"realises"| n_as_dev
  n_ac_oblig -.->|"realises"| n_as_alert
  n_ac_idp -.->|"realises"| n_as_auth
  n_as_ingest -->|"serves"| n_bp_intake
  n_as_extract -->|"serves"| n_bp_review
  n_as_qa -->|"serves"| n_bp_ask
  n_as_verify -->|"serves"| n_bp_verify
  n_as_dev -->|"serves"| n_bp_dev
  n_as_alert -->|"serves"| n_bp_renew
  n_as_auth -->|"serves"| n_ac_ui
  n_as_auth -->|"serves"| n_ac_apigw
  n_ac_clm ==>|"flow: contracts and permissions"| n_ac_ingest
  n_ac_ingest ==>|"flow: clause-aware chunks"| n_ac_extract
  n_ac_ingest ==>|"flow: chunks to embed"| n_ac_emb
  n_ac_ui ==>|"flow: requests"| n_ac_apigw
  n_ac_apigw ==>|"flow: questions"| n_ac_orch
  n_ac_apigw ==>|"flow: verification actions"| n_ac_verify
  n_ac_orch ==>|"flow: redacted prompt and context"| n_ac_llm
  n_ac_extract ==>|"flow: extraction prompts"| n_ac_llm
  n_ac_extract ==>|"flow: critical and low-confidence clauses"| n_ac_verify
  n_ac_verify ==>|"flow: verified clauses"| n_ac_playbook
  n_ac_extract ==>|"flow: key dates"| n_ac_oblig
  n_ac_oblig ==>|"flow: deadline alerts"| n_ac_notify
  n_ac_verify ==>|"flow: verified metadata (Release 2)"| n_ac_clm
  n_ac_emb -->|"serves: embeddings and reranking"| n_ac_orch
  n_ac_eval -->|"serves: release gate"| n_ac_orch
  n_ac_eval -->|"serves: release gate"| n_ac_extract
  n_nd_vpc -->|"composed of"| n_nd_k8s
  n_nd_vpc -->|"composed of"| n_nd_gpu
  n_nd_gpu -->|"assigned to"| n_ss_vllm
  n_nd_k8s -->|"assigned to"| n_ss_vec
  n_nd_k8s -->|"assigned to"| n_ss_search
  n_nd_k8s -->|"assigned to"| n_ss_db
  n_nd_k8s -->|"assigned to"| n_ss_reg
  n_nd_k8s -.->|"realises"| n_ts_runtime
  n_nd_vpc -.->|"realises"| n_ts_obj
  n_nd_gpu -.->|"realises"| n_ts_ocr
  n_nd_vpc -.->|"realises"| n_ts_vault
  n_nd_vpc -.->|"realises"| n_ts_obs
  n_nd_vpc -.->|"realises"| n_ts_aiobs
  n_ss_vllm -->|"serves"| n_ac_llm
  n_ss_vllm -->|"serves"| n_ac_emb
  n_ss_reg -->|"serves"| n_ac_llm
  n_ts_runtime -->|"serves"| n_ac_ui
  n_ts_runtime -->|"serves"| n_ac_apigw
  n_ts_runtime -->|"serves"| n_ac_ingest
  n_ts_runtime -->|"serves"| n_ac_extract
  n_ts_runtime -->|"serves"| n_ac_orch
  n_ts_runtime -->|"serves"| n_ac_verify
  n_ts_runtime -->|"serves"| n_ac_playbook
  n_ts_runtime -->|"serves"| n_ac_oblig
  n_ts_runtime -->|"serves"| n_ac_notify
  n_ts_runtime -->|"serves"| n_ac_eval
  n_ss_vec -->|"serves"| n_ac_orch
  n_ss_search -->|"serves"| n_ac_orch
  n_ss_db -->|"serves"| n_ac_verify
  n_ts_obj -->|"serves"| n_ac_ingest
  n_ts_ocr -->|"serves"| n_ac_ingest
  n_ts_vault -->|"serves"| n_ac_orch
  n_ts_obs -->|"serves"| n_ac_apigw
  n_ts_aiobs -->|"serves"| n_ac_orch
  n_nd_clm -->|"serves"| n_ac_clm
  n_nd_vpc -->|"serves"| n_ac_idp
  classDef c_Business fill:#ffffb5,stroke:#555,color:#000
  class n_ba_legal,n_br_counsel,n_br_para,n_br_proc,n_br_risk,n_bp_intake,n_bp_review,n_bp_verify,n_bp_dev,n_bp_ask,n_bp_renew,n_bs_review c_Business
  classDef c_Application fill:#b5ffff,stroke:#555,color:#000
  class n_ac_clm,n_ac_ui,n_ac_apigw,n_ac_idp,n_ac_ingest,n_ac_extract,n_ac_orch,n_ac_llm,n_ac_emb,n_ac_verify,n_ac_playbook,n_ac_oblig,n_ac_notify,n_ac_eval,n_as_ingest,n_as_extract,n_as_qa,n_as_verify,n_as_dev,n_as_alert,n_as_auth c_Application
  classDef c_Technology fill:#c9e7b7,stroke:#555,color:#000
  class n_nd_vpc,n_nd_k8s,n_nd_gpu,n_nd_clm,n_ss_vllm,n_ss_vec,n_ss_search,n_ss_db,n_ss_reg,n_ts_runtime,n_ts_obj,n_ts_ocr,n_ts_vault,n_ts_obs,n_ts_aiobs c_Technology
```

## AI system view (Layered viewpoint)

```mermaid
flowchart TB
  subgraph L_Motivation["Motivation"]
    n_goal_trust["<b>Trustworthy answers with verifiable citations (G-3, G-4)</b><br/><i>Goal</i>"]
    n_pr_cite["<b>No answer without a verbatim citation</b><br/><i>Principle</i>"]
    n_pr_human["<b>Humans verify the clauses the business relies on</b><br/><i>Principle</i>"]
    n_req_eval["«AI Requirement»<br/><b>Release gate: faithfulness 0.94, recall 0.92, extraction 95%</b><br/><i>Requirement</i>"]
    n_req_hitl["«AI Requirement»<br/><b>Verify liability cap and indemnity before reliance</b><br/><i>Requirement</i>"]
    n_req_cite["«AI Requirement»<br/><b>Check every citation verbatim before display</b><br/><i>Requirement</i>"]
    n_req_notfound["«AI Requirement»<br/><b>Answer 'not found' when sources do not support an answer</b><br/><i>Requirement</i>"]
    n_req_ttft["<b>Time to first token under 800 ms p95</b><br/><i>Requirement</i>"]
    n_con_aiact["«Regulation»<br/><b>EU AI Act transparency obligations</b><br/><i>Constraint</i>"]
  end
  subgraph L_Business["Business"]
    n_ba_legal["<b>Legal department</b><br/><i>BusinessActor</i>"]
    n_br_para["«HITL Reviewer»<br/><b>Paralegal verifier</b><br/><i>BusinessRole</i>"]
    n_bp_intake["<b>Register contract</b><br/><i>BusinessProcess</i>"]
    n_bp_review["<b>Review contract</b><br/><i>BusinessProcess</i>"]
    n_bp_verify["<b>Verify critical clauses</b><br/><i>BusinessProcess</i>"]
    n_bp_ask["<b>Ask contract question</b><br/><i>BusinessProcess</i>"]
    n_bo_clause["«AI Decision»<br/><b>Clause summary</b><br/><i>BusinessObject</i>"]
    n_bo_answer["«AI Decision»<br/><b>Cited answer</b><br/><i>BusinessObject</i>"]
  end
  subgraph L_Application["Application"]
    n_ac_apigw["«API Gateway»<br/><b>API gateway</b><br/><i>ApplicationComponent</i>"]
    n_ac_ingest["<b>Ingestion, OCR and layout pipeline</b><br/><i>ApplicationComponent</i>"]
    n_ac_extract["<b>Clause extraction service</b><br/><i>ApplicationComponent</i>"]
    n_ac_orch["«LLM Gateway»<br/><b>Q&A orchestrator and LLM gateway</b><br/><i>ApplicationComponent</i>"]
    n_ac_llm["«AI Model»<br/><b>Legal LLM (open-weight, self-hosted)</b><br/><i>ApplicationComponent</i>"]
    n_ac_emb["«AI Model»<br/><b>Embedding and reranker models</b><br/><i>ApplicationComponent</i>"]
    n_ac_eval["«Evaluation Service»<br/><b>Evaluation harness</b><br/><i>ApplicationComponent</i>"]
    n_af_retrieve["<b>Permission-aware hybrid retrieval and reranking</b><br/><i>ApplicationFunction</i>"]
    n_af_guard["«Guardrail»<br/><b>Input/output guardrails, injection and PII filters</b><br/><i>ApplicationFunction</i>"]
    n_af_cite["«Guardrail»<br/><b>Citation verifier</b><br/><i>ApplicationFunction</i>"]
    n_af_schema["«Guardrail»<br/><b>JSON schema validation of extractions</b><br/><i>ApplicationFunction</i>"]
    n_as_qa["<b>Grounded Q&A service</b><br/><i>ApplicationService</i>"]
    n_do_index["«Embedding Index»<br/><b>Dense vector index</b><br/><i>DataObject</i>"]
    n_do_clause["<b>Clause extraction records (JSON schema v1)</b><br/><i>DataObject</i>"]
    n_do_golden["«Evaluation Set»<br/><b>Golden set: 500 Q&A pairs, 300 annotated contracts</b><br/><i>DataObject</i>"]
    n_do_prompt["«Prompt»<br/><b>Versioned prompt templates</b><br/><i>DataObject</i>"]
    n_do_log["<b>Query, citation and audit log</b><br/><i>DataObject</i>"]
  end
  subgraph L_Technology["Technology"]
    n_nd_vpc["<b>Private VPC landing zone (no internet egress)</b><br/><i>Node</i>"]
    n_nd_k8s["<b>Managed Kubernetes cluster</b><br/><i>Node</i>"]
    n_nd_gpu["«GPU Pool»<br/><b>GPU node pool for inference</b><br/><i>Node</i>"]
    n_ss_vllm["<b>vLLM inference server</b><br/><i>SystemSoftware</i>"]
    n_ss_vec["«Vector Store»<br/><b>Vector database</b><br/><i>SystemSoftware</i>"]
    n_ss_search["<b>Search engine (BM25)</b><br/><i>SystemSoftware</i>"]
    n_ss_reg["«Model Registry»<br/><b>Model registry</b><br/><i>SystemSoftware</i>"]
    n_art_weights["«Model Artifact»<br/><b>Approved open-weight LLM weights (pinned version)</b><br/><i>Artifact</i>"]
    n_ts_runtime["<b>Container runtime</b><br/><i>TechnologyService</i>"]
    n_ts_ocr["<b>OCR and layout service (in-tenant)</b><br/><i>TechnologyService</i>"]
    n_ts_vault["«Key Management»<br/><b>Key vault with customer-managed keys</b><br/><i>TechnologyService</i>"]
    n_ts_aiobs["«AI Observability»<br/><b>LLM tracing, quality and cost monitoring</b><br/><i>TechnologyService</i>"]
  end
  subgraph L_Implementation["Implementation"]
    n_pl_pilot["<b>Plateau 1: Pilot (10k contracts, 8 clause types, months 1-3)</b><br/><i>Plateau</i>"]
  end
  n_pr_cite -.->|"realises"| n_goal_trust
  n_pr_human -.->|"realises"| n_goal_trust
  n_req_cite -.->|"realises"| n_pr_cite
  n_req_notfound -.->|"realises"| n_pr_cite
  n_req_hitl -.->|"realises"| n_pr_human
  n_req_eval -.->|"realises"| n_goal_trust
  n_con_aiact -.->|"influences"| n_req_hitl
  n_con_aiact -.->|"influences"| n_req_notfound
  n_ba_legal -->|"assigned to"| n_br_para
  n_br_para -->|"assigned to"| n_bp_verify
  n_br_para -->|"assigned to"| n_bp_intake
  n_bp_intake ==>|"triggers"| n_bp_review
  n_bp_review ==>|"triggers: critical clause or low confidence"| n_bp_verify
  n_bp_review ==>|"triggers: question"| n_bp_ask
  n_bp_verify -.->|"realises"| n_req_hitl
  n_bp_review -.->|"reads"| n_bo_clause
  n_bp_verify -.->|"reads/writes"| n_bo_clause
  n_bp_ask -.->|"reads"| n_bo_answer
  n_ac_orch -.->|"realises"| n_as_qa
  n_as_qa -->|"serves"| n_bp_ask
  n_ac_orch -->|"assigned to"| n_af_retrieve
  n_ac_orch -->|"assigned to"| n_af_guard
  n_ac_orch -->|"assigned to"| n_af_cite
  n_ac_extract -->|"assigned to"| n_af_schema
  n_af_cite -.->|"realises"| n_req_cite
  n_ac_orch -.->|"realises"| n_req_notfound
  n_ac_eval -.->|"realises"| n_req_eval
  n_ac_orch -.->|"realises"| n_req_ttft
  n_ac_ingest ==>|"flow: clause-aware chunks"| n_ac_extract
  n_ac_ingest ==>|"flow: chunks to embed"| n_ac_emb
  n_ac_apigw ==>|"flow: questions"| n_ac_orch
  n_ac_orch ==>|"flow: redacted prompt and context"| n_ac_llm
  n_ac_extract ==>|"flow: extraction prompts"| n_ac_llm
  n_ac_emb -->|"serves: embeddings and reranking"| n_ac_orch
  n_ac_eval -->|"serves: release gate"| n_ac_orch
  n_ac_eval -->|"serves: release gate"| n_ac_extract
  n_do_clause -.->|"realises"| n_bo_clause
  n_do_log -.->|"realises"| n_bo_answer
  n_ac_ingest -.->|"writes"| n_do_index
  n_af_retrieve -.->|"reads"| n_do_index
  n_ac_extract -.->|"writes"| n_do_clause
  n_ac_extract -.->|"reads"| n_do_prompt
  n_ac_orch -.->|"reads"| n_do_prompt
  n_ac_orch -.->|"writes"| n_do_log
  n_ac_eval -.->|"reads"| n_do_golden
  n_nd_vpc -->|"composed of"| n_nd_k8s
  n_nd_vpc -->|"composed of"| n_nd_gpu
  n_nd_gpu -->|"assigned to"| n_ss_vllm
  n_nd_gpu -->|"assigned to"| n_art_weights
  n_art_weights -.->|"realises"| n_ac_llm
  n_nd_k8s -->|"assigned to"| n_ss_vec
  n_nd_k8s -->|"assigned to"| n_ss_search
  n_nd_k8s -->|"assigned to"| n_ss_reg
  n_nd_k8s -.->|"realises"| n_ts_runtime
  n_nd_gpu -.->|"realises"| n_ts_ocr
  n_nd_vpc -.->|"realises"| n_ts_vault
  n_nd_vpc -.->|"realises"| n_ts_aiobs
  n_nd_gpu -.->|"realises"| n_req_ttft
  n_ss_vllm -->|"serves"| n_ac_llm
  n_ss_vllm -->|"serves"| n_ac_emb
  n_ss_reg -->|"serves"| n_ac_llm
  n_ts_runtime -->|"serves"| n_ac_apigw
  n_ts_runtime -->|"serves"| n_ac_ingest
  n_ts_runtime -->|"serves"| n_ac_extract
  n_ts_runtime -->|"serves"| n_ac_orch
  n_ts_runtime -->|"serves"| n_ac_eval
  n_ss_vec -->|"serves"| n_ac_orch
  n_ss_search -->|"serves"| n_ac_orch
  n_ts_ocr -->|"serves"| n_ac_ingest
  n_ts_vault -->|"serves"| n_ac_orch
  n_ts_aiobs -->|"serves"| n_ac_orch
  n_pl_pilot -->|"aggregates"| n_ac_apigw
  n_pl_pilot -->|"aggregates"| n_ac_ingest
  n_pl_pilot -->|"aggregates"| n_ac_extract
  n_pl_pilot -->|"aggregates"| n_ac_orch
  n_pl_pilot -->|"aggregates"| n_ac_llm
  n_pl_pilot -->|"aggregates"| n_ac_emb
  n_pl_pilot -->|"aggregates"| n_ac_eval
  n_pl_pilot -->|"aggregates"| n_nd_gpu
  classDef c_Motivation fill:#ccccff,stroke:#555,color:#000
  class n_goal_trust,n_pr_cite,n_pr_human,n_req_eval,n_req_hitl,n_req_cite,n_req_notfound,n_req_ttft,n_con_aiact c_Motivation
  classDef c_Business fill:#ffffb5,stroke:#555,color:#000
  class n_ba_legal,n_br_para,n_bp_intake,n_bp_review,n_bp_verify,n_bp_ask,n_bo_clause,n_bo_answer c_Business
  classDef c_Application fill:#b5ffff,stroke:#555,color:#000
  class n_ac_apigw,n_ac_ingest,n_ac_extract,n_ac_orch,n_ac_llm,n_ac_emb,n_ac_eval,n_af_retrieve,n_af_guard,n_af_cite,n_af_schema,n_as_qa,n_do_index,n_do_clause,n_do_golden,n_do_prompt,n_do_log c_Application
  classDef c_Technology fill:#c9e7b7,stroke:#555,color:#000
  class n_nd_vpc,n_nd_k8s,n_nd_gpu,n_ss_vllm,n_ss_vec,n_ss_search,n_ss_reg,n_art_weights,n_ts_runtime,n_ts_ocr,n_ts_vault,n_ts_aiobs c_Technology
  classDef c_Implementation fill:#ffe0e0,stroke:#555,color:#000
  class n_pl_pilot c_Implementation
```

## Security and compliance view (Layered viewpoint)

```mermaid
flowchart TB
  subgraph L_Motivation["Motivation"]
    n_stk_ciso["<b>CISO and privacy officer</b><br/><i>Stakeholder</i>"]
    n_pr_private["<b>Contract data never leaves the private tenant</b><br/><i>Principle</i>"]
    n_pr_secure["<b>Secure by design and Zero Trust</b><br/><i>Principle</i>"]
    n_req_hitl["«AI Requirement»<br/><b>Verify liability cap and indemnity before reliance</b><br/><i>Requirement</i>"]
    n_req_notfound["«AI Requirement»<br/><b>Answer 'not found' when sources do not support an answer</b><br/><i>Requirement</i>"]
    n_req_acl["«Security Requirement»<br/><b>Filter by document permissions before retrieval</b><br/><i>Requirement</i>"]
    n_req_sec["«Security Requirement»<br/><b>Authenticate and authorise every call</b><br/><i>Requirement</i>"]
    n_req_cmk["«Security Requirement»<br/><b>Encrypt with customer-managed keys</b><br/><i>Requirement</i>"]
    n_req_audit["«Security Requirement»<br/><b>Log every query, source and answer (7 years)</b><br/><i>Requirement</i>"]
    n_con_reg["«Regulation»<br/><b>GDPR, SOC 2, HIPAA</b><br/><i>Constraint</i>"]
    n_con_aiact["«Regulation»<br/><b>EU AI Act transparency obligations</b><br/><i>Constraint</i>"]
  end
  subgraph L_Application["Application"]
    n_ac_ui["<b>Contract Intelligence workspace (web)</b><br/><i>ApplicationComponent</i>"]
    n_ac_apigw["«API Gateway»<br/><b>API gateway</b><br/><i>ApplicationComponent</i>"]
    n_ac_idp["«Identity Provider»<br/><b>Enterprise identity provider (SSO, MFA)</b><br/><i>ApplicationComponent</i>"]
    n_ac_orch["«LLM Gateway»<br/><b>Q&A orchestrator and LLM gateway</b><br/><i>ApplicationComponent</i>"]
    n_ac_verify["<b>Verification workbench</b><br/><i>ApplicationComponent</i>"]
    n_af_retrieve["<b>Permission-aware hybrid retrieval and reranking</b><br/><i>ApplicationFunction</i>"]
    n_as_auth["<b>Authentication and authorisation</b><br/><i>ApplicationService</i>"]
    n_do_log["<b>Query, citation and audit log</b><br/><i>DataObject</i>"]
  end
  subgraph L_Technology["Technology"]
    n_nd_vpc["<b>Private VPC landing zone (no internet egress)</b><br/><i>Node</i>"]
    n_nd_k8s["<b>Managed Kubernetes cluster</b><br/><i>Node</i>"]
    n_nd_gpu["«GPU Pool»<br/><b>GPU node pool for inference</b><br/><i>Node</i>"]
    n_net_priv["<b>Private network with private endpoints</b><br/><i>CommunicationNetwork</i>"]
    n_ts_runtime["<b>Container runtime</b><br/><i>TechnologyService</i>"]
    n_ts_obj["<b>Encrypted object storage</b><br/><i>TechnologyService</i>"]
    n_ts_vault["«Key Management»<br/><b>Key vault with customer-managed keys</b><br/><i>TechnologyService</i>"]
    n_ts_obs["«SIEM»<br/><b>Logging and SIEM</b><br/><i>TechnologyService</i>"]
    n_ts_aiobs["«AI Observability»<br/><b>LLM tracing, quality and cost monitoring</b><br/><i>TechnologyService</i>"]
  end
  subgraph L_Implementation["Implementation"]
    n_pl_pilot["<b>Plateau 1: Pilot (10k contracts, 8 clause types, months 1-3)</b><br/><i>Plateau</i>"]
  end
  subgraph L_Other["Other"]
    n_loc_region["<b>Enterprise private cloud region (Azure or AWS)</b><br/><i>Location</i>"]
  end
  n_stk_ciso -->|"associated"| n_con_reg
  n_req_acl -.->|"realises"| n_pr_secure
  n_req_sec -.->|"realises"| n_pr_secure
  n_req_cmk -.->|"realises"| n_pr_private
  n_req_audit -.->|"realises"| n_pr_secure
  n_con_reg -.->|"influences"| n_req_acl
  n_con_reg -.->|"influences"| n_req_audit
  n_con_aiact -.->|"influences"| n_req_hitl
  n_con_aiact -.->|"influences"| n_req_notfound
  n_ac_idp -.->|"realises"| n_as_auth
  n_as_auth -->|"serves"| n_ac_ui
  n_as_auth -->|"serves"| n_ac_apigw
  n_as_auth -.->|"realises"| n_req_sec
  n_ac_orch -->|"assigned to"| n_af_retrieve
  n_af_retrieve -.->|"realises"| n_req_acl
  n_ac_orch -.->|"realises"| n_req_notfound
  n_ac_ui ==>|"flow: requests"| n_ac_apigw
  n_ac_apigw ==>|"flow: questions"| n_ac_orch
  n_ac_apigw ==>|"flow: verification actions"| n_ac_verify
  n_ac_orch -.->|"writes"| n_do_log
  n_do_log -.->|"realises"| n_req_audit
  n_loc_region -->|"aggregates"| n_nd_vpc
  n_nd_vpc -->|"composed of"| n_nd_k8s
  n_nd_vpc -->|"composed of"| n_nd_gpu
  n_net_priv -->|"associated"| n_nd_vpc
  n_nd_vpc -.->|"realises"| n_pr_private
  n_net_priv -.->|"realises"| n_pr_private
  n_nd_k8s -.->|"realises"| n_ts_runtime
  n_nd_vpc -.->|"realises"| n_ts_obj
  n_nd_vpc -.->|"realises"| n_ts_vault
  n_nd_vpc -.->|"realises"| n_ts_obs
  n_nd_vpc -.->|"realises"| n_ts_aiobs
  n_ts_vault -.->|"realises"| n_req_cmk
  n_ts_obs -.->|"realises"| n_req_audit
  n_ts_runtime -->|"serves"| n_ac_ui
  n_ts_runtime -->|"serves"| n_ac_apigw
  n_ts_runtime -->|"serves"| n_ac_orch
  n_ts_runtime -->|"serves"| n_ac_verify
  n_ts_vault -->|"serves"| n_ac_orch
  n_ts_obs -->|"serves"| n_ac_apigw
  n_ts_aiobs -->|"serves"| n_ac_orch
  n_nd_vpc -->|"serves"| n_ac_idp
  n_pl_pilot -->|"aggregates"| n_ac_ui
  n_pl_pilot -->|"aggregates"| n_ac_apigw
  n_pl_pilot -->|"aggregates"| n_ac_orch
  n_pl_pilot -->|"aggregates"| n_ac_verify
  n_pl_pilot -->|"aggregates"| n_nd_gpu
  classDef c_Motivation fill:#ccccff,stroke:#555,color:#000
  class n_stk_ciso,n_pr_private,n_pr_secure,n_req_hitl,n_req_notfound,n_req_acl,n_req_sec,n_req_cmk,n_req_audit,n_con_reg,n_con_aiact c_Motivation
  classDef c_Application fill:#b5ffff,stroke:#555,color:#000
  class n_ac_ui,n_ac_apigw,n_ac_idp,n_ac_orch,n_ac_verify,n_af_retrieve,n_as_auth,n_do_log c_Application
  classDef c_Technology fill:#c9e7b7,stroke:#555,color:#000
  class n_nd_vpc,n_nd_k8s,n_nd_gpu,n_net_priv,n_ts_runtime,n_ts_obj,n_ts_vault,n_ts_obs,n_ts_aiobs c_Technology
  classDef c_Implementation fill:#ffe0e0,stroke:#555,color:#000
  class n_pl_pilot c_Implementation
  classDef c_Other fill:#f0f0f0,stroke:#555,color:#000
  class n_loc_region c_Other
```

## Implementation and migration view (Implementation and Migration viewpoint)

```mermaid
flowchart TB
  subgraph L_Motivation["Motivation"]
    n_goal_fast["<b>Review contracts 80% faster (G-1, G-2)</b><br/><i>Goal</i>"]
    n_goal_trust["<b>Trustworthy answers with verifiable citations (G-3, G-4)</b><br/><i>Goal</i>"]
    n_goal_renew["<b>No missed renewal or notice deadlines (G-7)</b><br/><i>Goal</i>"]
    n_goal_cost["<b>US$3.5M annual legal cost savings (G-6)</b><br/><i>Goal</i>"]
  end
  subgraph L_Implementation["Implementation"]
    n_pl_base["<b>Baseline: manual review and spreadsheets</b><br/><i>Plateau</i>"]
    n_pl_pilot["<b>Plateau 1: Pilot (10k contracts, 8 clause types, months 1-3)</b><br/><i>Plateau</i>"]
    n_pl_r1["<b>Plateau 2: Release 1 (full estate, portfolio Q&A, alerts, months 4-6)</b><br/><i>Plateau</i>"]
    n_pl_r2["<b>Plateau 3: Release 2 (full playbook, CLM write-back, months 7-9)</b><br/><i>Plateau</i>"]
    n_gap_main["<b>No structured clause data, cited search or deadline alerts</b><br/><i>Gap</i>"]
    n_wp_found["<b>Private AI platform foundations</b><br/><i>WorkPackage</i>"]
    n_wp_eval["<b>Golden set and evaluation harness</b><br/><i>WorkPackage</i>"]
    n_wp_pilot["<b>Pilot ingestion, extraction, verification and Q&A</b><br/><i>WorkPackage</i>"]
    n_wp_backfill["<b>Full 250k-contract backfill</b><br/><i>WorkPackage</i>"]
    n_wp_portfolio["<b>Portfolio Q&A, playbook deviations and alerts</b><br/><i>WorkPackage</i>"]
    n_wp_full["<b>Full playbook clause set and CLM write-back</b><br/><i>WorkPackage</i>"]
    n_wp_change["<b>Counsel adoption and training (ADKAR)</b><br/><i>WorkPackage</i>"]
    n_dl_gate["<b>Evaluation release-gate report</b><br/><i>Deliverable</i>"]
    n_ie_gonogo["<b>Pilot go/no-go decision</b><br/><i>ImplementationEvent</i>"]
  end
  n_pl_base ==>|"triggers"| n_pl_pilot
  n_pl_pilot ==>|"triggers"| n_pl_r1
  n_pl_r1 ==>|"triggers"| n_pl_r2
  n_gap_main -->|"associated"| n_pl_base
  n_gap_main -->|"associated"| n_pl_r2
  n_wp_found -.->|"realises"| n_pl_pilot
  n_wp_pilot -.->|"realises"| n_pl_pilot
  n_wp_eval -.->|"realises"| n_dl_gate
  n_dl_gate -.->|"realises"| n_pl_pilot
  n_wp_backfill -.->|"realises"| n_pl_r1
  n_wp_portfolio -.->|"realises"| n_pl_r1
  n_wp_change -.->|"realises"| n_pl_r1
  n_wp_full -.->|"realises"| n_pl_r2
  n_wp_found ==>|"triggers"| n_wp_pilot
  n_wp_pilot ==>|"triggers"| n_ie_gonogo
  n_ie_gonogo ==>|"triggers"| n_wp_backfill
  n_wp_backfill ==>|"triggers"| n_wp_full
  classDef c_Motivation fill:#ccccff,stroke:#555,color:#000
  class n_goal_fast,n_goal_trust,n_goal_renew,n_goal_cost c_Motivation
  classDef c_Implementation fill:#ffe0e0,stroke:#555,color:#000
  class n_pl_base,n_pl_pilot,n_pl_r1,n_pl_r2,n_gap_main,n_wp_found,n_wp_eval,n_wp_pilot,n_wp_backfill,n_wp_portfolio,n_wp_full,n_wp_change,n_dl_gate,n_ie_gonogo c_Implementation
```

## Element catalogue
| Id | Name | Type | Layer | Specialisation | Properties |
|---|---|---|---|---|---|
| stk_gc | General Counsel (sponsor) | Stakeholder | Motivation |  |  |
| stk_counsel | Legal counsel and paralegals | Stakeholder | Motivation |  |  |
| stk_ciso | CISO and privacy officer | Stakeholder | Motivation |  |  |
| stk_proc | Procurement and risk | Stakeholder | Motivation |  |  |
| drv_time | 4 hours of manual reading per contract | Driver | Motivation |  |  |
| drv_risk | Unknown liability exposure across 250,000 contracts | Driver | Motivation |  |  |
| drv_renew | Renewals tracked in spreadsheets | Driver | Motivation |  |  |
| asm_search | Keyword search misses clause wording variations | Assessment | Motivation |  |  |
| goal_fast | Review contracts 80% faster (G-1, G-2) | Goal | Motivation |  |  |
| goal_trust | Trustworthy answers with verifiable citations (G-3, G-4) | Goal | Motivation |  |  |
| goal_renew | No missed renewal or notice deadlines (G-7) | Goal | Motivation |  |  |
| goal_cost | US$3.5M annual legal cost savings (G-6) | Goal | Motivation |  |  |
| out_review | Median review time under 15 minutes | Outcome | Motivation |  |  |
| out_quality | Faithfulness >= 0.94, context recall >= 0.92 | Outcome | Motivation |  |  |
| out_renew | Zero deadlines passed without a 90-day alert | Outcome | Motivation |  |  |
| pr_cite | No answer without a verbatim citation | Principle | Motivation |  |  |
| pr_private | Contract data never leaves the private tenant | Principle | Motivation |  |  |
| pr_human | Humans verify the clauses the business relies on | Principle | Motivation |  |  |
| pr_secure | Secure by design and Zero Trust | Principle | Motivation |  |  |
| req_eval | Release gate: faithfulness 0.94, recall 0.92, extraction 95% | Requirement | Motivation | AI Requirement |  |
| req_hitl | Verify liability cap and indemnity before reliance | Requirement | Motivation | AI Requirement |  |
| req_cite | Check every citation verbatim before display | Requirement | Motivation | AI Requirement |  |
| req_notfound | Answer 'not found' when sources do not support an answer | Requirement | Motivation | AI Requirement |  |
| req_ttft | Time to first token under 800 ms p95 | Requirement | Motivation |  |  |
| req_acl | Filter by document permissions before retrieval | Requirement | Motivation | Security Requirement |  |
| req_sec | Authenticate and authorise every call | Requirement | Motivation | Security Requirement |  |
| req_cmk | Encrypt with customer-managed keys | Requirement | Motivation | Security Requirement |  |
| req_audit | Log every query, source and answer (7 years) | Requirement | Motivation | Security Requirement |  |
| con_reg | GDPR, SOC 2, HIPAA | Constraint | Motivation | Regulation |  |
| con_aiact | EU AI Act transparency obligations | Constraint | Motivation | Regulation |  |
| con_private | Private cloud, dedicated vLLM GPU inference, no public APIs | Constraint | Motivation |  |  |
| cap_clm | Contract management | Capability | Strategy |  | heat=high importance / low performance |
| cap_review | Contract review | Capability | Strategy |  | ai_augmented=true; heat=red |
| cap_clause | Clause risk assessment | Capability | Strategy |  | ai_augmented=true; heat=red |
| cap_oblig | Obligation and renewal management | Capability | Strategy |  | ai_augmented=true; heat=red |
| cap_know | Legal knowledge retrieval | Capability | Strategy |  | ai_augmented=true; heat=amber |
| vs_review | Review and approve vendor contract | ValueStream | Strategy |  |  |
| ba_legal | Legal department | BusinessActor | Business |  |  |
| br_counsel | Legal counsel | BusinessRole | Business |  |  |
| br_para | Paralegal verifier | BusinessRole | Business | HITL Reviewer |  |
| br_proc | Procurement contract owner | BusinessRole | Business |  |  |
| br_risk | Risk analyst | BusinessRole | Business |  |  |
| bp_intake | Register contract | BusinessProcess | Business |  |  |
| bp_review | Review contract | BusinessProcess | Business |  |  |
| bp_verify | Verify critical clauses | BusinessProcess | Business |  |  |
| bp_dev | Decide on playbook deviations | BusinessProcess | Business |  |  |
| bp_ask | Ask contract question | BusinessProcess | Business |  |  |
| bp_renew | Act on renewal deadline | BusinessProcess | Business |  |  |
| bs_review | Contract review and advice | BusinessService | Business |  |  |
| bo_contract | Contract | BusinessObject | Business |  | classification=Highly confidential; personal_data=true; owner=Legal operations |
| bo_clause | Clause summary | BusinessObject | Business | AI Decision | classification=Confidential; owner=Legal operations |
| bo_answer | Cited answer | BusinessObject | Business | AI Decision | classification=Confidential |
| bo_dev | Playbook deviation | BusinessObject | Business |  | classification=Confidential |
| bo_playbook | Legal playbook | BusinessObject | Business |  | classification=Internal; owner=General Counsel |
| bo_keydate | Key date and obligation | BusinessObject | Business |  | classification=Confidential |
| ac_clm | Contract repository (existing CLM) | ApplicationComponent | Application |  | lifecycle=Retain; owner=Legal operations |
| ac_ui | Contract Intelligence workspace (web) | ApplicationComponent | Application |  | lifecycle=Invest |
| ac_apigw | API gateway | ApplicationComponent | Application | API Gateway | security=true |
| ac_idp | Enterprise identity provider (SSO, MFA) | ApplicationComponent | Application | Identity Provider | security=true |
| ac_ingest | Ingestion, OCR and layout pipeline | ApplicationComponent | Application |  |  |
| ac_extract | Clause extraction service | ApplicationComponent | Application |  |  |
| ac_orch | Q&A orchestrator and LLM gateway | ApplicationComponent | Application | LLM Gateway | risk_tier=2 |
| ac_llm | Legal LLM (open-weight, self-hosted) | ApplicationComponent | Application | AI Model | risk_tier=2; autonomy=L1 suggest |
| ac_emb | Embedding and reranker models | ApplicationComponent | Application | AI Model | risk_tier=3 |
| ac_verify | Verification workbench | ApplicationComponent | Application |  |  |
| ac_playbook | Playbook engine | ApplicationComponent | Application |  |  |
| ac_oblig | Key-date and obligation register | ApplicationComponent | Application |  |  |
| ac_notify | Notification service | ApplicationComponent | Application |  |  |
| ac_eval | Evaluation harness | ApplicationComponent | Application | Evaluation Service |  |
| af_retrieve | Permission-aware hybrid retrieval and reranking | ApplicationFunction | Application |  |  |
| af_guard | Input/output guardrails, injection and PII filters | ApplicationFunction | Application | Guardrail |  |
| af_cite | Citation verifier | ApplicationFunction | Application | Guardrail |  |
| af_schema | JSON schema validation of extractions | ApplicationFunction | Application | Guardrail |  |
| as_ingest | Contract ingestion service | ApplicationService | Application |  |  |
| as_extract | Clause summary service | ApplicationService | Application |  |  |
| as_qa | Grounded Q&A service | ApplicationService | Application |  |  |
| as_verify | Clause verification service | ApplicationService | Application |  |  |
| as_dev | Playbook comparison service | ApplicationService | Application |  |  |
| as_alert | Deadline alerting service | ApplicationService | Application |  |  |
| as_auth | Authentication and authorisation | ApplicationService | Application |  | security=true |
| do_doc | Contract file and OCR text with bounding boxes | DataObject | Application |  | classification=Highly confidential; personal_data=true; owner=Legal operations |
| do_chunk | Clause-aware chunks with ACL | DataObject | Application |  | classification=Highly confidential; personal_data=true |
| do_index | Dense vector index | DataObject | Application | Embedding Index | classification=Highly confidential |
| do_bm25 | Keyword (BM25) index | DataObject | Application |  | classification=Highly confidential |
| do_clause | Clause extraction records (JSON schema v1) | DataObject | Application |  | classification=Confidential |
| do_verif | Verification records | DataObject | Application |  | classification=Confidential |
| do_dev | Deviation decisions | DataObject | Application |  | classification=Confidential |
| do_playbook | Playbook rules (versioned) | DataObject | Application |  | classification=Internal |
| do_keydate | Key dates and obligations | DataObject | Application |  | classification=Confidential |
| do_golden | Golden set: 500 Q&A pairs, 300 annotated contracts | DataObject | Application | Evaluation Set | classification=Confidential |
| do_prompt | Versioned prompt templates | DataObject | Application | Prompt | classification=Internal |
| do_log | Query, citation and audit log | DataObject | Application |  | classification=Confidential; personal_data=true |
| loc_region | Enterprise private cloud region (Azure or AWS) | Location | Other |  |  |
| nd_vpc | Private VPC landing zone (no internet egress) | Node | Technology |  | security=true; trm_category=Network; building_block=ABB; standard=Private endpoints only; no internet egress; lifecycle=Invest (ASSUMED); owner=Platform engineering (ASSUMED) |
| nd_k8s | Managed Kubernetes cluster | Node | Technology |  | trm_category=Operating System; building_block=ABB; standard=mTLS inside the cluster; infrastructure as code with policy checks; lifecycle=Invest (ASSUMED); owner=Platform engineering (ASSUMED) |
| nd_gpu | GPU node pool for inference | Node | Technology | GPU Pool | trm_category=AI Platform (extension); building_block=ABB; standard=TBD; lifecycle=Invest (ASSUMED); owner=AI platform team (ASSUMED) |
| nd_clm | Existing CLM hosting | Node | Technology |  | trm_category=Operating System; building_block=ABB; standard=TBD; lifecycle=Retain (ASSUMED); owner=Legal operations (ASSUMED) |
| net_priv | Private network with private endpoints | CommunicationNetwork | Technology |  | security=true; trm_category=Communications Infrastructure; building_block=ABB; standard=Private endpoints; TLS 1.2+; lifecycle=Invest (ASSUMED); owner=Platform engineering (ASSUMED) |
| ss_vllm | vLLM inference server | SystemSoftware | Technology |  | trm_category=AI Platform (extension); building_block=SBB; standard=TBD; lifecycle=Invest (ASSUMED); owner=AI platform team (ASSUMED) |
| ss_vec | Vector database | SystemSoftware | Technology | Vector Store | trm_category=Data Management; building_block=ABB; standard=TLS 1.2+; AES-256 with customer-managed keys; lifecycle=Invest (ASSUMED); owner=Data platform team (ASSUMED) |
| ss_search | Search engine (BM25) | SystemSoftware | Technology |  | trm_category=Data Management; building_block=ABB; standard=TLS 1.2+; AES-256 with customer-managed keys; lifecycle=Invest (ASSUMED); owner=Data platform team (ASSUMED) |
| ss_db | Relational database | SystemSoftware | Technology |  | trm_category=Data Management; building_block=ABB; standard=TLS 1.2+; AES-256 with customer-managed keys; lifecycle=Invest (ASSUMED); owner=Data platform team (ASSUMED) |
| ss_reg | Model registry | SystemSoftware | Technology | Model Registry | trm_category=AI Platform (extension); building_block=ABB; standard=Signed, pinned model weights; lifecycle=Invest (ASSUMED); owner=AI platform team (ASSUMED) |
| art_weights | Approved open-weight LLM weights (pinned version) | Artifact | Technology | Model Artifact |  |
| ts_runtime | Container runtime | TechnologyService | Technology |  | trm_category=Operating System; building_block=ABB; standard=Signed, scanned container images with SBOM; lifecycle=Invest (ASSUMED); owner=Platform engineering (ASSUMED) |
| ts_obj | Encrypted object storage | TechnologyService | Technology |  | trm_category=Data Management; building_block=ABB; standard=TLS 1.2+; AES-256 with customer-managed keys; lifecycle=Invest (ASSUMED); owner=Platform engineering (ASSUMED) |
| ts_ocr | OCR and layout service (in-tenant) | TechnologyService | Technology |  | trm_category=AI Platform (extension); building_block=ABB; standard=Hosted in-tenant; lifecycle=Invest (ASSUMED); owner=AI platform team (ASSUMED) |
| ts_vault | Key vault with customer-managed keys | TechnologyService | Technology | Key Management | security=true; trm_category=Security; building_block=ABB; standard=Customer-managed keys; no secrets in code; lifecycle=Invest (ASSUMED); owner=Security operations (ASSUMED) |
| ts_obs | Logging and SIEM | TechnologyService | Technology | SIEM | security=true; trm_category=Security; building_block=ABB; standard=WORM audit log, 7-year retention; lifecycle=Invest (ASSUMED); owner=Security operations (ASSUMED) |
| ts_aiobs | LLM tracing, quality and cost monitoring | TechnologyService | Technology | AI Observability | trm_category=System and Network Management; building_block=ABB; standard=TBD; lifecycle=Invest (ASSUMED); owner=AI platform team (ASSUMED) |
| pl_base | Baseline: manual review and spreadsheets | Plateau | Implementation |  |  |
| pl_pilot | Plateau 1: Pilot (10k contracts, 8 clause types, months 1-3) | Plateau | Implementation |  |  |
| pl_r1 | Plateau 2: Release 1 (full estate, portfolio Q&A, alerts, months 4-6) | Plateau | Implementation |  |  |
| pl_r2 | Plateau 3: Release 2 (full playbook, CLM write-back, months 7-9) | Plateau | Implementation |  |  |
| gap_main | No structured clause data, cited search or deadline alerts | Gap | Implementation |  |  |
| wp_found | Private AI platform foundations | WorkPackage | Implementation |  |  |
| wp_eval | Golden set and evaluation harness | WorkPackage | Implementation |  |  |
| wp_pilot | Pilot ingestion, extraction, verification and Q&A | WorkPackage | Implementation |  |  |
| wp_backfill | Full 250k-contract backfill | WorkPackage | Implementation |  |  |
| wp_portfolio | Portfolio Q&A, playbook deviations and alerts | WorkPackage | Implementation |  |  |
| wp_full | Full playbook clause set and CLM write-back | WorkPackage | Implementation |  |  |
| wp_change | Counsel adoption and training (ADKAR) | WorkPackage | Implementation |  |  |
| dl_gate | Evaluation release-gate report | Deliverable | Implementation |  |  |
| ie_gonogo | Pilot go/no-go decision | ImplementationEvent | Implementation |  |  |

## Validation
- No errors.

## Completeness review
- Technology elements with no 'standard' (4): GPU node pool for inference, Existing CLM hosting, vLLM inference server, LLM tracing, quality and cost monitoring
