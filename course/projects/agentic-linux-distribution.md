# Final project — publish an agent-first Linux distribution

Selected by the student on October 4, 2026. This is the product direction for **M10**, with dedicated [M17 T3 Code and Omarchy Quattro study](../modules/agentic-linux.md). It is a long-term project family. Each execution slice will have one Obsidian owner and a deliverable that fits within 21 days.

The [project folder](agentic-linux-distribution/README.md) records the student's six goals: **Rust, easy remote SSH, distributed system, agentic first, safety and lightweight operation on multiple remote VPS nodes**. This is the course's main practical goal. Modules develop its components and evidence; M10 integrates and publishes them. The final architecture remains open.

## First release boundary

Plan a small derivative of an existing Linux base for one declared architecture and one supported VPS profile, tested on at least two remote VPS instances. Select the base after M17; studying Omarchy does not require an Omarchy fork. The distribution should make an agent workflow a normal part of using the system. Nodes must support headless use over SSH without a desktop, GPU or local model weights.

For version 0.1, a user must be able to obtain a versioned deployable system image, boot it through the supported VPS installation path, connect over SSH, configure their own provider access, run a bounded task, inspect and interrupt it, review its changes, and recover from a documented failure. Select the image format from the target's requirements; a desktop ISO is not assumed. A setup script can be an intermediate artifact. The final publication target includes the image, build recipe and release documentation.

The first design decision must identify the intended user, one important workflow and one improvement over the existing tools. Compare that workflow with a plain upstream setup. Packaging alone does not prove that the integration is useful.

## Acceptance evidence

