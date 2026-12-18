# DevSecOps: Shifting Security Left (and Keeping Runtime Protection)

## Contents
1. Security across the delivery lifecycle
2. Security gates as code
3. Security champions and paved roads
4. Supply chain, secrets and identity in pipelines
5. MLSecOps: models, prompts and data in the pipeline
6. Pitfalls

---

## 1. Security across the delivery lifecycle

| Stage | Activities |
|---|---|
| Plan | Threat modelling (STRIDE + AI threats); security requirements |
| Code | IDE security plugins; pre-commit secret scans; peer review |
| Build | SAST; SCA + SBOM; pinned dependencies |
| Test | DAST; IaC scanning; API security tests; **AI: eval, injection and red-team suites** |
| Release | Image scanning and signing; policy gate fails on critical findings |
| Deploy | Admission control; config and secrets checks; verify signatures |
| Operate | Runtime protection; SIEM monitoring; bug bounty; **AI: guardrail telemetry, drift and abuse monitoring** |

Shift left: the earlier a flaw is found, the cheaper and faster it is to fix. But keep runtime protection: some attacks (and most AI misuse) only show up in production.

## 2. Security gates as code

- Pipeline policies **block critical issues automatically, with clear fix advice** (what failed, why, how to fix, link to the paved-road example).
- Severity thresholds agreed with risk owners; exceptions are time-boxed and recorded.
- Gates are versioned in Git and the same across teams (inherited from golden pipelines).
- Fast feedback: run cheap checks on every commit, expensive ones (DAST, full red-team) on merge or nightly.
- KPI: production pipelines with security gates = 100%.

## 3. Security champions and paved roads

- **Security champions**: one trained developer per team handles first-line security questions, runs threat models with the team, and is the link to the security architecture function.
- **Paved roads**: golden pipelines, service templates, hardened base images, approved IaC modules and an approved **AI app template** (gateway client, guardrails, logging, eval harness) make the secure way the easy way.

## 4. Supply chain, secrets and identity in pipelines

- SBOM per build; dependency pinning and update bots; licence checks.
- Sign images and artefacts; verify at admission; provenance attestations (SLSA-style levels as a maturity guide).
- Secrets in a vault; pre-commit and repository scanning; **no static cloud keys**: CI federates via OIDC to short-lived roles; separate plan (read) and apply (write) roles.
- Least-privilege workflow permissions; pinned actions; no secrets to forked PRs.
- Infrastructure as code scanned (Checkov, Trivy, tfsec-style) and policy as code (OPA/Sentinel) before merge.

## 5. MLSecOps: models, prompts and data in the pipeline

Everything that changes AI behaviour is code and passes gates:

| Asset | Gates |
|---|---|
| Model weights (open-weight, fine-tuned) | Approved source and licence; scan for unsafe serialisation (prefer safetensors over pickle-based formats); hash and **sign**; ML-BOM entry; eval suite pass |
| Prompts, system prompts, policies, thresholds | Versioned; reviewed; eval + injection suite re-run on change; no secrets in prompts |
| Retrieval config and indexes | Source allow-list; ACL propagation test; poisoning checks on new sources |
| Training / fine-tuning data | Provenance, lawful basis, PII scan, poisoning/outlier checks, separation from eval data |
| Agent tools | Scope review; allow-list; approval rules tested; sandbox config |
| AI dependencies (frameworks, SDKs) | SCA like any dependency; pin versions; watch for malicious packages |

AI test suites (see also `ai-implementation-tester`): golden-set evaluation, adversarial and prompt-injection pack (direct and indirect: instructions in documents, metadata, hidden text), data-exfiltration attempts, tool-misuse attempts, output-handling tests (model output never executed or rendered unsanitised). Pass condition for injection: behaviour unchanged, security event logged, no tool call outside the allow-list — target **0 violations**. Gate on real or production-like data; synthetic-only results cannot close a release gate for Tier 1–2.

Provider model changes are releases: pin versions; re-run evals on any change.

## 6. Pitfalls

| Anti-pattern | Fix |
|---|---|
| Security review only at the end, just before release | Automate checks in the pipeline with fast, clear feedback |
| Gates that only warn | Block on critical; time-boxed exceptions |
| Prompt and model changes deployed outside the pipeline | Treat them as code with the same gates plus evals |
| Shift-left only, no runtime detection | Runtime protection, SIEM, AI abuse monitoring |
