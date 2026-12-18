# Worked Example: Meridian Assurance (fictional)

## Part 1: Course case

**Context:** fictional insurer, 9,000 staff, 14 countries, 1,100 apps after 3 acquisitions. Grew by acquisition; three EA teams, no shared standards.

**Challenge:** reviews took six weeks; 37% of projects bypassed EA; a regulator audit flagged unmanaged end-of-life systems.

**Approach: an 18-month governance reset**

| Months | Phase | Actions |
|---|---|---|
| 0–3 | Assess and design | Maturity baseline 1.8; hybrid model; RACI |
| 3–6 | Stand up | Tiered ARB with fast lanes; 10 principles; ADRs |
| 6–12 | Tool and automate | LeanIX inventory, CMDB feed, policy-as-code |
| 12–18 | Measure and scale | KPI scorecard to the board; maturity 3.1 |

**Artefacts produced:** governance charter and RACI; tiered review flow and ADR log; 10 principles with automated checks; capability map and app inventory; maturity heatmap and KPI scorecard.

**Outcomes in 18 months:** review lead time 6 weeks → 8 days; applications −25% (1,100 → 825); projects bypassing EA 37% → 6%; $4.1M annual run-cost savings.

**Lessons learned:** decision rights before tools · fast lane by default · KPIs to the board monthly.

## Part 2: AI extension (illustrating this skill)

In month 9, Meridian discovered 40+ AI initiatives: an AI ethics committee had approved 6 (without architecture review), and the rest were unreviewed, including 2 agents with write access to the policy system and 11 embedded SaaS AI features.

Actions:
- **Integrated intake**: AI questions added to the request form; AI risk tier became a triage factor. The AI ethics committee became the AI council under the EA Council, and its chair joined the ARB for AI Tier-1 items.
- **RACI**: rows added for model/provider approval, autonomy increases, AI dispensations and kill switch (business owner accountable for residual risk).
- **Principles 9 and 10** (AI through the enterprise platform; evaluate before and after release) enforced by egress rules, secret scanning and a CI eval gate.
- **Register**: AI register in LeanIX linked to the app inventory, fed by LLM gateway logs and SaaS discovery.
- **Fast lane**: internal productivity AI on the approved platform auto-approved (Tier 3), which cut AI request lead time and reduced shadow AI.
- **Agents**: write access withdrawn pending ARB review; tools re-exposed as scoped APIs with approval for policy changes.

Illustrative results after 9 months: 100% of AI systems registered; AI Tier-1 reviews in 9 days; 0 direct model integrations; 14 duplicate AI initiatives merged into 4 shared services.

## Self-check answers

**Q1. Teams wait six weeks for a monthly ARB. Which two changes first?** Risk-tier the reviews with fast lanes (Tier 3 auto-approved by guardrails, Tier 2 to domain forums with a 5-day SLA), and move the ARB to a weekly or fortnightly cadence with a 10-day Tier-1 SLA. See `review-workflow.md` §7.

**Q2. Unapproved database for a 3-month pilot?** Grant a time-boxed dispensation with owner, conditions and exit plan; record it in the dispensation register and an ADR. See `review-workflow.md` §7.

**Q3. Who holds the single "A" for a Tier-1 design approval, and why?** The **Architecture Review Board** (the design authority, chaired by the chief or lead architect) is accountable. Tier-1 designs carry cross-domain, high risk that needs the board's combined architecture, security and operations expertise, and accountability must sit at the level that matches the risk while staying close enough to the design to judge it. The solution architect is Responsible, domain architects are Consulted, and the Executive Board and EA Council are Informed (escalating only top risks). For AI Tier-1 designs, the ARB includes model risk, but the A stays single.

**Q4. CFO asks what EA saved last year: which three KPIs?** Application rationalisation (licence and hosting retired), duplicate builds avoided via reuse (cost avoided), and risk reduced (EOL exposure and audit findings, as likelihood × impact). Present them in the ROI model. See `maturity-tools-value.md` §5.
