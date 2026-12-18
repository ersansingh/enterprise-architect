# Enterprise Contract Intelligence: Design Folder

This folder holds the target architecture for the [Enterprise Contract Intelligence requirements](../enterprise-contract-intelligence-rag-requirements.md). This README explains how to open, import and visualise the design in **Archi** (free), in other ArchiMate tools, and without any modelling tool (IDE, GitHub, images).

The model has 124 elements, 215 relationships and 15 views. It was validated in Archi 5.7.0 on 2026-12-19 with 0 errors and 0 warnings; see [`validation-report.md`](validation-report.md).

---

## 1. What is in this folder

| File | What it is | Open it with |
|---|---|---|
| [`architecture-document.md`](architecture-document.md) | The architecture document: summary card, business, data, application, technology, security, AI design, roadmap, ADRs, risks; 4 diagrams embedded | Any Markdown viewer (IntelliJ, VS Code, GitHub) |
| [`contract-intelligence.archimate`](contract-intelligence.archimate) | Native Archi model, ready to open | **Archi**: *File → Open* |
| [`model.xml`](model.xml) | ArchiMate 3.1/3.2 **Open Group Exchange Format** file with 15 laid-out diagrams | Archi, BiZZdesign, Sparx EA, MEGA, Orbus, Avolution, and any tool with ArchiMate Exchange import |
| [`architecture-views.md`](architecture-views.md) | All 15 views as **Mermaid** diagrams, the element catalogue and the validation summary | Markdown viewer with Mermaid support |
| [`model.json`](model.json) | Model source (the input that generates `model.xml`) | Text editor; not for viewing |
| [`open-questions.md`](open-questions.md) | Decisions needed before the ARB | Markdown viewer |
| [`validation-report.md`](validation-report.md) | Schema, import and rule-check results, and how to re-run them | Markdown viewer |
| `artefacts/build_model.py` | Script that writes `model.json`: edit it to change the model | Python 3 |
| `artefacts/archi_checks.py` | Relationship-rule and hygiene checks against Archi's rule tables | Python 3 |
| `artefacts/security-assessment.md`, `control-matrix.csv` | Control-once compliance matrix and AI threat profile | Markdown viewer, Excel |

**Which file should I use?**
- To **look at and edit diagrams** in Archi, use `contract-intelligence.archimate`.
- To **move the model into another EA tool**, use `model.xml`.
- To **read the design without installing anything**, use `architecture-document.md` and `architecture-views.md`.

---

## 2. Archi (recommended, free)

