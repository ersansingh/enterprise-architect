"""Builds the AI ecosystem framework mapping PDF. Edit the tables here and re-run (needs reportlab)."""
import os
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, PageBreak, PageTemplate, Paragraph, Spacer, Table,
                                TableStyle, CondPageBreak)
from reportlab.platypus.tableofcontents import TableOfContents

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ai-ecosystem-framework-mapping.pdf")

# Short codes used in the component table
ROWS = ["Executive", "Business Mgmt", "Architect", "Engineer", "Technician", "Enterprise"]
COLS = ["What", "How", "Where", "Who", "When", "Why"]
T_GOV, T_RUN, T_INF, T_STK, NA = ("AI governance", "Runtime inspection and enforcement",
                                  "Information governance", "Infrastructure and stack", "-")
DM, OS, SEC, AI = "Data Management", "Operating System", "Security", "AI Platform (ext.)"
SMS, DI, UI, SE, NET = ("System and Network Management", "Data Interchange", "User Interface",
                        "Software Engineering", "Network")

# group, name, description, ADM phases, TRM category, (Zachman row, column), FEAF model and category,
# Gartner TRiSM layer, Gartner maturity pillar, ArchiMate element
G = []
def g(name, rows):
    G.append((name, rows))

g("Strategy and value", [
 ("AI strategy and ambition", "Where AI will and will not be used; investment thesis", "Prelim, A", "-", (0,5), "PRM: Goals (agency strategic goal)", NA, "Strategy", "Goal, Driver"),
 ("AI use-case portfolio", "Intake, inventory and prioritisation of use cases", "A, E", "-", (0,0), "BRM: business functions and services", T_GOV, "AI product and value", "Capability, Course of action"),
 ("Value and KPI framework", "Baseline, target KPIs, unit cost, kill criteria", "A, F, H", "-", (1,5), "PRM: measurement area and category", NA, "AI product and value", "Outcome, Value"),
 ("AI principles and policy", "Principles, acceptable use, risk appetite", "Prelim", "-", (0,5), "SRM: Purpose", T_GOV, "Governance", "Principle, Constraint"),
])
g("People and operating model", [
 ("Accountable owners and decision rights", "Named owner per AI system; RACI for AI-influenced decisions", "Prelim, B", "-", (0,3), "BRM: business functions", T_GOV, "Operating model", "Business role"),
 ("Human-in-the-loop review", "People who approve, correct or override AI output", "B, G", "-", (1,3), "BRM: services", T_RUN, "Operating model", "Business role, Business process"),
 ("AI skills, literacy and change", "Training, adoption, new roles", "B, F", "-", (0,3), "PRM: measurement area and category", NA, "Culture", "Capability, Work package"),
 ("AI centre of excellence", "Shared platform, standards and enablement team", "Prelim, G", "-", (1,3), "BRM: support services", T_GOV, "Operating model", "Business collaboration"),
])
g("Data and knowledge", [
 ("Source systems and data", "Systems of record feeding AI", "C", DM, (2,0), "DRM: Mission and Enterprise Support Data", T_INF, "Data", "Application component, Data object"),
 ("Ingestion and data pipelines", "Batch, change capture and streaming into AI stores", "C, D", DI, (3,1), "ARM: Middleware", T_INF, "Data", "Application component"),
 ("Data catalogue, lineage and quality", "Ownership, classification, provenance, quality rules", "C", DM, (1,0), "DRM: taxonomy (domain, subject, topic)", T_INF, "Data", "Data object, Application component"),
 ("Training and evaluation datasets", "Versioned training data and golden sets, kept separate", "C, G", DM, (4,0), "DRM: Resources Data (contents)", T_INF, "Data", "Data object"),
 ("Knowledge corpus and embedding index", "Documents, chunks, metadata, vectors with access control", "C", DM, (3,0), "DRM: Resources Data (contents)", T_INF, "Data", "Data object"),
 ("Feature store", "Reusable features for training and inference", "C, D", DM, (3,0), "ARM: Data Management", T_INF, "Data", "System software"),
])
g("Models and development", [
 ("Foundation and predictive models", "LLMs, ML models, embedding and reranking models", "C, D", AI, (2,1), "ARM: application components", T_GOV, "Engineering", "Application component"),
 ("Model weights and artefacts", "Signed, pinned weights and adapters", "D, G", AI, (4,0), "ARM: application components", T_STK, "Engineering", "Artifact"),
 ("Model registry and model cards", "Versions, approvals, limitations, lineage", "D, G", AI, (4,0), "ARM: Development Environment and Tools", T_GOV, "Governance", "System software, Representation"),
 ("Experimentation and fine-tuning", "Notebooks, training runs, experiment tracking", "D", SE, (3,1), "ARM: Development Environment and Tools", T_STK, "Engineering", "Application component"),
 ("Prompt and policy registry", "Versioned prompts, system instructions, rules", "C, G", AI, (4,5), "ARM: Development Environment and Tools", T_GOV, "Engineering", "Data object, Artifact"),
 ("MLOps / LLMOps pipeline", "Build, test, release and rollback of AI assets", "D, G", SE, (4,1), "ARM: Development Environment and Tools", T_STK, "Engineering", "Application process"),
])
g("Orchestration and applications", [
 ("LLM gateway", "Single controlled access to models: routing, quotas, logging", "C, D", AI, (2,2), "ARM: Middleware", T_RUN, "Engineering", "Application component"),
 ("RAG orchestrator and retrieval", "Permission-aware retrieval, reranking, grounding", "C", AI, (2,1), "ARM: Knowledge Discovery and Management", T_RUN, "Engineering", "Application component, Application function"),
 ("AI agents", "Plan-and-act loops with bounded autonomy", "C, E", AI, (2,1), "ARM: Process Automation and Management", T_RUN, "Engineering", "Application component, Application process"),
 ("Agent tools and integration", "Governed APIs that agents and apps may call", "C, D", DI, (3,1), "ARM: application interfaces", T_RUN, "Engineering", "Application service, Application interface"),
 ("User experience and copilots", "Chat, copilots, review workbenches, explanations", "B, C", UI, (2,3), "ARM: Web Access", NA, "AI product and value", "Application component, Business interface"),
 ("Deterministic fallback", "Rules or manual path when AI is unavailable or unsure", "C, G", AI, (3,4), "ARM: Process Automation and Management", T_RUN, "Engineering", "Application process"),
])
g("Trust, risk and security", [
 ("AI risk tiering and register", "Classification of every AI system; register entry", "Prelim, A, H", "-", (1,5), "SRM: Risk", T_GOV, "Governance", "Assessment, Requirement"),
 ("Regulatory compliance", "EU AI Act, GDPR, sector rules, NIST AI RMF, ISO 42001", "Prelim, A, G", "-", (0,4), "SRM: Controls (compliance)", T_GOV, "Governance", "Constraint, Driver"),
 ("Guardrails", "Input and output checks, injection and PII filtering", "C, D", SEC, (3,5), "SRM: Controls; ARM: Security Controls", T_RUN, "Governance", "Application function"),
 ("Evaluation and red teaming", "Accuracy, groundedness, fairness, adversarial tests", "A, G", AI, (4,5), "PRM: measurement category (quality)", T_GOV, "Engineering", "Application component, Assessment"),
 ("Identity and access for users and agents", "SSO, MFA, workload identity, least privilege", "C, D", SEC, (4,3), "SRM: Controls; ARM: Security Controls", T_STK, "Governance", "Application component, Application service"),
 ("Data protection and privacy", "Classification, encryption, residency, erasure", "C, D", SEC, (3,0), "SRM: Controls", T_INF, "Data", "Requirement, Technology service"),
 ("Audit, logging and traceability", "Who asked what, which model and sources, what answer", "G", SEC, (5,0), "SRM: Controls", T_RUN, "Governance", "Data object"),
])
g("Platform and operations", [
 ("Compute and accelerators", "GPU and CPU pools, capacity and quota", "D", AI, (3,2), "IRM: Platform (hardware)", T_STK, "Engineering", "Node, Device"),
 ("Containers and serving runtime", "Kubernetes, inference servers, autoscaling", "D", OS, (3,2), "IRM: Platform (virtualization, operating system)", T_STK, "Engineering", "Node, System software"),
 ("Vector, search and database engines", "Stores behind retrieval, features and records", "D", DM, (3,0), "ARM: Data Management", T_STK, "Data", "System software"),
 ("Network, landing zone and locations", "Regions, private endpoints, data residency", "D", NET, (2,2), "IRM: Network, Facility", T_STK, "Engineering", "Communication network, Location"),
 ("External model providers", "Model APIs and their contractual terms", "D, E", AI, (1,2), "ARM: application interfaces", T_GOV, "Governance", "Technology service"),
 ("AI observability and FinOps", "Quality, drift, latency, tokens and cost", "G, H", SMS, (5,4), "PRM: measurement category (technology)", T_RUN, "Engineering", "Technology service"),
 ("Incident, change and retirement", "Drift and incident response, kill switch, decommissioning", "H", SMS, (5,4), "SRM: Risk", T_GOV, "Operating model", "Business process, Implementation event"),
])

