"""Starter ArchiMate models for common enterprise application archetypes (used by archimate_builder.py).

Each pattern is a starting point: rename, delete and extend elements to fit the real system,
then validate with archimate_builder.py. "{name}" is replaced by the system name.
"""
import copy


def E(i, t, n, spec=None, **props):
    e = {"id": i, "type": t, "name": n}
    if spec:
        e["specialization"] = spec
    if props:
        e["properties"] = {k: str(v).lower() if isinstance(v, bool) else str(v) for k, v in props.items()}
    return e


def R(s, t, d, name=None, access=None):
    r = {"source": s, "type": t, "target": d}
    if name:
        r["name"] = name
    if access:
        r["accessType"] = access
    return r


# TOGAF TRM defaults by element id: (trm_category, building_block). Standard, lifecycle and owner
# depend on the organisation, so they stay TBD and the builder reports them.
DM, OS, SEC, AI = "Data Management", "Operating System", "Security", "AI Platform (extension)"
TRM = {
    "nd_cloud": ("Network", "ABB"), "nd_dc": (OS, "ABB"), "nd_mainframe": (OS, "ABB"), "nd_edge": (SEC, "ABB"),
    "ts_vault": (SEC, "ABB"), "ts_obs": (SEC, "ABB"), "ts_siem": (SEC, "ABB"),
    "ts_runtime": (OS, "ABB"), "ts_k8s": (OS, "ABB"), "ts_serve": (AI, "ABB"), "ts_llm": (AI, "ABB"),
    "ts_aiobs": ("System and Network Management", "ABB"), "ts_storage": (DM, "ABB"),
    "ts_stream": ("Data Interchange", "ABB"), "ss_db": (DM, "ABB"), "ss_vec": (DM, "ABB"),
    "ss_compute": (DM, "ABB"), "ss_fs": (AI, "ABB"), "ss_reg": (AI, "ABB"),
}


def add_trm(elements):
    for e in elements:
        if e["id"] in TRM:
            cat, bb = TRM[e["id"]]
            e.setdefault("properties", {}).update(trm_category=cat, building_block=bb, standard="TBD",
                                                  lifecycle="TBD", owner="TBD")
    return elements


# Shared motivation + security scaffolding --------------------------------------------------------
def _common(goal):
    els = [
        E("stk_sponsor", "Stakeholder", "Business sponsor"),
        E("drv_main", "Driver", "Business driver (replace)"),
        E("goal_main", "Goal", goal),
        E("out_main", "Outcome", "Measurable outcome (replace with KPI target)"),
        E("pr_secure", "Principle", "Secure by design and Zero Trust"),
        E("req_sec", "Requirement", "Authenticate and authorise every call", "Security Requirement"),
        E("ac_idp", "ApplicationComponent", "Enterprise identity provider (SSO, MFA)", "Identity Provider",
          security=True),
        E("as_auth", "ApplicationService", "Authentication and authorisation", security=True),
        E("ts_vault", "TechnologyService", "Secrets and key management", "Secrets Vault", security=True),
        E("ts_obs", "TechnologyService", "Observability and SIEM (logs, metrics, traces)", "SIEM", security=True),
        E("nd_cloud", "Node", "Cloud landing zone (approved region)"),
    ]
    rels = [
        R("stk_sponsor", "Association", "drv_main"),
        R("drv_main", "Influence", "goal_main"),
        R("out_main", "Realization", "goal_main"),
        R("pr_secure", "Realization", "goal_main"),
        R("req_sec", "Realization", "pr_secure"),
        R("ac_idp", "Realization", "as_auth"),
        R("as_auth", "Realization", "req_sec"),
        R("nd_cloud", "Realization", "ts_vault"),
        R("nd_cloud", "Realization", "ts_obs"),
        R("nd_cloud", "Serving", "ac_idp"),
    ]
    return els, rels


