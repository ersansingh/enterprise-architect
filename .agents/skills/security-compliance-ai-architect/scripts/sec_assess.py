#!/usr/bin/env python3
"""Security architecture assessor: maturity checklist, Zero Trust pillar gaps,
control-once compliance matrix, cloud-control priorities, AI threat profiles
and KPI status.

Standard library only.

Usage:
    python scripts/sec_assess.py --example > input.json          # starter input
    python scripts/sec_assess.py input.json                      # markdown report
    python scripts/sec_assess.py input.json --json               # machine-readable
    python scripts/sec_assess.py input.json --csv matrix.csv     # also export the control matrix

Every section of the input is optional; the report covers what is supplied.
Clause references come from references/compliance-control-mapping.md; anything
marked "verify" must be checked against the current official text.
Output is a reasoned starting point for the architect, not a verdict.
Exit code 1 if the input has errors.
"""
import argparse
import csv
import json
import sys

# --------------------------------------------------------------------------
# Reference data (Module 6 + references/*.md)
# --------------------------------------------------------------------------

CORE_QUESTIONS = {
    "q1": ("One identity source with MFA for every user and admin?",
           "Consolidate to one IdP fed from HR; MFA for all users and admins, then phishing-resistant (FIDO2)."),
    "q2": ("Access decisions use device posture and risk signals?",
           "Enrol devices in MDM/EDR and feed posture and sign-in risk into conditional access."),
    "q3": ("Crown-jewel systems segmented and reached only via ZTNA?",
           "Pick 1-2 protect surfaces, map flows, segment them and put ZTNA in front."),
    "q4": ("Controls mapped once to all regulations, evidence automated?",
           "Build the control-once matrix and connect a GRC tool to pull evidence."),
    "q5": ("Every production pipeline enforces security gates?",
           "Golden pipelines with SAST/SCA/IaC/image scans and blocking policy gates as code."),
    "q6": ("Cloud posture monitored continuously, with owners and SLAs?",
           "CSPM/CNAPP across all accounts; owner and SLA per finding; no critical misconfig open > 7 days."),
}
AI_QUESTIONS = {
    "a1": ("All AI systems (incl. bought/embedded) registered with owner and risk tier?",
           "Create the AI register and tiering procedure; inventory bought and embedded AI too."),
    "a2": ("All model calls via an enterprise gateway; no provider keys in apps?",
           "Stand up the LLM gateway (authN/Z, quotas, logging) and move provider keys into it."),
    "a3": ("Input/output guardrails and PII redaction enforced at the gateway?",
           "Add injection detection, output validation and redaction policies at the gateway."),
    "a4": ("Agents have own identities, scoped tools, approval for consequential actions?",
           "Agent workload identities, delegated user-capped tokens, per-tool scopes, approval steps."),
    "a5": ("RAG retrieval enforces user permissions, tested per role?",
           "Carry ACLs into chunk metadata, filter at query time, test with users of different roles."),
    "a6": ("Models/prompts pass pipeline gates (eval, injection, scan, sign) and red-team before launch?",
           "Add eval and injection suites, model scanning and signing to pipelines; red-team Tier 1-2 before launch."),
}
STAGES = [(0, 5, "Traditional"), (6, 10, "Initial"), (11, 15, "Advanced"), (16, 18, "Optimal")]

ZT_PILLARS = {
    "identity": ["One IdP; MFA for all users and admins",
                 "Phishing-resistant MFA (FIDO2); PAM for admins",
                 "Risk-adaptive sign-in; just-in-time access"],
    "devices": ["Inventory every device; enrol in MDM / EDR",
                "Device posture checked at every access",
                "Auto-quarantine non-compliant devices"],
    "networks": ["Map traffic flows; segment crown jewels",
                 "Replace VPN with ZTNA; micro-segment DC",
                 "Encrypted, per-application connectivity"],
    "apps_workloads": ["SSO in front of key apps; catalogue APIs",
                       "Workload identities; app-level policies",
                       "Policy-as-code; runtime protection"],
    "data": ["Classify sensitive data; encrypt it",
             "DLP and access rules by classification",
             "Data-centric controls that follow the data"],
    "visibility_governance": ["Central logs in SIEM; ZT steering board",
                              "Analytics on identity and device signals",
                              "Automated response (SOAR); policy tuning"],
    "ai": ["AI register; approved providers; LLM gateway mandatory; no provider keys in apps",
           "Guardrails and redaction at the gateway; agent identities with scoped tools; RAG ACL enforcement",
           "Risk-adaptive model access; automated AI incident response; continuous red-teaming"],
}
PHASE_NAMES = ["Foundations (0-6 mo)", "Expand (6-18 mo)", "Optimise (18-36 mo)"]

