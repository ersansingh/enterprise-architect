#!/usr/bin/env python3
"""EA framework fit, EA/AI maturity, AI risk tier and Zachman coverage assessor.

Standard library only.

Usage:
    python scripts/ea_assess.py --example > input.json   # write a starter input
    python scripts/ea_assess.py input.json               # markdown report
    python scripts/ea_assess.py input.json --json        # machine-readable

Every section of the input is optional; the report covers what is supplied.
The output is a reasoned starting point for the architect to explain or
override, not a verdict.
"""
import argparse
import json
import sys

# --------------------------------------------------------------------------
# Reference data (from the course material: fit scorecard, maturity model,
# Zachman grid; AI tiers from references/ai-project-best-practices.md)
# --------------------------------------------------------------------------

FIT_RULES = [
    # (situation key, recommendation, kind it mostly informs)
    ("regulated_or_public_sector", "FEAF reference models + TOGAF ADM", "reference_models"),
    ("large_multi_unit", "TOGAF 10 ADM (tailored)", "method"),
    ("needs_inventory_or_completeness", "Zachman as a completeness check", "completeness"),
    ("fast_value_focused_leadership", "Gartner-style outcome-driven practice", "method"),
    ("mature_team_mixed_needs", "Hybrid / custom blend", "method"),
    ("many_teams_modelling", "ArchiMate 3.x as the common notation", "notation"),
]

EA_LEVELS = {
    1: ("Initial", "Ad hoc; depends on individual heroes",
        "Pick a framework, agree principles, produce starter artefacts for one priority initiative. "
        "Do not attempt a full ADM: Prelim-lite + Phase A, then one value stream thin through B-F."),
    2: ("Under development", "Framework chosen; first artefacts produced",
        "Make the ADM repeatable; stand up a repository and ArchiMate style guide; B-D only for priority capabilities."),
    3: ("Defined", "Repeatable ADM; repository and standards in use",
        "Enforce governance gates and start tracking EA KPIs; run full ADM cycles for programmes."),
    4: ("Managed", "Governance gates enforced; KPIs tracked",
        "Measure EA value in business terms and feed it into continuous improvement; standardise AI contract clauses."),
    5: ("Measured", "EA value measured and continuously improved",
        "Sustain; harvest proven patterns (including AI patterns) into reference models."),
}

AI_TIERS = {
    0: ("Tier 0 Prohibited", ["Reject at intake; record the decision in the AI register"]),
    1: ("Tier 1 High", [
        "Full model risk management and second-line validation",
        "Impact assessment (algorithmic / fundamental rights / DPIA as applicable)",
        "Documented data governance and representativeness/bias testing",
        "Pre-deployment evaluation, robustness and red-team with signed thresholds",
        "Human oversight with authority to override; adverse decisions stay human",
        "Decision logging and traceability; post-market monitoring",
        "Architecture Contract with all AI clauses; Architecture Board approval",
    ]),
    2: ("Tier 2 Medium / transparency", [
        "Disclose AI use to users",
        "Input/output guardrails, PII handling, prompt-injection defences",
        "Groundedness / hallucination monitoring on sampled traffic",
        "Red-team before launch; human escalation path",
    ]),
    3: ("Tier 3 Low / minimal", [
        "Acceptable-use policy and AI register entry",
        "Basic telemetry and standard security controls",
    ]),
}

HIGH_IMPACT_DOMAINS = {
    "credit", "lending", "employment", "hiring", "insurance", "health", "medical",
    "education", "legal", "justice", "essential_services", "safety", "critical_infrastructure",
    "biometric", "migration", "law_enforcement", "benefits",
}

ZACHMAN_ROWS = ["Executive", "Business Mgmt", "Architect", "Engineer", "Technician", "Enterprise"]
ZACHMAN_COLS = ["What", "How", "Where", "Who", "When", "Why"]
ROW_ALIASES = {
    "executive": "Executive", "planner": "Executive", "scope": "Executive",
    "business mgmt": "Business Mgmt", "business management": "Business Mgmt", "owner": "Business Mgmt",
    "business": "Business Mgmt",
    "architect": "Architect", "designer": "Architect", "system": "Architect",
    "engineer": "Engineer", "builder": "Engineer", "technology": "Engineer",
    "technician": "Technician", "implementer": "Technician", "subcontractor": "Technician",
    "enterprise": "Enterprise", "user": "Enterprise", "operations": "Enterprise",
}
AI_CRITICAL_CELLS = {
    ("Architect", "Who"): "no human-in-the-loop / reviewer interface design",
    ("Business Mgmt", "Who"): "no decision-rights (RACI) for AI-influenced decisions",
    ("Architect", "Why"): "AI policies and thresholds not modelled as business rules",
    ("Architect", "When"): "no inference / evaluation / retraining cadence",
    ("Business Mgmt", "Why"): "no value hypothesis, KPIs or kill criteria",
    ("Executive", "What"): "no AI use-case / system inventory",
}