def digital_app():
    els, rels = _common("Grow digital self-service adoption")
    els += [
        E("cap_self", "Capability", "Customer self-service"),
        E("ba_cust", "BusinessActor", "Customer"),
        E("br_agent", "BusinessRole", "Service agent"),
        E("bs_online", "BusinessService", "Online request service"),
        E("bp_submit", "BusinessProcess", "Submit request online"),
        E("bp_exception", "BusinessProcess", "Handle exception"),
        E("bo_request", "BusinessObject", "Customer request", personal_data=True, classification="Confidential"),
        E("ac_front", "ApplicationComponent", "{name} web and mobile front end"),
        E("ai_api", "ApplicationInterface", "{name} public API (REST/OpenAPI)"),
        E("as_req", "ApplicationService", "Request management service"),
        E("ac_back", "ApplicationComponent", "{name} backend services"),
        E("ac_apigw", "ApplicationComponent", "API gateway", "API Gateway", security=True),
        E("ac_crm", "ApplicationComponent", "CRM (system of record)"),
        E("do_req", "DataObject", "Request record", personal_data=True, classification="Confidential"),
        E("ts_runtime", "TechnologyService", "Container runtime"),
        E("ss_db", "SystemSoftware", "Managed relational database"),
        E("nd_edge", "Node", "CDN and web application firewall", "WAF", security=True),
    ]
    rels += [
        R("bp_submit", "Realization", "cap_self"), R("cap_self", "Realization", "out_main"),
        R("ba_cust", "Assignment", "bp_submit"), R("br_agent", "Assignment", "bp_exception"),
        R("bp_submit", "Triggering", "bp_exception", "if validation fails"),
        R("bp_submit", "Realization", "bs_online"), R("bs_online", "Serving", "ba_cust"),
        R("bp_submit", "Access", "bo_request", access="Write"),
        R("as_req", "Serving", "bp_submit"), R("as_req", "Serving", "bp_exception"),
        R("ac_back", "Realization", "as_req"), R("ac_back", "Composition", "ai_api"),
        R("ac_front", "Flow", "ac_apigw", "API calls"), R("ac_apigw", "Flow", "ac_back"),
        R("as_auth", "Serving", "ac_apigw"), R("ac_back", "Flow", "ac_crm", "request events"),
        R("ac_back", "Access", "do_req", access="ReadWrite"), R("do_req", "Realization", "bo_request"),
        R("nd_cloud", "Realization", "ts_runtime"), R("ts_runtime", "Serving", "ac_back"),
        R("ts_runtime", "Serving", "ac_apigw"), R("nd_cloud", "Composition", "ss_db"),
        R("ss_db", "Serving", "ac_back"), R("nd_edge", "Serving", "ac_front"),
        R("ts_vault", "Serving", "ac_back"), R("ts_obs", "Serving", "ac_back"),
        R("ts_runtime", "Serving", "ac_front"), R("ts_runtime", "Serving", "ac_crm"),
    ]
    return els, rels


def genai_rag():
    els, rels = _common("Answer staff questions faster with grounded answers")
    els += [
        E("con_reg", "Constraint", "EU AI Act, GDPR and sector rules", "Regulation"),
        E("req_eval", "Requirement", "Groundedness >= 0.9 on golden set before release", "AI Requirement"),
        E("req_hitl", "Requirement", "Human reviews low-confidence answers", "AI Requirement"),
        E("cap_know", "Capability", "Knowledge management", ai_augmented=True),
        E("br_user", "BusinessRole", "Knowledge worker"),
        E("br_rev", "BusinessRole", "Content owner reviewer", "HITL Reviewer"),
        E("bp_ask", "BusinessProcess", "Ask and get grounded answer"),
        E("bp_review", "BusinessProcess", "Review low-confidence answer"),
        E("bo_answer", "BusinessObject", "Grounded answer with citations", "AI Decision"),
        E("as_answer", "ApplicationService", "Grounded answer service"),
        E("ac_app", "ApplicationComponent", "{name} assistant UI"),
        E("ac_gw", "ApplicationComponent", "{name} orchestrator and LLM gateway", "LLM Gateway", risk_tier=2),
        E("af_guard", "ApplicationFunction", "Input/output guardrails and PII redaction", "Guardrail"),
        E("af_retrieve", "ApplicationFunction", "Permission-aware retrieval"),
        E("ac_eval", "ApplicationComponent", "Evaluation harness", "Evaluation Service"),
        E("do_index", "DataObject", "Document embedding index", "Embedding Index", classification="Internal"),
        E("do_golden", "DataObject", "Golden question set", "Evaluation Set"),
        E("do_prompt", "DataObject", "Versioned prompt templates", "Prompt"),
        E("ac_dms", "ApplicationComponent", "Document management system (source)"),
        E("ac_ingest", "ApplicationComponent", "Ingestion and chunking pipeline"),
        E("ts_llm", "TechnologyService", "LLM API (approved provider, in-region)", "Model Provider"),
        E("ss_vec", "SystemSoftware", "Vector store", "Vector Store"),
        E("ts_runtime", "TechnologyService", "Container runtime"),
        E("ts_aiobs", "TechnologyService", "LLM tracing, cost and quality monitoring", "AI Observability"),
    ]
    rels += [
        R("con_reg", "Influence", "req_hitl"), R("req_eval", "Realization", "goal_main"),
        R("req_hitl", "Realization", "goal_main"),
        R("bp_ask", "Realization", "cap_know"), R("cap_know", "Realization", "out_main"),
        R("br_user", "Assignment", "bp_ask"), R("br_rev", "Assignment", "bp_review"),
        R("bp_ask", "Triggering", "bp_review", "confidence below threshold"),
        R("bp_review", "Realization", "req_hitl"), R("bp_ask", "Access", "bo_answer", access="Read"),
        R("as_answer", "Serving", "bp_ask"), R("ac_gw", "Realization", "as_answer"),
        R("ac_app", "Flow", "ac_gw", "question"), R("as_auth", "Serving", "ac_app"),
        R("ac_gw", "Assignment", "af_guard"), R("ac_gw", "Assignment", "af_retrieve"),
        R("af_retrieve", "Access", "do_index", access="Read"), R("ac_gw", "Access", "do_prompt", access="Read"),
        R("ac_eval", "Access", "do_golden", access="Read"), R("ac_eval", "Serving", "ac_gw", "release eval gate"),
        R("ac_eval", "Realization", "req_eval"),
        R("ac_dms", "Flow", "ac_ingest", "documents + ACLs"), R("ac_ingest", "Access", "do_index", access="Write"),
        R("ts_llm", "Serving", "ac_gw"), R("ss_vec", "Realization", "do_index"),
        R("nd_cloud", "Composition", "ss_vec"), R("nd_cloud", "Realization", "ts_runtime"),
        R("nd_cloud", "Realization", "ts_aiobs"),
        R("ts_runtime", "Serving", "ac_gw"), R("ts_runtime", "Serving", "ac_app"),
        R("ts_runtime", "Serving", "ac_eval"), R("ts_runtime", "Serving", "ac_ingest"),
        R("ts_runtime", "Serving", "ac_dms"), R("ts_aiobs", "Serving", "ac_gw"),
        R("ts_vault", "Serving", "ac_gw"), R("ts_obs", "Serving", "ac_gw"),
    ]
    return els, rels


