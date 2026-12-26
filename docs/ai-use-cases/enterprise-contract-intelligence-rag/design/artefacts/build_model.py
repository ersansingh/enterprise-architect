"""Builds model.json for the Contract Intelligence target architecture (source of truth for the ArchiMate model)."""
import json, sys
E, R = [], []
def e(i, t, n, spec=None, doc=None, **props):
    x = {"id": i, "type": t, "name": n}
    if spec: x["specialization"] = spec
    if doc: x["documentation"] = doc
    if props: x["properties"] = {k: str(v) for k, v in props.items()}
    E.append(x)
def r(s, t, d, name=None, access=None):
    x = {"source": s, "type": t, "target": d}
    if name: x["name"] = name
    if access: x["accessType"] = access
    R.append(x)

# ---------------- Motivation
e("stk_gc", "Stakeholder", "General Counsel (sponsor)")
e("stk_counsel", "Stakeholder", "Legal counsel and paralegals")
e("stk_ciso", "Stakeholder", "CISO and privacy officer")
e("stk_proc", "Stakeholder", "Procurement and risk")
e("drv_time", "Driver", "4 hours of manual reading per contract")
e("drv_risk", "Driver", "Unknown liability exposure across 250,000 contracts")
e("drv_renew", "Driver", "Renewals tracked in spreadsheets")
e("asm_search", "Assessment", "Keyword search misses clause wording variations")
e("goal_fast", "Goal", "Review contracts 80% faster (G-1, G-2)")
e("goal_trust", "Goal", "Trustworthy answers with verifiable citations (G-3, G-4)")
e("goal_renew", "Goal", "No missed renewal or notice deadlines (G-7)")
e("goal_cost", "Goal", "US$3.5M annual legal cost savings (G-6)")
e("out_review", "Outcome", "Median review time under 15 minutes")
e("out_quality", "Outcome", "Faithfulness >= 0.94, context recall >= 0.92")
e("out_renew", "Outcome", "Zero deadlines passed without a 90-day alert")
e("pr_cite", "Principle", "No answer without a verbatim citation")
e("pr_private", "Principle", "Contract data never leaves the private tenant")
e("pr_human", "Principle", "Humans verify the clauses the business relies on")
e("pr_secure", "Principle", "Secure by design and Zero Trust")
e("req_eval", "Requirement", "Release gate: faithfulness 0.94, recall 0.92, extraction 95%", "AI Requirement")
e("req_hitl", "Requirement", "Verify liability cap and indemnity before reliance", "AI Requirement")
e("req_cite", "Requirement", "Check every citation verbatim before display", "AI Requirement")
e("req_notfound", "Requirement", "Answer 'not found' when sources do not support an answer", "AI Requirement")
e("req_ttft", "Requirement", "Time to first token under 800 ms p95")
e("req_acl", "Requirement", "Filter by document permissions before retrieval", "Security Requirement")
e("req_sec", "Requirement", "Authenticate and authorise every call", "Security Requirement")
e("req_cmk", "Requirement", "Encrypt with customer-managed keys", "Security Requirement")
e("req_audit", "Requirement", "Log every query, source and answer (7 years)", "Security Requirement")
e("con_reg", "Constraint", "GDPR, SOC 2, HIPAA", "Regulation")
e("con_aiact", "Constraint", "EU AI Act transparency obligations", "Regulation")
e("con_private", "Constraint", "Private cloud, dedicated vLLM GPU inference, no public APIs")

for s, d in [("stk_gc","drv_time"),("stk_gc","drv_risk"),("stk_counsel","drv_time"),("stk_proc","drv_renew"),("stk_ciso","con_reg"),("asm_search","drv_time")]:
    r(s, "Association", d)
r("drv_time","Influence","goal_fast"); r("drv_time","Influence","goal_cost"); r("drv_risk","Influence","goal_trust"); r("drv_renew","Influence","goal_renew")
r("asm_search","Influence","goal_trust")
r("out_review","Realization","goal_fast"); r("out_review","Realization","goal_cost"); r("out_quality","Realization","goal_trust"); r("out_renew","Realization","goal_renew")
for p in ["pr_cite","pr_private","pr_human","pr_secure"]: r(p,"Realization","goal_trust")
r("req_cite","Realization","pr_cite"); r("req_notfound","Realization","pr_cite"); r("req_hitl","Realization","pr_human")
r("req_acl","Realization","pr_secure"); r("req_sec","Realization","pr_secure"); r("req_cmk","Realization","pr_private"); r("req_audit","Realization","pr_secure")
r("req_eval","Realization","goal_trust"); r("req_ttft","Realization","goal_fast")
r("con_private","Influence","pr_private"); r("con_reg","Influence","req_acl"); r("con_reg","Influence","req_audit"); r("con_aiact","Influence","req_hitl"); r("con_aiact","Influence","req_notfound")

