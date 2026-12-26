#!/usr/bin/env python3
"""ArchiMate 3.2 model builder: validate, lay out views, export Open Exchange XML + Mermaid.

Standard library only.

Usage:
    python scripts/archimate_builder.py --list-patterns
    python scripts/archimate_builder.py --pattern genai-rag --name "Claims Copilot" > model.json
    python scripts/archimate_builder.py model.json --check            # validate + completeness only
    python scripts/archimate_builder.py model.json --out out_dir      # write model.xml + architecture-views.md
    python scripts/archimate_builder.py --example > model.json        # full worked example

Input JSON:
{
  "name": "Model name", "documentation": "optional",
  "elements": [{"id": "ac_portal", "type": "ApplicationComponent", "name": "Customer portal",
                "specialization": "optional stereotype", "documentation": "...",
                "properties": {"owner": "...", "risk_tier": "2"}}],
  "relationships": [{"source": "a", "target": "b", "type": "Serving", "name": "optional",
                     "accessType": "Read|Write|ReadWrite|Access (Access only)"}],
  "views": [{"name": "Claims layered view", "viewpoint": "Layered",
             "elements": ["ids..."] | "layers": ["Business", ...] | "types": [...] | "specializations": [...],
             "include_neighbours": false}],
  "auto_views": true
}

Outputs (with --out):
  model.xml               Open Group ArchiMate Model Exchange File Format with elements, relationships,
                          properties and laid-out diagrams; import into Archi via
                          File > Import > Open Exchange XML Model (also BiZZdesign, Sparx EA, others).
  architecture-views.md   one Mermaid diagram per view, element catalogue, validation and completeness report.

Exit code: 0 ok (warnings allowed), 1 validation errors, 2 usage error.
"""
import argparse
import json
import os
import re
import sys
from xml.sax.saxutils import escape, quoteattr

LAYERS = {
    "Motivation": ["Stakeholder", "Driver", "Assessment", "Goal", "Outcome", "Principle",
                   "Requirement", "Constraint", "Meaning", "Value"],
    "Strategy": ["Resource", "Capability", "ValueStream", "CourseOfAction"],
    "Business": ["BusinessActor", "BusinessRole", "BusinessCollaboration", "BusinessInterface",
                 "BusinessProcess", "BusinessFunction", "BusinessInteraction", "BusinessEvent",
                 "BusinessService", "BusinessObject", "Contract", "Representation", "Product"],
    "Application": ["ApplicationComponent", "ApplicationCollaboration", "ApplicationInterface",
                    "ApplicationFunction", "ApplicationInteraction", "ApplicationProcess",
                    "ApplicationEvent", "ApplicationService", "DataObject"],
    "Technology": ["Node", "Device", "SystemSoftware", "TechnologyCollaboration", "TechnologyInterface",
                   "Path", "CommunicationNetwork", "TechnologyFunction", "TechnologyProcess",
                   "TechnologyInteraction", "TechnologyEvent", "TechnologyService", "Artifact"],
    "Physical": ["Equipment", "Facility", "DistributionNetwork", "Material"],
    "Implementation": ["WorkPackage", "Deliverable", "ImplementationEvent", "Plateau", "Gap"],
    "Other": ["Grouping", "Location", "AndJunction", "OrJunction"],
}
TYPE_LAYER = {t: layer for layer, ts in LAYERS.items() for t in ts}
TYPE_ALIASES = {"Junction": "AndJunction", "Realisation": "Realization"}
LAYER_ORDER = list(LAYERS)
STACK = {"Physical": 0, "Technology": 1, "Application": 2, "Business": 3, "Strategy": 4}

RELATIONSHIPS = ["Composition", "Aggregation", "Assignment", "Realization", "Serving", "Access",
                 "Influence", "Triggering", "Flow", "Specialization", "Association"]
REL_ALIASES = {"realisation": "Realization", "realizes": "Realization", "realises": "Realization",
               "serves": "Serving", "used_by": "Serving", "accesses": "Access", "triggers": "Triggering",
               "flows": "Flow", "assigned": "Assignment", "specialisation": "Specialization",
               "composed_of": "Composition", "aggregates": "Aggregation", "influences": "Influence",
               "associated": "Association"}
ACCESS_TYPES = {"Access", "Read", "Write", "ReadWrite"}