EA_DIMENSIONS = ["method", "repository_and_standards", "governance_gates",
                 "stakeholder_engagement", "value_measurement"]
AI_DIMENSIONS = ["ai_governance", "data_foundation", "mlops_llmops",
                 "evaluation_practice", "ai_skills_literacy"]

EXAMPLE = {
    "organisation": {
        "name": "Asterra Insurance (fictional)",
        "sector": "insurance",
        "notes": "9,000 staff, 3 countries, two acquisitions, 420 applications",
    },
    "situation": {
        "regulated_or_public_sector": True,
        "large_multi_unit": True,
        "needs_inventory_or_completeness": True,
        "fast_value_focused_leadership": True,
        "mature_team_mixed_needs": False,
        "many_teams_modelling": True,
    },
    "ea_maturity": {"method": 3, "repository_and_standards": 3, "governance_gates": 3,
                    "stakeholder_engagement": 3, "value_measurement": 3},
    "ai_readiness": {"ai_governance": 2, "data_foundation": 3, "mlops_llmops": 1,
                     "evaluation_practice": 1, "ai_skills_literacy": 2},
    "ai_use_case": {
        "name": "GenAI claims triage",
        "prohibited_practice": False,
        "decision_domain": "insurance",
        "affects_individuals": True,
        "customer_facing": False,
        "generative": True,
        "autonomy": "recommend",
        "personal_or_sensitive_data": True,
    },
    "concerned_cells": [["Architect", "Who"], ["Business Mgmt", "Why"], ["Engineer", "Where"]],
    "artefacts": [
        {"name": "AI system register", "cell": ["Executive", "What"]},
        {"name": "Goals and outcome KPIs", "cell": ["Executive", "Why"]},
        {"name": "Business capability map", "cell": ["Business Mgmt", "How"]},
        {"name": "Stakeholder map with concerns", "cell": ["Business Mgmt", "Who"]},
        {"name": "Value hypothesis and kill criteria", "cell": ["Business Mgmt", "Why"]},
        {"name": "Logical data model incl. eval and training sets", "cell": ["Architect", "What"]},
        {"name": "Application co-operation view (ArchiMate)", "cell": ["Architect", "How"]},
        {"name": "Data residency and model hosting view", "cell": ["Architect", "Where"]},
        {"name": "AI policy and threshold catalogue", "cell": ["Architect", "Why"]},
        {"name": "Transition roadmap", "cell": ["Business Mgmt", "When"]},
    ],
}


# --------------------------------------------------------------------------
# Assessment logic
# --------------------------------------------------------------------------

def _score_block(values, dims):
    """Return (mean, per-dim dict, missing dims, invalid dims) for a 1-5 scored block."""
    scores, missing, invalid = {}, [], []
    for d in dims:
        v = values.get(d)
        if v is None:
            missing.append(d)
        elif not isinstance(v, (int, float)) or not 1 <= v <= 5:
            invalid.append(d)
        else:
            scores[d] = v
    for d, v in values.items():  # accept extra user-defined dimensions
        if d in dims:
            continue
        if isinstance(v, (int, float)) and 1 <= v <= 5:
            scores[d] = v
        else:
            invalid.append(d)
    mean = round(sum(scores.values()) / len(scores), 2) if scores else None
    return mean, scores, missing, invalid


