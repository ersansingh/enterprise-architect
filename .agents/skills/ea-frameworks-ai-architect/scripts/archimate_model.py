#!/usr/bin/env python3
"""Build an ArchiMate 3.x model from simple JSON and export it.

Outputs:
  * Open Group ArchiMate Model Exchange File Format XML (elements, relationships,
    properties; no diagrams) - import into Archi (File > Import > Open Exchange
    XML Model), BiZZdesign, Sparx EA and other compliant tools.
  * A Mermaid flowchart grouped by layer, for markdown documents.
  * A validation report: unknown types, duplicate / dangling ids (errors), and
    common semantic slips such as Access to a non-passive element or Serving
    that points "up the stack" (warnings).

Standard library only.

Usage:
    python scripts/archimate_model.py --example > model.json
    python scripts/archimate_model.py model.json --xml model.xml --mermaid model.mmd
    python scripts/archimate_model.py model.json --check     # validate only

Input JSON:
{
  "name": "Model name",
  "elements": [
    {"id": "gw", "type": "ApplicationComponent", "name": "Claims AI gateway",
     "specialization": "LLM Gateway", "documentation": "...", "properties": {"risk_tier": "1"}}
  ],
  "relationships": [
    {"source": "gw", "target": "svc", "type": "Realization", "name": "optional"},
    {"source": "proc", "target": "obj", "type": "Access", "accessType": "Read"}
  ]
}
Exit code: 0 ok, 1 validation errors, 2 usage error.
"""
import argparse
import json
import re
import sys
from xml.sax.saxutils import escape, quoteattr

LAYERS = {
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
    "Motivation": ["Stakeholder", "Driver", "Assessment", "Goal", "Outcome", "Principle",
                   "Requirement", "Constraint", "Meaning", "Value"],
    "Implementation": ["WorkPackage", "Deliverable", "ImplementationEvent", "Plateau", "Gap"],
    "Other": ["Grouping", "Location", "Junction"],
}
TYPE_LAYER = {t: layer for layer, ts in LAYERS.items() for t in ts}
RELATIONSHIPS = ["Composition", "Aggregation", "Assignment", "Realization", "Serving", "Access",
                 "Influence", "Triggering", "Flow", "Specialization", "Association"]
REL_ALIASES = {"realisation": "Realization", "realizes": "Realization", "realises": "Realization",
               "serves": "Serving", "used_by": "Serving", "accesses": "Access",
               "triggers": "Triggering", "flows": "Flow", "assigned": "Assignment",
               "specialisation": "Specialization", "composed_of": "Composition",
               "aggregates": "Aggregation", "influences": "Influence", "associated": "Association"}
ACCESS_TYPES = {"Access", "Read", "Write", "ReadWrite"}

PASSIVE = {"BusinessObject", "Contract", "Representation", "DataObject", "Artifact", "Material"}
EVENTS = {"BusinessEvent", "ApplicationEvent", "TechnologyEvent", "ImplementationEvent"}
BEHAVIOUR = {t for t in TYPE_LAYER if any(k in t for k in ("Process", "Function", "Interaction",
                                                           "Service"))} | EVENTS | {
    "ValueStream", "CourseOfAction", "Capability", "WorkPackage"}
ACTIVE = {"BusinessActor", "BusinessRole", "BusinessCollaboration", "BusinessInterface",
          "ApplicationComponent", "ApplicationCollaboration", "ApplicationInterface",
          "Node", "Device", "SystemSoftware", "TechnologyCollaboration", "TechnologyInterface",
          "Path", "CommunicationNetwork", "Equipment", "Facility", "DistributionNetwork", "Resource"}
STACK = {"Physical": 0, "Technology": 1, "Application": 2, "Business": 3, "Strategy": 4}

MERMAID_STYLE = {
    "Strategy": "fill:#f5deaa,stroke:#8a6d3b,color:#000",
    "Business": "fill:#ffffb5,stroke:#8a8a00,color:#000",
    "Application": "fill:#b5ffff,stroke:#00808a,color:#000",
    "Technology": "fill:#c9e7b7,stroke:#3c763d,color:#000",
    "Physical": "fill:#c9e7b7,stroke:#3c763d,color:#000",
    "Motivation": "fill:#ccccff,stroke:#4b4b9a,color:#000",
    "Implementation": "fill:#ffe0e0,stroke:#a94442,color:#000",
    "Other": "fill:#eeeeee,stroke:#666,color:#000",
}
MERMAID_VERB = {"Serving": "serves", "Realization": "realises", "Assignment": "assigned to",
                "Access": "accesses", "Triggering": "triggers", "Flow": "flow", "Composition": "composed of",
                "Aggregation": "aggregates", "Influence": "influences", "Specialization": "specialises",
                "Association": "associated"}