PASSIVE = {"BusinessObject", "Contract", "Representation", "DataObject", "Artifact", "Material"}
MOTIVATION = set(LAYERS["Motivation"])
JUNCTIONS = {"AndJunction", "OrJunction"}
CONTAINERS = {"Grouping", "Location", "Plateau"}
ACTIVE = {"BusinessActor", "BusinessRole", "BusinessCollaboration", "BusinessInterface",
          "ApplicationComponent", "ApplicationCollaboration", "ApplicationInterface",
          "Node", "Device", "SystemSoftware", "TechnologyCollaboration", "TechnologyInterface",
          "Path", "CommunicationNetwork", "Equipment", "Facility", "DistributionNetwork", "Resource",
          "Stakeholder"}

# sub-rows inside a layer band (top to bottom) for readable layered diagrams
SUBROW = {
    "BusinessActor": 0, "BusinessRole": 0, "BusinessCollaboration": 0, "BusinessInterface": 0,
    "BusinessService": 1, "BusinessEvent": 1, "BusinessProcess": 2, "BusinessFunction": 2,
    "BusinessInteraction": 2, "BusinessObject": 3, "Contract": 3, "Representation": 3, "Product": 3,
    "ApplicationService": 0, "ApplicationInterface": 0, "ApplicationEvent": 0,
    "ApplicationComponent": 1, "ApplicationCollaboration": 1, "ApplicationFunction": 1,
    "ApplicationProcess": 1, "ApplicationInteraction": 1, "DataObject": 2,
    "TechnologyService": 0, "TechnologyInterface": 0, "TechnologyEvent": 0,
    "Node": 1, "Device": 1, "SystemSoftware": 1, "TechnologyCollaboration": 1, "TechnologyFunction": 1,
    "TechnologyProcess": 1, "TechnologyInteraction": 1, "Artifact": 2, "Path": 2, "CommunicationNetwork": 2,
    "Stakeholder": 0, "Driver": 0, "Assessment": 0, "Goal": 1, "Outcome": 1, "Value": 1, "Meaning": 1,
    "Principle": 2, "Requirement": 2, "Constraint": 2,
    "CourseOfAction": 0, "Capability": 1, "ValueStream": 1, "Resource": 2,
    "Plateau": 0, "Gap": 0, "WorkPackage": 1, "ImplementationEvent": 1, "Deliverable": 2,
}
FILL = {"Motivation": (204, 204, 255), "Strategy": (245, 222, 170), "Business": (255, 255, 181),
        "Application": (181, 255, 255), "Technology": (201, 231, 183), "Physical": (201, 231, 183),
        "Implementation": (255, 224, 224), "Other": (240, 240, 240)}
NODE_W, NODE_H, HGAP, VGAP, BAND_GAP, PER_ROW, X0, Y0 = 160, 60, 30, 25, 45, 6, 20, 20

AI_SPECS = {"AI Model", "Agent", "Agent Tool", "LLM Gateway", "Guardrail", "Evaluation Service", "Prompt",
            "Policy", "Training Dataset", "Evaluation Set", "Embedding Index", "Vector Store", "Feature Store",
            "Model Registry", "GPU Pool", "HITL Reviewer", "AI Decision", "Eval Result", "Model Card",
            "Model Provider", "Model Artifact", "AI Requirement", "AI Observability"}
SEC_SPECS = {"Security Control", "Identity Provider", "WAF", "API Gateway", "Secrets Vault", "Key Management",
             "SIEM", "Trust Zone", "Policy Enforcement Point", "Policy Decision Point", "Firewall",
             "Security Requirement", "Regulation", "Data Classification", "PAM", "DLP"}

VIEW_VIEWPOINTS = {"Stakeholder", "Goal Realization", "Requirements Realization", "Motivation", "Strategy",
                   "Capability Map", "Value Stream", "Outcome Realization", "Resource Map", "Organization",
                   "Business Process Cooperation", "Product", "Application Cooperation", "Application Usage",
                   "Implementation and Deployment", "Technology", "Technology Usage", "Physical", "Layered",
                   "Information Structure", "Service Realization", "Project", "Migration",
                   "Implementation and Migration"}

MERMAID_VERB = {"Serving": "serves", "Realization": "realises", "Assignment": "assigned to",
                "Access": "accesses", "Triggering": "triggers", "Flow": "flow", "Composition": "composed of",
                "Aggregation": "aggregates", "Influence": "influences", "Specialization": "specialises",
                "Association": "associated"}