def ml_decision():
    els, rels = _common("Better, faster, consistent decisions")
    els += [
        E("con_reg", "Constraint", "Fairness, explainability and model risk rules", "Regulation"),
        E("req_hitl", "Requirement", "Human decides adverse outcomes", "AI Requirement"),
        E("req_eval", "Requirement", "AUC and fairness thresholds met before release", "AI Requirement"),
        E("cap_decide", "Capability", "Risk assessment", ai_augmented=True),
        E("br_analyst", "BusinessRole", "Decision analyst", "HITL Reviewer"),
        E("bp_assess", "BusinessProcess", "Assess case"),
        E("bp_decide", "BusinessProcess", "Make final decision"),
        E("bo_score", "BusinessObject", "Risk score with reasons", "AI Decision"),
        E("as_score", "ApplicationService", "Risk scoring service"),
        E("ac_model", "ApplicationComponent", "{name} scoring model", "AI Model", risk_tier=1),
        E("ac_case", "ApplicationComponent", "Case management system"),
        E("ac_eval", "ApplicationComponent", "Model validation and monitoring", "Evaluation Service"),
        E("af_guard", "ApplicationFunction", "Input validation and score bounds", "Guardrail"),
        E("do_features", "DataObject", "Feature vector", personal_data=True, classification="Confidential"),
        E("do_train", "DataObject", "Training dataset (versioned)", "Training Dataset", personal_data=True,
          classification="Confidential"),
        E("ss_fs", "SystemSoftware", "Feature store", "Feature Store"),
        E("ss_reg", "SystemSoftware", "Model registry", "Model Registry"),
        E("art_model", "Artifact", "Model artifact v1.x", "Model Artifact"),
        E("ts_serve", "TechnologyService", "Model serving runtime"),
    ]
    rels += [
        R("con_reg", "Influence", "req_hitl"), R("req_hitl", "Realization", "goal_main"),
        R("req_eval", "Realization", "goal_main"),
        R("bp_assess", "Realization", "cap_decide"), R("cap_decide", "Realization", "out_main"),
        R("bp_assess", "Triggering", "bp_decide"), R("br_analyst", "Assignment", "bp_decide"),
        R("bp_decide", "Realization", "req_hitl"), R("bp_assess", "Access", "bo_score", access="Read"),
        R("as_score", "Serving", "bp_assess"), R("ac_model", "Realization", "as_score"),
        R("ac_case", "Flow", "ac_model", "case data"), R("ac_model", "Assignment", "af_guard"),
        R("ac_model", "Access", "do_features", access="Read"), R("ac_eval", "Access", "do_train", access="Read"),
        R("ac_eval", "Serving", "ac_model", "validation gate + drift alerts"),
        R("ac_eval", "Realization", "req_eval"), R("as_auth", "Serving", "ac_case"),
        R("ss_fs", "Realization", "do_features"), R("art_model", "Realization", "ac_model"),
        R("ss_reg", "Assignment", "art_model"), R("nd_cloud", "Composition", "ss_fs"),
        R("nd_cloud", "Composition", "ss_reg"), R("nd_cloud", "Realization", "ts_serve"),
        R("ts_serve", "Serving", "ac_model"), R("ts_serve", "Serving", "ac_eval"),
        R("ts_serve", "Serving", "ac_case"), R("ts_obs", "Serving", "ac_model"),
        R("ts_vault", "Serving", "ac_model"),
    ]
    return els, rels