REGIMES = {
    "gdpr": "GDPR", "hipaa": "HIPAA", "soc2": "SOC 2 (TSC)", "iso27001": "ISO 27001:2022",
    "eu_ai_act": "EU AI Act", "nist_ai_rmf": "NIST AI RMF 1.0", "iso42001": "ISO/IEC 42001",
}

CONTROL_LIBRARY = [
    # id, statement, {regime: clause}
    ("ACCESS", "Access control & strong authentication",
     {"gdpr": "Art. 32", "hipaa": "§164.312(a), (d)", "soc2": "CC6.1–CC6.3", "iso27001": "A.5.15, A.8.5"}),
    ("ENCRYPT", "Encryption at rest and in transit",
     {"gdpr": "Art. 32(1)(a)", "hipaa": "§164.312(a)(2)(iv), (e)", "soc2": "CC6.1, CC6.7", "iso27001": "A.8.24"}),
    ("LOGGING", "Logging & monitoring",
     {"gdpr": "Art. 5(2), Art. 32", "hipaa": "§164.312(b)", "soc2": "CC7.2", "iso27001": "A.8.15, A.8.16"}),
    ("INCIDENT", "Incident response & breach notice",
     {"gdpr": "Art. 33–34 (72 h)", "hipaa": "§164.400–414 (60 days)", "soc2": "CC7.3–CC7.5", "iso27001": "A.5.24–A.5.26"}),
    ("PRIVACY", "Data inventory & privacy rights",
     {"gdpr": "Art. 30, Art. 15–22", "hipaa": "§164.524 (access)", "soc2": "Privacy (P series)", "iso27001": "A.5.12, A.5.34"}),
    ("VENDOR", "Third-party / vendor risk",
     {"gdpr": "Art. 28", "hipaa": "BAAs, §164.308(b)", "soc2": "CC9.2", "iso27001": "A.5.19–A.5.22"}),
    ("AI-REG", "AI system register and risk classification",
     {"eu_ai_act": "Art. 5; Art. 6 + Annex III", "nist_ai_rmf": "GOVERN, MAP", "iso42001": "AI inventory & impact (verify clause)"}),
    ("AI-RISK", "AI risk management across the lifecycle",
     {"eu_ai_act": "Art. 9", "nist_ai_rmf": "GOVERN, MAP, MEASURE, MANAGE", "iso42001": "AI risk assessment & treatment (verify clause)"}),
    ("AI-DATA", "Data governance and quality for training/evaluation",
     {"eu_ai_act": "Art. 10", "nist_ai_rmf": "MAP, MEASURE", "iso42001": "Data for AI systems (verify clause)", "gdpr": "Art. 5, Art. 30"}),
    ("AI-DOC", "Technical documentation (model/system cards)",
     {"eu_ai_act": "Art. 11 + Annex IV", "nist_ai_rmf": "GOVERN, MAP", "iso42001": "AI system documentation (verify clause)"}),
    ("AI-LOG", "Decision logging with model/prompt/data versions",
     {"eu_ai_act": "Art. 12", "nist_ai_rmf": "MEASURE, MANAGE", "iso42001": "(verify clause)"}),
    ("AI-TRANS", "Transparency to deployers and users",
     {"eu_ai_act": "Art. 13; Art. 50", "nist_ai_rmf": "GOVERN, MAP", "iso42001": "(verify clause)", "gdpr": "Art. 13–15"}),
    ("AI-HIL", "Human oversight / approval",
     {"eu_ai_act": "Art. 14", "nist_ai_rmf": "MANAGE", "iso42001": "(verify clause)", "gdpr": "Art. 22"}),
    ("AI-ROBUST", "Accuracy, robustness and cybersecurity incl. adversarial testing",
     {"eu_ai_act": "Art. 15", "nist_ai_rmf": "MEASURE", "iso42001": "(verify clause)"}),
    ("AI-PMM", "Post-market monitoring of AI systems",
     {"eu_ai_act": "Art. 72", "nist_ai_rmf": "MANAGE", "iso42001": "Monitoring & continual improvement (verify clause)"}),
    ("AI-INC", "Serious AI incident reporting",
     {"eu_ai_act": "Art. 73", "nist_ai_rmf": "MANAGE", "iso42001": "(verify clause)"}),
    ("AI-VENDOR", "AI vendor / model provider risk",
     {"eu_ai_act": "Value-chain obligations (verify article)", "nist_ai_rmf": "GOVERN", "iso42001": "Supplier relationships (verify clause)"}),
    ("AI-IMPACT", "Impact assessment for affected people",
     {"eu_ai_act": "Art. 27 (FRIA, certain deployers)", "nist_ai_rmf": "MAP", "iso42001": "AI impact assessment (verify clause)", "gdpr": "Art. 35 (DPIA)"}),
]
STATUS_SCORE = {"implemented": 1.0, "partial": 0.5, "planned": 0.0, "missing": 0.0}