MERMAID_STYLE = {k: "fill:#%02x%02x%02x,stroke:#555,color:#000" % v for k, v in FILL.items()}


# ----------------------------------------------------------------------------- helpers
def _id(raw, prefix="id-"):
    return prefix + re.sub(r"[^A-Za-z0-9_.-]", "_", str(raw))


def normalise_rel(t):
    if t in RELATIONSHIPS:
        return t
    key = str(t).strip().lower().replace(" ", "_").replace("-", "_")
    for r in RELATIONSHIPS:
        if r.lower() == key or r.lower() + "relationship" == key.replace("_", ""):
            return r
    return REL_ALIASES.get(key)


def is_ai(e):
    p = e.get("properties") or {}
    return e.get("specialization") in AI_SPECS or str(p.get("ai", "")).lower() == "true"


def is_sec(e):
    p = e.get("properties") or {}
    return e.get("specialization") in SEC_SPECS or str(p.get("security", "")).lower() == "true"


# TOGAF TRM service categories (Application Platform taxonomy) plus Communications Infrastructure.
# The TRM has no AI category, so the last entry is a local extension.
TRM_CATEGORIES = [
    "Data Interchange", "Data Management", "Graphics and Imaging", "International Operation",
    "Location and Directory", "Network", "Operating System", "Software Engineering",
    "Transaction Processing", "User Interface", "Security", "System and Network Management",
    "Communications Infrastructure", "AI Platform (extension)",
]
TRM_TYPES = {"Node", "Device", "SystemSoftware", "TechnologyService", "CommunicationNetwork"}
TRM_PROPS = ("trm_category", "building_block", "standard", "lifecycle", "owner")


def trm_gaps(ids):
    """One line per missing or invalid TOGAF property, listing the elements concerned."""
    missing, out = {}, []
    for e in ids.values():
        if e["type"] not in TRM_TYPES:
            continue
        p, nm = e.get("properties") or {}, e.get("name", e["id"])
        for k in TRM_PROPS:
            if str(p.get(k, "")).strip().upper() in ("", "TBD"):
                missing.setdefault(k, []).append(nm)
        cat, bb = p.get("trm_category"), p.get("building_block")
        if cat and cat != "TBD" and cat not in TRM_CATEGORIES:
            out.append(f"'{nm}' has unknown trm_category '{cat}'")
        if bb and bb not in ("ABB", "SBB", "TBD"):
            out.append(f"'{nm}' has building_block '{bb}'; use ABB or SBB")
    return out + [f"Technology elements with no '{k}' ({len(v)}): {', '.join(v)}" for k, v in missing.items()]