C = []
for gi, (gname, rows) in enumerate(G, 1):
    for i, r in enumerate(rows, 1):
        C.append((f"{gi}.{i}", gname) + r)

# ------------------------------------------------------------------ styles and helpers
ss = getSampleStyleSheet()
NAVY, PALE, GRID = colors.HexColor("#14365c"), colors.HexColor("#eef2f7"), colors.HexColor("#aab4c2")
H1 = ParagraphStyle("H1", parent=ss["Heading1"], textColor=NAVY, fontSize=16, spaceAfter=6)
H2 = ParagraphStyle("H2", parent=ss["Heading2"], textColor=NAVY, fontSize=12, spaceBefore=8)
BODY = ParagraphStyle("body", parent=ss["BodyText"], fontSize=9, leading=12)
CELL = ParagraphStyle("cell", parent=BODY, fontSize=7.4, leading=9)
HEAD = ParagraphStyle("head", parent=CELL, textColor=colors.white, fontName="Helvetica-Bold")
W = landscape(A4)[0] - 28 * mm

def P(t, s=BODY):
    return Paragraph(escape(t), s)

def table(head, rows, widths, first_col=False):
    data = [[P(h, HEAD) for h in head]] + [[c if isinstance(c, Paragraph) else P(str(c), CELL) for c in r] for r in rows]
    t = Table(data, colWidths=[W * w / sum(widths) for w in widths], repeatRows=1)
    st = [("BACKGROUND", (0,0), (-1,0), NAVY), ("GRID", (0,0), (-1,-1), .4, GRID), ("VALIGN", (0,0), (-1,-1), "TOP"),
          ("LEFTPADDING", (0,0), (-1,-1), 3), ("RIGHTPADDING", (0,0), (-1,-1), 3),
          ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, PALE])]
    if first_col:
        st.append(("BACKGROUND", (0,1), (0,-1), colors.HexColor("#d9e2ee")))
    t.setStyle(TableStyle(st))
    return t