# ---------------- Strategy
e("cap_clm", "Capability", "Contract management", heat="high importance / low performance")
e("cap_review", "Capability", "Contract review", ai_augmented="true", heat="red")
e("cap_clause", "Capability", "Clause risk assessment", ai_augmented="true", heat="red")
e("cap_oblig", "Capability", "Obligation and renewal management", ai_augmented="true", heat="red")
e("cap_know", "Capability", "Legal knowledge retrieval", ai_augmented="true", heat="amber")
e("vs_review", "ValueStream", "Review and approve vendor contract")
for c in ["cap_review","cap_clause","cap_oblig","cap_know"]: r("cap_clm","Composition",c)
r("cap_review","Serving","vs_review"); r("cap_clause","Serving","vs_review"); r("vs_review","Realization","out_review")
r("cap_review","Realization","out_review"); r("cap_know","Realization","out_quality"); r("cap_oblig","Realization","out_renew")

# ---------------- Business
e("ba_legal", "BusinessActor", "Legal department")
e("br_counsel", "BusinessRole", "Legal counsel")
e("br_para", "BusinessRole", "Paralegal verifier", "HITL Reviewer")
e("br_proc", "BusinessRole", "Procurement contract owner")
e("br_risk", "BusinessRole", "Risk analyst")
e("bp_intake", "BusinessProcess", "Register contract")
e("bp_review", "BusinessProcess", "Review contract")
e("bp_verify", "BusinessProcess", "Verify critical clauses")
e("bp_dev", "BusinessProcess", "Decide on playbook deviations")
e("bp_ask", "BusinessProcess", "Ask contract question")
e("bp_renew", "BusinessProcess", "Act on renewal deadline")
e("bs_review", "BusinessService", "Contract review and advice")
e("bo_contract", "BusinessObject", "Contract", classification="Highly confidential", personal_data="true", owner="Legal operations")
e("bo_clause", "BusinessObject", "Clause summary", "AI Decision", classification="Confidential", owner="Legal operations")
e("bo_answer", "BusinessObject", "Cited answer", "AI Decision", classification="Confidential")
e("bo_dev", "BusinessObject", "Playbook deviation", classification="Confidential")
e("bo_playbook", "BusinessObject", "Legal playbook", classification="Internal", owner="General Counsel")
e("bo_keydate", "BusinessObject", "Key date and obligation", classification="Confidential")
r("ba_legal","Assignment","br_counsel"); r("ba_legal","Assignment","br_para")
r("br_counsel","Assignment","bp_review"); r("br_counsel","Assignment","bp_dev"); r("br_counsel","Assignment","bp_ask")
r("br_para","Assignment","bp_verify"); r("br_para","Assignment","bp_intake")
r("br_proc","Assignment","bp_renew"); r("br_risk","Assignment","bp_ask")
r("bp_intake","Triggering","bp_review"); r("bp_review","Triggering","bp_verify",name="critical clause or low confidence")
r("bp_verify","Triggering","bp_dev"); r("bp_review","Triggering","bp_ask",name="question")
r("bp_review","Realization","bs_review"); r("bs_review","Serving","br_proc"); r("bs_review","Realization","cap_clm")
for p,c in [("bp_intake","cap_review"),("bp_review","cap_review"),("bp_verify","cap_clause"),("bp_dev","cap_clause"),("bp_ask","cap_know"),("bp_renew","cap_oblig")]:
    r(p,"Realization",c)
r("bp_verify","Realization","req_hitl")
r("bp_intake","Access","bo_contract",access="Write"); r("bp_review","Access","bo_clause",access="Read")
r("bp_verify","Access","bo_clause",access="ReadWrite"); r("bp_dev","Access","bo_dev",access="ReadWrite")
r("bp_dev","Access","bo_playbook",access="Read"); r("bp_ask","Access","bo_answer",access="Read"); r("bp_renew","Access","bo_keydate",access="Read")