# ----------------------------------------------------------------------------- validation
def validate(model):
    errors, warnings = [], []
    ids = {}
    for i, e in enumerate(model.get("elements", [])):
        e["type"] = TYPE_ALIASES.get(e.get("type"), e.get("type"))
        eid, et = e.get("id"), e.get("type")
        if not eid:
            errors.append(f"element #{i} has no id")
            continue
        if eid in ids:
            errors.append(f"duplicate element id '{eid}'")
            continue
        if et not in TYPE_LAYER:
            errors.append(f"element '{eid}': unknown type '{et}'")
        if not e.get("name") and et not in JUNCTIONS:
            warnings.append(f"element '{eid}' has no name")
        ids[eid] = e
    rel_ids = set()
    for i, r in enumerate(model.get("relationships", [])):
        tag = f"rel #{i} {r.get('source')} -{r.get('type')}-> {r.get('target')}"
        rt = normalise_rel(r.get("type", ""))
        if rt is None:
            errors.append(f"{tag}: unknown relationship type")
            continue
        r["type"] = rt
        r.setdefault("id", f"r{i + 1}")
        if r["id"] in rel_ids or r["id"] in ids:
            errors.append(f"{tag}: duplicate id '{r['id']}'")
        rel_ids.add(r["id"])
        s, t = ids.get(r.get("source")), ids.get(r.get("target"))
        if s is None or t is None:
            errors.append(f"{tag}: dangling reference")
            continue
        st, tt = s["type"], t["type"]
        if st in JUNCTIONS or tt in JUNCTIONS or rt == "Association":
            continue
        sl, tl = TYPE_LAYER.get(st), TYPE_LAYER.get(tt)
        bad = lambda msg: errors.append(f"{tag}: {msg}")  # noqa: E731
        warn = lambda msg: warnings.append(f"{tag}: {msg}")  # noqa: E731
        if rt == "Access":
            if tt not in PASSIVE:
                bad(f"Access must target a passive element (object/data/artifact), not {tt}")
            if st in PASSIVE or st in MOTIVATION:
                bad(f"Access source must be behaviour or active structure, not {st}")
            if r.get("accessType") and r["accessType"] not in ACCESS_TYPES:
                bad(f"accessType must be one of {sorted(ACCESS_TYPES)}")
        elif rt == "Specialization":
            if st != tt:
                bad(f"Specialization requires the same type ({st} vs {tt})")
        elif rt == "Serving":
            if st in PASSIVE or tt in PASSIVE:
                bad("passive elements cannot serve or be served; use Access from the behaviour")
            elif st in MOTIVATION or tt in MOTIVATION:
                bad("use Realization/Influence/Association with motivation elements, not Serving")
            elif sl in STACK and tl in STACK and STACK[sl] > STACK[tl]:
                warn(f"Serving points down the stack ({sl} serves {tl}); lower layers normally serve higher")
        elif rt in ("Triggering", "Flow"):
            if {st, tt} & (PASSIVE | MOTIVATION):
                bad(f"{rt} connects behaviour (or active structure), not {st}/{tt}")
        elif rt == "Assignment":
            if st not in ACTIVE:
                bad(f"Assignment source must be active structure (actor/role/component/node/resource), not {st}")
            elif tt in MOTIVATION:
                bad("Assignment cannot target a motivation element")
            elif tt in PASSIVE and tt != "Artifact":
                warn(f"Assignment to passive {tt} is unusual; use Access")
        elif rt == "Realization":
            if tt in {"Driver", "Stakeholder", "Assessment"}:
                bad(f"{tt} cannot be realised; use Influence or Association")
            elif sl in STACK and tl in STACK and STACK[sl] > STACK[tl] and tl != "Strategy":
                warn(f"Realization from {sl} to lower layer {tl} is unusual")
        elif rt == "Influence":
            if st not in MOTIVATION and tt not in MOTIVATION:
                warn("Influence is normally used with motivation elements")
        elif rt in ("Composition", "Aggregation"):
            if st not in CONTAINERS and sl != tl and not (sl == "Strategy" or tl == "Strategy"):
                warn(f"{rt} across layers ({sl} -> {tl}) is unusual; consider Realization/Serving")
    return errors, warnings, ids