OWASP = {
    "LLM01": "Prompt injection", "LLM02": "Sensitive information disclosure", "LLM03": "Supply chain",
    "LLM04": "Data and model poisoning", "LLM05": "Improper output handling", "LLM06": "Excessive agency",
    "LLM07": "System prompt leakage", "LLM08": "Vector and embedding weaknesses", "LLM09": "Misinformation",
    "LLM10": "Unbounded consumption",
}
RISK_CONTROLS = {
    "LLM01": ["AI-IG", "AI-AGT", "AI-HIL", "AI-EVAL"],
    "LLM02": ["AI-GW", "AI-RED", "AI-ACL", "AI-OG"],
    "LLM03": ["AI-SUP"],
    "LLM04": ["AI-SRC", "AI-SUP", "AI-EVAL"],
    "LLM05": ["AI-OG", "AI-SBX"],
    "LLM06": ["AI-AGT", "AI-HIL", "AI-SBX"],
    "LLM07": ["AI-SPL"],
    "LLM08": ["AI-ACL", "AI-SRC"],
    "LLM09": ["AI-GRD", "AI-HIL", "AI-EVAL"],
    "LLM10": ["AI-GW"],
}
TIER_BASELINE = {
    1: ["AI-REG", "AI-GW", "AI-LOG", "AI-HIL", "AI-EVAL", "AI-RT", "AI-MON", "AI-IR"],
    2: ["AI-REG", "AI-GW", "AI-LOG", "AI-EVAL", "AI-RT", "AI-MON", "AI-IR"],
    3: ["AI-REG", "AI-GW"],
}
TIER_NAMES = {0: "Tier 0 Prohibited", 1: "Tier 1 High", 2: "Tier 2 Medium / transparency", 3: "Tier 3 Low / minimal"}
LLM_PATTERNS = {"rag", "agent", "chat", "genai", "finetuned"}
ALL_PATTERNS = LLM_PATTERNS | {"predictive"}

KPI_TARGETS = [
    # key, label, comparator, target
    ("mfa_admins_pct", "Phishing-resistant MFA: admins (%)", ">=", 100),
    ("mfa_users_pct", "Phishing-resistant MFA: users (%)", ">", 95),
    ("pam_pct", "Privileged accounts in PAM (%)", ">=", 100),
    ("critical_vulns_in_sla_pct", "Critical vulns fixed within 15 days (%)", ">", 95),
    ("critical_misconfigs_open_over_7d", "Critical cloud misconfigs open > 7 days (count)", "<=", 0),
    ("pipelines_with_gates_pct", "Prod pipelines with security gates (%)", ">=", 100),
    ("audit_findings_on_time_pct", "Audit findings closed on time (%)", ">", 90),
    ("mttd_mttr_trend", "MTTD / MTTR trend", "trend", "falling"),
    ("ai_gateway_pct", "AI: model calls via gateway (%)", ">=", 100),
    ("ai_registered_pct", "AI: systems registered with tier and owner (%)", ">=", 100),
    ("ai_redteam_closed_pct", "AI: high/critical red-team findings closed before launch (%)", ">=", 100),
    ("ai_injection_violations", "AI: injection-suite violations at release (count)", "<=", 0),
    ("ai_approval_pct", "AI: state-changing agent actions with required approval (%)", ">=", 100),
]