| Area | Required demonstration |
|---|---|
| Rust systems component | Use Rust for a suitable component owned by the project; select its boundary through a small experiment. Explain and test errors, cancellation, concurrency and resource use. Reuse R1 and existing service work; no full rewrite is required. |
| Remote SSH workflow | Show first connection with host identity verification, node inspection, disconnect/reconnect, access revocation and recovery from bad configuration. Record user steps and human time. |
| Lightweight VPS target | Declare CPU/RAM/disk limits and workload before measurement. Report base OS cost separately from added services, at idle and under bounded load. Test memory/disk pressure and bounded logs/queues. Numerical targets remain open until the first target experiment. |
| Build and installation | Record upstream versions, package inputs and build commands. Build from a clean environment and install on a fresh test target. Publish checksums and build logs. Repeatable installation is required; claim byte-identical builds only if tested. |
| Agent workflow | Show task entry, visible execution state, review, cancellation and resume. Explain which component owns each process, session, checkout and result. |
| Safety and access boundaries | Use ordinary user permissions for normal agent work. Test a denied action, cross-workspace access, untrusted instructions that request more authority, and an explicit elevation path. Keep personal credentials out of the image and logs. Record actions and demonstrate recovery. |
| Updates and recovery | Demonstrate one update and one failed-update recovery path. State what rollback restores and what needs backup. Record supported versions and known failures. |
| Distributed system | Retain M10's durable jobs, isolated workers and model-serving boundary. Demonstrate operation across at least two real remote VPS nodes, duplicate delivery, link failure, worker/server loss, cancellation and overload. Place larger services or model execution separately when needed; each small node need not contain every course component. |
| Evaluation | Compare a fixed workload with a baseline. Report correctness, latency, resource use, failures and human intervention. Separate measured results from assumptions and simulation. |
| Public release | Provide source/build instructions, component notices, installation and recovery guides, supported-target limits, release notes and an issue-reporting route. Verify the uploaded version and a fresh download when publication is authorized. |
| Learner defense | Revisit the [Agent OS design question](#agent-os-design-question) using the [five acceptance experiments](#five-agent-os-acceptance-experiments). Explain design choices and diagnose an unfamiliar failure under the shared rubric. Agent-generated artifacts alone do not establish mastery. |

Kernel development, broad hardware support, a new package manager and a replacement agent harness are outside version 0.1. M12 compiler and M13–M16 evidence remain graduation requirements; those teaching artifacts do not need to ship in the image.

## Agent OS design question

> If the LLM is the CPU, is an agent a **process**, an **application**, or a **user**?

At M10.1, sketch all three interpretations for one job. For each, identify what the scheduler runs, whose authority the worker uses, who owns its state and who pays for retries. Choose a model or combine roles. Write one prediction that could prove your design wrong.

At M10.7, revisit your answer with evidence from the experiments below. Suppose a worker dies after an external write, the user's access is revoked, and a different node takes over. What can resume, under whose identity, and whose budget applies? Trace your answer through the system. Show where the analogy breaks and defend your design against one alternative.

## Five Agent OS acceptance experiments

Run all five as part of the acceptance evidence above. Reuse one bounded job, a disposable workspace and a test endpoint that records effects independently. Before each run, state the expected invariant and pass condition. Submit the revision, setup, injection, observed trace, verdict and any limits on the claim. Link the same evidence wherever it applies.

### 1. Reproducibility (M10.2, M10.6)

Start with a fresh target, a pinned Git revision and a documented backup. Restore the service and a saved workspace without copying the old host. Supply test credentials separately.

**Pass when** the documented restore produces files matching the backup manifest, SSH works and the reference job produces the expected result. List what came from Git, the backup and operator input.

### 2. Persistence (M10.3, M10.5)

Use an external test counter. Interrupt the worker node abruptly after the endpoint records a write but before the worker saves completion. Restart the node and redeliver the job. Compare the job history with the endpoint ledger.

**Pass when** the unfinished work resumes to completion, the ledger shows one effect for that job, and the trace explains the retry decision. Show how an uncertain outcome is reconciled before retrying. Limit the guarantee to the tested endpoint and failure window.

### 3. Isolation (M10.3, M10.5)

Run two agents in separate workspaces. Have A attempt to read B's private fixture and overwrite B's output, then crash A while B continues. Check access results, file hashes and host health from outside A.

**Pass when** both accesses are denied, B finishes correctly, the host remains reachable and the audit trail identifies A's failed actions.

### 4. Self-management (M10.3, M10.4)

Give an ordinary agent a bounded service configuration change. Have it propose a diff, run a check and request activation. Try activation without approval, then approve the reviewed revision. Exercise recovery with a deliberately unhealthy update on a test target.

**Pass when** the unapproved attempt leaves the active service unchanged, the approved revision passes a live probe, and recovery restores the last healthy service. Show the approval, activated revision and probe results. Identify any state that requires a separate backup.

### 5. Resource governance (M10.1, M10.5)

Start **20 concurrent agent sessions** across the test deployment and submit one job per session. Set per-agent and shared CPU, RAM, token and API cost budgets first. Have one agent try to exceed each limit in turn, including a retry that would exhaust its budget. A metered test endpoint with a fixed price schedule can exercise billing controls without paid calls.

**Pass when** all 20 requests are accounted for, the system enforces the declared limits and unaffected work continues. Report peak active agents, queued or rejected requests, CPU and memory measurements, token counts and cost by agent and in total. Distinguish simulated charges from invoices. Twenty requests test admission and overload, with no assumption that a single VPS can run 20 workers at once.

## Sequence of bounded work

1. **Design brief and upstream comparison:** reuse M17 C1 and M5/M6 resource evidence. Decide the user, workflow, base, Rust component and supported VPS profile. Set measurable resource limits.
2. **Bootable VPS baseline:** one minimal image, the supported deployment path, a first SSH connection and a resource baseline; initially 6–9h.
3. **Agent integration:** connect the selected interface to the existing worker/service; use the original M10 integration allowance and prior M4/M5 components. Split into 6–9h slices at entry.
4. **Update and recovery:** one controlled change and a recovery drill; initially 6–9h of distribution-specific work.
5. **Distributed evaluation and defense:** reuse the original M10 workload and failure tests, split into 6–9h execution slices.
6. **Release preparation:** source/build packet, notices, guides and clean-download check; initially 6–9h, with up to 3h of review in a separate primary lesson if needed.

The distribution adds a provisional **18–30h** to M10's existing **35–55h**, giving **53–85h** for M10. M17 adds separate study time. These estimates assume a narrow derivative and reuse of working course components, including the Rust and distributed-service work. They have not yet been validated against the VPS target or image delivery method. The first target experiment and C1 must test these assumptions before build work begins. An unsuitable build host, difficult image tooling or wider scope requires a revised estimate, not unpaid extra work.

## Ownership and current state

The existing GUI collaboration owner owns T1. An existing team project remains a bounded M7/M10 contributor; it does not own this entire distribution. Each execution slice gets its own owner at activation.

Before each slice starts, select or create its one owning project, record the entry evidence and allocated hours, and set dates within the 21-day limit. No new project is active and no release date is promised by this plan. The student's publication goal is recorded; uploading an actual release follows review of the concrete artifact and task-specific publication authorization under the charter.