def completeness(model, ids):
    """Architecture completeness heuristics (warnings)."""
    out = []
    rels = [r for r in model.get("relationships", []) if r.get("source") in ids and r.get("target") in ids]
    inc, outg = {}, {}
    for r in rels:
        outg.setdefault(r["source"], []).append(r)
        inc.setdefault(r["target"], []).append(r)
    has_tech = any(TYPE_LAYER.get(e["type"]) == "Technology" for e in ids.values())
    for eid, e in ids.items():
        t, nm = e["type"], e.get("name", eid)
        i_types = {r["type"] for r in inc.get(eid, [])}
        o_types = {r["type"] for r in outg.get(eid, [])}
        if not inc.get(eid) and not outg.get(eid) and t not in {"Grouping", "Location"}:
            out.append(f"'{nm}' ({t}) is not connected to anything")
            continue
        if t == "Goal" and not (i_types & {"Influence", "Realization"}):
            out.append(f"Goal '{nm}' is not traced (no driver influences it, nothing realises it)")
        if t == "Capability" and "Realization" not in i_types:
            out.append(f"Capability '{nm}' is not realised by any process, function, component or resource")
        if t in ("Requirement", "Principle") and "Realization" not in i_types:
            out.append(f"{t} '{nm}' is not realised by any design element")
        if t in ("ApplicationService", "BusinessService", "TechnologyService") and \
                not (o_types & {"Serving", "Realization"}):
            out.append(f"{t} '{nm}' serves nothing")
        if t == "ApplicationComponent":
            if not (o_types & {"Realization", "Serving", "Assignment", "Flow", "Triggering"}) and \
                    not (i_types & {"Flow", "Triggering"}):
                out.append(f"Application component '{nm}' realises/serves nothing and receives no flows")
            if has_tech and not any(ids[r["source"]]["type"] in ("Node", "SystemSoftware", "Device",
                                                                  "TechnologyService", "Artifact")
                                    for r in inc.get(eid, [])):
                out.append(f"Application component '{nm}' is not deployed on / served by any technology")
        if t == "DataObject" and "Access" not in i_types and "Realization" not in o_types:
            out.append(f"Data object '{nm}' is not accessed by anything")
        p = e.get("properties") or {}
        if t in ("DataObject", "BusinessObject") and str(p.get("personal_data", "")).lower() == "true" \
                and not p.get("classification"):
            out.append(f"'{nm}' holds personal data but has no 'classification' property")
    ai = [e for e in ids.values() if is_ai(e)]
    if any(e.get("specialization") in ("AI Model", "Agent", "LLM Gateway") for e in ai):
        specs = {e.get("specialization") for e in ai}
        for e in ai:
            if e.get("specialization") in ("AI Model", "Agent", "LLM Gateway") and \
                    not (e.get("properties") or {}).get("risk_tier"):
                out.append(f"AI component '{e.get('name')}' has no 'risk_tier' property")
        if not specs & {"Evaluation Service", "Evaluation Set", "Eval Result"}:
            out.append("AI elements present but no evaluation (Evaluation Service / Evaluation Set) is modelled")
        if not specs & {"Guardrail"}:
            out.append("AI elements present but no Guardrail is modelled")
        tiers = {str((e.get("properties") or {}).get("risk_tier")) for e in ai}
        if tiers & {"1", "2"} and "HITL Reviewer" not in specs:
            out.append("AI risk tier 1/2 present but no «HITL Reviewer» role is modelled")
        if "Agent" in specs and not any(e["type"] == "Requirement" and "approv" in e.get("name", "").lower()
                                        for e in ids.values()):
            out.append("Agent present but no approval Requirement for state-changing tools is modelled")
    return out + trm_gaps(ids)


# ----------------------------------------------------------------------------- views
def _neighbours(sel, model):
    extra = set()
    for r in model.get("relationships", []):
        if r.get("source") in sel:
            extra.add(r.get("target"))
        if r.get("target") in sel:
            extra.add(r.get("source"))
    return sel | extra


def resolve_view(v, model, ids):
    if v.get("elements"):
        sel = {x for x in v["elements"] if x in ids}
    else:
        sel = set()
        for eid, e in ids.items():
            if v.get("layers") and TYPE_LAYER.get(e["type"]) in v["layers"]:
                sel.add(eid)
            if v.get("types") and e["type"] in v["types"]:
                sel.add(eid)
            if v.get("specializations") and e.get("specialization") in v["specializations"]:
                sel.add(eid)
            if v.get("ai") and is_ai(e):
                sel.add(eid)
            if v.get("security") and is_sec(e):
                sel.add(eid)
    if v.get("include_neighbours"):
        sel = {x for x in _neighbours(sel, model) if x in ids}
    return [eid for eid in ids if eid in sel]  # keep model order


AUTO_VIEWS = [
    {"name": "Motivation view", "viewpoint": "Motivation", "layers": ["Motivation"]},
    {"name": "Strategy and capability view", "viewpoint": "Capability Map", "layers": ["Strategy"],
     "types": ["Goal", "Outcome"]},
    {"name": "Business process cooperation view", "viewpoint": "Business Process Cooperation",
     "layers": ["Business"]},
    {"name": "Information structure view", "viewpoint": "Information Structure",
     "types": ["BusinessObject", "Contract", "Representation", "DataObject", "Artifact"]},
    {"name": "Application cooperation view", "viewpoint": "Application Cooperation", "layers": ["Application"]},
    {"name": "Technology and deployment view", "viewpoint": "Implementation and Deployment",
     "layers": ["Technology", "Physical"], "types": ["ApplicationComponent", "Location"],
     "require": ["Technology", "Physical"]},
    {"name": "Layered view", "viewpoint": "Layered",
     "types": ["BusinessActor", "BusinessRole", "BusinessProcess", "BusinessService", "ApplicationService",
               "ApplicationComponent", "ApplicationInterface", "TechnologyService", "Node", "SystemSoftware",
               "Device"]},
    {"name": "AI system view", "viewpoint": "Layered", "ai": True, "include_neighbours": True},
    {"name": "Security and compliance view", "viewpoint": "Layered", "security": True, "include_neighbours": True},
    {"name": "Implementation and migration view", "viewpoint": "Implementation and Migration",
     "layers": ["Implementation"], "types": ["Goal"], "require": ["Implementation"]},
]