EXAMPLE = {
    "organisation": "MedNova Health (example)",
    "maturity": {
        "core": {"q1": 1, "q2": 0, "q3": 0, "q4": 1, "q5": 1, "q6": 1},
        "ai": {"a1": 1, "a2": 0, "a3": 0, "a4": 0, "a5": 1, "a6": 0},
    },
    "zero_trust": {"identity": 1, "devices": 0, "networks": 0, "apps_workloads": 1, "data": 0,
                   "visibility_governance": 1, "ai": 0},
    "controls": {
        "regimes": ["hipaa", "gdpr", "soc2", "eu_ai_act"],
        "controls": [
            {"id": "ACCESS", "status": "implemented", "owner": "IAM lead", "evidence_automated": True},
            {"id": "ENCRYPT", "status": "implemented", "owner": "Platform lead", "evidence_automated": True},
            {"id": "LOGGING", "status": "partial", "owner": "SOC manager", "evidence_automated": False},
            {"id": "INCIDENT", "status": "partial", "owner": "CISO", "evidence_automated": False},
            {"id": "PRIVACY", "status": "planned", "owner": "DPO"},
            {"id": "VENDOR", "status": "implemented", "owner": "Procurement risk", "evidence_automated": False},
            {"id": "AI-REG", "status": "partial", "owner": "AI governance lead"},
            {"id": "AI-HIL", "status": "planned", "owner": "Clinical safety officer"},
        ],
    },
    "cloud": {"cloud_accounts": 40, "iaas_or_container_prod": True, "saas_heavy_sensitive": True,
              "remote_workforce": True, "branches": 12, "vpn_backhaul": True, "ai_in_use": True,
              "posture_visibility": False},
    "ai_systems": [
        {"name": "Clinical-notes assistant", "pattern": "genai", "user_facing": False, "external_content": False,
         "tools": True, "tools_state_changing": True, "decisions_about_people": False, "health_or_safety": True,
         "data_classes": ["phi"], "output_to_systems": True,
         "controls_in_place": ["AI-GW", "AI-RED"]},
        {"name": "Policy Q&A", "pattern": "rag", "user_facing": False, "external_content": False,
         "data_classes": ["internal"], "controls_in_place": ["AI-GW"]},
    ],
    "kpis": {"mfa_admins_pct": 100, "mfa_users_pct": 99, "pam_pct": 85, "critical_vulns_in_sla_pct": 91,
             "critical_misconfigs_open_over_7d": 3, "pipelines_with_gates_pct": 70,
             "audit_findings_on_time_pct": 93, "mttd_mttr_trend": "falling", "ai_gateway_pct": 60},
}


class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def err(self, m):
        self.errors.append(m)

    def warn(self, m):
        self.warnings.append(m)


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def stage_for(total):
    for lo, hi, name in STAGES:
        if lo <= total <= hi:
            return name
    return "?"


# --------------------------------------------------------------------------
# Sections
# --------------------------------------------------------------------------

def _score_block(block, questions, label, rep):
    if block is None:
        return None
    scores = {}
    for k, v in block.items():
        if k not in questions:
            rep.err(f"maturity.{label}: unknown question '{k}' (allowed: {', '.join(questions)})")
            continue
        if not _num(v) or v not in (0, 1, 2, 3):
            rep.err(f"maturity.{label}: '{k}' must be 0, 1, 2 or 3, got {v!r}")
            continue
        scores[k] = int(v)
    missing = [q for q in questions if q not in scores]
    total = sum(scores.values())
    res = {"scores": scores, "total": total, "max": 18, "complete": not missing}
    if missing:
        rep.warn(f"maturity.{label}: unanswered {', '.join(missing)}; total and stage are lower bounds")
    res["stage"] = stage_for(total)
    nxt = sorted(scores.items(), key=lambda kv: (kv[1], kv[0]))
    res["priorities"] = [{"id": k, "score": v, "question": questions[k][0], "next": questions[k][1]}
                         for k, v in nxt if v < 3]
    return res


