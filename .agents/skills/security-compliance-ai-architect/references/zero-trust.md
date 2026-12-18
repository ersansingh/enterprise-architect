# Zero Trust Architecture

## Contents
1. Principles
2. NIST SP 800-207 reference components
3. Protect surfaces
4. Phased roadmap by CISA pillar
5. CISA ZTMM stages
6. Zero Trust for AI systems
7. What Zero Trust is not

---

## 1. Principles

| Principle | Meaning |
|---|---|
| **Never trust, always verify** | Location on the network grants nothing. |
| **Least-privilege, per-session access** | Each request is authorised separately, for that resource, for that session. |
| **Assume breach** | Segment, monitor and limit blast radius. |
| **Decide with dynamic context** | Identity, device health, behaviour, data sensitivity feed every decision. |

## 2. NIST SP 800-207 reference components

**Signals (data sources)**: identity (IdP) · device posture (MDM/EDR) · threat intelligence · activity logs and SIEM · data access policies.

**Control plane – Policy Decision Point (PDP)**:
- **Policy Engine (PE)**: decides allow/deny using the signals.
- **Policy Administrator (PA)**: sets up or ends the session, configuring the enforcement point.

**Data plane**:
- **Subject**: user + device, anywhere.
- **Policy Enforcement Point (PEP)**: gateway, proxy or agent in front of the resource.
- **Enterprise resource**: app, API, data.

Flow: the subject requests a resource → the PEP asks the policy engine → the engine scores identity, device and risk → access is granted to **that one resource, for that session only**.

Typical SBB mapping (verify fit): PE/PA = IdP conditional access + ZTNA/SSE policy; PEP = ZTNA connector, identity-aware proxy, API gateway, service mesh sidecar, **LLM gateway** for model calls; signals = IdP risk, MDM/EDR posture, SIEM/UEBA.

## 3. Protect surfaces

Instead of protecting the whole attack surface at once, define **protect surfaces**: the critical data, apps, assets and services (DAAS). For each:
1. Identify the DAAS and its owner and classification.
2. **Map the transaction flows** to and from it.
3. Build the micro-perimeter with a PEP in front of it.
4. Write policy (who, what, when, where, why, how).
5. Monitor and maintain.

**Start small**: pick 1–2 protect surfaces (crown-jewel apps or data), run all three roadmap phases for them, then scale out.

## 4. Phased roadmap by CISA pillar

| Pillar | Phase 1 · Foundations (0–6 mo) | Phase 2 · Expand (6–18 mo) | Phase 3 · Optimise (18–36 mo) |
|---|---|---|---|
| **Identity** | One IdP; MFA for all users and admins | Phishing-resistant MFA (FIDO2); PAM for admins | Risk-adaptive sign-in; just-in-time access |
| **Devices** | Inventory every device; enrol in MDM/EDR | Device posture checked at every access | Auto-quarantine non-compliant devices |
| **Networks** | Map traffic flows; segment crown jewels | Replace VPN with ZTNA; micro-segment DC | Encrypted, per-application connectivity |
| **Apps & workloads** | SSO in front of key apps; catalogue APIs | Workload identities; app-level policies | Policy-as-code; runtime protection |
| **Data** | Classify sensitive data; encrypt it | DLP and access rules by classification | Data-centric controls that follow the data |
| **Visibility, automation, governance** | Central logs in SIEM; ZT steering board | Analytics on identity and device signals | Automated response (SOAR); policy tuning |
| **AI (overlay)** | AI register; approved providers; LLM gateway mandatory; no provider keys in apps | Guardrails and redaction at the gateway; agent identities with scoped tools; RAG ACL enforcement | Risk-adaptive model access; automated AI incident response (kill switch, rollback); continuous red-teaming |

`scripts/sec_assess.py` `zero_trust` section takes the current phase per pillar (0 = not started, 1–3 = phase complete) and lists the next actions, lowest pillar first.

## 5. CISA ZTMM stages

Zero Trust Maturity Model 2.0 stages, from left to right more automated, dynamic and integrated:

| Stage | Description |
|---|---|
| Traditional | Manual set-up, static policies, perimeter trust, siloed tools |
| Initial | Some automation; MFA rolling out; basic visibility |
| Advanced | Central identity; device-aware access; cross-pillar policy |
| Optimal | Fully automated, just-in-time access; continuous monitoring |

Assess each pillar separately; organisations are rarely at one stage everywhere.

## 6. Zero Trust for AI systems

- **Subjects include non-humans**: services, workloads and **AI agents** authenticate with their own workload identities. An agent acting for a user carries both identities (delegation), and authorisation considers both.
- **The LLM gateway is a PEP** for model resources: every call authenticated, authorised per app/user, inspected (guardrails, redaction), logged and rate-limited. Provider credentials live only in the gateway.
- **Tools are resources**: each tool call by an agent is a separate authorisation decision with the narrowest scope; consequential actions require step-up (human approval).
- **Retrieved content is untrusted**: data plane content cannot alter policy; enforce at the PEP and guardrails, not by asking the model to behave.
- **Data-centric**: classification labels travel with documents into RAG indexes; retrieval filters on the requesting user's entitlements.
- **Signals**: add AI signals (injection detections, anomalous tool use, token spikes) to the SIEM and to the policy engine's risk score.
- **Assume breach for models**: a model may be manipulated; limit what it can reach so a successful injection has a small blast radius.

## 7. What Zero Trust is not

- Not a product: buying a "Zero Trust product" and calling it done is the first pitfall. Treat Zero Trust as a strategy: protect surfaces, pillars, phased roadmap.
- Not only network: ZTNA without identity, device and data work is VPN with a new name.
- Not a one-off project: policies are tuned continuously from signals.