def build_views(model, ids):
    views = []
    for v in model.get("views", []):
        views.append({**v, "members": resolve_view(v, model, ids)})
    if model.get("auto_views", True):
        user_names = {v.get("name") for v in views}
        for v in AUTO_VIEWS:
            if v["name"] in user_names:
                continue
            m = resolve_view(v, model, ids)
            if v.get("require") and not any(TYPE_LAYER[ids[x]["type"]] in v["require"] for x in m):
                continue
            if len(m) >= 2:
                views.append({**v, "members": m, "auto": True})
    for i, v in enumerate(views):
        v.setdefault("id", f"view-{i + 1}")
    return views


def layout(members, ids):
    """Layer bands top to bottom; sub-rows per element kind; wrap at PER_ROW."""
    pos, y = {}, Y0
    for layer in LAYER_ORDER:
        in_layer = [m for m in members if TYPE_LAYER.get(ids[m]["type"]) == layer]
        if not in_layer:
            continue
        rows = {}
        for m in in_layer:
            rows.setdefault(SUBROW.get(ids[m]["type"], 0), []).append(m)
        for key in sorted(rows):
            items = rows[key]
            for k, m in enumerate(items):
                col, line = k % PER_ROW, k // PER_ROW
                pos[m] = (X0 + col * (NODE_W + HGAP), y + line * (NODE_H + VGAP))
            y += ((len(items) - 1) // PER_ROW + 1) * (NODE_H + VGAP)
        y += BAND_GAP
    return pos


# ----------------------------------------------------------------------------- XML
def to_xml(model, ids, views):
    lang = 'xml:lang="en"'
    prop_keys = []
    for e in ids.values():
        keys = (["Specialization"] if e.get("specialization") else []) + list((e.get("properties") or {}))
        prop_keys += [k for k in keys if k not in prop_keys]
    pdef = {k: f"propid-{i + 1}" for i, k in enumerate(prop_keys)}
    rels = [r for r in model.get("relationships", []) if r.get("source") in ids and r.get("target") in ids]
    o = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<model xmlns="http://www.opengroup.org/xsd/archimate/3.0/"',
         '       xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"',
         '       xsi:schemaLocation="http://www.opengroup.org/xsd/archimate/3.0/ '
         'http://www.opengroup.org/xsd/archimate/3.1/archimate3_Diagram.xsd"',
         f'       identifier={quoteattr(_id(model.get("id", "model")))}>',
         f'  <name {lang}>{escape(model.get("name", "ArchiMate model"))}</name>']
    if model.get("documentation"):
        o.append(f'  <documentation {lang}>{escape(model["documentation"])}</documentation>')
    o.append("  <elements>")
    for e in ids.values():
        o.append(f'    <element identifier={quoteattr(_id(e["id"]))} xsi:type="{e["type"]}">')
        o.append(f'      <name {lang}>{escape(e.get("name", ""))}</name>')
        if e.get("documentation"):
            o.append(f'      <documentation {lang}>{escape(e["documentation"])}</documentation>')
        props = ({"Specialization": e["specialization"]} if e.get("specialization") else {})
        props.update(e.get("properties") or {})
        if props:
            o.append("      <properties>")
            for k, v in props.items():
                o.append(f'        <property propertyDefinitionRef="{pdef[k]}"><value {lang}>{escape(str(v))}'
                         f'</value></property>')
            o.append("      </properties>")
        o.append("    </element>")
    o.append("  </elements>")
    if rels:
        o.append("  <relationships>")
        for r in rels:
            a = (f'identifier={quoteattr(_id(r["id"], "rel-"))} source={quoteattr(_id(r["source"]))} '
                 f'target={quoteattr(_id(r["target"]))} xsi:type="{r["type"]}"')
            if r["type"] == "Access" and r.get("accessType"):
                a += f' accessType="{r["accessType"]}"'
            if r.get("name"):
                o += [f"    <relationship {a}>", f'      <name {lang}>{escape(r["name"])}</name>',
                      "    </relationship>"]
            else:
                o.append(f"    <relationship {a}/>")
        o.append("  </relationships>")
    if pdef:
        o.append("  <propertyDefinitions>")
        o += [f'    <propertyDefinition identifier="{pid}" type="string"><name {lang}>{escape(k)}</name>'
              f'</propertyDefinition>' for k, pid in pdef.items()]
        o.append("  </propertyDefinitions>")
    if views:
        o += ["  <views>", "    <diagrams>"]
        for v in views:
            vp = f' viewpoint="{v["viewpoint"]}"' if v.get("viewpoint") in VIEW_VIEWPOINTS else ""
            o.append(f'      <view identifier={quoteattr(_id(v["id"], "view-"))} xsi:type="Diagram"{vp}>')
            o.append(f'        <name {lang}>{escape(v["name"])}</name>')
            if v.get("documentation"):
                o.append(f'        <documentation {lang}>{escape(v["documentation"])}</documentation>')
            pos = layout(v["members"], ids)
            node_id = {m: _id(f'{v["id"]}-{m}', "n-") for m in v["members"]}
            for m in v["members"]:
                x, y = pos[m]
                r_, g_, b_ = FILL[TYPE_LAYER[ids[m]["type"]]]
                o.append(f'        <node identifier={quoteattr(node_id[m])} elementRef={quoteattr(_id(m))} '
                         f'xsi:type="Element" x="{x}" y="{y}" w="{NODE_W}" h="{NODE_H}">')
                o.append(f'          <style><fillColor r="{r_}" g="{g_}" b="{b_}"/>'
                         f'<lineColor r="92" g="92" b="92"/></style>')
                o.append("        </node>")
            mem = set(v["members"])
            for r in rels:
                if r["source"] in mem and r["target"] in mem and r["source"] != r["target"]:
                    o.append(f'        <connection identifier={quoteattr(_id(v["id"] + "-" + r["id"], "c-"))} '
                             f'relationshipRef={quoteattr(_id(r["id"], "rel-"))} xsi:type="Relationship" '
                             f'source={quoteattr(node_id[r["source"]])} target={quoteattr(node_id[r["target"]])}/>')
            o.append("      </view>")
        o += ["    </diagrams>", "  </views>"]
    o.append("</model>")
    return "\n".join(o) + "\n"