[Archi](https://www.archimatetool.com) is the free, open-source ArchiMate tool from the Open Group community. It runs on Windows, macOS and Linux. On this machine it is already installed: Archi 5.7.0 at `C:\Program Files\Archi\Archi.exe`.

### 2.1 Install (other machines)

1. Download Archi from <https://www.archimatetool.com/download/>. The Windows installer is `Archi-Win64-Setup-<version>.exe`.
2. Run the installer and accept the defaults. Archi ships with its own Java runtime, so nothing else is needed.
3. Use version **5.x or later**, which supports ArchiMate 3.2.

### 2.2 Option A: Open the native model (fastest)

1. Start **Archi**.
2. Choose **File → Open...**
3. Select the native model file:
   ```
   docs/ai-use-cases/enterprise-contract-intelligence-rag/design/contract-intelligence.archimate
   ```
   On this machine that is `C:\Users\dell\IdeaProjects\enterprise-architect\docs\ai-use-cases\enterprise-contract-intelligence-rag\design\contract-intelligence.archimate`.
4. The model **"Enterprise Contract Intelligence - target architecture"** appears in the **Models** tree on the left.

### 2.3 Option B: Import the Open Exchange file

Use this after regenerating `model.xml`, or when you only have the XML.

1. Choose **File → Import → Open Exchange XML Model...**
2. Select `model.xml` from this folder and click **Open**.
3. Archi validates the file against the ArchiMate schema and imports it as a new model. A schema error at this point means the file is damaged; regenerate it (§7).
4. Save it in Archi's format with **File → Save As...**, for example as `contract-intelligence.archimate`.

> **Importing again creates a second model.** Archi does not merge. Close the old copy first: right-click it in the Models tree, then **Close Model**. Layout changes made in the old copy are not carried over.

### 2.4 Find your way around

| Archi area | What you see |
|---|---|
| **Models tree** (left) | Folders by layer: *Strategy, Business, Application, Technology & Physical, Motivation, Implementation & Migration, Relations, Views* |
| **Views** folder | The 15 diagrams; double-click one to open it |
| **Properties** window (*Window → Properties*) | For the selected element: the **Properties** tab shows `Specialization`, `risk_tier`, `classification`, `owner`, `lifecycle` and other properties. The **Analysis → Model Relations** tab shows every relationship and every view the element is in. |
| **Navigator** (*Window → Navigator*) | Follow relationships from the selected element (traceability) |
| **Palette** (right of a diagram) | Add new ArchiMate elements and relationships |

### 2.5 Which view to open for which audience

| Audience | Views |
|---|---|
| General Counsel / sponsor | *Motivation view*, *Strategy and capability view*, *Capability realisation view* |
| Counsel, paralegals, process owners | *Business process cooperation view*, *Clause extraction and verification flow* |
| Solution architects and engineers | *Grounded Q&A request path*, *Application cooperation view*, *Layered view* |
| Platform and operations | *Technology and deployment view* |
| CISO, privacy officer, audit | *Security and compliance view*, *Information structure view* |
| ARB and model-risk reviewers | *AI governance view (model risk and ARB)*, *AI system view* |
| PMO / programme | *Implementation and migration view*, *Plateau content view* |

### 2.6 Validate in Archi

Choose **Tools → Validate Model**. Expected result: **no errors**. Archi may list *hints* (for example "element is nested but has no relationship") if you rearrange diagrams; these are advisory only.

The command-line equivalents of these checks were already run; see [`validation-report.md`](validation-report.md).

### 2.7 Tidy the diagrams before presenting

The diagrams were laid out automatically in layer bands: motivation at the top, then strategy, business, application, technology and implementation. They are readable, but some connection labels overlap.

- **Move elements:** drag them. To align several, select them and use the **Align** toolbar buttons or **Ctrl+Shift+arrow** keys.
- **Hide a cluttered connection:** select it and press **Delete**. Choose *delete from view*, **not** from the model.
- **Reroute a connection:** select it and drag its midpoint to add a bendpoint.
- **Resize boxes to fit long names:** select them and choose **Format → Match Size** or **Default Size**.
- Save with **Ctrl+S**.

### 2.8 Export for slides, documents and reviewers

| Need | How in Archi |
|---|---|
| One diagram as an image | Open the view, right-click the canvas, choose **Export View As Image...** (PNG, SVG, PDF, BMP or JPEG) |
| All diagrams as a browsable website | **File → Report → HTML...**, choose a folder, then open `index.html`. Reviewers need only a browser. |
| A Word/PDF report | **File → Report → Jasper...** (built-in templates) |
| Element and relationship lists for Excel | **File → Export → Model To CSV...** |
| Back to the exchange format | **File → Export → Model to Open Exchange File...** |

### 2.9 Optional: turn specialisations into real Archi specialisations

The Open Exchange format has no specialisation field. So «LLM Gateway», «Guardrail», «HITL Reviewer», «Identity Provider» and the rest are stored as a **`Specialization` property** on each element. To show them as real specialisations, with their own names and icons:

1. Open **Tools → Specializations Manager**.
2. Add each specialisation for its element type, for example *LLM Gateway* for Application Component, or *Guardrail* for Application Function.
3. Select the elements; you can find them through *Search*, filtering on property `Specialization`. Set **Specialization** in the Properties window.

---

## 3. Other ArchiMate tools (import `model.xml`)

`model.xml` follows the **Open Group ArchiMate Exchange Format** (namespace `http://www.opengroup.org/xsd/archimate/3.0/`). It validates against the 3.1 schema `archimate3_Diagram.xsd`. Most enterprise EA tools import it. Menu names change between versions, so treat these paths as a guide and check the tool's help for "ArchiMate Exchange" or "Open Exchange".

| Tool | Where to import (typical) | Notes |
|---|---|---|
| **BiZZdesign Horizzon / Enterprise Studio** | *File → Import → ArchiMate Model Exchange File* | Imports elements, relations, properties and views. Map the `Specialization` property to BiZZdesign profiles afterwards if needed. |
| **Sparx Systems Enterprise Architect** | *Publish (or Specialize) → Model Exchange → Import → ArchiMate 3 Model Exchange File (Open Group)*. Requires the ArchiMate 3 MDG technology to be enabled. | Import into an empty package. Diagrams are imported; check layout afterwards. |
| **MEGA HOPEX** | *Import → ArchiMate Exchange Format* (needs the ArchiMate solution) | Check the property mapping for custom properties. |
| **Orbus iServer365** | ArchiMate Open Exchange import from the modelling (Visio) or repository import options | Elements and relationships import; views may need rebuilding as Visio diagrams. |
| **Avolution ABACUS** | *File → Import → ArchiMate Exchange* | Elements, relations and properties import into the ArchiMate metamodel. |
| **Visual Paradigm (Enterprise edition)** | *Project → Import → ArchiMate Exchange Format* (or *File → Import*) | Includes diagrams. |
| **LeanIX / Ardoq** | No native diagram import of ArchiMate Exchange | Use CSV instead: in Archi, *File → Export → Model To CSV* produces `elements.csv`, `relations.csv` and `properties.csv`, which you map to the tool's import templates. |

**General tips for any tool:**
- Import into an **empty** project, package or repository to avoid id clashes.
- Check afterwards that the element and relationship counts are **124** and **215**, with **15** views.
- Custom properties such as `risk_tier`, `classification`, `owner` and `Specialization` arrive as properties or tagged values; map them to the tool's own fields if it has them.
- If the tool rejects the file, validate it first (§6) and confirm the tool supports ArchiMate **3.1 or later**.

---

## 4. Without a modelling tool: Mermaid diagrams

[`architecture-views.md`](architecture-views.md) contains the same 15 views as **Mermaid** diagrams. [`architecture-document.md`](architecture-document.md) embeds four of them.

| Where | How |
|---|---|
| **IntelliJ IDEA** | Open the `.md` file and switch to the **preview** (split editor). If diagrams show as code, enable Mermaid under *Settings → Languages & Frameworks → Markdown → Markdown Extensions → Mermaid* (download it when prompted), or install the **Mermaid** plugin from the Marketplace. |
| **VS Code** | Install the extension **Markdown Preview Mermaid Support**, open the file and press **Ctrl+Shift+V**. |
| **GitHub / GitLab** | Open the file in the repository web UI; Mermaid blocks render automatically. |
| **Images (PNG/SVG) offline** | Install Node.js, then run `npx -p @mermaid-js/mermaid-cli mmdc -i architecture-views.md -o views.svg`. It writes one image per diagram (`views-1.svg`, `views-2.svg`, ...). |

**Notes:**
- Large views can look cramped in Mermaid: *Layered view* has 48 elements and the *AI system* and *AI governance* views have 47 each. Use Archi for those; Mermaid suits the smaller views (13–21 elements).
- **Do not paste the diagrams into online editors** such as mermaid.live. The design is internal and names security controls; use the offline CLI above instead.

---

## 5. Other visualisation options

| Tool | How | When it fits |
|---|---|---|
| **Archi HTML report** | §2.8: *File → Report → HTML...* | Sharing with reviewers who have no Archi; host it on an internal web server or share the folder |
| **draw.io / diagrams.net** | Export views from Archi as **SVG** (§2.8) and insert them into draw.io. Or rebuild a view using the draw.io *ArchiMate 3* shape library (*More Shapes → ArchiMate 3.0*). | Polished one-off diagrams for decks; not a model, so changes don't flow back |
| **PowerPoint / Word** | Insert PNG or SVG exported from Archi | ARB packs, steering committee slides |
| **Excel** | CSV export from Archi (§2.8), or `artefacts/control-matrix.csv` | Element catalogues, control mapping reviews |

---

## 6. Validate the files yourself

The full commands are in [`validation-report.md`](validation-report.md#how-to-re-run). In summary:

1. **Builder check:** from `.agents/skills/enterprise-architect-skill`, run `python scripts/archimate_builder.py <design>/model.json --check`.
2. **Schema check:** run `xmllint` against the XSDs bundled in Archi's `org.opengroup.archimate.xmlexchange` plugin.
3. **Headless import with Archi:** run `--xmlexchange.import` through the Archi command-line application.
4. **Relationship rules and hygiene:** run `python artefacts/archi_checks.py contract-intelligence.archimate "<Archi>/plugins/com.archimatetool.model_<version>/model"`.

Expected: valid schema, `[XML Exchange] Validated!`, 0 invalid relationships and 0 hygiene warnings.

---

## 7. Changing the design and keeping files in sync

There are two ways to work. Pick one, so the copies don't drift apart.

**A. Code-first (while the design is still changing; reviewed in Git)**
1. Edit `artefacts/build_model.py`. Add or rename elements, relationships or views there; keep ids stable.
2. Regenerate the model:
   ```bash
   python docs/ai-use-cases/enterprise-contract-intelligence-rag/design/artefacts/build_model.py \
          docs/ai-use-cases/enterprise-contract-intelligence-rag/design/model.json
   cd .agents/skills/enterprise-architect-skill
   python scripts/archimate_builder.py ../../../docs/ai-use-cases/enterprise-contract-intelligence-rag/design/model.json \
          --out ../../../docs/ai-use-cases/enterprise-contract-intelligence-rag/design
   ```
   This rewrites `model.json`, `model.xml` and `architecture-views.md`, and prints the validation result.
3. Re-import `model.xml` into Archi (§2.3) and save over `contract-intelligence.archimate`.
4. Update `architecture-document.md` if the change affects the narrative, ADRs or views.

The downside: layout tweaks made in Archi are lost on each re-import, so polish the layout last.

**B. Tool-first (after ARB approval, maintained in an EA repository)**
1. Make Archi (or the corporate EA tool) the master copy, and edit there.
2. After changes, export with **File → Export → Model to Open Exchange File...** over `model.xml`, save the `.archimate` file, and commit both.
3. Stop using `build_model.py` for this model, or regenerate it from the exported model, so there is only one master.

---

## 8. Troubleshooting

| Problem | Cause and fix |
|---|---|
| *File → Import* has no "Open Exchange XML Model" | The Archi version is older than 4. Install Archi 5.x. |
| Import fails with a schema or validation error | `model.xml` was edited by hand or truncated. Regenerate it (§7A) and validate it (§6). |
| Two copies of the model in the Models tree | It was imported twice. Close one: right-click, then **Close Model**. |
| Diagrams look crowded or labels overlap | Automatic layout. Tidy the views as in §2.7, or present the smaller custom views. |
| «Specializations» don't show on the shapes | They are stored as a `Specialization` property (§2.9). Convert them in the Specializations Manager if you need them visible. |
| Mermaid shows as code in IntelliJ | Enable the Mermaid Markdown extension (§4). |
| Another tool imports elements but not diagrams | Some tools import the model only. Rebuild the key views in that tool, or use Archi exports (SVG/HTML) for viewing. |
| Archi's HTML report logs `no such template: /IGNORE_ERROR_...` | Harmless messages about custom property names; the report is still generated. |