# ---------------- Application
e("ac_clm", "ApplicationComponent", "Contract repository (existing CLM)", lifecycle="Retain", owner="Legal operations")
e("ac_ui", "ApplicationComponent", "Contract Intelligence workspace (web)", lifecycle="Invest")
e("ac_apigw", "ApplicationComponent", "API gateway", "API Gateway", security="true")
e("ac_idp", "ApplicationComponent", "Enterprise identity provider (SSO, MFA)", "Identity Provider", security="true")
e("ac_ingest", "ApplicationComponent", "Ingestion, OCR and layout pipeline")
e("ac_extract", "ApplicationComponent", "Clause extraction service")
e("ac_orch", "ApplicationComponent", "Q&A orchestrator and LLM gateway", "LLM Gateway", risk_tier=2)
e("ac_llm", "ApplicationComponent", "Legal LLM (open-weight, self-hosted)", "AI Model", risk_tier=2, autonomy="L1 suggest")
e("ac_emb", "ApplicationComponent", "Embedding and reranker models", "AI Model", risk_tier=3)
e("ac_verify", "ApplicationComponent", "Verification workbench")
e("ac_playbook", "ApplicationComponent", "Playbook engine")
e("ac_oblig", "ApplicationComponent", "Key-date and obligation register")
e("ac_notify", "ApplicationComponent", "Notification service")
e("ac_eval", "ApplicationComponent", "Evaluation harness", "Evaluation Service")
e("af_retrieve", "ApplicationFunction", "Permission-aware hybrid retrieval and reranking")
e("af_guard", "ApplicationFunction", "Input/output guardrails, injection and PII filters", "Guardrail")
e("af_cite", "ApplicationFunction", "Citation verifier", "Guardrail")
e("af_schema", "ApplicationFunction", "JSON schema validation of extractions", "Guardrail")
e("as_ingest", "ApplicationService", "Contract ingestion service")
e("as_extract", "ApplicationService", "Clause summary service")
e("as_qa", "ApplicationService", "Grounded Q&A service")
e("as_verify", "ApplicationService", "Clause verification service")
e("as_dev", "ApplicationService", "Playbook comparison service")
e("as_alert", "ApplicationService", "Deadline alerting service")
e("as_auth", "ApplicationService", "Authentication and authorisation", security="true")
for c,s in [("ac_ingest","as_ingest"),("ac_extract","as_extract"),("ac_orch","as_qa"),("ac_verify","as_verify"),("ac_playbook","as_dev"),("ac_oblig","as_alert"),("ac_idp","as_auth")]:
    r(c,"Realization",s)
for s,p in [("as_ingest","bp_intake"),("as_extract","bp_review"),("as_qa","bp_ask"),("as_verify","bp_verify"),("as_dev","bp_dev"),("as_alert","bp_renew")]:
    r(s,"Serving",p)
r("as_auth","Serving","ac_ui"); r("as_auth","Serving","ac_apigw"); r("as_auth","Realization","req_sec")
r("ac_orch","Assignment","af_retrieve"); r("ac_orch","Assignment","af_guard"); r("ac_orch","Assignment","af_cite"); r("ac_extract","Assignment","af_schema")
r("af_cite","Realization","req_cite"); r("af_retrieve","Realization","req_acl"); r("ac_orch","Realization","req_notfound"); r("ac_eval","Realization","req_eval")
r("ac_orch","Realization","req_ttft")
for s,t,n in [("ac_clm","ac_ingest","contracts and permissions"),("ac_ingest","ac_extract","clause-aware chunks"),("ac_ingest","ac_emb","chunks to embed"),
              ("ac_ui","ac_apigw","requests"),("ac_apigw","ac_orch","questions"),("ac_apigw","ac_verify","verification actions"),
              ("ac_orch","ac_llm","redacted prompt and context"),("ac_extract","ac_llm","extraction prompts"),
              ("ac_extract","ac_verify","critical and low-confidence clauses"),("ac_verify","ac_playbook","verified clauses"),
              ("ac_extract","ac_oblig","key dates"),("ac_oblig","ac_notify","deadline alerts"),("ac_verify","ac_clm","verified metadata (Release 2)")]:
    r(s,"Flow",t,name=n)