def assess_fit(situation, ea_mean):
    applies = [(k, rec, kind) for k, rec, kind in FIT_RULES if situation.get(k)]
    blend = {"method": None, "notation": None, "completeness": None, "reference_models": None}
    reasons = []

    s = situation
    if s.get("mature_team_mixed_needs") and (ea_mean or 0) >= 3:
        blend["method"] = "Hybrid: tailored TOGAF ADM spine with Gartner-style outcome cycles"
        reasons.append("Mature team with mixed needs and EA maturity >= 3 can sustain a governed hybrid.")
    elif s.get("large_multi_unit") or s.get("regulated_or_public_sector"):
        blend["method"] = "TOGAF 10 ADM (tailored)"
        reasons.append("Scale and/or regulation need a repeatable, governed method; tailor it to avoid artefact overload.")
        if s.get("fast_value_focused_leadership"):
            blend["method"] += " run in 90-day Gartner-style outcome cycles"
            reasons.append("Value-focused leadership: lead with outcomes and just-enough artefacts inside the ADM.")
    elif s.get("fast_value_focused_leadership"):
        blend["method"] = "Gartner-style outcome-driven practice with a thin ADM (Prelim-lite, A, light B-F)"
        reasons.append("Fast, value-focused leadership without scale/regulation pressure favours a lean practice.")
    else:
        blend["method"] = "TOGAF 10 ADM, lightly tailored (default)"
        reasons.append("No strong signal; a lightly tailored ADM is the safest repeatable default.")

    # ArchiMate is recommended "with any" approach; strongly when many teams model.
    blend["notation"] = "ArchiMate 3.2 with a modelling style guide and one repository"
    if s.get("many_teams_modelling"):
        reasons.append("Many teams modelling: one notation and repository make reviews fast and models comparable.")

    if s.get("needs_inventory_or_completeness"):
        blend["completeness"] = "Zachman coverage check (rows Executive-Engineer), not a work plan"
        reasons.append("Inventory/completeness need: Zachman shows what is missing, not what to do next.")
    else:
        blend["completeness"] = "Optional light Zachman check at end of Phase D"

    refs = []
    if s.get("regulated_or_public_sector"):
        refs.append("FEAF-style reference models (BRM/DRM/PRM) or the sector's industry model")
    blend["reference_models"] = refs
    return applies, blend, reasons


def classify_ai(uc):
    if not uc:
        return None
    rationale = []
    domain = str(uc.get("decision_domain", "")).lower().replace(" ", "_")
    autonomy = str(uc.get("autonomy", "")).lower()
    if uc.get("prohibited_practice"):
        tier = 0
        rationale.append("Flagged as a prohibited practice.")
    elif domain in HIGH_IMPACT_DOMAINS and uc.get("affects_individuals", True):
        tier = 1
        rationale.append(f"Decision domain '{domain}' with impact on individuals is high-risk.")
    elif uc.get("safety_component"):
        tier = 1
        rationale.append("Acts as a safety component.")
    elif uc.get("customer_facing") or uc.get("generative") or autonomy in ("act_with_approval", "autonomous"):
        tier = 2
        if uc.get("customer_facing"):
            rationale.append("Customer/public-facing output needs transparency controls.")
        if uc.get("generative"):
            rationale.append("Generative output can be ungrounded; needs guardrails and monitoring.")
        if autonomy in ("act_with_approval", "autonomous"):
            rationale.append(f"Autonomy '{autonomy}' lets the system act, not only advise.")
    else:
        tier = 3
        rationale.append("Internal, advisory, low-impact use.")

    controls = list(AI_TIERS[tier][1])
    notes = []
    if uc.get("personal_or_sensitive_data") and tier >= 2:
        controls.append("PII/sensitive data: DPIA, minimisation, residency and retention controls")
    if tier == 1 and autonomy == "autonomous":
        notes.append("Autonomous operation of a Tier 1 system needs explicit legal and risk sign-off; "
                     "default to 'recommend' with human decision on adverse outcomes.")
    return {"tier": tier, "label": AI_TIERS[tier][0], "rationale": rationale,
            "controls": controls, "notes": notes,
            "caveat": "Confirm against current EU AI Act / local law and sector rules; this is a provisional tier."}


def _norm_cell(cell):
    if not isinstance(cell, (list, tuple)) or len(cell) != 2:
        return None
    row = ROW_ALIASES.get(str(cell[0]).strip().lower(), str(cell[0]).strip())
    col = str(cell[1]).strip().capitalize()
    if row not in ZACHMAN_ROWS or col not in ZACHMAN_COLS:
        return None
    return row, col


