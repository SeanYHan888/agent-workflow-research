# “The Next Scaling Problem”: source review

Research date: November 28, 2026. Question: what can a learner in this course take from the post, and does the course already teach it? Disposition: material and exercise additions inside existing outcomes (M3, M5, M7, M10). No milestone, criterion or estimate changed. Nothing was installed or run.

## The post

[The Next Scaling Problem](https://tetral.ai/blog/the-next-scaling-problem/), by Yang Li, September 6, 2026, on the blog of Tetral, the author's open-source cloud agent platform. It is a builder's account of the author's own system and ends with the company's bets. The system is described as an alpha on a personal k3s cluster.

The argument: scaling cloud agents is not the same as adding sandboxes. “A computer should be something the agent calls, not somewhere the agent lives.” The agent runtime should be a replaceable process that owns no durable state. Sessions, events, queues, credentials and policy live in separate services, with PostgreSQL as the only recovery authority. Computers are allocated only when a shell or file tool needs one. The author then argues that the next limits are authorization, identity, storage and build/test capacity rather than model inference.

## What is worth learning

| Lesson | Where the post shows it | Course connection |
|---|---|---|
| Commit the step before its effect. Each declared operation has a stable identity that works as an idempotency key; a retry returns the stored receipt, and the same identity with different content is rejected. | “Write ahead of execution” | Already required: [M3.4](../course/modules/typed-agent.md#checkpoints) and M7 [D2/D3](../course/modules/systems-foundations.md#m7--storage-before-distributed-state-2030h-inside-m7) |
| A lost worker's open requests are marked failed, not resumed. “The protocol cannot make an arbitrary external system transactional.” | Same section; `runtime_pod_lost` | Already required: M3.4 recovery policy; the [M7 broker reasoning](../course/modules/message-brokers.md#required-reasoning-and-acceptance) on uncertain external effects |
| The model's context is a projection of a stored record. Compaction changes what the next request loads, never the stored history. | The event table and session-message projection, adapted from OpenCode | Added as a comparison reading for M3.3/M3.4 |
| Inbox row and queue job in one transaction; the notification is only a wake-up and polling recovers lost ones. | “Durable delivery” | Already required: outbox/inbox analysis in M7 |
| A timeout does not hand work to someone else. Work moves only after the old holder is proven gone, and every write carries the holder's identity so a stale one is rejected. | Fencing by binding generation and pod UID | **Gap.** The roadmap requires leases in M7 but no guide taught fencing. Added to the M7 broker reasoning |
| Holding a credential and being allowed to act are separate decisions. The agent process holds no provider key; a gateway adds it to the outgoing request. A deterministic tool gate runs before any optional reviewer model. | “Calling the model” and “A separate decision” | **Partial gap.** M5 S1, M19 MC4 and M20 CU4 test refusals; none separated the two checks. Added to M5 S1 |
| Where the agent lives is an architecture choice: on the machine it operates, or outside it, calling machines as resources. | “Computers as resources” | Added to the M10 design brief as a question to settle with evidence |
| Rejected calls, overturned reviews and corrections become evaluation data. | “Work that compounds” | Already required: [M11 E7](../course/modules/engineering-practice.md#feedback-to-fix-loop-e7) |
| Once agents are fast, the build and test loop sets the pace. The author's full validation pass takes about thirty minutes. | “Scaling the system around intelligence” | Already present: the [agent review/CI lab](../course/projects/agent-review-ci-lab.md) measures human review effort and CI |

## What was checked

The [Tetral repository](https://github.com/tetral-ai/tetral) is MIT-licensed. Checked at commit `6a747ad1aaf3` (November 17, 2026), read through the GitHub API without cloning.

| Claim in the post | Where in the repository | Result |
|---|---|---|
| Durable state uses `session_events`, `session_messages` and `session_bridge_operations` | `database/README.md` role-grant tables | Confirmed, together with a separate `session_event_idempotency_keys` table |
| A lost pod's open requests are failed, and losing the runtime never releases the session's sandbox | `services/job-runner/runtime_pod_lost.go` | Confirmed. The file header: “Runtime custody is disposable; losing it never releases the Session's Sandbox.” |
| Work is fenced by pod identity, and a timeout alone does not reassign it | `services/job-runner/README.md`, “The binding fence and pod visibility” | Confirmed and more careful than the post. A binding names the pod UID and process ID. Only a fresh API read showing the pod absent or replaced proves loss. A cached deletion timestamp, an IP change or a missing cache entry cannot. A failed confirming read means retry without inferring loss. |
| A deterministic tool gate with an `approve_for_me` reviewer mode | `services/agent-runtime/packages/core/src/tools/tool-gate.ts` | Confirmed: three modes (`full_access`, `ask_for_approval`, `approve_for_me`). A reviewer failure falls back to asking the user. It never becomes permission. |
| The runtime's turn logic is a pure reducer | `services/agent-runtime/packages/core/src/thread-loop/turn/reducer.ts` | The file exists. Its purity was not read. |
| Coordinated and independent multi-agent work can spend similar tokens per result | Anthropic's multi-agent research post | Not opened |
| Bun's Rust port and TypeScript's Go port improved speed and memory | The Bun and Microsoft posts | Not opened; attributed figures only |
| `temperature`, `top_k` and `top_p` are deprecated on newer Claude models | Claude Messages API reference | Not opened; recheck before teaching sampling |

## Read it critically

- **There are no measurements of the system.** No load, latency, throughput or recovery numbers are given. The only figures are the author's development-loop timings.
- **The architecture choices are argued, not compared.** Kubernetes pods, Firecracker and Temporal are set aside by reasoning, without an experiment. Choosing PostgreSQL as the single recovery authority is a reasonable design that the post does not test against alternatives.
- **The reviewer model is not evaluated.** The post says it may use the same model as the acting agent and that its policy is early. Treat an LLM reviewer as optional depth. It does not replace a deterministic boundary.
- **The limitations are stated honestly.** Placement is not capacity-aware, backpressure is not connected, multi-node recovery has not been demonstrated, and a rollout interrupts in-flight turns. The course's M7 and M10 evidence requires the multi-node and overload results this alpha lacks.
- **Scale differs.** The post is about a hosted multi-tenant platform. The course's distribution runs on a few small VPS nodes. The fencing and credential lessons transfer, but a pod-churn argument does not by itself justify Kubernetes for the capstone. M8 and M10.1 decide that with measurements.

## Sources read

The post; the Tetral repository files named above. Not opened: the post's other linked articles (Manus, E2B, Modal, Cursor, OpenCode, Codex auto-review, Claude Code auto mode, Anthropic's managed-agents, containment and multi-agent posts, Bun, TypeScript, Stripe, Cloudflare and the OpenAI posts).