# ----------------------------------------------------------------------------- Mermaid / markdown
def _mid(raw):
    return "n_" + re.sub(r"[^A-Za-z0-9_]", "_", str(raw))


def _mt(s):
    return str(s).replace('"', "'").replace("<", "‹").replace(">", "›")


def to_mermaid(members, ids, rels):
    mem = set(members)
    o = ["flowchart TB"]
    by = {}
    for m in members:
        by.setdefault(TYPE_LAYER[ids[m]["type"]], []).append(m)
    for layer in LAYER_ORDER:
        if layer not in by:
            continue
        o.append(f'  subgraph L_{layer}["{layer}"]')
        for m in by[layer]:
            e = ids[m]
            spec = f"«{_mt(e['specialization'])}»<br/>" if e.get("specialization") else ""
            o.append(f'    {_mid(m)}["{spec}<b>{_mt(e.get("name", ""))}</b><br/><i>{e["type"]}</i>"]')
        o.append("  end")
    for r in rels:
        if r["source"] in mem and r["target"] in mem:
            verb = MERMAID_VERB[r["type"]]
            if r["type"] == "Access" and r.get("accessType") in ("Read", "Write", "ReadWrite"):
                verb = {"Read": "reads", "Write": "writes", "ReadWrite": "reads/writes"}[r["accessType"]]
            if r.get("name"):
                verb += f": {_mt(r['name'])}"
            arrow = {"Realization": "-.->", "Access": "-.->", "Influence": "-.->", "Triggering": "==>",
                     "Flow": "==>"}.get(r["type"], "-->")
            o.append(f'  {_mid(r["source"])} {arrow}|"{verb}"| {_mid(r["target"])}')
    for layer in LAYER_ORDER:
        if layer in by:
            o.append(f"  classDef c_{layer} {MERMAID_STYLE[layer]}")
            o.append(f"  class {','.join(_mid(m) for m in by[layer])} c_{layer}")
    return "\n".join(o)


