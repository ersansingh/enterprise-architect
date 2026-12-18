# Cloud Security: CSPM vs CWPP vs CASB vs SASE (and CNAPP, SSE)

## Contents
1. Comparison
2. Consolidated platforms: CNAPP and SSE
3. Selection and sequencing rules (what the script applies)
4. AI in the cloud security stack
5. Pitfalls

---

## 1. Comparison

| Capability | What it protects | Where it sits | Key capabilities | Use it when |
|---|---|---|---|---|
| **CSPM** – Cloud Security Posture Management | Cloud accounts and their configurations | API link to cloud accounts (agentless) | Misconfiguration detection, CIS/NIST benchmarks, drift alerts, auto-fix | You run many cloud accounts and need continuous posture and audit evidence |
| **CWPP** – Cloud Workload Protection | VMs, containers, Kubernetes, serverless | Agents or agentless scans on workloads | Vulnerability scanning, runtime threat detection, hardening | You run production workloads on IaaS or containers |
| **CASB** – Cloud Access Security Broker | SaaS apps and the data users put in them | Between users and SaaS (API or inline proxy) | Shadow IT discovery, DLP, SaaS configuration checks | Heavy SaaS use (e.g. M365, Salesforce) with sensitive data |
| **SASE** – Secure Access Service Edge | Users and branches connecting from anywhere | Cloud-delivered edge between users and resources | SD-WAN + SWG, CASB, ZTNA and firewall-as-a-service | Hybrid workforce, many branches, replacing VPN and backhaul |

Related: **CIEM** (cloud infrastructure entitlement management) finds excessive permissions for humans and non-humans; **DSPM** (data security posture) finds where sensitive data sits in cloud stores.

## 2. Consolidated platforms: CNAPP and SSE

- **CNAPP** = CSPM + CWPP + CIEM, often with code/IaC scanning: one platform for cloud-native apps.
- **SSE** = the security half of SASE (SWG, CASB, ZTNA) without SD-WAN: a common first step toward full SASE.

Tool sprawl (overlapping cloud tools that share no data) is a pitfall. Reference architecture first; consolidate (CNAPP, SSE) and integrate with the SIEM and GRC.

## 3. Selection and sequencing rules (what the script applies)

`scripts/sec_assess.py` `cloud` section prioritises from an estate profile:

1. **Many cloud accounts** (≥ 10) or no posture visibility → **CSPM first** (agentless, fast, gives audit evidence and quick wins), growing into **CNAPP** with CIEM.
2. **Heavy SaaS with sensitive data** → **CASB** (API mode for discovery, DLP and configuration).
3. **Remote workforce or many branches on VPN/backhaul** → **SSE/ZTNA** first, **SASE** when SD-WAN refresh is due.
4. **Production workloads on IaaS/containers** → **CWPP** (runtime protection, vuln management), usually inside the CNAPP.
5. **AI in use** → add AI-SPM / shadow-AI discovery (see §4).

Worked answer (module self-check Q4): 40 AWS accounts, heavy M365, remote staff → CSPM/CNAPP across the 40 accounts first (posture, misconfigurations, entitlements), then SSE with CASB and ZTNA for M365 data and remote access; CWPP as part of CNAPP for production workloads. Identity (one IdP, phishing-resistant MFA) underpins all of it.

## 4. AI in the cloud security stack

- **Shadow AI discovery**: CASB/SSE logs show which GenAI services staff use; block unapproved ones and steer users to the enterprise gateway and approved tools.
- **DLP for prompts**: inline SSE/CASB or the LLM gateway inspects prompts and uploads for sensitive data.
- **AI-SPM** (AI security posture management, often a CNAPP module): inventories models, endpoints, notebooks, vector stores and AI services across clouds; flags public model endpoints, unencrypted training buckets, over-privileged AI service roles, unapproved models.
- **CIEM for AI identities**: agents and AI services are non-human identities; find and trim their excessive permissions.
- **DSPM for training and RAG data**: locate sensitive data before it reaches a training set or index.

## 5. Pitfalls

| Anti-pattern | Fix |
|---|---|
| Tool sprawl: overlapping cloud tools that share no data | Reference architecture first; consolidate (CNAPP, SSE) and integrate |
| Findings without owners | Every account and finding has an owner and SLA (no critical misconfig open > 7 days) |
| ZTNA bought, identity and device work skipped | Identity and device pillars first; ZTNA enforces them |
| Shadow AI blocked without an alternative | Provide the approved gateway and tools, then block |