EXAMPLE = {
    "name": "Asterra GenAI claims triage - target (T2 Recommend)",
    "elements": [
        {"id": "drv_backlog", "type": "Driver", "name": "Claims intake backlog"},
        {"id": "goal_cycle", "type": "Goal", "name": "Cut intake handling time 40%"},
        {"id": "con_euai", "type": "Constraint", "name": "EU AI Act and GDPR obligations",
         "specialization": "Regulation"},
        {"id": "req_hitl", "type": "Requirement", "name": "Humans decide fraud referral and severity",
         "specialization": "AI Requirement"},
        {"id": "cap_claims", "type": "Capability", "name": "Claims assessment",
         "properties": {"ai_augmented": "true"}},
        {"id": "bp_triage", "type": "BusinessProcess", "name": "Triage claim"},
        {"id": "bp_confirm", "type": "BusinessProcess", "name": "Confirm triage"},
        {"id": "br_handler", "type": "BusinessRole", "name": "Claims handler", "specialization": "HITL Reviewer"},
        {"id": "bo_decision", "type": "BusinessObject", "name": "Triage recommendation",
         "specialization": "AI Decision"},
        {"id": "as_triage", "type": "ApplicationService", "name": "Claim triage service"},
        {"id": "ac_gateway", "type": "ApplicationComponent", "name": "Claims AI gateway",
         "specialization": "LLM Gateway", "properties": {"risk_tier": "1"}},
        {"id": "af_pii", "type": "ApplicationFunction", "name": "PII redaction", "specialization": "Guardrail"},
        {"id": "ac_eval", "type": "ApplicationComponent", "name": "Triage evaluation harness",
         "specialization": "Evaluation Service"},
        {"id": "do_index", "type": "DataObject", "name": "Policy wording index", "specialization": "Embedding Index"},
        {"id": "do_golden", "type": "DataObject", "name": "Claims golden set v1", "specialization": "Evaluation Set"},
        {"id": "ac_claims", "type": "ApplicationComponent", "name": "Claims system"},
        {"id": "ts_llm", "type": "TechnologyService", "name": "In-region LLM API", "specialization": "Model Provider"},
        {"id": "nd_platform", "type": "Node", "name": "Cloud container platform"},
    ],
    "relationships": [
        {"source": "drv_backlog", "target": "goal_cycle", "type": "Influence"},
        {"source": "req_hitl", "target": "goal_cycle", "type": "Influence"},
        {"source": "con_euai", "target": "req_hitl", "type": "Influence"},
        {"source": "bp_triage", "target": "cap_claims", "type": "Realization"},
        {"source": "bp_triage", "target": "bp_confirm", "type": "Triggering"},
        {"source": "br_handler", "target": "bp_confirm", "type": "Assignment"},
        {"source": "bp_confirm", "target": "req_hitl", "type": "Realization"},
        {"source": "bp_triage", "target": "bo_decision", "type": "Access", "accessType": "Write"},
        {"source": "as_triage", "target": "bp_triage", "type": "Serving"},
        {"source": "ac_gateway", "target": "as_triage", "type": "Realization"},
        {"source": "ac_gateway", "target": "af_pii", "type": "Assignment"},
        {"source": "ac_gateway", "target": "do_index", "type": "Access", "accessType": "Read"},
        {"source": "ac_eval", "target": "do_golden", "type": "Access", "accessType": "Read"},
        {"source": "ac_eval", "target": "ac_gateway", "type": "Serving", "name": "release eval gate"},
        {"source": "ac_claims", "target": "ac_gateway", "type": "Flow", "name": "claim documents"},
        {"source": "ts_llm", "target": "ac_gateway", "type": "Serving"},
        {"source": "nd_platform", "target": "ac_gateway", "type": "Serving"},
        {"source": "nd_platform", "target": "ac_claims", "type": "Serving"},
    ],
}


def _ncname(raw, prefix):
    s = re.sub(r"[^A-Za-z0-9_.-]", "_", str(raw))
    return f"{prefix}{s}"


def normalise_rel(t):
    if t in RELATIONSHIPS:
        return t
    key = str(t).strip().lower().replace(" ", "_").replace("-", "_")
    for r in RELATIONSHIPS:
        if r.lower() == key or r.lower() + "relationship" == key.replace("_", ""):
            return r
    return REL_ALIASES.get(key)