def agentic():
    els, rels = genai_rag()
    els = [e for e in els if e["id"] not in ("ac_dms", "ac_ingest")]
    rels = [r for r in rels if "ac_dms" not in (r["source"], r["target"])
            and "ac_ingest" not in (r["source"], r["target"])]
    for e in els:
        if e["id"] == "ac_gw":
            e["name"], e["specialization"] = "{name} agent", "Agent"
            e["properties"]["autonomy"] = "L2"
    els += [
        E("req_approve", "Requirement", "Human approval before state-changing actions", "AI Requirement"),
        E("ap_loop", "ApplicationProcess", "Plan, act and check loop"),
        E("as_tool_read", "ApplicationService", "Read customer record (tool)", "Agent Tool"),
        E("as_tool_write", "ApplicationService", "Update order (tool, needs approval)", "Agent Tool"),
        E("ac_core", "ApplicationComponent", "Order management system"),
        E("ac_llmgw", "ApplicationComponent", "Enterprise LLM gateway", "LLM Gateway", risk_tier=2),
    ]
    rels += [
        R("req_approve", "Realization", "goal_main"), R("bp_review", "Realization", "req_approve"),
        R("ac_gw", "Assignment", "ap_loop"), R("as_tool_read", "Serving", "ap_loop"),
        R("as_tool_write", "Serving", "ap_loop"), R("ac_core", "Realization", "as_tool_read"),
        R("ac_core", "Realization", "as_tool_write"), R("req_approve", "Association", "as_tool_write"),
        R("ac_llmgw", "Serving", "ac_gw"), R("ts_llm", "Serving", "ac_llmgw"),
        R("ts_runtime", "Serving", "ac_core"), R("ts_runtime", "Serving", "ac_llmgw"),
    ]
    rels = [r for r in rels if not (r["source"] == "ts_llm" and r["target"] == "ac_gw")]
    return els, rels


def data_platform():
    els, rels = _common("Trusted, reusable data for BI and AI")
    els += [
        E("pr_owned", "Principle", "Data is owned, classified and quality-measured"),
        E("cap_data", "Capability", "Data and analytics management"),
        E("br_owner", "BusinessRole", "Data owner"), E("br_steward", "BusinessRole", "Data steward"),
        E("bp_govern", "BusinessProcess", "Govern data quality and access"),
        E("bp_analyse", "BusinessProcess", "Analyse and report"),
        E("ac_src", "ApplicationComponent", "Operational source systems"),
        E("ac_ingest", "ApplicationComponent", "Ingestion (batch + CDC + streaming)"),
        E("ac_lake", "ApplicationComponent", "{name} lakehouse"),
        E("ac_catalog", "ApplicationComponent", "Data catalog and lineage"),
        E("ac_mdm", "ApplicationComponent", "Master data management hub"),
        E("ac_bi", "ApplicationComponent", "BI and semantic layer"),
        E("as_products", "ApplicationService", "Certified data products"),
        E("do_bronze", "DataObject", "Bronze (raw)"), E("do_silver", "DataObject", "Silver (conformed)"),
        E("do_gold", "DataObject", "Gold (certified products)", classification="Internal"),
        E("do_features", "DataObject", "Feature tables and training sets", "Training Dataset"),
        E("ss_compute", "SystemSoftware", "Lakehouse compute engine"),
        E("ts_storage", "TechnologyService", "Object storage"),
        E("ts_stream", "TechnologyService", "Event streaming"),
    ]
    rels += [
        R("pr_owned", "Realization", "goal_main"), R("bp_govern", "Realization", "pr_owned"),
        R("bp_govern", "Realization", "cap_data"), R("bp_analyse", "Realization", "cap_data"),
        R("cap_data", "Realization", "out_main"),
        R("br_owner", "Assignment", "bp_govern"), R("br_steward", "Assignment", "bp_govern"),
        R("ac_catalog", "Serving", "bp_govern"), R("as_products", "Serving", "bp_analyse"),
        R("ac_lake", "Realization", "as_products"), R("ac_bi", "Serving", "bp_analyse"),
        R("ac_src", "Flow", "ac_ingest"), R("ac_ingest", "Flow", "ac_lake"), R("ac_mdm", "Flow", "ac_lake"),
        R("ac_ingest", "Access", "do_bronze", access="Write"), R("ac_lake", "Access", "do_bronze", access="Read"),
        R("ac_lake", "Access", "do_silver", access="ReadWrite"), R("ac_lake", "Access", "do_gold", access="Write"),
        R("ac_lake", "Access", "do_features", access="Write"), R("ac_bi", "Access", "do_gold", access="Read"),
        R("ac_catalog", "Access", "do_gold", access="Read"), R("as_auth", "Serving", "ac_bi"),
        R("nd_cloud", "Composition", "ss_compute"), R("nd_cloud", "Realization", "ts_storage"),
        R("nd_cloud", "Realization", "ts_stream"), R("ss_compute", "Serving", "ac_lake"),
        R("ts_storage", "Serving", "ac_lake"), R("ts_stream", "Serving", "ac_ingest"),
        R("ts_obs", "Serving", "ac_lake"),
        R("ss_compute", "Serving", "ac_bi"), R("ss_compute", "Serving", "ac_catalog"),
        R("ss_compute", "Serving", "ac_mdm"), R("ss_compute", "Serving", "ac_src"),
        R("ss_compute", "Serving", "ac_ingest"), R("ts_vault", "Serving", "ac_lake"),
    ]
    return els, rels