def zachman_coverage(artefacts, concerned_cells, ai_in_scope):
    grid = {(r, c): [] for r in ZACHMAN_ROWS for c in ZACHMAN_COLS}
    invalid = []
    for a in artefacts:
        cell = _norm_cell(a.get("cell"))
        if cell is None:
            invalid.append(a.get("name", "?"))
            continue
        grid[cell].append(a.get("name", "?"))

    concerned = {c for c in (_norm_cell(x) for x in concerned_cells) if c}
    address, note = [], []
    for r in ZACHMAN_ROWS[:4]:  # Technician/Enterprise rows are referenced, not re-documented
        for c in ZACHMAN_COLS:
            if grid[(r, c)]:
                continue
            reason = None
            if (r, c) in concerned:
                reason = "named stakeholder concern"
            elif ai_in_scope and (r, c) in AI_CRITICAL_CELLS:
                reason = "AI: " + AI_CRITICAL_CELLS[(r, c)]
            (address if reason else note).append({"cell": [r, c], "reason": reason})
    covered = sum(1 for v in grid.values() if v)
    overloaded = [{"cell": list(k), "count": len(v)} for k, v in grid.items() if len(v) >= 4]
    return {"grid": {f"{r}|{c}": grid[(r, c)] for r in ZACHMAN_ROWS for c in ZACHMAN_COLS},
            "covered_cells": covered, "address": address, "note": note,
            "invalid_artefacts": invalid, "possible_overload": overloaded}


def assess(data):
    out = {"organisation": data.get("organisation", {})}
    ea_mean, ea_scores, ea_missing, ea_invalid = _score_block(data.get("ea_maturity", {}), EA_DIMENSIONS)
    ai_mean, ai_scores, ai_missing, ai_invalid = _score_block(data.get("ai_readiness", {}), AI_DIMENSIONS)

    if ea_mean is not None:
        level = max(1, min(5, int(ea_mean)))  # a practice is only as mature as it consistently is
        name, desc, nxt = EA_LEVELS[level]
        weakest = sorted(ea_scores.items(), key=lambda kv: kv[1])[:2]
        out["ea_maturity"] = {"mean": ea_mean, "level": level, "name": name, "description": desc,
                              "next_step": nxt, "scores": ea_scores, "weakest": weakest,
                              "missing": ea_missing, "invalid": ea_invalid}
    if ai_mean is not None:
        weakest = sorted(ai_scores.items(), key=lambda kv: kv[1])[:2]
        out["ai_readiness"] = {"mean": ai_mean, "scores": ai_scores, "weakest": weakest,
                               "missing": ai_missing, "invalid": ai_invalid}

    applies, blend, reasons = assess_fit(data.get("situation", {}), ea_mean)
    out["fit"] = {"matched": [{"situation": k, "start_with": r} for k, r, _ in applies],
                  "blend": blend, "reasons": reasons}

    ai = classify_ai(data.get("ai_use_case"))
    if ai:
        out["ai_risk"] = ai
        refs = out["fit"]["blend"]["reference_models"]
        refs.append("NIST AI RMF 1.0 (+ GenAI profile) and ISO/IEC 42001 controls")
        if ai["tier"] <= 1:
            refs.append("EU AI Act high-risk obligations (where in scope) / sector model-risk guidance")

    guidance = []
    if ea_mean is not None and ea_mean < 3:
        guidance.append("EA maturity below 3: do not run a full ADM; start with Preliminary-lite + Phase A "
                        "and the starter artefact set.")
    if ea_mean is not None and ai_mean is not None and ai_mean < ea_mean:
        guidance.append(f"AI readiness ({ai_mean}) lags EA maturity ({ea_mean}): put AI governance, data "
                        "foundation and evaluation practice at the front of the roadmap.")
    if ai and ai["tier"] == 1 and ai_mean is not None and ai_mean < 3:
        guidance.append("Tier 1 AI on low AI readiness: first transition should be L0/L1 (assist/recommend) "
                        "while evaluation, oversight and monitoring are built.")
    out["guidance"] = guidance

    if "artefacts" in data:
        out["zachman"] = zachman_coverage(data.get("artefacts", []), data.get("concerned_cells", []),
                                          ai_in_scope=bool(ai))
    return out


# --------------------------------------------------------------------------
# Rendering
# --------------------------------------------------------------------------