r("ac_emb","Serving","ac_orch",name="embeddings and reranking"); r("ac_eval","Serving","ac_orch",name="release gate"); r("ac_eval","Serving","ac_extract",name="release gate")

# ---------------- Data
e("do_doc", "DataObject", "Contract file and OCR text with bounding boxes", classification="Highly confidential", personal_data="true", owner="Legal operations")
e("do_chunk", "DataObject", "Clause-aware chunks with ACL", classification="Highly confidential", personal_data="true")
e("do_index", "DataObject", "Dense vector index", "Embedding Index", classification="Highly confidential")
e("do_bm25", "DataObject", "Keyword (BM25) index", classification="Highly confidential")
e("do_clause", "DataObject", "Clause extraction records (JSON schema v1)", classification="Confidential")
e("do_verif", "DataObject", "Verification records", classification="Confidential")
e("do_dev", "DataObject", "Deviation decisions", classification="Confidential")
e("do_playbook", "DataObject", "Playbook rules (versioned)", classification="Internal")
e("do_keydate", "DataObject", "Key dates and obligations", classification="Confidential")
e("do_golden", "DataObject", "Golden set: 500 Q&A pairs, 300 annotated contracts", "Evaluation Set", classification="Confidential")
e("do_prompt", "DataObject", "Versioned prompt templates", "Prompt", classification="Internal")
e("do_log", "DataObject", "Query, citation and audit log", classification="Confidential", personal_data="true")
for d,b in [("do_doc","bo_contract"),("do_clause","bo_clause"),("do_dev","bo_dev"),("do_playbook","bo_playbook"),("do_keydate","bo_keydate"),("do_log","bo_answer")]:
    r(d,"Realization",b)
for c,d,a in [("ac_ingest","do_doc","Write"),("ac_ingest","do_chunk","Write"),("ac_ingest","do_index","Write"),("ac_ingest","do_bm25","Write"),
              ("af_retrieve","do_index","Read"),("af_retrieve","do_bm25","Read"),("af_retrieve","do_chunk","Read"),
              ("ac_extract","do_clause","Write"),("ac_extract","do_prompt","Read"),("ac_verify","do_clause","ReadWrite"),("ac_verify","do_verif","Write"),
              ("ac_playbook","do_playbook","Read"),("ac_playbook","do_dev","Write"),("ac_oblig","do_keydate","Write"),
              ("ac_orch","do_prompt","Read"),("ac_orch","do_log","Write"),("ac_eval","do_golden","Read")]:
    r(c,"Access",d,access=a)
r("do_log","Realization","req_audit")

# ---------------- Technology
e("loc_region", "Location", "Enterprise private cloud region (Azure or AWS)")
e("nd_vpc", "Node", "Private VPC landing zone (no internet egress)", security="true")
e("nd_k8s", "Node", "Managed Kubernetes cluster")
e("nd_gpu", "Node", "GPU node pool for inference", "GPU Pool")
e("nd_clm", "Node", "Existing CLM hosting")
e("net_priv", "CommunicationNetwork", "Private network with private endpoints", security="true")
e("ss_vllm", "SystemSoftware", "vLLM inference server")
e("ss_vec", "SystemSoftware", "Vector database", "Vector Store")
e("ss_search", "SystemSoftware", "Search engine (BM25)")
e("ss_db", "SystemSoftware", "Relational database")
e("ss_reg", "SystemSoftware", "Model registry", "Model Registry")
e("art_weights", "Artifact", "Approved open-weight LLM weights (pinned version)", "Model Artifact")
e("ts_runtime", "TechnologyService", "Container runtime")
e("ts_obj", "TechnologyService", "Encrypted object storage")
e("ts_ocr", "TechnologyService", "OCR and layout service (in-tenant)")
e("ts_vault", "TechnologyService", "Key vault with customer-managed keys", "Key Management", security="true")
e("ts_obs", "TechnologyService", "Logging and SIEM", "SIEM", security="true")
e("ts_aiobs", "TechnologyService", "LLM tracing, quality and cost monitoring", "AI Observability")
r("loc_region","Aggregation","nd_vpc"); r("nd_vpc","Composition","nd_k8s"); r("nd_vpc","Composition","nd_gpu"); r("net_priv","Association","nd_vpc")
r("nd_vpc","Realization","pr_private"); r("net_priv","Realization","pr_private")
r("nd_gpu","Assignment","ss_vllm"); r("nd_gpu","Assignment","art_weights"); r("art_weights","Realization","ac_llm")
for s in ["ss_vec","ss_search","ss_db","ss_reg"]: r("nd_k8s","Assignment",s)
r("nd_k8s","Realization","ts_runtime"); r("nd_vpc","Realization","ts_obj"); r("nd_gpu","Realization","ts_ocr")
r("nd_vpc","Realization","ts_vault"); r("nd_vpc","Realization","ts_obs"); r("nd_vpc","Realization","ts_aiobs")
r("ts_vault","Realization","req_cmk"); r("ts_obs","Realization","req_audit"); r("nd_gpu","Realization","req_ttft")
r("ss_vllm","Serving","ac_llm"); r("ss_vllm","Serving","ac_emb"); r("ss_reg","Serving","ac_llm")
for c in ["ac_ui","ac_apigw","ac_ingest","ac_extract","ac_orch","ac_verify","ac_playbook","ac_oblig","ac_notify","ac_eval"]:
    r("ts_runtime","Serving",c)
