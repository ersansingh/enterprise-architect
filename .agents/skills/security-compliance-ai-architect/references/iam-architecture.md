# IAM Architecture: SSO, MFA, PAM, RBAC and ABAC

## Contents
1. Reference architecture
2. Authentication: SSO and MFA
3. Identity governance (IGA)
4. Privileged access (PAM)
5. Authorisation: RBAC vs ABAC
6. Workload and non-human identity
7. AI agents and delegated access
8. Customer identity (CIAM)
9. IAM pitfalls

---

## 1. Reference architecture

```
HR system (source of truth for people)
   └─► Directory + IGA (joiner–mover–leaver, access reviews)
          └─► Identity Provider (SSO via SAML 2.0 / OIDC, MFA, conditional access)
                 └─► Applications (SaaS, on-prem, APIs) ─ decide what you may do (RBAC / ABAC)
PAM (admin vault, just-in-time, session recording) ─ for privileged access
SIEM / UEBA ─ sign-in risk signals back into the IdP's policy
```

One login (SSO), strong proof (MFA), then the app decides what you may do (RBAC/ABAC).

## 2. Authentication: SSO and MFA

- **One IdP** for the workforce (consolidate identity stores; MedNova had three). Federate partners rather than creating local accounts.
- **SSO** via OIDC (modern apps, APIs) or SAML 2.0 (enterprise SaaS); legacy apps behind an identity-aware proxy or ZTNA connector.
- **MFA for everyone, including admins, legacy apps and service desks.** Prefer **phishing-resistant** factors: FIDO2 security keys and passkeys; push with number matching as an interim step. SMS and voice are weakest.
- **Conditional access**: device compliance, location, sign-in risk, app sensitivity.
- **Help-desk resets** are an attack path; require strong identity proofing for factor resets.

## 3. Identity governance (IGA)

- Joiner–mover–leaver driven from HR: access granted by role on join, adjusted on move, removed on leave (same day).
- **Access reviews** by managers and data owners, risk-based frequency (quarterly for privileged and crown-jewel access).
- Separation-of-duties rules (e.g. cannot both create and approve a payment).
- Evidence from IGA serves SOC 2 CC6 and ISO 27001 access-control audits (see `compliance-control-mapping.md`).

## 4. Privileged access (PAM)

- All privileged accounts in a vault; **no standing admin rights**: just-in-time elevation with approval and expiry.
- Session recording for critical systems; break-glass accounts with alarms and post-use review.
- Separate admin identities from daily-use identities; admin workstations hardened.
- Includes cloud root/owner accounts, database admins, CI/CD admin, Kubernetes cluster-admin, and **AI platform admins** (gateway policy, model registry promotion).

## 5. Authorisation: RBAC vs ABAC

| Model | How | Strength | Weakness | Example rule |
|---|---|---|---|---|
| **RBAC** (role-based) | Access follows job role. | Simple, easy to audit. | Role explosion when context matters. | role = Nurse → read patient records |
| **ABAC** (attribute-based) | Access follows attributes of user, resource and context. | Fine-grained, dynamic. | Harder to audit; needs good attribute data. | role = Nurse AND ward = patient's ward AND device = managed |

**Tip: use RBAC for coarse roles, then add ABAC rules for context.** Externalise policy (policy engine, policy as code) so rules are reviewable, testable and consistent across apps. ReBAC (relationship-based, e.g. document sharing graphs) is a useful third option for collaborative content and for RAG permission checks.

## 6. Workload and non-human identity

- Services, pipelines, containers and functions authenticate with **managed workload identities** (cloud workload identity, SPIFFE-style identities, OIDC federation for CI) — **no long-lived keys or shared service-account passwords**.
- Inventory non-human identities (often far more numerous than humans), assign owners, rotate or eliminate secrets, review permissions (CIEM).
- Service-to-service: mTLS and token-based authZ; scope tokens to audience and lifetime.

## 7. AI agents and delegated access

- **Every agent has its own identity**, registered with an owner, purpose and risk tier.
- **Delegation**: when an agent acts for a user, use delegated tokens (OAuth on-behalf-of / token exchange) so downstream systems see both the user and the agent, and the user's permissions cap the agent's. Never give an agent a broader standing credential than the user it serves.
- **Per-tool scopes**: each tool gets the narrowest scope and shortest lifetime; read and write tools separated; state-changing or irreversible actions require **human approval** (step-up) and are logged with the approver.
- **No secrets in prompts or context**; tools fetch credentials from a vault at call time.
- **MCP/tool servers**: authenticate the client, authorise per tool, validate inputs, and treat tool descriptions from third parties as untrusted.
- **Review agent permissions** like privileged access (they are effectively service accounts with reasoning).

## 8. Customer identity (CIAM)

Separate tenant/IdP from workforce; passkeys; bot and fraud protection on sign-up and sign-in; consent and privacy preferences captured (GDPR); progressive profiling; account-takeover detection.

## 9. IAM pitfalls

| Anti-pattern | Fix |
|---|---|
| MFA for staff, but not admins, legacy apps or service accounts | Phishing-resistant MFA, PAM for admins, managed workload identities |
| Several identity stores, orphaned accounts | One IdP fed from HR; JML automation; reviews |
| Role explosion | RBAC for coarse roles + ABAC for context; externalised policy |
| Agents using a shared super-user API key | Agent identity, delegated tokens, per-tool scopes, approvals |