def to_markdown(model, ids, views, errors, warnings, gaps):
    rels = [r for r in model.get("relationships", []) if r.get("source") in ids and r.get("target") in ids]
    L = [f"# ArchiMate views: {model.get('name', 'Model')}\n",
         f"{len(ids)} elements · {len(rels)} relationships · {len(views)} views. "
         "Import `model.xml` into Archi via *File > Import > Open Exchange XML Model*.\n"]
    counts = {}
    for e in ids.values():
        counts[TYPE_LAYER[e["type"]]] = counts.get(TYPE_LAYER[e["type"]], 0) + 1
    L.append("| Layer | Elements |\n|---|---|")
    L += [f"| {k} | {counts.get(k, 0)} |" for k in LAYER_ORDER if k != "Other" or counts.get(k)]
    L.append("")
    for v in views:
        L.append(f"## {v['name']}" + (f" ({v['viewpoint']} viewpoint)" if v.get("viewpoint") else ""))
        if v.get("documentation"):
            L.append(v["documentation"])
        L += ["", "```mermaid", to_mermaid(v["members"], ids, rels), "```", ""]
    L.append("## Element catalogue")
    L.append("| Id | Name | Type | Layer | Specialisation | Properties |\n|---|---|---|---|---|---|")
    for e in ids.values():
        props = "; ".join(f"{k}={v}" for k, v in (e.get("properties") or {}).items())
        L.append(f"| {e['id']} | {e.get('name', '')} | {e['type']} | {TYPE_LAYER[e['type']]} | "
                 f"{e.get('specialization', '')} | {props} |")
    L.append("\n## Validation")
    L += [f"- ERROR: {x}" for x in errors] or ["- No errors."]
    L += [f"- Warning: {x}" for x in warnings]
    L.append("\n## Completeness review")
    L += [f"- {x}" for x in gaps] or ["- No completeness gaps found."]
    return "\n".join(L) + "\n"


# ----------------------------------------------------------------------------- CLI
def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("input", nargs="?", help="model JSON")
    p.add_argument("--out", help="output directory for model.xml and architecture-views.md")
    p.add_argument("--check", action="store_true", help="validate and review completeness only")
    p.add_argument("--example", action="store_true", help="print the full worked example model")
    p.add_argument("--pattern", help="print a starter model for an application archetype")
    p.add_argument("--name", default=None, help="system name used with --pattern")
    p.add_argument("--list-patterns", action="store_true")
    a = p.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import archimate_patterns as pats  # noqa: E402
    if a.list_patterns:
        for k, (desc, _) in pats.PATTERNS.items():
            print(f"{k:22} {desc}")
        return 0
    if a.example:
        print(json.dumps(pats.EXAMPLE, indent=2, ensure_ascii=False))
        return 0
    if a.pattern:
        if a.pattern not in pats.PATTERNS:
            print(f"unknown pattern '{a.pattern}'; use --list-patterns", file=sys.stderr)
            return 2
        print(json.dumps(pats.build(a.pattern, a.name), indent=2, ensure_ascii=False))
        return 0
    if not a.input:
        p.print_usage(sys.stderr)
        return 2
    with open(a.input, encoding="utf-8") as fh:
        model = json.load(fh)
    errors, warnings, ids = validate(model)
    gaps = completeness(model, ids) if not errors else []
    print(f"Model: {model.get('name', '?')} - {len(ids)} elements, {len(model.get('relationships', []))} relationships")
    for x in errors:
        print(f"ERROR    {x}")
    for x in warnings:
        print(f"WARNING  {x}")
    for x in gaps:
        print(f"GAP      {x}")
    if errors:
        print(f"{len(errors)} error(s); nothing written. Fix and re-run.")
        return 1
    print(f"Valid: {len(warnings)} warning(s), {len(gaps)} completeness gap(s).")
    if a.check:
        return 0
    views = build_views(model, ids)
    out = a.out or "."
    os.makedirs(out, exist_ok=True)
    xml_path, md_path = os.path.join(out, "model.xml"), os.path.join(out, "architecture-views.md")
    with open(xml_path, "w", encoding="utf-8") as fh:
        fh.write(to_xml(model, ids, views))
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write(to_markdown(model, ids, views, errors, warnings, gaps))
    print(f"Views: {', '.join(v['name'] + ' (' + str(len(v['members'])) + ')' for v in views)}")
    print(f"Wrote {xml_path}\nWrote {md_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