def assess_maturity(m, rep):
    out = {}
    core = _score_block(m.get("core"), CORE_QUESTIONS, "core", rep)
    if core:
        out["core"] = core
    ai = _score_block(m.get("ai"), AI_QUESTIONS, "ai", rep)
    if ai:
        out["ai"] = ai
    return out


def assess_zero_trust(zt, rep):
    rows = []
    for p, v in zt.items():
        if p not in ZT_PILLARS:
            rep.err(f"zero_trust: unknown pillar '{p}' (allowed: {', '.join(ZT_PILLARS)})")
            continue
        if not _num(v) or v not in (0, 1, 2, 3):
            rep.err(f"zero_trust: '{p}' must be the number of phases completed (0-3), got {v!r}")
            continue
        v = int(v)
        nxt = None if v >= 3 else {"phase": PHASE_NAMES[v], "action": ZT_PILLARS[p][v]}
        rows.append({"pillar": p, "phases_done": v, "next": nxt})
    rows.sort(key=lambda r: (r["phases_done"], r["pillar"]))
    done = {r["pillar"]: r["phases_done"] for r in rows}
    if "identity" in done and any(v > done["identity"] for k, v in done.items() if k != "identity"):
        rep.warn("zero_trust: identity is behind other pillars; identity is the usual foundation - bring it forward")
    if done.get("ai", 3) < 1 and "ai" in done:
        rep.warn("zero_trust: AI pillar not started; mandate the gateway and register before AI use scales")
    return rows


def assess_controls(c, rep):
    regimes = c.get("regimes", [])
    for r in regimes:
        if r not in REGIMES:
            rep.err(f"controls: unknown regime '{r}' (allowed: {', '.join(REGIMES)})")
    regimes = [r for r in regimes if r in REGIMES]
    lib = {cid: (stmt, mp) for cid, stmt, mp in CONTROL_LIBRARY}
    for cc in c.get("custom_controls", []):
        if "id" not in cc or "statement" not in cc:
            rep.err("controls: custom control needs id and statement")
            continue
        lib[cc["id"]] = (cc["statement"], cc.get("mapping", {}))
    given = {}
    for st in c.get("controls", []):
        cid = st.get("id")
        if cid not in lib:
            rep.err(f"controls: unknown control id '{cid}' (add it under custom_controls)")
            continue
        s = st.get("status", "missing")
        if s not in STATUS_SCORE:
            rep.err(f"controls: '{cid}' status must be one of {', '.join(STATUS_SCORE)}")
            continue
        given[cid] = st
    rows = []
    for cid, (stmt, mp) in lib.items():
        rel = [r for r in regimes if r in mp]
        if not rel:
            continue
        st = given.get(cid, {})
        rows.append({"id": cid, "statement": stmt, "status": st.get("status", "missing"),
                     "owner": st.get("owner", ""), "evidence_automated": bool(st.get("evidence_automated")),
                     "clauses": {r: mp[r] for r in rel}})
    coverage = {}
    for r in regimes:
        rel = [x for x in rows if r in x["clauses"]]
        if not rel:
            coverage[r] = {"controls": 0, "coverage_pct": None, "gaps": []}
            continue
        sc = sum(STATUS_SCORE[x["status"]] for x in rel) / len(rel)
        gaps = [x["id"] for x in rel if x["status"] in ("missing", "planned", "partial")]
        coverage[r] = {"controls": len(rel), "coverage_pct": round(100 * sc), "gaps": gaps}
    live = [x for x in rows if x["status"] in ("implemented", "partial")]
    auto = round(100 * sum(1 for x in live if x["evidence_automated"]) / len(live)) if live else 0
    unowned = [x["id"] for x in rows if not x["owner"]]
    if unowned:
        rep.warn(f"controls: no owner for {', '.join(unowned)}")
    if any(r in regimes for r in ("eu_ai_act", "nist_ai_rmf", "iso42001")):
        rep.warn("controls: AI regime clauses marked 'verify' must be checked against the current text; "
                 "EU AI Act obligations depend on role (provider/deployer) and application dates")
    return {"regimes": regimes, "rows": rows, "coverage": coverage, "evidence_automated_pct": auto}


