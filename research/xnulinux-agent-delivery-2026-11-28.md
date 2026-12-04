# xnulinux: source review

Research date: November 28, 2026. Question: what can a learner in this course take from this repository, and does the course already teach it? Disposition: an example source for existing outcomes (M2, M3, M5, M10, M11). No milestone, criterion, estimate or module guide changed. Nothing was cloned, installed or run.

## The repository

[AFK-surf/xnulinux](https://github.com/AFK-surf/xnulinux), created November 20, 2026 and published November 23, by Heyang Zhou (a co-founder of AFK AI, Inc.) and contributors. It builds XNU, the open-source kernel of macOS, as a Linux kernel module, so macOS processes run beside Linux processes on one arm64 machine with no hypervisor between them. Read at commit `b180a6a425fb` (November 28, 2026) through the GitHub API.

It is a repository, not an article. No write-up of how it was built was found: the company site returned an empty page to the fetcher, and the tree has no `AGENTS.md`, `CLAUDE.md` or other agent instruction file. The lessons below come from its pull requests and documents.

The kernel work is outside this course: the [charter](../course/CHARTER.md#destination-and-scope) lists kernel development as an optional specialization. What transfers is how changes are checked and reported. Of 27 pull requests sampled, 26 end with a “Generated with Claude Code” footer, so the pull request bodies are examples of agent-written delivery reports that a maintainer accepted.

## What is worth learning

| Lesson | Where the repository shows it | Course connection |
|---|---|---|
| A killed child is not a child that exited. A bring-up test read only the exit-status byte of the wait status, so a child killed by a signal read as “exited with 0” and the test passed in the one case it existed to catch. | [PR #84](https://github.com/AFK-surf/xnulinux/pull/84) | Already required: [M2.3 and M2.5](../course/modules/programs-and-processes.md#checkpoints) (nonzero exit, exit signal). A real-world instance for the fake-worker and cancellation labs |
| A check must be shown to fail. A tool unpacked a truncated download and exited 0. A comparer printed “0 differences” when one side lacked a whole component. A boot script missed a panic late in a long log. | [PR #86](https://github.com/AFK-surf/xnulinux/pull/86), [PR #93](https://github.com/AFK-surf/xnulinux/pull/93), commit “a panic in a long run's log is still a panic” | Already required: [M11 E3](../course/modules/engineering-practice.md#learning-sequence-and-tests) (observe a failing test) and the seeded defects in the [agent review/CI lab](../course/projects/agent-review-ci-lab.md) |
| A test should not share code with what it tests. The linker's output is read back by a reader that shares nothing with the linker, “so a mistake is not made a second time in its test”. | PR #93 | Already required in spirit: [M20 CU3](../course/modules/computer-use.md#course-sequence) independent final-state check; a useful rule for M11 E3 |
| A pull request as an evidence record. It states the gap, the change, a green run and a deliberately broken red run, what the job does not do on purpose, and two decisions left to the maintainer. | [PR #106](https://github.com/AFK-surf/xnulinux/pull/106) | Already required: M11 E5 focused PR description and the [review and acceptance packet](../course/modules/engineering-practice.md#review-and-acceptance-packet). A model to compare a learner's packet against |
| Report what still fails and what was not run. A race fix gives boots per build in a table, lists the crashes that remain “so nobody takes them for it”, and has a “Not run” section. | [PR #40](https://github.com/AFK-surf/xnulinux/pull/40) | Already required: [M10](../course/modules/capstone.md#defense) reporting of correctness and human intervention; M20 CU3 repeat runs |
| A narrow contract between two systems. One shared header: named calls, one request struct per call, a version number, a retired call number left as a comment, and a host that logs an unknown call and continues. | `xnu-patches/include/linux64_abi.h`; [docs/production.md](https://github.com/AFK-surf/xnulinux/blob/main/docs/production.md) §2 | Already required: [M3 contracts and validation](../course/modules/typed-agent.md#checkpoints), M19 schema and versioning. The C is not required reading; the shape is the lesson |
| A boundary enforced by a check. The licence line between the Linux side and the XNU side is a rule (“calls Linux only through `fki_*`”) and CI rejects any source file without a licence header. | README “Repository layout and licenses”; `.github/workflows/modules.yml` | Already required: M5 S1 and M19 MC4 distinguish an enforced boundary from a stated one |
| A ledger of shortcuts. Every stopgap is a row, “Now / Replace with”, ordered by what it costs if left in place, with finished rows marked done. | [docs/production.md](https://github.com/AFK-surf/xnulinux/blob/main/docs/production.md) | A format option for the [M10 release brief](../course/projects/agentic-linux-distribution.md) and M11 E4 decisions |
| Name the real isolation boundary. “The tenant boundary is the VM (or the machine), never the Linux”: the guest kernel runs with the host kernel's privilege, so a compromised guest owns the host. | [docs/hosted-service.md](https://github.com/AFK-surf/xnulinux/blob/main/docs/hosted-service.md) §3 | Already required: [M5 S1](../course/modules/systems-foundations.md) sandbox boundaries; M10 safety |
| An installer needs a way back. Two installers left a service, a boot unit and a reduced-memory kernel command line with no removal; the fix adds `remove`, says what it removed and kept, and is checked across two reboots. | [PR #92](https://github.com/AFK-surf/xnulinux/pull/92) | Already required: M5 supervised worker start/stop and M10 failed-update recovery |
| Each step ends with proof. The bring-up plan lists five steps and says each “ends with dmesg proof”. | [docs/m2.md](https://github.com/AFK-surf/xnulinux/blob/main/docs/m2.md) | Same rule as the session brief's one observable acceptance check |

No gap was found. Each lesson has an existing criterion; the repository supplies concrete cases for them.

## What was checked

| Statement | How | Result |
|---|---|---|
| Pull requests are agent-written | The bodies of 27 pull requests (#11–#107, three authors) searched for the Claude Code footer | 26 carry it. Which model, how many sessions and how much human editing are not stated anywhere |
| No agent instructions are published | The full tree at the commit searched for `AGENTS.md`, `CLAUDE.md`, `.claude`, `.cursor` | None |
| The interface is versioned with named calls | `linux64_abi.h` read | Confirmed: `LINUX64_ABI_VERSION 5`, `enum linux64_call`, a retired number 225 kept as a comment. The header's request structs were not read past the enum |
| PR #84's bug and fix | Its description read | Confirmed as described, with a before/after table. The assembly was not run |
| PR #106's red run | Its description read | It links a green and a deliberately failing workflow run on the author's fork. The runs were not opened |
| The README's boot and performance figures | Not checked | Attributed only. Nothing was built or booted |
| The 30-minute stress run “with no panic and no crash report” | Compared with PR #40 | PR #40 lists three to five crashing processes per boot on a different host type. The two statements describe different configurations and are not reconciled in the repository |

## Read it critically

- **The method is invisible.** The repository shows accepted results, not prompts, harness, rejected attempts or review effort. It cannot show how much human direction a pull request needed, which is what the [agent review/CI lab](../course/projects/agent-review-ci-lab.md) measures.
- **Self-reported checks.** “Checked” sections are the author's own account. A reviewer still has to open the linked run or repeat the check. A well-written report is not evidence by itself.
- **One week old.** Most history is one person's, and about thirty pull requests from one contributor merged within two days. Review depth on those is unknown.
- **Its safety posture is not a model.** The hosted system runs with code-signing enforcement relaxed and system integrity protection partly off, and the documents say so. The honest statement is the lesson; the configuration is not.
- **Do not read the kernel code for this course.** The register-sharing table in `docs/m2.md` could later support M13 A2 or M5 O1 as optional depth. It needs exceptions and page tables first and replaces no assigned material.

## A first use

In the M2 fake-worker lab, before reading PR #84: the learner predicts what the runner reports when its child is killed by a signal instead of exiting, then tests it. PR #84 is read afterwards as the same mistake in someone else's test. This is an example inside M2.3/M2.5 time, not an added exercise.

## Sources read

The README; `docs/production.md`, `docs/hosted-service.md` and `docs/m2.md` (first 150 lines each); `linux64_abi.h` (first 70 lines); the descriptions of pull requests #40, #84, #86, #92, #93 and #106; the titles of the 100 most recent commits and 30 most recent pull requests. Not opened: the source code, `docs/smp.md`, `docs/free-kc.md`, `docs/corecrypto.md`, the workflow files and the linked CI runs.