def validate(model):
    errors, warnings = [], []
    elements = model.get("elements", [])
    rels = model.get("relationships", [])
    ids = {}
    for i, e in enumerate(elements):
        eid, etype = e.get("id"), e.get("type")
        if not eid:
            errors.append(f"element #{i} has no id")
            continue
        if eid in ids:
            errors.append(f"duplicate element id '{eid}' (first definition kept for checks)")
            continue
        if etype not in TYPE_LAYER:
            errors.append(f"element '{eid}': unknown type '{etype}'")
        if not e.get("name") and etype != "Junction":
            warnings.append(f"element '{eid}' has no name")
        ids[eid] = e

    connected = set()
    for i, r in enumerate(rels):
        tag = f"relationship #{i} ({r.get('source')} -> {r.get('target')})"
        rtype = normalise_rel(r.get("type", ""))
        if rtype is None:
            errors.append(f"{tag}: unknown type '{r.get('type')}'")
            continue
        r["type"] = rtype
        s, t = ids.get(r.get("source")), ids.get(r.get("target"))
        if s is None or t is None:
            errors.append(f"{tag}: dangling reference")
            continue
        connected.update([r["source"], r["target"]])
        st, tt = s.get("type"), t.get("type")
        sl, tl = TYPE_LAYER.get(st), TYPE_LAYER.get(tt)
        if rtype == "Access":
            if tt not in PASSIVE:
                warnings.append(f"{tag}: Access should target a passive element (object/data/artifact), not {tt}")
            if st in PASSIVE:
                warnings.append(f"{tag}: Access source should be behaviour or active structure, not {st}")
            at = r.get("accessType")
            if at and at not in ACCESS_TYPES:
                errors.append(f"{tag}: accessType must be one of {sorted(ACCESS_TYPES)}")
        elif rtype == "Assignment":
            if st not in ACTIVE:
                warnings.append(f"{tag}: Assignment source is usually active structure (actor/role/component/node), not {st}")
        elif rtype in ("Triggering", "Flow"):
            for side, typ in (("source", st), ("target", tt)):
                if typ not in BEHAVIOUR and typ not in ACTIVE and typ != "Junction":
                    warnings.append(f"{tag}: {rtype} {side} should be behaviour (or active structure), not {typ}")
        elif rtype == "Serving":
            if sl in STACK and tl in STACK and STACK[sl] > STACK[tl]:
                warnings.append(f"{tag}: Serving points down the stack ({sl} serves {tl}); "
                                "lower layers normally serve higher ones")
            if tl == "Motivation" or sl == "Motivation":
                warnings.append(f"{tag}: use Influence/Realization/Association with motivation elements, not Serving")
            if st in PASSIVE:
                warnings.append(f"{tag}: passive element {st} cannot serve; use Access from the behaviour instead")
        elif rtype == "Realization":
            if sl in STACK and tl in STACK and STACK[sl] > STACK[tl] and tl != "Strategy":
                warnings.append(f"{tag}: Realization from {sl} to lower layer {tl} is unusual")
        elif rtype in ("Composition", "Aggregation", "Specialization"):
            if rtype == "Specialization" and st != tt:
                errors.append(f"{tag}: Specialization requires the same element type ({st} vs {tt})")
    for eid, e in ids.items():
        if eid not in connected and e.get("type") not in ("Grouping", "Location"):
            warnings.append(f"element '{eid}' ({e.get('name')}) is not connected to anything")
    return errors, warnings


def to_xml(model):
    elements, rels = model.get("elements", []), model.get("relationships", [])
    prop_keys = []
    for e in elements:
        keys = (["Specialization"] if e.get("specialization") else []) + list((e.get("properties") or {}).keys())
        for k in keys:
            if k not in prop_keys:
                prop_keys.append(k)
    pdef = {k: f"pd-{i + 1}" for i, k in enumerate(prop_keys)}
    lang = 'xml:lang="en"'
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<model xmlns="http://www.opengroup.org/xsd/archimate/3.0/"',
           '       xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"',
           '       xsi:schemaLocation="http://www.opengroup.org/xsd/archimate/3.0/ '
           'http://www.opengroup.org/xsd/archimate/3.1/archimate3_Model.xsd"',
           f'       identifier={quoteattr(_ncname(model.get("id", "model"), "id-"))}>',
           f'  <name {lang}>{escape(model.get("name", "ArchiMate model"))}</name>']
    if model.get("documentation"):
        out.append(f'  <documentation {lang}>{escape(model["documentation"])}</documentation>')
    out.append("  <elements>")
    for e in elements:
        out.append(f'    <element identifier={quoteattr(_ncname(e["id"], "id-"))} xsi:type="{e["type"]}">')
        out.append(f'      <name {lang}>{escape(e.get("name", ""))}</name>')
        if e.get("documentation"):
            out.append(f'      <documentation {lang}>{escape(e["documentation"])}</documentation>')
        props = {}
        if e.get("specialization"):
            props["Specialization"] = e["specialization"]
        props.update(e.get("properties") or {})
        if props:
            out.append("      <properties>")
            for k, v in props.items():
                out.append(f'        <property propertyDefinitionRef="{pdef[k]}"><value {lang}>'
                           f'{escape(str(v))}</value></property>')
            out.append("      </properties>")
        out.append("    </element>")
    out.append("  </elements>")
    if rels:
        out.append("  <relationships>")
        for i, r in enumerate(rels):
            rid = _ncname(r.get("id", f"rel-{i + 1}"), "id-")
            attrs = (f'identifier={quoteattr(rid)} source={quoteattr(_ncname(r["source"], "id-"))} '
                     f'target={quoteattr(_ncname(r["target"], "id-"))} xsi:type="{r["type"]}"')
            if r["type"] == "Access" and r.get("accessType"):
                attrs += f' accessType="{r["accessType"]}"'
            if r.get("name"):
                out.append(f"    <relationship {attrs}>")
                out.append(f'      <name {lang}>{escape(r["name"])}</name>')
                out.append("    </relationship>")
            else:
                out.append(f"    <relationship {attrs}/>")
        out.append("  </relationships>")
    if pdef:
        out.append("  <propertyDefinitions>")
        for k, pid in pdef.items():
            out.append(f'    <propertyDefinition identifier="{pid}" type="string">'
                       f'<name {lang}>{escape(k)}</name></propertyDefinition>')
        out.append("  </propertyDefinitions>")
    out.append("</model>")
    return "\n".join(out) + "\n"