def assess_cloud(p, rep):
    recs = []
    accounts = p.get("cloud_accounts", 0)
    if accounts >= 10 or p.get("posture_visibility") is False:
        recs.append(("CSPM → CNAPP (with CIEM)",
                     f"{accounts} cloud accounts" + (" and no posture visibility" if p.get("posture_visibility") is False else "")
                     + ": agentless, fast quick wins and continuous audit evidence"))
    if p.get("saas_heavy_sensitive"):
        recs.append(("CASB (API mode first)", "heavy SaaS with sensitive data: shadow IT discovery, DLP, SaaS config"))
    if p.get("remote_workforce") or p.get("vpn_backhaul") or p.get("branches", 0) >= 5:
        recs.append(("SSE (SWG + CASB + ZTNA) → SASE when SD-WAN is refreshed",
                     "remote workforce / branches / VPN backhaul: replace VPN with per-app access"))
    if p.get("iaas_or_container_prod"):
        recs.append(("CWPP (inside the CNAPP)", "production IaaS/container workloads: vuln management and runtime protection"))
    if accounts and accounts < 10 and not any(r[0].startswith("CSPM") for r in recs):
        recs.append(("CSPM", "few accounts: still needed for posture and evidence, lower urgency"))
    if p.get("ai_in_use"):
        recs.append(("AI-SPM + shadow-AI discovery (via SSE/CASB) + DLP on prompts",
                     "AI in use: inventory models/endpoints, find unapproved GenAI use, inspect prompts"))
    if not recs:
        rep.warn("cloud: profile gave no signals; supply cloud_accounts, saas_heavy_sensitive, remote_workforce, ...")
    return [{"order": i + 1, "control": c, "why": w} for i, (c, w) in enumerate(recs)]


def assess_ai_systems(systems, rep):
    out = []
    for s in systems:
        name = s.get("name", "AI system")
        pat = s.get("pattern")
        if pat not in ALL_PATTERNS:
            rep.err(f"ai_systems: '{name}' pattern must be one of {', '.join(sorted(ALL_PATTERNS))}")
            continue
        llm = pat in LLM_PATTERNS
        tools = s.get("tools") or s.get("tools_state_changing") or pat == "agent"
        if s.get("prohibited"):
            tier, why = 0, "prohibited practice"
        elif s.get("decisions_about_people") or s.get("safety_component") or s.get("health_or_safety"):
            tier, why = 1, "consequential decisions about people / health or safety impact"
        elif s.get("user_facing") or s.get("tools_state_changing") or (llm and s.get("public")):
            tier, why = 2, "user-facing GenAI or state-changing tools"
        else:
            tier, why = 3, "internal, human uses the output"
        risks = []
        if llm:
            risks += ["LLM01", "LLM07"]
            if s.get("data_classes") or pat == "rag" or s.get("multi_tenant"):
                risks.append("LLM02")
            if s.get("open_weight_model") or s.get("fine_tuned") or pat == "finetuned":
                risks.append("LLM03")
            if s.get("fine_tuned") or pat in ("finetuned", "rag"):
                risks.append("LLM04")
            if s.get("output_to_systems") or tools:
                risks.append("LLM05")
            if tools:
                risks.append("LLM06")
            if pat == "rag":
                risks.append("LLM08")
            if s.get("user_facing") or tier <= 2:
                risks.append("LLM09")
            if s.get("user_facing") or s.get("public"):
                risks.append("LLM10")
        else:
            risks += ["LLM03", "LLM04"]
            if s.get("data_classes"):
                risks.append("LLM02")
        risks = sorted(set(risks))
        notes = []
        if pat == "rag" or s.get("external_content"):
            notes.append("Indirect prompt injection via ingested content is the default threat; minimise agency.")
        if not llm:
            notes.append("Predictive ML: also assess evasion, model extraction and inversion (MITRE ATLAS).")
        if tier == 1:
            notes.append("Tier 1: impact assessment, second-line validation and human oversight before production.")
        if tier == 0:
            notes.append("Reject at intake.")
        req = set() if tier == 0 else set(TIER_BASELINE[tier] + [c for r in risks for c in RISK_CONTROLS[r]])
        # keep controls only where the system's traits make them relevant
        if not tools:
            req -= {"AI-AGT"}
            if tier > 1:
                req -= {"AI-HIL"}
        if not s.get("code_execution"):
            req -= {"AI-SBX"}
        if not (pat == "rag" or s.get("multi_tenant")):
            req -= {"AI-ACL"}
        if not (s.get("open_weight_model") or s.get("fine_tuned") or pat == "finetuned" or not llm):
            req -= {"AI-SUP"}
        req = sorted(req)
        have = set(s.get("controls_in_place", []))
        missing = [c for c in req if c not in have] if "controls_in_place" in s else None
        out.append({"name": name, "pattern": pat, "tier": tier, "tier_name": TIER_NAMES[tier], "tier_reason": why,
                    "risks": [{"id": r, "name": OWASP[r]} for r in risks], "required_controls": req,
                    "missing_controls": missing, "notes": notes})
    if out:
        rep.warn("ai_systems: tiers are provisional; confirm with AI risk / second line and the user's jurisdiction")
    return out


