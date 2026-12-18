# Workload forecast and scheduling method

## December 17 capstone acceptance — v1.15

The [five M10 experiments](projects/agentic-linux-distribution.md#five-agent-os-acceptance-experiments) share the existing install, recovery, isolation, update and overload runs. Use the design brief and defense for the role comparison. Keep **53–85h for M10** and **629–971h total** provisionally. At M10.1 check that the existing worker, fault fixtures and usage meter support the 20-session run. Reforecast any missing instrumentation before scheduling the slice.

## November 28 computer-use addition — v1.14

Required [M20](modules/computer-use.md) adds **13–18 directed hours**, taking **616–953 → 629–971h**. CU1 trace 2–3h, CU2 action-space comparison 5–7h, CU3 verification and evaluation 3–4h, CU4 boundary experiments 3–4h. It reuses the runner fixtures, the M4.9 code-mode evidence, M5 S1 isolation and M19 MC4 untrusted-content work without charging them again. The optional Cua pilot stays outside the total unless it substitutes for CU3. No new weekly lane, deadline or owner; the 15h cap is retained.

## November 16 feedback-to-fix loop — v1.13

Required [M11 E7](modules/engineering-practice.md#feedback-to-fix-loop-e7) adds **4–6 directed hours**, taking M11 from 12–18h to 16–24h and the total from **612–947 → 616–953h**. Intake 1h, fix 1.5–2h, lesson 1–2h and defense 0.5–1h, including the selected reading. It reuses the runner and the checks from the agent review/CI lab, counted once. It has no deadline and needs no new owner: it follows the review lab in the same owner, as one project slice of about two weeks at three project hours a week.

## November 15 code-mode comparison — v1.12

Required [M4.9](modules/agent-harnesses.md#checkpoints) adds **3–4 directed hours**, taking M4 from 39–60h to 42–64h and the total from **609–943 → 612–947h**. It reuses the M1 fixture habits and the Pi codemode reading that M19 MC3 already needs, counted once. It has no deadline and needs no new owner: it runs inside the M4 owner or as an early two-hour exploration plus one core session.

## November 15 M2/M3 pairing — v1.11

M3 no longer waits for M2 to finish; the two run as one [paired track](CHARTER.md#workload-and-teaching-rhythm). No estimate changes: M2 stays 25–45h, M3 stays 35–55h and the total stays 609–943h. Pairing reorders hours and adds none, so each milestone advances at about half the pace it would have alone, and a runner window planned for M2 alone holds less of the runner. Split the week between one M2 increment and one M3 increment, and reforecast both from observed pace.

## October 17 MCP addition — v1.10

Required [M19](modules/mcp.md) adds **13–18 directed hours**, taking **596–925 → 609–943h**. MC1 trace 2–3h, MC2 server 5–7h, MC3 host comparison 3–4h, MC4 boundary experiments 3–4h. Claude Academy A7/A8 are now charged here; the MCP chapter of the A6 API course, already reserved inside M3/M4, counts once where it overlaps with MC1. Reuse the runner, the M4 Pi trace and M18 evaluation fixtures without charging them again. No new weekly lane, deadline or owner; the 15h cap is retained and the temporary lower live allocation still applies.

## October 16 agent-skills addition — v1.9

Required [M18](modules/agent-skills.md) adds **12–18 directed hours**, taking **584–907 → 596–925h**. Existing M1–M17 allocations and credit remain. AS1–AS4 includes preparation, experiments and assessment; do not add the existing three-hour skill trial again if it demonstrates overlapping criteria. Later blocks consume future core/lab or project capacity and displace another block in sequence; no new weekly lane or changed deadline. The 15h charter cap is retained. The live overview currently allocates only 10h/week to the course October 16–29, so the full-capacity week figures below are scenarios, not the live calendar. The October 4/6 estimates below preserve their historical context.

## October 6 teaching revision

Project-first delivery changes the use of existing hours, not the 584–907h provisional scope estimate. Within the 10 core/lab hours, normally use about 7h for attempts, building/debugging, experiments and feedback and 3h for focused concepts, sources and explicit completion work. The 3h project and 2h exploration allowances remain; assessment is included, and overlapping artifacts count once. See the [charter](CHARTER.md#project-first-teaching--adopted-october-6-2026).

The [first runner slices](PROJECTS.md#select-the-next-hands-on-slice) initially use 14–20 of the restart window's maximum 30 core/lab hours. Diagnose the remaining language-course work before claiming it fits. This changes teaching practice immediately without adopting the separate 78–126h alpha proposal or converting advanced subjects to electives. Existing deadlines and October 12 return remain.

The numerical forecast was updated October 4, 2026 for curriculum v1.7 and is retained in v1.8; the prior v1.6 forecast is preserved in the [snapshot](../HISTORY.md#2026-10-04-before-agentic-linux). This is a teacher's planning estimate, not measured learner effort or an agreed graduation date. The learner's progress record owns calendar dates, tasks and actual hours. The [charter](CHARTER.md) and [roadmap](../ROADMAP.md) retain authority over outcomes.

## Estimate the remaining work once

The archived tool-cycle assessment credits M1. JS/Node has no subsequent assessed checkpoint or actual-hour record in its current project log; diagnose it before deducting further work. These ranges assume focused selections, the same evolving agent, and learner-authored experiments. They include instruction, readings, implementation, explanation and assessment. They are intentionally wider than the earlier compact foundation timeboxes.

| Milestone | Remaining directed hours, provisional | What the estimate buys |
|---|---:|---|
| M1 | 0 | Existing demonstrated tool-cycle work remains credited. |
| M2 | 25–45 | JS/Node/Bash completion and process runner; TypeScript language work is charged to M3 below, although it also satisfies M2. |
| M3 | 35–55 | Boot.dev TS, typed agent, validation/state/provider boundary, selected agent-component lessons and API-course share. |
| M4 | 42–64 | Small-to-large source traces, Pi extension, worker adapter, terminal/GUI ownership, the 3–4h code-mode comparison and remaining API-course share. An estimated 6–10h of the former M4 envelope is allocated to Rust readiness and transferred to M12 R1. |
| M5 | 69–100 | Former F0 machine allowance transferred to M13; OS/concurrency mechanisms, socket/packet/failure experiments, security and existing operation/container/recovery labs; module breakdown counts overlap once. |
| M6 | 35–55 | Python/tensor/attention bridge as needed, generation/cache/memory accounting and a single-host serving experiment. |
| M7 | 70–105 | Existing 50–75h MIT/broker/coordination/comparison selection plus 20–30h D1–D3 local storage/index/transaction/recovery foundations. |
| M8 | 20–35 | Kubernetes lifecycle, networking/state/resources and recovery using the existing service. |
| M9 | 40–65 | Selected kernels/vLLM/batching/quantization/speculation/parallelism study and bounded measurements. |
| M10 | 53–85 | Existing 35–55h integration/evaluation/failure defense plus 18–30h for a narrow distribution image, update/recovery and release packet. Reuse prior components; reforecast after the base/target decision. |
| M11 | 16–24 | Initial Git/recovery/testing/review/ADR/acceptance instruction woven through M2–M4 (12–18h), plus the 4–6h E7 feedback-to-fix loop after the review lab. |
| M12 | 60–95 | R1 Rust foundations and K1–K5 typed language/compiler/VM/optimization/backend/rustc defense; includes the reading-bridge allowance transferred from M4. |
| M13 | 24–36 | A1–A4 representation/logic, instruction execution/calls, cache/pipeline and link/load; includes former F0 6–10h. |
| M14 | 30–45 | ALG1–ALG4 analysis, structures, graphs and algorithm design; targeted Python/Rust implementations and correctness defense. |
| M15 | 24–36 | DM1–DM4 logic/proofs, induction/recurrences, discrete structures/invariants and counting/probability. |
| M16 | 24–36 | P1–P4 functional programming, OOD, types/Rust transfer and comparative design; additional depth beyond already-budgeted language syntax. |
| M17 | 24–36 | T2 Linux service, Q1 Quattro architecture, Q2 reversible extension and C1 comparison, each 6–9h. T1 reuses existing M4 GUI work. |
| M18 | 12–18 | AS1 selection/anatomy 2–3h, AS2 authoring 4–6h, AS3 evaluation 4–6h, AS4 maintenance/transfer 2–3h. Existing M11/M4 instruction and genuinely shared experiments count once. |
| M19 | 13–18 | MC1 protocol trace, MC2 learner-built server, MC3 two-host and CLI/skill comparison, MC4 boundary experiments; includes A7/A8. |
| M20 | 13–18 | CU1 screenshot-loop trace, CU2 three action spaces on one task, CU3 independent check and evaluation, CU4 boundary experiments. |
| **Total** | **629–971** | Directed study and practical work, before contingency and optional exploration. |

This is a first bottom-up planning envelope, not an empirical prediction. A lower bound assumes substantial reuse and quick prerequisite mastery. The upper bound is not a guarantee: unfamiliar mathematics, full resource completion, unavailable hardware or repeated assessment gaps can exceed it. Update the affected row using observed pace, not arbitrary compression.

## Overlap ledger

- **One runner → typed agent → adapter → service → distributed capstone.** Initial implementation belongs to its first milestone; subsequent rows pay for the new mechanism, integration and fresh assessment. No repeated greenfield agent builds.
- **MIT D1–D6: 20–27h inside M7**, replacing generic distributed-theory reading. The broker selection's **16–18h is also inside M7**, including its two six-hour labs. Shared failure traces are performed once; theory and hands-on experiments are distinct work. The remainder of M7 covers orchestration, integration and comparison.
- **Stanford S1–S4: 20–28h inside M3/M4/M7/M10**, replacing equivalent component, harness, comparison and evaluation lessons. Do not add a second Stanford course total. Use the same baseline and evaluation fixtures.
- **M11's 16–24h is separately counted once.** On a week containing two hours of initial Git instruction, deduct those two hours from that week's M2/M3 lesson allocation. Later routine review is already included in each artifact's effort, not another M11 surcharge.
- **October 1 M11 delivery substitution:** the [agent review/CI experiment](projects/agent-review-ci-lab.md) uses up to six hours already reserved for the generic delivery/recovery slice, including setup and assessment. No added hours in the total. E7 (v1.13) is separate, later work on the same artifact and is the only M11 addition since. Reuse one small artifact and existing tooling; narrow or reforecast if setup exceeds the estimate rather than hiding extra work.
- **Boot.dev JS/TS completion remains required.** JS is charged to M2; TS to M3. Selected source explanations do not imply that either course is complete.
- **The Claude API course remains a completion goal.** Reserve roughly 14–20h across M3/M4 for its approximately nine hours of content plus practice; this allowance is inside those rows. Shared exercises can count once, but unviewed/uncompleted content cannot be silently removed. Recheck actual remaining content and pace at entry.
- **Terminal pilot: four hours within M4's estimate**, potentially performed early using the project allowance. Debit it from M4 when completed; no extra four-hour addition. GUI and worker trials are also M4 work.
- **September 30 systems change:** M12 +60–95h, M4 −6–10h for the transferred Rust bridge, M5 +30–40h and M7 +20–30h: net **+104–155h**, taking 342–543h to 446–698h. These are planning assumptions, not measured learning pace. [Module breakdown](modules/systems-foundations.md) defines the scope. At v1.4 F0 was inside M5; the subsequent transfer below supersedes that placement. Storage remains inside M7.
- **September 30 core-foundations change (v1.5):** M13 +24–36h, M14 +30–45h, M15 +24–36h, M5 −6–10h transferred F0 = net **+72–107h**, taking 446–698h to **518–805h**. [Module](modules/core-foundations.md) defines selected depth, not three full university-course workloads. Existing parser/index/protocol applications remain in their original estimates; new rows pay for dedicated analysis, proof and machine instruction, reusing valid artifacts without duplicate assignments. Reduce estimates after diagnostics demonstrate prior mastery.
- **September 30 paradigms change (v1.6):** M16 adds **24–36h**, taking 518–805h to **542–841h**. P1 6–9h + P2 6–9h + P3 4–6h + P4 8–12h include the shared lab and design assessment. M2/M3/R1 syntax stays in its existing rows; M11 review/ADR introduction and M7 retry/distribution guarantees are not charged again. Reuse the existing task component and fixtures; diagnostics may credit already demonstrated design outcomes.
- **October 4 agentic Linux change (v1.7):** M17 +24–36h and M10 +18–30h = **+42–66h**, taking 542–841h to **584–907h**. T1 source tracing remains in M4; general Linux instruction stays in M5; C1 is performed once in M17 and reused by M10. The release addition assumes one base, architecture and tested target. Image tooling and host suitability remain uncertain; C1 must check this estimate before activation. New blocks consume later course capacity; they do not add a parallel weekly lane or move existing dates.
- Reuse R1 ownership/types in M4, N3 failure traces in M7, and S1 sandbox/permission evidence in the existing container lab. Rust channel/async evidence belongs to O3; do not assign another mandatory executor project.
- Full original MIT labs, full Stanford coursework, Cua/tool trials beyond M20, Rust beyond R1/K1–K5, Python native extensions, embedded systems and the optional TypeScript plugin project are excluded from the required total. Exploration can sample them; activating a larger elective consumes course time and changes the forecast.

## Capacity and uncertainty

The normal **15h week** provides **13h directed work** (10 core/labs + 3 project) and **2h exploration**. Thus 629–971 directed hours imply approximately **48–75 active study weeks** before contingency. A provisional **20% revision/recovery allowance** gives approximately 755–1165 directed hours, or **58–90 active study weeks**, plus explicit breaks. These are planning ranges, not an agreed finish date. The allocation between core and project work can be adjusted explicitly within the total; a project-slot bottleneck can lengthen the calendar.

Planned breaks contribute zero required hours and create no catch-up debt; record them, and the date study resumes, in the learner's own plan.

## Make projects small enough to execute

Keep one primary module and one bounded practical project. Milestone-hour estimates are not permission to put 60–110 hours into a three-week side project. At the usual three project hours/week, a practical slice can use at most nine hours; a primary teaching block has its separately allocated core/lab time.

Before activation, write a useful independent deliverable, entry evidence, estimated hours, acceptance test and owner. Split a larger section into separate project owners before scheduling it; preserve its tasks and evidence through the learner's planning system's structural-change workflow. The current Linux/coordination backlog particularly needs subdivision before activation. Calendar labels alone cannot make that backlog fit a 30-hour sprint.

Use rolling planning: commit the next two study weeks, use a third week only as an explicit bounded completion/review window, and keep distant dates provisional or unassigned. If an initial diagnostic shows the active scope cannot fit, split it at entry instead of repeatedly extending its deadline. Resource-completion work remains owned and visible when capability practice is split.

## Evidence needed at restart

Before restarting after a gap, inspect the learner's actual work rather than dates or prepared material. Credit only demonstrated checkpoints, then run a short diagnostic of the next milestone's entry skills and start the first build increment from what it shows.

At each weekly review, record actual focused hours, one explanation/artifact and the smallest remaining gap in the owning project. At a milestone assessment, replace that row's forecast with demonstrated work plus a new estimate for unmet criteria. Changes to agreed deadlines still follow the charter.

## VPS direction clarification — October 4, 2026

The [six project goals](projects/agentic-linux-distribution/README.md) guide existing Rust, SSH/Linux, distributed-system and resource-measurement work toward one product. They do not create a second build allocation. The October 4 584–907h range was provisional (now 596–925h with M18); it is not a validated estimate for a selected VPS profile. Check the Rust component, image delivery path and measured resource limits at the first target experiment. Reuse M12/M5/M7 work and update the estimate if that scope does not fit. Existing dates and the 15h weekly cap remain.