def _mid(raw):
    return "n_" + re.sub(r"[^A-Za-z0-9_]", "_", str(raw))


def _mtext(s):
    return str(s).replace('"', "'").replace("<", "‹").replace(">", "›")


def to_mermaid(model):
    by_layer = {}
    for e in model.get("elements", []):
        by_layer.setdefault(TYPE_LAYER.get(e.get("type"), "Other"), []).append(e)
    out = ["flowchart TB"]
    order = ["Motivation", "Strategy", "Business", "Application", "Technology", "Physical", "Implementation", "Other"]
    for layer in order:
        if layer not in by_layer:
            continue
        out.append(f'  subgraph L_{layer}["{layer}"]')
        for e in by_layer[layer]:
            spec = f"«{_mtext(e['specialization'])}»<br/>" if e.get("specialization") else ""
            out.append(f'    {_mid(e["id"])}["{spec}<b>{_mtext(e.get("name", ""))}</b><br/><i>{e["type"]}</i>"]')
        out.append("  end")
    for r in model.get("relationships", []):
        verb = MERMAID_VERB.get(r["type"], r["type"])
        if r["type"] == "Access" and r.get("accessType") in ("Read", "Write", "ReadWrite"):
            verb = {"Read": "reads", "Write": "writes", "ReadWrite": "reads/writes"}[r["accessType"]]
        if r.get("name"):
            verb += f": {_mtext(r['name'])}"
        arrow = {"Realization": "-.->", "Access": "-.->", "Influence": "-.->",
                 "Triggering": "==>", "Flow": "==>"}.get(r["type"], "-->")
        out.append(f'  {_mid(r["source"])} {arrow}|"{verb}"| {_mid(r["target"])}')
    for layer in order:
        if layer in by_layer:
            out.append(f"  classDef c_{layer} {MERMAID_STYLE[layer]}")
            out.append(f"  class {','.join(_mid(e['id']) for e in by_layer[layer])} c_{layer}")
    return "\n".join(out) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("input", nargs="?", help="model JSON")
    p.add_argument("--xml", help="write Open Exchange XML to this path")
    p.add_argument("--mermaid", help="write Mermaid flowchart to this path")
    p.add_argument("--check", action="store_true", help="validate only")
    p.add_argument("--example", action="store_true", help="print an example model JSON and exit")
    a = p.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    if a.example:
        print(json.dumps(EXAMPLE, indent=2))
        return 0
    if not a.input:
        p.print_usage(sys.stderr)
        return 2
    with open(a.input, encoding="utf-8") as fh:
        model = json.load(fh)
    errors, warnings = validate(model)
    n_el, n_rel = len(model.get("elements", [])), len(model.get("relationships", []))
    print(f"Model: {model.get('name', '?')} - {n_el} elements, {n_rel} relationships")
    for e in errors:
        print(f"ERROR   {e}")
    for w in warnings:
        print(f"WARNING {w}")
    if errors:
        print(f"{len(errors)} error(s); no files written.")
        return 1
    print(f"Valid ({len(warnings)} warning(s)).")
    if a.check:
        return 0
    if a.xml:
        with open(a.xml, "w", encoding="utf-8") as fh:
            fh.write(to_xml(model))
        print(f"Wrote {a.xml}")
    if a.mermaid:
        with open(a.mermaid, "w", encoding="utf-8") as fh:
            fh.write(to_mermaid(model))
        print(f"Wrote {a.mermaid}")
    if not a.xml and not a.mermaid:
        print(to_mermaid(model))
    return 0


if __name__ == "__main__":
    sys.exit(main())