def render_md(r):
    L = []
    org = r.get("organisation", {})
    L.append(f"# EA Assessment: {org.get('name', 'Organisation')}\n")

    f = r["fit"]
    L.append("## Framework fit")
    if f["matched"]:
        L.append("| Situation | Start with |\n|---|---|")
        L += [f"| {m['situation'].replace('_', ' ')} | {m['start_with']} |" for m in f["matched"]]
    else:
        L.append("_No situation factors supplied._")
    b = f["blend"]
    L.append("\n**Recommended blend**\n")
    L.append("| Kind | Choice |\n|---|---|")
    L.append(f"| Method | {b['method']} |")
    L.append(f"| Notation | {b['notation']} |")
    L.append(f"| Completeness check | {b['completeness']} |")
    L.append(f"| Reference models | {'; '.join(b['reference_models']) or 'None required by inputs'} |")
    L.append("\nWhy: " + " ".join(f["reasons"]))

    if "ea_maturity" in r:
        m = r["ea_maturity"]
        L.append(f"\n## EA maturity: {m['mean']} / 5 (Level {m['level']} {m['name']})")
        L.append(f"{m['description']}. **Next:** {m['next_step']}")
        L.append("\nWeakest: " + ", ".join(f"{k} ({v})" for k, v in m["weakest"]))
        if m["missing"]:
            L.append("Missing (not scored): " + ", ".join(m["missing"]))
        if m["invalid"]:
            L.append("Invalid (must be 1-5): " + ", ".join(m["invalid"]))
    if "ai_readiness" in r:
        a = r["ai_readiness"]
        L.append(f"\n## AI readiness: {a['mean']} / 5")
        L.append("| Dimension | Score |\n|---|---|")
        L += [f"| {k} | {v} |" for k, v in a["scores"].items()]
        L.append("\nWeakest: " + ", ".join(f"{k} ({v})" for k, v in a["weakest"]))
        if a["missing"]:
            L.append("Missing (not scored): " + ", ".join(a["missing"]))
        if a["invalid"]:
            L.append("Invalid (must be 1-5): " + ", ".join(a["invalid"]))

    if "ai_risk" in r:
        k = r["ai_risk"]
        L.append(f"\n## AI risk: {k['label']} (provisional)")
        L.append("Rationale: " + " ".join(k["rationale"]))
        L.append("\nMinimum controls:")
        L += [f"- {c}" for c in k["controls"]]
        L += [f"\n> {n}" for n in k["notes"]]
        L.append(f"\n_{k['caveat']}_")

    if r["guidance"]:
        L.append("\n## Maturity-driven guidance")
        L += [f"- {g}" for g in r["guidance"]]

    if "zachman" in r:
        z = r["zachman"]
        L.append(f"\n## Zachman coverage: {z['covered_cells']} / 36 cells")
        L.append("| Perspective | " + " | ".join(ZACHMAN_COLS) + " |")
        L.append("|---|" + "---|" * len(ZACHMAN_COLS))
        for row in ZACHMAN_ROWS:
            cells = [str(len(z["grid"][f"{row}|{c}"]) or "·") for c in ZACHMAN_COLS]
            L.append(f"| {row} | " + " | ".join(cells) + " |")
        if z["address"]:
            L.append("\n**Address** (empty and needed):")
            L += [f"- {g['cell'][0]} × {g['cell'][1]}: {g['reason']}" for g in z["address"]]
        if z["note"]:
            L.append("\n**Note only** (empty, no stated concern; do not fill for completeness' sake): "
                     + ", ".join(f"{g['cell'][0]}×{g['cell'][1]}" for g in z["note"]))
        if z["possible_overload"]:
            L.append("\n**Possible artefact overload:** " + ", ".join(
                f"{o['cell'][0]}×{o['cell'][1]} ({o['count']})" for o in z["possible_overload"]))
        if z["invalid_artefacts"]:
            L.append("\n**Unmapped artefacts (bad cell):** " + ", ".join(z["invalid_artefacts"]))
        L.append("\nTechnician and Enterprise rows: reference delivery/operations sources rather than re-documenting.")
    return "\n".join(L) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("input", nargs="?", help="input JSON file")
    p.add_argument("--json", action="store_true", help="emit JSON instead of markdown")
    p.add_argument("--example", action="store_true", help="print an example input and exit")
    a = p.parse_args(argv)
    if a.example:
        print(json.dumps(EXAMPLE, indent=2))
        return 0
    if not a.input:
        p.error("input JSON required (or use --example)")
    with open(a.input, encoding="utf-8") as fh:
        data = json.load(fh)
    result = assess(data)
    if a.json:
        print(json.dumps(result, indent=2))
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(render_md(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
