# Worked Example: MedNova Health (+ AI extension) and Self-Check Answers

MedNova is the fictional Module 6 case. Sections 1–6 follow the course material. Section 7 is an **illustrative AI extension** written for this skill (not part of the course case).

## 1. Context

Regional healthcare provider · 8,500 staff · 12 hospitals · hybrid Azure + on-prem EHR.

## 2. Challenge

- Phishing-led ransomware hit two hospitals.
- Three identity stores, a flat network over VPN, passwords only.
- Manual audit evidence and a failed SOC 2 readiness check.

## 3. Approach

- Zero Trust roadmap by pillar.
- One IdP with FIDO2 MFA and PAM.
- ZTNA via SASE; segmented EHR.
- ABAC for patient records.
- Control-once matrix for HIPAA, GDPR and SOC 2.
- Pipeline security gates; CNAPP for Azure; GRC evidence automation.

## 4. Architecture: before → after

| Before (perimeter trust) | After (Zero Trust) |
|---|---|
| VPN into a flat network | SASE / ZTNA, segmented EHR |
| 3 identity stores, passwords only | One IdP + FIDO2, PAM |
| Manual audit evidence | GRC evidence automation, CI/CD gates, CNAPP (Azure) |

Artefacts: Zero Trust roadmap, IAM reference architecture, control mapping matrix, ADRs.

## 5. Outcomes (18 months)

- MFA coverage **99%** (from 41%).
- Account-takeover incidents **−88%**.
- Audit evidence prep **4 days** (from 6 weeks).
- **15 months** to SOC 2 Type II report.

## 6. Lessons

Start with identity; sequence by protect surface; make evidence automatic.

## 7. Illustrative AI extension (not in the course case)

MedNova now wants (a) an ambient clinical-notes assistant that drafts notes from consultation audio, and (b) an internal policy Q&A assistant (RAG over clinical and HR policies), and IT has found staff pasting discharge summaries into public chatbots.

| System | Tier (provisional) | Main OWASP risks | Key controls |
|---|---|---|---|
| Clinical-notes assistant (drafts into EHR after clinician approval) | Tier 1 candidate (health data; influences care records) — confirm with second line | LLM02, LLM09, LLM05, LLM03 | PHI processed in-region with BAA and zero retention; gateway with redaction of what is not needed; clinician approval before anything is written to EHR (AI-HIL); output schema validation before EHR write; decision logs with versions; red-team; DPIA; post-market monitoring |
| Policy Q&A (RAG) | Tier 2 (internal but material guidance) or Tier 3 if purely informational | LLM01 (indirect), LLM08, LLM09 | Permission-aware retrieval (HR policies only for HR), source allow-list, citations, injection suite in CI |
| Shadow AI | — | LLM02 | AUP; approved enterprise assistant via gateway; SSE/CASB to discover and block unapproved GenAI for PHI; DLP on prompts |

Security architecture consequences: LLM gateway added as a PEP (ZT apps & workloads pillar); AI rows added to the control-once matrix (HIPAA §164.312 access, audit and transmission controls reused; EU AI Act/GDPR items for EU patients, verify applicability); AI register and AI add-on checklist scored (start ≈ 4 → target 11 in 12 months); kill switch drops the notes assistant to "record only, no draft".

## 8. Self-check answers

**Q1. Your CISO wants to "buy Zero Trust" this quarter. What would you propose instead?**
Treat Zero Trust as a strategy, not a product: pick 1–2 protect surfaces (e.g. the EHR, finance), map their transaction flows, and run a phased roadmap by pillar starting with identity (one IdP, phishing-resistant MFA, PAM). Products (ZTNA, EDR, IdP) are bought to fill specific gaps in that roadmap, with KPIs to show progress. A quarter is enough for the plan, the first protect surface and MFA for admins.

**Q2. Nurses may view records only for their own ward, on managed devices. RBAC or ABAC? Why?**
**ABAC** (on top of RBAC). The role (Nurse) is coarse RBAC; the ward match and device state are attributes of the user, resource and context, which RBAC alone would turn into role explosion (a role per ward × device state). Rule: role = Nurse AND ward = patient's ward AND device = managed.

**Q3. SOC 2 and ISO 27001 auditors both want access-control evidence. How do you avoid doing it twice?**
Control once, comply many: one access-control control in the unified set mapped to SOC 2 CC6.1–CC6.3 and ISO 27001 A.5.15/A.8.5 (and GDPR Art. 32, HIPAA §164.312 if in scope), implemented via IdP, IGA and PAM, with the GRC tool pulling evidence (MFA coverage, access reviews, JML records) automatically. Both auditors review the same evidence set.

**Q4. 40 AWS accounts, heavy M365 use and remote staff: which cloud controls first, and why?**
CSPM (growing into CNAPP with CIEM) across the 40 accounts first: agentless, fast, finds misconfigurations and excessive permissions and gives audit evidence. Then SSE (CASB + ZTNA + SWG) for M365 data protection and remote access, moving toward SASE when networking is refreshed. CWPP comes with the CNAPP for production workloads. All on top of one IdP with phishing-resistant MFA.
