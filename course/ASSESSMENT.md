# Assessment and feedback

The [roadmap](../ROADMAP.md) specifies each milestone's content. This page owns the common standard. Outcomes are **demonstrated** or **revise**, with dated evidence in the owning Obsidian project.

## Required evidence

Every milestone needs a working artifact or reproducible experiment, an explanation in the student's own words, and an unfamiliar modification or debugging task. A download, reading checkbox, passing build or AI-generated solution alone is insufficient.

| Dimension | Demonstrated when | Revision trigger |
|---|---|---|
| Correctness | Intended behavior and relevant failure cases are observed with reproducible inputs | Only a happy-path demo, missing verification, or incorrect result |
| Understanding | Student traces control/data/state ownership and explains the key mechanism and assumptions | Repeats terminology without explaining an actual example |
| Transfer and diagnosis | Student reasons through an unfamiliar change or failure, tests a hypothesis, and explains the result | Cannot adapt beyond the supplied solution |
| Evidence and judgment | Revisions, commands/conditions, measurements and limitations support the conclusion | Unsupported performance claims, confused simulation/measurement, or hidden failures |

All four dimensions must be demonstrated; a strong demo does not compensate for unexplained behavior. Use a short diagnostic early to credit prior knowledge and target instruction.

## Project checkpoints