def modernisation():
    els, rels = _common("Retire legacy risk and speed up change")
    els += [
        E("as_assess", "Assessment", "Legacy system: unsupported, 2 SMEs, slow change"),
        E("cap_core", "Capability", "Core business capability (replace)"),
        E("bp_core", "BusinessProcess", "Core process (replace)"),
        E("as_core", "ApplicationService", "Core business service"),
        E("ac_legacy", "ApplicationComponent", "Legacy {name} (mainframe/monolith)", lifecycle="Retire"),
        E("ac_facade", "ApplicationComponent", "API facade / strangler router", "API Gateway"),
        E("ac_new", "ApplicationComponent", "{name} cloud-native services", lifecycle="Invest"),
        E("do_core", "DataObject", "Core business records"),
        E("ts_runtime", "TechnologyService", "Container runtime"),
        E("nd_mainframe", "Node", "On-premise mainframe / data centre"),
        E("pl_base", "Plateau", "Baseline (today)"),
        E("pl_t1", "Plateau", "Transition 1: facade + first slices migrated"),
        E("pl_target", "Plateau", "Target: legacy retired"),
        E("gap_1", "Gap", "Gap: monolith to services; batch to events"),
        E("wp_1", "WorkPackage", "WP1 API facade and integration layer"),
        E("wp_2", "WorkPackage", "WP2 Migrate slices (strangler fig)"),
        E("wp_3", "WorkPackage", "WP3 Decommission legacy and exit data centre"),
        E("dl_1", "Deliverable", "Facade live with routing rules"),
        E("ie_exit", "ImplementationEvent", "Legacy switched off"),
    ]
    rels += [
        R("as_assess", "Influence", "goal_main"), R("as_assess", "Association", "ac_legacy"),
        R("bp_core", "Realization", "cap_core"), R("cap_core", "Realization", "out_main"),
        R("as_core", "Serving", "bp_core"), R("ac_facade", "Realization", "as_core"),
        R("ac_legacy", "Realization", "as_core", "baseline"), R("ac_new", "Realization", "as_core", "target"),
        R("ts_vault", "Serving", "ac_new"),
        R("ac_facade", "Flow", "ac_legacy", "unmigrated calls"), R("ac_facade", "Flow", "ac_new", "migrated calls"),
        R("ac_legacy", "Access", "do_core", access="ReadWrite"), R("ac_new", "Access", "do_core", access="ReadWrite"),
        R("as_auth", "Serving", "ac_facade"), R("nd_mainframe", "Serving", "ac_legacy"),
        R("nd_cloud", "Realization", "ts_runtime"), R("ts_runtime", "Serving", "ac_new"),
        R("ts_runtime", "Serving", "ac_facade"), R("ts_obs", "Serving", "ac_new"),
        R("pl_base", "Triggering", "pl_t1"), R("pl_t1", "Triggering", "pl_target"),
        R("gap_1", "Association", "pl_base"), R("gap_1", "Association", "pl_target"),
        R("pl_base", "Aggregation", "ac_legacy"), R("pl_t1", "Aggregation", "ac_facade"),
        R("pl_t1", "Aggregation", "ac_legacy"), R("pl_target", "Aggregation", "ac_new"),
        R("pl_target", "Aggregation", "ac_facade"),
        R("wp_1", "Realization", "dl_1"), R("dl_1", "Realization", "pl_t1"),
        R("wp_1", "Triggering", "wp_2"), R("wp_2", "Triggering", "wp_3"),
        R("wp_2", "Realization", "pl_target"), R("wp_3", "Triggering", "ie_exit"),
        R("wp_3", "Realization", "out_main"),
    ]
    return els, rels


