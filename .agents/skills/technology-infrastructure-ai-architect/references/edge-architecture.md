# Edge Architecture for Distributed Sites

Put compute where data is created, and run thousands of sites like one.

## Contents
1. The four tiers
2. When to place workloads at the edge
3. Design patterns
4. Edge site blueprint
5. Edge AI
6. Pitfalls

---

## 1. The four tiers

| Tier | Examples | Role | Needs |
|---|---|---|---|
| 1 · Devices and sensors | Scanners, PLCs, cameras, POS | Produce data, act on commands | Real-time response |
| 2 · Edge node (on site) | Small K3s or MicroShift cluster (1–3 nodes) | Run local workloads; keep running offline | Autonomy, small footprint, remote management |
| 3 · Regional hub | Colocation or telco near-edge | Aggregate many sites; near-edge latency | Low latency to sites, more capacity |
| 4 · Central cloud | AWS · Azure · GCP | Analytics, AI training, fleet control | Scale |

Data flows: **up** = filtered events and summaries, not raw data; **down** = configuration, apps and AI models, via GitOps.

## 2. When to place workloads at the edge

Place a workload at the edge when at least one is true:
1. A cloud round trip is too slow for the process (machine control, vision on a line, checkout).
2. Sending raw data costs too much bandwidth (video, high-frequency sensor data).
3. Data must stay on site (residency, privacy).
4. Operations must continue when the link fails.

If none is true, keep it central: every edge workload multiplies operational cost by the number of sites.

## 3. Design patterns

| Pattern | What | Why |
|---|---|---|
| **Fleet GitOps** | One commit updates every site, **in rings** (canary sites → 10% → 50% → all) with automatic halt on health regression. | Thousands of sites, one change process. |
| **Zero-touch provisioning** | Ship hardware; it boots, attests (TPM), enrols itself securely and pulls its configuration. | No hand-built sites, no truck roll per change. |
| **Store-and-forward** | Queue data locally when the link drops; forward in order when it returns; size the buffer for the longest expected outage. | Production continues offline. |
| **Local-first apps** | Site apps keep a local data copy and reconcile later. | Offline operation. |
| **Site templates** | Sites built from a small number of versioned blueprints (small/medium/large). | Consistency. |

## 4. Edge site blueprint (one per site class)

| Element | Decision |
|---|---|
| Hardware | Node count (1 for small, 3 for HA), CPU/RAM, accelerator if edge AI, storage, ruggedisation, spares policy |
| OS and platform | Immutable OS where possible; K3s, RKE2 or MicroShift; one standard per tier |
| Connectivity | Primary + backup (e.g. fibre + 5G), SD-WAN, local breakout policy |
| Security | Secure boot, disk encryption, device identity/attestation, no inbound management ports, local network segmentation (OT vs IT) |
| Management | Fleet manager, GitOps agent, remote console, out-of-band access |
| Observability | Local health + summarised telemetry upstream; buffer when offline |
| Data | What stays local, retention, what is summarised and sent |
| Update rings | Which ring the site is in; maintenance windows |
| Offline target | How long the site must run without the link |

## 5. Edge AI

- **Train centrally, infer at the edge**: models trained in the central cloud (or private GPU pool) and pushed down via fleet GitOps as signed, versioned artefacts.
- **Size the model to the hardware**: quantization, distillation, smaller architectures; benchmark accuracy after compression on the golden set before release.
- **Ring rollout for models** like apps: canary sites run the new model, ideally in **shadow mode** first (predict but do not act) and compare against the current model.
- **Rollback**: keep the previous model on the device; one config change reverts.
- **Upstream**: send predictions, confidence, and a **sampled** set of inputs (respecting privacy rules) for drift detection and retraining, not raw streams.
- **Privacy by placement**: process video and images on site; send events ("pallet mis-scanned at dock 3"), not footage.
- **Monitor at the edge**: model version per site, inference latency, confidence distribution, accelerator health; alert on version skew across the fleet.
- **Security**: verify model signature before load; protect weights at rest; restrict who can publish to the model channel.

## 6. Pitfalls

| Anti-pattern | Fix |
|---|---|
| Edge sites built by hand, one truck roll at a time. | Zero-touch provisioning plus fleet GitOps, rolled out in rings. |
| Everything at the edge "just in case". | Apply the four tests; keep the rest central. |
| Raw data shipped to the cloud. | Filter and summarise on site. |
| Edge AI models updated all at once. | Rings, shadow mode, on-device rollback. |
| Sites invisible when offline. | Local buffering of telemetry; last-seen and version-skew alerts. |