def ids(pred):
    return ", ".join(f"{c[0]} {c[2]}" for c in C if pred(c)) or "-"

class Doc(BaseDocTemplate):
    def afterFlowable(self, f):
        if isinstance(f, Paragraph) and f.style.name == "H1":
            key = f"s{self.seq.nextf('sec')}"
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(f.getPlainText(), key, 0)
            self.notify("TOCEntry", (0, f.getPlainText(), self.page, key))

def footer(cv, doc):
    cv.setFont("Helvetica", 7.5); cv.setFillColor(colors.grey)
    cv.drawString(14*mm, 8*mm, "AI ecosystem mapping: TOGAF, Zachman, FEAF v2, Gartner")
    cv.drawRightString(landscape(A4)[0]-14*mm, 8*mm, f"Page {doc.page}")

s = []
def h1(t, new=True):
    if new: s.append(PageBreak())
    s.append(Paragraph(t, H1))
def h2(t):
    s.append(CondPageBreak(40*mm)); s.append(Paragraph(t, H2))
def para(t):
    s.append(P(t)); s.append(Spacer(1, 4))

# ------------------------------------------------------------------ cover
s += [Spacer(1, 30*mm), Paragraph("AI Ecosystem Framework Mapping", ParagraphStyle("t", parent=H1, fontSize=30, leading=36)),
      Paragraph("TOGAF 10 &middot; Zachman &middot; FEAF v2 &middot; Gartner", ParagraphStyle("st", parent=H2, fontSize=16)),
      Spacer(1, 8*mm)]