r("ss_vec","Serving","ac_orch"); r("ss_search","Serving","ac_orch"); r("ss_db","Serving","ac_verify")
r("ts_obj","Serving","ac_ingest"); r("ts_ocr","Serving","ac_ingest"); r("ts_vault","Serving","ac_orch")
r("ts_obs","Serving","ac_apigw"); r("ts_aiobs","Serving","ac_orch"); r("nd_clm","Serving","ac_clm"); r("nd_vpc","Serving","ac_idp",)

# ---------------- Implementation and migration
e("pl_base", "Plateau", "Baseline: manual review and spreadsheets")
e("pl_pilot", "Plateau", "Plateau 1: Pilot (10k contracts, 8 clause types, months 1-3)")
e("pl_r1", "Plateau", "Plateau 2: Release 1 (full estate, portfolio Q&A, alerts, months 4-6)")
e("pl_r2", "Plateau", "Plateau 3: Release 2 (full playbook, CLM write-back, months 7-9)")
e("gap_main", "Gap", "No structured clause data, cited search or deadline alerts")
e("wp_found", "WorkPackage", "Private AI platform foundations")
e("wp_eval", "WorkPackage", "Golden set and evaluation harness")
e("wp_pilot", "WorkPackage", "Pilot ingestion, extraction, verification and Q&A")
e("wp_backfill", "WorkPackage", "Full 250k-contract backfill")
e("wp_portfolio", "WorkPackage", "Portfolio Q&A, playbook deviations and alerts")
e("wp_full", "WorkPackage", "Full playbook clause set and CLM write-back")
e("wp_change", "WorkPackage", "Counsel adoption and training (ADKAR)")
e("dl_gate", "Deliverable", "Evaluation release-gate report")
e("ie_gonogo", "ImplementationEvent", "Pilot go/no-go decision")
r("pl_base","Triggering","pl_pilot"); r("pl_pilot","Triggering","pl_r1"); r("pl_r1","Triggering","pl_r2")
r("gap_main","Association","pl_base"); r("gap_main","Association","pl_r2")
r("pl_base","Aggregation","ac_clm")
for c in ["ac_ui","ac_apigw","ac_ingest","ac_extract","ac_orch","ac_llm","ac_emb","ac_verify","ac_eval","nd_gpu"]: r("pl_pilot","Aggregation",c)
for c in ["ac_playbook","ac_oblig","ac_notify"]: r("pl_r1","Aggregation",c)
r("pl_r2","Aggregation","ac_clm")
r("wp_found","Realization","pl_pilot"); r("wp_pilot","Realization","pl_pilot"); r("wp_eval","Realization","dl_gate"); r("dl_gate","Realization","pl_pilot")
r("wp_backfill","Realization","pl_r1"); r("wp_portfolio","Realization","pl_r1"); r("wp_change","Realization","pl_r1"); r("wp_full","Realization","pl_r2")
r("wp_found","Triggering","wp_pilot"); r("wp_pilot","Triggering","ie_gonogo"); r("ie_gonogo","Triggering","wp_backfill"); r("wp_backfill","Triggering","wp_full")