PATTERNS = {
    "digital-app": ("Customer-facing web/mobile application on cloud with API gateway, CIAM and CRM",
                    digital_app),
    "genai-rag": ("GenAI assistant: RAG over governed documents, LLM gateway, guardrails, evaluation, HITL",
                  genai_rag),
    "ml-decision": ("Predictive ML decision support: model, feature store, registry, validation, HITL",
                    ml_decision),
    "agentic": ("AI agent with governed tools, approval before state changes, LLM gateway", agentic),
    "data-platform": ("Lakehouse data platform: ingestion, medallion layers, MDM, catalog, BI, AI features",
                      data_platform),
    "modernisation": ("Legacy modernisation: strangler facade, plateaus, gap, work packages, DC exit",
                      modernisation),
}


def build(pattern, name=None):
    desc, fn = PATTERNS[pattern]
    els, rels = fn()
    nm = name or "System"
    els = add_trm(copy.deepcopy(els))
    for e in els:
        e["name"] = e["name"].replace("{name}", nm)
    return {"name": f"{nm} - {pattern} starter architecture", "documentation": desc + ". Starter model: replace "
            "placeholders, remove what does not apply, add the specifics of the system.",
            "auto_views": True, "elements": els, "relationships": rels}


# Full worked example (Helios Bank, fictional) -------------------------------------------------------
def _example():
    els = [
        E("stk_cro", "Stakeholder", "Chief Risk Officer"), E("stk_coo", "Stakeholder", "COO Retail Lending"),
        E("drv_time", "Driver", "Loan decisions take 9 days; applicants abandon"),
        E("drv_reg", "Driver", "Regulator scrutiny of credit models"),
        E("as_legacy", "Assessment", "Origination on 20-year-old monolith; manual document checks"),
        E("goal_fast", "Goal", "Decide 80% of personal loans within 24 hours"),
        E("goal_fair", "Goal", "Fair, explainable credit decisions"),
        E("out_kpi", "Outcome", "Median time to decision < 1 day; abandonment -30%"),
        E("pr_api", "Principle", "API-first, reuse before buy before build"),
        E("pr_human", "Principle", "Humans decide adverse credit outcomes"),
        E("con_ai", "Constraint", "EU AI Act high-risk (creditworthiness), GDPR, consumer credit rules",
          "Regulation"),
        E("req_hitl", "Requirement", "Underwriter decides every decline and borderline case", "AI Requirement"),
        E("req_eval", "Requirement", "Model passes AUC, calibration and fairness thresholds before release",
          "AI Requirement"),
        E("req_explain", "Requirement", "Reason codes for every decision", "AI Requirement"),
        E("req_zt", "Requirement", "Zero Trust: verify identity and device for every call", "Security Requirement"),
        E("cap_orig", "Capability", "Loan origination", heat="high importance / low performance"),
        E("cap_credit", "Capability", "Credit risk assessment", ai_augmented=True),
        E("cap_docs", "Capability", "Document verification", ai_augmented=True),
        E("vs_loan", "ValueStream", "Acquire loan customer"),
        E("ba_app", "BusinessActor", "Applicant"),
        E("br_uw", "BusinessRole", "Underwriter", "HITL Reviewer"),
        E("bs_apply", "BusinessService", "Online loan application"),
        E("bp_apply", "BusinessProcess", "Apply for loan"),
        E("bp_verify", "BusinessProcess", "Verify documents"),
        E("bp_assess", "BusinessProcess", "Assess credit"),
        E("bp_decide", "BusinessProcess", "Decide and offer"),
        E("bo_app", "BusinessObject", "Loan application", personal_data=True, classification="Confidential"),
        E("bo_rec", "BusinessObject", "Credit recommendation with reasons", "AI Decision"),
        E("ct_loan", "Contract", "Loan agreement"),
        E("ac_portal", "ApplicationComponent", "Lending portal (web/mobile)"),
        E("ac_orig", "ApplicationComponent", "Origination platform (SaaS)", lifecycle="Invest"),
        E("ac_legacy", "ApplicationComponent", "Legacy origination monolith", lifecycle="Retire"),
        E("ac_model", "ApplicationComponent", "Credit scoring model", "AI Model", risk_tier=1),
        E("ac_docai", "ApplicationComponent", "Document extraction service", "AI Model", risk_tier=2),
        E("ac_llmgw", "ApplicationComponent", "Enterprise LLM gateway", "LLM Gateway", risk_tier=2),
        E("af_guard", "ApplicationFunction", "PII redaction and output validation", "Guardrail"),
        E("ac_eval", "ApplicationComponent", "Model validation and monitoring", "Evaluation Service"),
        E("ac_core", "ApplicationComponent", "Core banking"),
        E("ac_crm", "ApplicationComponent", "CRM"),
        E("ac_apigw", "ApplicationComponent", "API gateway", "API Gateway", security=True),
        E("ac_idp", "ApplicationComponent", "Customer and workforce identity (SSO, MFA)", "Identity Provider",
          security=True),
        E("as_apply", "ApplicationService", "Application intake API"),
        E("as_score", "ApplicationService", "Credit scoring service"),
        E("as_extract", "ApplicationService", "Document extraction service"),
        E("as_book", "ApplicationService", "Loan booking service"),
        E("do_app", "DataObject", "Application record", personal_data=True, classification="Confidential"),
        E("do_features", "DataObject", "Credit feature vector", personal_data=True, classification="Confidential"),
        E("do_train", "DataObject", "Credit training set v3", "Training Dataset", personal_data=True,
          classification="Confidential"),
        E("do_golden", "DataObject", "Fairness and back-test evaluation set", "Evaluation Set"),
        E("nd_cloud", "Node", "Cloud landing zone (EU region)"),
        E("ts_k8s", "TechnologyService", "Managed Kubernetes"),
        E("ss_fs", "SystemSoftware", "Feature store", "Feature Store"),
        E("ss_reg", "SystemSoftware", "Model registry", "Model Registry"),
        E("art_model", "Artifact", "credit-model v3.2", "Model Artifact"),
        E("ts_llm", "TechnologyService", "LLM API (EU data boundary)", "Model Provider"),
        E("ts_vault", "TechnologyService", "Secrets and key management", "Secrets Vault", security=True),
        E("ts_siem", "TechnologyService", "SIEM and AI observability", "SIEM", security=True),
        E("nd_dc", "Node", "On-premise data centre (core banking)"),
        E("pl_base", "Plateau", "Baseline: monolith, manual checks"),
        E("pl_t1", "Plateau", "T1 (+6m): SaaS origination, document AI with human verification"),
        E("pl_target", "Plateau", "Target (+15m): ML credit recommendation, underwriter decides; monolith retired"),
        E("wp_1", "WorkPackage", "WP1 API gateway, identity and integration to core banking"),
        E("wp_2", "WorkPackage", "WP2 SaaS origination and document AI"),
        E("wp_3", "WorkPackage", "WP3 Credit model, feature store, validation; retire monolith"),
        E("gap_1", "Gap", "Manual decisions to AI-assisted with HITL; monolith to SaaS + APIs"),
    ]
    rels = [
        R("stk_coo", "Association", "drv_time"), R("stk_cro", "Association", "drv_reg"),
        R("drv_time", "Influence", "goal_fast"), R("drv_reg", "Influence", "goal_fair"),
        R("as_legacy", "Influence", "goal_fast"), R("out_kpi", "Realization", "goal_fast"),
        R("pr_human", "Realization", "goal_fair"), R("pr_api", "Realization", "goal_fast"),
        R("con_ai", "Influence", "req_hitl"), R("req_hitl", "Realization", "pr_human"),
        R("req_eval", "Realization", "goal_fair"), R("req_explain", "Realization", "goal_fair"),
        R("req_zt", "Realization", "goal_fair", "protects customer data"),
        R("cap_orig", "Composition", "cap_credit"), R("cap_orig", "Composition", "cap_docs"),
        R("cap_orig", "Realization", "out_kpi"), R("cap_orig", "Serving", "vs_loan"),
        R("bp_apply", "Realization", "cap_orig"), R("bp_assess", "Realization", "cap_credit"),
        R("bp_verify", "Realization", "cap_docs"),
        R("bp_apply", "Triggering", "bp_verify"), R("bp_verify", "Triggering", "bp_assess"),
        R("bp_assess", "Triggering", "bp_decide"), R("ba_app", "Assignment", "bp_apply"),
        R("br_uw", "Assignment", "bp_decide"), R("bp_decide", "Realization", "req_hitl"),
        R("bp_apply", "Realization", "bs_apply"), R("bs_apply", "Serving", "ba_app"),
        R("bp_apply", "Access", "bo_app", access="Write"), R("bp_assess", "Access", "bo_rec", access="Write"),
        R("bp_decide", "Access", "bo_rec", access="Read"), R("bp_decide", "Access", "ct_loan", access="Write"),
        R("as_apply", "Serving", "bp_apply"), R("as_extract", "Serving", "bp_verify"),
        R("as_score", "Serving", "bp_assess"), R("as_book", "Serving", "bp_decide"),
        R("ac_orig", "Realization", "as_apply"), R("ac_docai", "Realization", "as_extract"),
        R("ac_model", "Realization", "as_score"), R("ac_core", "Realization", "as_book"),
        R("ac_model", "Realization", "req_explain"), R("ac_eval", "Realization", "req_eval"),
        R("ac_idp", "Realization", "req_zt"), R("ac_apigw", "Realization", "pr_api"),
        R("ac_legacy", "Realization", "as_apply", "baseline only"),
        R("ac_portal", "Flow", "ac_apigw", "application"), R("ac_apigw", "Flow", "ac_orig"),
        R("ac_orig", "Flow", "ac_docai", "documents"), R("ac_orig", "Flow", "ac_model", "scoring request"),
        R("ac_orig", "Flow", "ac_core", "booking"), R("ac_orig", "Flow", "ac_crm", "customer events"),
        R("ac_docai", "Flow", "ac_llmgw", "extraction prompts"), R("ac_llmgw", "Assignment", "af_guard"),
        R("ac_idp", "Serving", "ac_apigw"), R("ac_idp", "Serving", "ac_orig"),
        R("ac_orig", "Access", "do_app", access="ReadWrite"), R("do_app", "Realization", "bo_app"),
        R("ac_model", "Access", "do_features", access="Read"), R("ac_eval", "Access", "do_train", access="Read"),
        R("ac_eval", "Access", "do_golden", access="Read"),
        R("ac_eval", "Serving", "ac_model", "release gate, drift and fairness monitoring"),
        R("ac_legacy", "Access", "do_app", access="ReadWrite"),
        R("nd_cloud", "Realization", "ts_k8s"), R("nd_cloud", "Composition", "ss_fs"),
        R("nd_cloud", "Composition", "ss_reg"), R("nd_cloud", "Realization", "ts_vault"),
        R("nd_cloud", "Realization", "ts_siem"),
        R("ss_fs", "Realization", "do_features"), R("art_model", "Realization", "ac_model"),
        R("ss_reg", "Assignment", "art_model"),
        R("ts_k8s", "Serving", "ac_model"), R("ts_k8s", "Serving", "ac_docai"), R("ts_k8s", "Serving", "ac_llmgw"),
        R("ts_k8s", "Serving", "ac_eval"), R("ts_k8s", "Serving", "ac_apigw"), R("ts_k8s", "Serving", "ac_portal"),
        R("ts_k8s", "Serving", "ac_idp"), R("ts_k8s", "Serving", "ac_orig", "SaaS integration runtime"),
        R("ts_k8s", "Serving", "ac_crm"),
        R("ts_llm", "Serving", "ac_llmgw"), R("ts_vault", "Serving", "ac_llmgw"), R("ts_siem", "Serving", "ac_model"),
        R("ts_siem", "Serving", "ac_llmgw"),
        R("nd_dc", "Serving", "ac_core"), R("nd_dc", "Serving", "ac_legacy"),
        R("pl_base", "Triggering", "pl_t1"), R("pl_t1", "Triggering", "pl_target"),
        R("pl_base", "Aggregation", "ac_legacy"), R("pl_t1", "Aggregation", "ac_orig"),
        R("pl_t1", "Aggregation", "ac_docai"), R("pl_t1", "Aggregation", "ac_legacy"),
        R("pl_target", "Aggregation", "ac_model"), R("pl_target", "Aggregation", "ac_orig"),
        R("gap_1", "Association", "pl_base"), R("gap_1", "Association", "pl_target"),
        R("wp_1", "Triggering", "wp_2"), R("wp_2", "Triggering", "wp_3"),
        R("wp_2", "Realization", "pl_t1"), R("wp_3", "Realization", "pl_target"),
        R("wp_1", "Realization", "pl_t1"),
    ]
    return {
        "name": "Helios Bank (fictional) - AI-assisted loan origination",
        "documentation": "Worked example for enterprise-architect-skill. Target architecture with transition "
                         "plateaus. Illustrative only.",
        "auto_views": True,
        "views": [{"name": "Credit decision AI (stakeholder view for model risk)", "viewpoint": "Layered",
                   "elements": ["req_hitl", "req_eval", "req_explain", "con_ai", "br_uw", "bp_assess",
                                "bp_decide", "bo_rec", "as_score", "ac_model", "ac_eval", "do_features",
                                "do_train", "do_golden", "ss_fs", "ss_reg", "art_model", "ts_k8s"]}],
        "elements": add_trm(els), "relationships": rels,
    }


EXAMPLE = _example()