para(f"{len(C)} AI ecosystem components in {len(G)} groups, each mapped to all four frameworks and to an ArchiMate element. Version 1.0, 26 December 2026.")
s.append(Spacer(1, 8*mm))
para("Status: this is a practitioner mapping for architecture work. None of The Open Group, Zachman International, the US OMB or Gartner publishes or endorses it. Component assignments are judgements: tailor and confirm them for your organisation.")
s.append(Spacer(1, 6*mm))
toc = TableOfContents(); toc.levelStyles = [ParagraphStyle("toc", parent=BODY, fontSize=10, leading=15)]
s += [PageBreak(), Paragraph("Contents", ParagraphStyle("contents", parent=H1)), toc]

# 1
h1("1. How to use the four frameworks together")
s.append(table(["Framework", "What it is", "Question it answers for AI", "Use it for", "What it does not do"], [
 ["TOGAF 10", "Architecture method (ADM) with content framework and reference models", "How do we design, deliver and govern AI change?", "Phasing, deliverables, gates, building blocks", "No AI-specific content as used here; the overlay is added"],
 ["Zachman", "Classification grid: 6 perspectives by 6 questions", "What descriptions of the AI estate exist, and what is missing?", "Completeness check", "No process, sequence or priorities"],
 ["FEAF v2", "US federal framework: 6 reference models and a planning method", "How do we categorise and compare AI investments?", "Common taxonomy, portfolio comparison, reuse", "Government-specific; taxonomy predates generative AI"],
 ["Gartner", "Research and practice guidance (outcome-driven EA, AI TRiSM, AI maturity)", "Where is value, what must be trusted, how mature are we?", "Value focus, trust controls, capability assessment", "Not an open standard; detail is behind a subscription"],
], [11, 22, 22, 20, 22], True))
h2("Recommended sequence")
s.append(table(["Step", "Action", "Framework"], [
 ["1", "Agree outcomes, KPIs and the few AI use cases that matter", "Gartner outcome-driven; TOGAF Phase A"],
 ["2", "Assess maturity across the seven pillars to set the pace", "Gartner maturity model"],
 ["3", "Run a tailored ADM for the chosen use cases", "TOGAF"],
 ["4", "Check for missing descriptions, especially Who, When and Why", "Zachman"],
 ["5", "Tag systems to shared taxonomies for portfolio reporting", "FEAF v2"],
 ["6", "Put trust, risk and security controls in place and monitor them", "Gartner AI TRiSM; TOGAF Phases G and H"],
], [6, 60, 34]))

# 2
h1("2. AI ecosystem component catalogue")
para("Component IDs are used throughout the document.")
s.append(table(["ID", "Group", "Component", "What it covers", "ArchiMate element"],
               [[c[0], c[1], c[2], c[3], c[10]] for c in C], [5, 17, 24, 34, 20]))