Use the same standard during the [project route](../ROADMAP.md#project-route). Before a slice, agree on observable behavior and a relevant failure case; after it, inspect the actual artifact/output and have the learner trace the mechanism. Add an unfamiliar variation when assessing mastery. A useful failure with a reasoned next experiment can close a learning session without passing the milestone.

Map each accepted artifact to the exact criteria it demonstrates and record remaining gaps. Reuse a runner or failure trace across milestones only when it supports their distinct claims; neither shipping a component nor finishing reading automatically completes a subject. Proofs, controlled experiments and source traces remain valid hands-on evidence for foundations and advanced modules.

## Assessment session

1. Name the milestone and exact criteria being assessed. Read earlier evidence first.
2. Student demonstrates the artifact/experiment and explains one path end to end.
3. Teacher introduces a small unseen variation or failure. Ask for a prediction before execution.
4. Record the result for each dimension, assistance used, links to evidence and the smallest remaining gap.
5. For `revise`, assign focused practice and reassess that gap with a fresh variation. Reuse already valid evidence; no arbitrary restart or penalty.

AI assistance is welcome during practice. During assessment, the teacher supplies the scenario and can clarify it; the student supplies the reasoning. If substantial hints or generated solutions are needed, record the support and use another variation before crediting independent transfer. Providing a requested worked explanation is teaching, not passing an assessment.

## Advanced work and capstone

Advanced milestones add a bounded research comparison or reproduction: state the claim, inspect its source, define a controlled test, report results and limits. Derive relevant quantities such as memory costs rather than copying them without assumptions. A failed reproduction can demonstrate understanding when the method and explanation are sound.

The capstone requires a design defense, evaluation workload and failure experiments. Record exact artifacts/revisions, deployment topology, model/runtime/hardware conditions, correctness and errors, latency/resource use, human interventions and unresolved limitations. Demonstrate cancellation, overload, worker/server loss and recovery. Use real multi-host execution for the distributed-agent claim; simulation can support an inference-parallelism analysis but must be labeled as such.

For M10, record a separate verdict for each of the [five Agent OS experiments](projects/agentic-linux-distribution.md#five-agent-os-acceptance-experiments). Missing observations leave a claim unverified. In the [design defense](projects/agentic-linux-distribution.md#agent-os-design-question), assess how the learner connects scheduling, authority, state ownership and cost to those traces. Accept any defensible mapping of the roles. Vary one failure condition for the independent diagnosis.

## Deliverable acceptance versus learner mastery

Apply [M11 engineering practice](modules/engineering-practice.md) to substantive course deliverables: identify the candidate revision, acceptance criteria, verification and review evidence, unresolved limits and recovery method before recording accept/revise. PR approval, merge permission and deployment permission are separate decisions. A result can meet its requirements while the learner still needs assessment of understanding; preserve both judgments distinctly.

## Systems evidence — September 30, 2026

Use the [R1/K1–K5, F0/O/N/S and D1–D3 criteria](modules/systems-foundations.md). M12 requires learner-authored compiler/VM behavior, semantics-preserving transformation evidence and an unseen extension or bug diagnosis; a copied interpreter is insufficient. M5 requires OS/network/security mechanism explanations with failure experiments, beyond command familiarity. M7 storage requires stated commit/recovery assumptions and transaction-history reasoning; process-kill tests do not prove power-loss safety. Reuse demonstrated evidence across modules and record only remaining gaps.

## Core-foundations evidence — September 30, 2026

[M13–M15](modules/core-foundations.md) use A1–A4, ALG1–ALG4 and DM1–DM4. Require a machine trace and controlled experiment, algorithm cost/correctness reasoning, and proofs/derivations with explicit assumptions. A mathematical artifact can be a proof plus counterexample/simulation rather than a software build. Each needs learner explanation and an unfamiliar variation. Diagnostics credit existing mastery; unsupported assumptions based on Python experience do not. F0 evidence is credited through M13 and reused in M5, never reassigned as a second requirement.

## Programming-paradigm evidence — September 30, 2026

[M16 P1–P4](modules/programming-paradigms.md) require one shared contract exercised through FP and object-oriented designs, explicit effect/state boundaries, a substitution counterexample, type-model limitations, and a small Rust transfer after R1. The learner defends two changes and independently handles an unfamiliar variation. Existing syntax, tests and ADR evidence can be reused; fixtures support tested cases, not universal equivalence. Require reasons for the chosen combination of styles rather than a preferred pattern name.

## Evidence record

In the owning Obsidian project, record: date, milestone/criterion, focused time, artifact/revision and output links, student explanation, unfamiliar scenario, assistance, dimension results and next step. Preserve historical completion when the curriculum changes; record additional requirements as new gaps linked to the approved change.

## M7 broker evidence — added September 28, 2026

The required [RabbitMQ/Kafka module](modules/message-brokers.md) uses the same artifact, explanation and unfamiliar-change rubric. Require both bounded lab results and a justified transport choice. Inspect the crash-after-effect/before-ack-or-commit case, duplicate handling, retry/overload limits and replay/ordering evidence. A single-node lab does not grant the separate multi-host failure criterion, and broker-level delivery guarantees do not establish exactly-once external effects. Preserve earlier queue evidence and assess only unmet criteria.

## University-source assessments — September 28, 2026

For the [selected MIT/Stanford route](../materials/university-course-integration.md), require a paper claim with assumptions and a counterexample/failure history, plus a short independent design defense. MIT selections add concurrent-history and protocol reasoning; Stanford selections add a simple baseline, development/held-out separation, scorer validation and error analysis. Reuse valid existing evidence and assess only gaps. Our adapted checkpoints are not university exams, grades or full-course completion. If using original assignments, inspect their current collaboration rules; retain learner authorship and keep MIT lab solutions private. No public recording, peer grading or university access is presumed.

## Agentic Linux evidence — October 4, 2026

[M17](modules/agentic-linux.md) requires a source trace, service/access experiment, reversible desktop change and comparison. Credit the existing M4 GUI trace only when demonstrated. Assess explanation and an unfamiliar failure as well as the artifact. The [M10 distribution](projects/agentic-linux-distribution.md) adds fresh installation, update/recovery and release evidence to the retained distributed-system criteria. Public availability, a booting image and learner mastery are separate facts. Record each accurately.

The [six project goals](projects/agentic-linux-distribution/README.md) now guide the final evaluation: a suitable Rust component, easy SSH operation, distributed behavior across remote VPS nodes, agent control, enforced safety and measured resource use. Set numerical limits and a workload before claiming the system is lightweight. Retain per-module evidence as the project develops; publication does not replace explanation or unfamiliar-failure assessment.

## Agent Skills evidence — October 16, 2026

[M18 AS1–AS4](modules/agent-skills.md) requires a learner-authored skill, evidence of correct and inappropriate activation, no-skill comparison on fixed fixtures, held-out cases, failure analysis and version/disable behavior. Explain which behavior comes from instructions and which boundaries the host enforces. Defend an unfamiliar trigger, missing-tool or misleading-input scenario. A skill can fail to improve outcomes while the learner demonstrates sound evaluation; installation and a polished generated skill do not prove mastery. Reuse M1/M4/M11 evidence for the criteria it already supports.

## MCP evidence — October 17, 2026

[M19 MC1–MC4](modules/mcp.md) requires a learner-explained protocol trace, a learner-authored server with validated inputs and tested error/missing-data cases, a two-host comparison under fixed conditions that includes a CLI or skill alternative, and denied-operation evidence for untrusted content, path scope and destructive tools. Explain which process executes each action and what the server, host and operating system each enforce. Defend an unfamiliar protocol or attack variation. A configured third-party server or working demo does not prove mastery; a supported conclusion that MCP adds no value for a workflow is acceptable. Reuse M1/M3/M4/M18 evidence for the criteria it already supports.

## Computer-use evidence — November 28, 2026

[M20 CU1–CU4](modules/computer-use.md) requires a learner-explained screenshot-loop trace, one task compared across pixel, element-reference and code action spaces under fixed conditions with repeated runs, a final-state check that does not rely on the agent's report, and denied-operation evidence for untrusted page content, an unapproved consequential action and cancellation. Explain which process executes each action and what the container, harness and model each enforce. Defend an unfamiliar page, fault or attack variation, and say what a small sample does and does not show. A recorded demo does not prove mastery; a supported conclusion that a task should not use computer use is acceptable. Reuse M1/M4.9/M5/M19 evidence for the criteria it already supports.