def assess_kpis(k, rep):
    rows = []
    known = {key for key, *_ in KPI_TARGETS}
    for key in k:
        if key not in known:
            rep.err(f"kpis: unknown KPI '{key}' (allowed: {', '.join(sorted(known))})")
    for key, label, cmp_, target in KPI_TARGETS:
        if key not in k:
            continue
        v = k[key]
        if cmp_ == "trend":
            if v not in ("falling", "flat", "rising"):
                rep.err(f"kpis: '{key}' must be falling, flat or rising")
                continue
            ok = v == "falling"
        else:
            if not _num(v):
                rep.err(f"kpis: '{key}' must be a number")
                continue
            ok = {">=": v >= target, ">": v > target, "<=": v <= target}[cmp_]
        rows.append({"kpi": label, "value": v, "target": f"{cmp_} {target}" if cmp_ != "trend" else "falling",
                     "met": ok})
    return rows


# --------------------------------------------------------------------------
# Output
# --------------------------------------------------------------------------

def write_csv(path, ctrl):
    regs = ctrl["regimes"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["control_id", "control", "owner", "status", "evidence_automated"] + [REGIMES[r] for r in regs])
        for x in ctrl["rows"]:
            w.writerow([x["id"], x["statement"], x["owner"], x["status"], "yes" if x["evidence_automated"] else "no"]
                       + [x["clauses"].get(r, "") for r in regs])