# 3
h1("3. Master crosswalk")
para("One row per component. Zachman shows the primary cell only, as perspective / question. ADM phases: Prelim and A to H. 'AI Platform (ext.)' is a local category that is not part of the TOGAF TRM. A dash means the framework has no natural place for the component.")
s.append(table(["ID", "Component", "TOGAF ADM", "TOGAF TRM category", "Zachman cell", "FEAF v2", "Gartner TRiSM layer", "Gartner maturity pillar"],
    [[c[0], c[2], c[4], c[5], f"{ROWS[c[6][0]]} / {COLS[c[6][1]]}", c[7], c[8], c[9]] for c in C],
    [4, 18, 9, 12, 13, 19, 13, 11]))

# 4 TOGAF
h1("4. TOGAF 10 mapping")
h2("4.1 ADM phases with AI overlay")
phases = [
 ("Prelim", "Preliminary", "AI principles, risk-tiering procedure, use-case intake, repository conventions", "Principles and tiering procedure approved"),
 ("A", "Architecture Vision", "Outcome KPIs and baseline, provisional risk tier and autonomy level, kill criteria, evaluation acceptance criteria", "Sponsor approves vision, tier and KPIs"),
 ("B", "Business Architecture", "AI-augmented capability heatmap, where AI acts and humans decide, decision rights, operating-model change", "Accountability assigned to named roles"),
 ("C", "Information Systems Architectures", "Data lineage and lawful basis, golden sets, AI pattern choice, gateway, guardrails, evaluation, fallback", "Data is legally and practically fit for use"),
 ("D", "Technology Architecture", "Model hosting, accelerators, stores, observability, resilience, approved models and versions", "Hosting, residency and cost accepted"),
 ("E", "Opportunities and Solutions", "Work packages and transitions that raise autonomy step by step; build, buy or partner; unit economics", "Each transition is viable and valuable"),
 ("F", "Migration Planning", "Roadmap with evaluation gates between autonomy levels; funding tranches", "Autonomy rises only on evidence"),
 ("G", "Implementation Governance", "Architecture Contracts with AI clauses; compliance review at each release", "Release meets thresholds and controls"),
 ("H", "Architecture Change Management", "Triggers: drift, incident, regulation, model deprecation, cost change, new use", "Re-tier or retire when triggered"),
]
def has(c, p):
    return p in [x.strip() for x in c[4].split(",")]
s.append(table(["Phase", "Name", "AI activities and artefacts", "Gate", "Components"],
    [[k, n, a, gate, ", ".join(c[0] for c in C if has(c, k))] for k, n, a, gate in phases], [7, 15, 36, 18, 24], True))
para("Requirements Management sits at the centre: trace each business KPI to an evaluation metric, threshold, test and monitoring alert.")
h2("4.2 Technical Reference Model categories")
cats = sorted({c[5] for c in C if c[5] != "-"})
s.append(table(["TRM category", "AI components"], [[k, ids(lambda c: c[5] == k)] for k in cats], [24, 76], True))
h2("4.3 Building blocks and Enterprise Continuum")
s.append(table(["Continuum level", "AI example (ABB to SBB)"], [
 ["Foundation", "Generic platform services: compute, storage, identity, networking"],
 ["Common Systems", "LLM gateway, vector search, model registry, evaluation service, guardrails (ABBs)"],
 ["Industry", "Sector models, datasets and controls, for example clinical or credit-risk rules"],
 ["Organisation-Specific", "Chosen products and configurations (SBBs): approved models, prompt library, golden sets"],
], [22, 78], True))