# ---------------- TOGAF properties on technology elements
# id: (trm_category, building_block, standard, lifecycle, owner). Standards are only those the
# architecture document states. TBD = open. ASSUMED = proposed, to be confirmed.
NET, OS, DM, SEC, AI = "Network", "Operating System", "Data Management", "Security", "AI Platform (extension)"
PLAT, DATA, AIP, SECO = [f"{t} (ASSUMED)" for t in
                         ("Platform engineering", "Data platform team", "AI platform team", "Security operations")]
NEW, KEEP = "Invest (ASSUMED)", "Retain (ASSUMED)"
REST = "TLS 1.2+; AES-256 with customer-managed keys"
TRM = {
    "nd_vpc": (NET, "ABB", "Private endpoints only; no internet egress", NEW, PLAT),
    "nd_k8s": (OS, "ABB", "mTLS inside the cluster; infrastructure as code with policy checks", NEW, PLAT),
    "nd_gpu": (AI, "ABB", "TBD", NEW, AIP),
    "nd_clm": (OS, "ABB", "TBD", KEEP, "Legal operations (ASSUMED)"),
    "net_priv": ("Communications Infrastructure", "ABB", "Private endpoints; TLS 1.2+", NEW, PLAT),
    "ss_vllm": (AI, "SBB", "TBD", NEW, AIP),
    "ss_vec": (DM, "ABB", REST, NEW, DATA),
    "ss_search": (DM, "ABB", REST, NEW, DATA),
    "ss_db": (DM, "ABB", REST, NEW, DATA),
    "ss_reg": (AI, "ABB", "Signed, pinned model weights", NEW, AIP),
    "ts_runtime": (OS, "ABB", "Signed, scanned container images with SBOM", NEW, PLAT),
    "ts_obj": (DM, "ABB", REST, NEW, PLAT),
    "ts_ocr": (AI, "ABB", "Hosted in-tenant", NEW, AIP),
    "ts_vault": (SEC, "ABB", "Customer-managed keys; no secrets in code", NEW, SECO),
    "ts_obs": (SEC, "ABB", "WORM audit log, 7-year retention", NEW, SECO),
    "ts_aiobs": ("System and Network Management", "ABB", "TBD", NEW, AIP),
}
for x in E:
    if x["id"] in TRM:
        x.setdefault("properties", {}).update(zip(("trm_category", "building_block", "standard",
                                                   "lifecycle", "owner"), TRM[x["id"]]))

views = [
  {"name": "AI governance view (model risk and ARB)", "viewpoint": "Layered", "ai": True, "include_neighbours": True},
  {"name": "Grounded Q&A request path", "viewpoint": "Application Cooperation",
   "elements": ["br_counsel","bp_ask","as_qa","ac_ui","ac_apigw","ac_idp","as_auth","ac_orch","af_guard","af_retrieve","af_cite","ac_emb","ac_llm","do_index","do_bm25","do_chunk","do_prompt","do_log","req_acl","req_cite","req_notfound"]},
  {"name": "Clause extraction and verification flow", "viewpoint": "Layered",
   "elements": ["br_para","br_counsel","bp_review","bp_verify","bp_dev","as_extract","as_verify","as_dev","ac_ingest","ac_extract","af_schema","ac_llm","ac_verify","ac_playbook","ac_oblig","do_clause","do_verif","do_playbook","do_dev","do_keydate","req_hitl"]},
  {"name": "Capability realisation view", "viewpoint": "Capability Map",
   "elements": ["cap_clm","cap_review","cap_clause","cap_oblig","cap_know","vs_review","bs_review","bp_intake","bp_review","bp_verify","bp_dev","bp_ask","bp_renew","out_review","out_quality","out_renew"]},
  {"name": "Plateau content view", "viewpoint": "Migration",
   "elements": ["pl_base","pl_pilot","pl_r1","pl_r2","gap_main","ac_clm","ac_ui","ac_apigw","ac_ingest","ac_extract","ac_orch","ac_llm","ac_emb","ac_verify","ac_eval","nd_gpu","ac_playbook","ac_oblig","ac_notify"]},
]
json.dump({"name": "Enterprise Contract Intelligence - target architecture",
           "documentation": "Standard-depth target architecture for the requirements in ../enterprise-contract-intelligence-rag-requirements.md. Version 0.1, 2026-12-19. Generated by Claude, pending review.",
           "auto_views": True, "elements": E, "relationships": R, "views": views}, open(sys.argv[1], "w", encoding="utf-8"), indent=2)
print(len(E), "elements,", len(R), "relationships")
