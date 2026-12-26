# Enterprise Contract Intelligence: ArchiMate Model Validation Report

| Field | Value |
|---|---|
| Model | [`model.xml`](model.xml) (generated from [`model.json`](model.json)) |
| Validated with | Archi 5.7.0, installed at `C:\Program Files\Archi` |
| Date / result | 2026-12-19 · **Passed**: 0 errors, 0 warnings |
| Native Archi model | [`contract-intelligence.archimate`](contract-intelligence.archimate): open in Archi with *File → Open* |

## Results

| # | Check | How | Result |
|---|---|---|---|
| 1 | Builder validation and completeness | `python scripts/archimate_builder.py model.json --check` (enterprise-architect-skill) | 124 elements, 215 relationships; 0 errors, 0 warnings, 1 completeness gap: no `standard` yet for the GPU node pool, existing CLM hosting, vLLM and LLM monitoring (re-run 2026-12-26) |
| 2 | Exchange-format schema | `xmllint --schema archimate3_Diagram.xsd model.xml`, using the Open Group XSDs bundled in Archi's `org.opengroup.archimate.xmlexchange` plugin | `model.xml validates` |
| 3 | Archi import | Archi command line `--xmlexchange.import` | `[XML Exchange] Validated!` then `XML Imported!`; 124 elements, 215 relationships, 15 views loaded; saved as `.archimate` |
| 4 | Rendering | Archi command line `--html.createReport` | All 15 views rendered to images |
| 5 | ArchiMate 3.2 relationship rules | [`artefacts/archi_checks.py`](artefacts/archi_checks.py) checks each relationship against Archi's `relationships.xml` (3,844 allowed source–target pairs) | 0 invalid relationships |
| 6 | Model hygiene (equivalents of Archi's *Validate Model*) | Same script: empty views, elements in no view, relationships in no view, duplicate elements, unconnected elements | 0 / 0 / 0 / 0 / 0 |

**Fixed during validation:** the first run of check 6 found 12 valid relationships that appeared in no view: 7 process-to-capability realisations and 5 plateau-to-component aggregations. Two views were added to show them: *Capability realisation view* and *Plateau content view*. All checks were then rerun and passed.

**Known, accepted:**
- **Layout.** The automatic layout places elements in layer bands, and some connection labels overlap. Tidy the views you present in Archi; this is cosmetic and does not affect validity.
- **Report noise.** During HTML report generation, Archi logs `no such template: /IGNORE_ERROR_<property>` for custom properties such as `Specialization` and `classification`. The report builder tries to make a CSS class from each property name and finds no template. The messages are harmless and the report is generated correctly.
- **Specialisations.** These are stored as a `Specialization` property, because the exchange format has no specialisation field. To make them real Archi specialisations, convert them in Archi under *Tools → Specializations Manager* (optional).

## How to re-run

From a Git Bash shell, after changing the model:

```bash
# 1. Regenerate and check (from .agents/skills/enterprise-architect-skill)
python <design>/artefacts/build_model.py <design>/model.json
python scripts/archimate_builder.py <design>/model.json --out <design>

# 2. Schema check: extract the XSDs bundled with Archi once
mkdir xsd && cd xsd && unzip -j "/c/Program Files/Archi/plugins/org.opengroup.archimate.xmlexchange_5.7.0.202509230807.jar" 'xsd/*'
sed -i 's#http://www.w3.org/2001/xml.xsd#xml.xsd#' archimate3_Model.xsd     # keep the check offline
xmllint --noout --nonet --schema archimate3_Diagram.xsd <design>/model.xml

# 3. Import with Archi (headless), save the native model and an HTML report
cd "/c/Program Files/Archi"
./jre/bin/java.exe -jar plugins/org.eclipse.equinox.launcher_1.6.800.v20240513-1750.jar \
  -application com.archimatetool.commandline.app -consoleLog -nosplash -data <workdir> \
  --xmlexchange.import <design>/model.xml --saveModel <design>/contract-intelligence.archimate \
  --html.createReport <workdir>/html-report

# 4. Relationship rules and model hygiene
python <design>/artefacts/archi_checks.py <design>/contract-intelligence.archimate \
  "/c/Program Files/Archi/plugins/com.archimatetool.model_5.7.0.202509230807/model"
```

In the Archi desktop app you can also run *Tools → Validate Model* on the opened model as a final interactive check.