# 5 Zachman
h1("5. Zachman mapping")
h2("5.1 Artefacts per cell")
Z = [
 ["AI use-case inventory; key data assets","AI-touched value streams","Jurisdictions where AI operates","Accountable owners per AI system","Regulatory deadlines; renewal dates","AI ambition and risk appetite"],
 ["Business objects AI reads or creates","Process with AI and human steps","Channels where decisions take effect","Decision rights and reviewer roles","Service levels; review turnaround","Value hypothesis, KPIs, kill criteria"],
 ["Logical model of features, embeddings, prompts, outputs","RAG, agent or ML application architecture","Residency and hosting topology","Review and explanation experience","Inference, batch and retrain cadence","AI policies as rules"],
 ["Physical schemas; vector index design","Gateway, guardrail and fallback design","Regions, GPU pools, private endpoints","Reviewer console design","Retries, timeouts, circuit breakers","Guardrail and policy design"],
 ["Dataset, prompt and model versions","Code, pipelines, infrastructure as code","Network and endpoint configuration","Roles, secrets, access policies","Schedules and SLA timers","Policy as code; evaluation thresholds"],
 ["Production data, inference logs, results","Running AI service","Live endpoints and traffic","Real users and reviewers","Actual latency and drift timeline","Realised outcomes against KPIs"],
]
s.append(table(["Perspective"] + COLS, [[r] + Z[i] for i, r in enumerate(ROWS)], [13] + [14.5]*6, True))
h2("5.2 Components by primary cell")
def cell(i, j):
    return Paragraph("<br/>".join(escape(f"{c[0]} {c[2]}") for c in C if c[6] == (i, j)) or "-", CELL)
s.append(table(["Perspective"] + COLS, [[r] + [cell(i, j) for j in range(6)] for i, r in enumerate(ROWS)], [13] + [14.5]*6, True))
para("A dash in 5.2 means no component has that cell as its primary home, not that the cell is irrelevant: use 5.1 to decide whether a stakeholder needs it.")

# 6 FEAF
h1("6. FEAF v2 mapping")
para("FEAF v2 (29 January 2013) has six sub-architecture domains (Strategy, Business, Data, Applications, Infrastructure, Security) and a Consolidated Reference Model of six reference models.")
h2("6.1 Reference models and AI components")
models = [
 ("PRM", "Performance: goals, measurement areas and categories", "Tie each AI system to a strategic goal and measures"),
 ("BRM", "Business: 10 mission sectors, functions and services", "Tag each AI system with the function it serves"),
 ("DRM", "Data: 4 domains, 22 subjects, 144 topics", "Categorise training, retrieval and output data"),
 ("ARM", "Application: systems, application components, interfaces", "Categorise AI software and find reuse"),
 ("IRM", "Infrastructure: Platform, Network and Facility domains", "Inventory AI compute, network and hosting"),
 ("SRM", "Security: Purpose, Risk, Controls; spans all layers", "Drive AI controls from policy and risk"),
]
s.append(table(["Model", "Scope", "AI use", "Components"],
    [[m, d, u, ids(lambda c: (m + ":") in c[7])] for m, d, u in models], [7, 25, 24, 44], True))
h2("6.2 Collaborative Planning Methodology applied to AI")
s.append(table(["Step", "AI activities", "TOGAF equivalent (approximate)"], [
 ["1. Identify and Validate", "Confirm the mission need, stakeholders and candidate AI use cases", "Preliminary, A"],
 ["2. Research and Leverage", "Reuse existing platforms, models, data and controls before building", "A to D (baseline and reuse)"],
 ["3. Define and Plan", "Target architecture, risk tier, roadmap and funding", "B to F"],
 ["4. Invest and Execute", "Build or buy, evaluate, release", "G"],
 ["5. Perform and Measure", "Monitor outcomes, drift, risk and cost; decide changes", "H"],
], [20, 55, 25], True))

# 7 Gartner
h1("7. Gartner mapping")
para("Gartner material is proprietary. The points below rest on public summaries, mostly secondary, and have not been checked against subscriber research. Verify names before citing them as Gartner's.")
h2("7.1 Outcome-driven EA")
s.append(table(["Practice", "Applied to AI"], [
 ["Start from business outcomes", "Pick the outcome and baseline before choosing a model"],
 ["Define the future state first", "Target autonomy level and operating model, then only the gaps that matter"],
 ["Just-enough artefacts", "One-page use-case canvas, risk tier, heatmap, roadmap"],
 ["Measure value and iterate", "Evaluation evidence and unit cost decide the next increment"],
], [30, 70], True))
h2("7.2 AI TRiSM layers (trust, risk and security management)")
layers = [(T_GOV, "Inventory AI assets; map them to policies and regulations"),
          (T_RUN, "Monitor and control prompts, responses and agent actions at run time"),
          (T_INF, "Classify data and control what AI may use"),
          (T_STK, "Baseline security applied to AI workloads")]