def render_md(data, res, rep):
    L = [f"# Security assessment: {data.get('organisation', 'organisation')}", ""]
    m = res.get("maturity")
    if m:
        L += ["## Maturity", ""]
        for key, title in (("core", "Core checklist (module)"), ("ai", "AI security add-on")):
            b = m.get(key)
            if not b:
                continue
            L += [f"**{title}: {b['total']}/18 → {b['stage']}**" + ("" if b["complete"] else " (incomplete)"), "",
                  "| # | Score | Question | Next step |", "|---|---|---|---|"]
            for p in b["priorities"]:
                L.append(f"| {p['id']} | {p['score']} | {p['question']} | {p['next']} |")
            L.append("")
        L += ["Bands: 0–5 Traditional · 6–10 Initial · 11–15 Advanced · 16–18 Optimal. Lowest items first.", ""]
    zt = res.get("zero_trust")
    if zt:
        L += ["## Zero Trust roadmap gaps (lowest pillar first)", "",
              "| Pillar | Phases done | Next phase | Next action |", "|---|---|---|---|"]
        for r in zt:
            n = r["next"]
            L.append(f"| {r['pillar']} | {r['phases_done']}/3 | {n['phase'] if n else '—'} | "
                     f"{n['action'] if n else 'Sustain and tune'} |")
        L.append("")
    c = res.get("controls")
    if c and c["regimes"]:
        regs = c["regimes"]
        L += ["## Control-once matrix", "",
              "| Control | Status | Owner | Evidence auto | " + " | ".join(REGIMES[r] for r in regs) + " |",
              "|---|---|---|---|" + "---|" * len(regs)]
        for x in c["rows"]:
            L.append(f"| {x['id']} {x['statement']} | {x['status']} | {x['owner'] or '—'} | "
                     f"{'yes' if x['evidence_automated'] else 'no'} | "
                     + " | ".join(x["clauses"].get(r, "") for r in regs) + " |")
        L += ["", "| Regime | Controls | Coverage | Gaps (missing / planned / partial) |", "|---|---|---|---|"]
        for r, v in c["coverage"].items():
            cov = f"{v['coverage_pct']}%" if v["coverage_pct"] is not None else "—"
            L.append(f"| {REGIMES[r]} | {v['controls']} | {cov} | {', '.join(v['gaps']) or 'none'} |")
        L += ["", f"Evidence automated for **{c['evidence_automated_pct']}%** of implemented/partial controls.", ""]
    cl = res.get("cloud")
    if cl:
        L += ["## Cloud security priorities", "", "| # | Control | Why |", "|---|---|---|"]
        for r in cl:
            L.append(f"| {r['order']} | {r['control']} | {r['why']} |")
        L += ["", "Consolidate where possible (CNAPP, SSE) and integrate with SIEM and GRC; identity underpins all.", ""]
    ai = res.get("ai_systems")
    if ai:
        L += ["## AI systems", ""]
        for s in ai:
            L += [f"### {s['name']} ({s['pattern']}) — {s['tier_name']}", "",
                  f"Reason: {s['tier_reason']}.", "",
                  "Applicable OWASP LLM risks: " + (", ".join(f"{r['id']} {r['name']}" for r in s["risks"]) or "none"),
                  "", "Required controls: " + (", ".join(s["required_controls"]) or "none (reject)")]
            if s["missing_controls"] is not None:
                L.append("Missing controls: " + (", ".join(s["missing_controls"]) or "none"))
            for n in s["notes"]:
                L.append(f"- {n}")
            L.append("")
        L += ["Control IDs: see references/ai-security-best-practices.md §12.", ""]
    k = res.get("kpis")
    if k:
        L += ["## KPIs", "", "| KPI | Value | Target | Status |", "|---|---|---|---|"]
        for r in k:
            L.append(f"| {r['kpi']} | {r['value']} | {r['target']} | {'Met' if r['met'] else '**Not met**'} |")
        L.append("")
    if rep.errors:
        L += ["## Errors", ""] + [f"- ERROR: {e}" for e in rep.errors] + [""]
    if rep.warnings:
        L += ["## Warnings", ""] + [f"- {w}" for w in rep.warnings] + [""]
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", nargs="?", help="JSON input file")
    ap.add_argument("--example", action="store_true", help="print an example input and exit")
    ap.add_argument("--json", action="store_true", help="print JSON instead of markdown")
    ap.add_argument("--csv", help="write the control-once matrix as CSV to this path")
    args = ap.parse_args()
    if args.example:
        print(json.dumps(EXAMPLE, indent=2, ensure_ascii=False))
        return 0
    if not args.input:
        ap.error("input file required (or --example)")
    with open(args.input, encoding="utf-8") as f:
        data = json.load(f)
    rep = Report()
    res = {}
    if "maturity" in data:
        res["maturity"] = assess_maturity(data["maturity"], rep)
    if "zero_trust" in data:
        res["zero_trust"] = assess_zero_trust(data["zero_trust"], rep)
    if "controls" in data:
        res["controls"] = assess_controls(data["controls"], rep)
    if "cloud" in data:
        res["cloud"] = assess_cloud(data["cloud"], rep)
    if "ai_systems" in data:
        res["ai_systems"] = assess_ai_systems(data["ai_systems"], rep)
    if "kpis" in data:
        res["kpis"] = assess_kpis(data["kpis"], rep)
    if args.csv:
        if res.get("controls") and res["controls"]["rows"]:
            write_csv(args.csv, res["controls"])
        else:
            rep.warn("--csv given but no control matrix was built; no CSV written")
    sys.stdout.reconfigure(encoding="utf-8")
    if args.json:
        res["errors"], res["warnings"] = rep.errors, rep.warnings
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(render_md(data, res, rep))
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main())