s.append(table(["Layer", "Purpose", "Components"], [[l, d, ids(lambda c: c[8] == l)] for l, d in layers], [18, 27, 55], True))
h2("7.3 AI maturity pillars")
pillars = [("Strategy","Is there a funded AI ambition tied to business goals?"), ("AI product and value","Are use cases run as products with measured value?"),
           ("Governance","Are risks tiered, controlled and auditable?"), ("Engineering","Can AI be built, released and operated repeatably?"),
           ("Data","Is data findable, lawful and good enough?"), ("Operating model","Are roles, ownership and ways of working clear?"),
           ("Culture","Do people have the skills and trust to use AI?")]
s.append(table(["Pillar", "Assessment question", "Components"], [[p, q, ids(lambda c: c[9] == p)] for p, q in pillars], [18, 27, 55], True))
para("Public sources describe five maturity stages. Current summaries use Foundational, Emerging, Operational, Scaled, Transformational; many still cite the earlier Awareness, Active, Operational, Systemic, Transformational.")

# 8
h1("8. Cross-framework crosswalk by concern")
s.append(table(["Concern", "TOGAF 10", "Zachman", "FEAF v2", "Gartner"], [
 ["Why: strategy and value", "Prelim, A", "Why column; Executive row", "PRM", "Outcome-driven EA; Strategy, value pillars"],
 ["Who: accountability and people", "B (roles, decision rights)", "Who column", "BRM", "Operating model, Culture pillars"],
 ["Data and knowledge", "C (Data)", "What column", "DRM", "Data pillar; Information governance"],
 ["Models and applications", "C (Application)", "How column", "ARM", "Engineering pillar"],
 ["Platform and location", "D; TRM", "Where column", "IRM", "Infrastructure and stack"],
 ["Trust, risk, security", "Security across ADM; G", "Why and Who columns", "SRM", "AI TRiSM; Governance pillar"],
 ["Operations and change", "G, H", "When column; Enterprise row", "PRM; CPM step 5", "Runtime inspection and enforcement"],
 ["Roadmap", "E, F", "Not covered", "CPM step 3", "Maturity-based sequencing"],
], [22, 20, 18, 14, 26], True))

# 9
h1("9. Basis and sources")
for t in [
 "FEAF v2: Federal Enterprise Architecture Framework Version 2, OMB, 29 January 2013, https://obamawhitehouse.archives.gov/sites/default/files/omb/assets/egov_docs/fea_v2.pdf (model structure and names). Component assignments to categories are ours.",
 "TOGAF: ADM overlay from this repository's ea-frameworks-ai-architect references. TRM categories per https://pubs.opengroup.org/togaf-standard/reference-models/trm.html. 'AI Platform (ext.)' is our addition.",
 "Zachman: grid and AI examples from the repository's coverage reference, which uses simplified perspective names.",
 "Gartner AI TRiSM layers: secondary summaries, for example https://www.zscaler.com/zpedia/ai-trism and https://mindgard.ai/blog/gartner-ai-trism-market-guide.",
 "Gartner AI maturity: secondary summaries, for example https://www.hupside.com/resources/how-to-interpret-and-apply-the-gartner-ai-maturity-model and https://www.pixelmatters.com/insights/ai-maturity-model-comparison.",
 "ArchiMate elements: this repository's ArchiMate modelling guide.",
]:
    para(t)

doc = Doc(OUT, pagesize=landscape(A4), title="AI Ecosystem Framework Mapping", author="Enterprise Architecture",
          leftMargin=14*mm, rightMargin=14*mm, topMargin=12*mm, bottomMargin=14*mm)
doc.addPageTemplates(PageTemplate(frames=[Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, 0,0,0,0)], onPage=footer))
doc.multiBuild(s)
print(OUT, len(C), "components")
