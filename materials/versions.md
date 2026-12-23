# Material versions

## December 23, 2026

**Teaching baseline for v1.15.** Use the [source table](README.md#source-repositories) for exact pins and the [module guides](../course/modules/README.md) for assignments. This audit covers the shareable course, including its research and teaching references. It preserves the 20 milestones, the 15-hour week, the 629–971 directed-hour forecast and the existing credit rules.

### What to teach now

| Area | Change to the existing lesson |
|---|---|
| [M1](../course/modules/agent-tool-cycle.md) · [M2](../course/modules/programs-and-processes.md) · [M3](../course/modules/typed-agent.md) | Updated source locations. Check the Node LTS line, distinguish type stripping from checking and compare the original arguments with the validated copy. |
| [M4](../course/modules/agent-harnesses.md) · [M17](agentic-linux.md) | Compare RPC acceptance with completion, identify the isolation boundary, and check code-mode capabilities at the pin. T3 documents a Pi provider. Use the tagged Quattro shell and plugin contracts. |
| [M5](../course/modules/systems-foundations.md) · [M7](../course/modules/message-brokers.md) · [M8](../course/modules/kubernetes.md) | Inspect effective Docker reachability, SQLite WAL assumptions, replay after worker loss, Kafka KRaft, RabbitMQ quarantine and Kubernetes readiness and resource signals. |
| [M6](../course/modules/model-inference.md) · [M9](../course/modules/efficient-inference.md) | Trace the updated cache and previous embedding. Use the supported endpoint for live work. Compare the original attention papers with current kernel selection and vLLM scheduler code. |
| [M10](../course/modules/capstone.md) · [M11](../course/projects/agent-review-ci-lab.md) | Connect the tested revision to the release artifact. Separate a trace of an action from evidence of its effect. The telemetry and provenance examples are optional. |
| [M12](systems-reading-map.md) · [M13–M15](../course/modules/core-foundations.md) · [M16](../course/modules/programming-paradigms.md) | Keep the compiler, architecture, algorithms, proofs and comparative design selections. Match Rust editions and targets. Older textbooks still support the mechanisms being assessed. |
| [M18](../course/modules/agent-skills.md) · [M19](../course/modules/mcp.md) · [M20](../course/modules/computer-use.md) | Check host support for skill metadata, use the released MCP schema and v2 SDK, inspect compatibility negotiation and secret storage, and measure browser actions separately from model calls. |
| [University readings](university-course-integration.md) | Use the released Fall Stanford lectures and the Spring MIT schedule. Compare single and delegated runs on the same budget. |

**Historical development.** Keep the early Pi debate, older MCP handshake, ZooKeeper coordination paper, Omarchy 4.0 introduction and retired nanochat web server as comparisons. The historical server remains readable at `d575940` by permalink, so it no longer blocks updates to the decoder. The original Linux stack and 160-hour schedule describe earlier plans. Dated research and [Session 01](../teaching/SESSION-01.md) retain their own observations. A historical checkout may be valuable for a trace without being a suitable installation target.

### Source refresh

Compared 32 Git references. Selected the highest stable numeric release tags for Pi (v1.11.0) and Omarchy (v4.6.2) and the observed default branch commits for the rest. These are reading revisions. Choose supported releases and matching documentation for runtime work. Eight pins were unchanged.

| Changed source | Previous | Selected |
|---|---|---|
| `agents/claude-code` | `310ef75bcc81` | `c0b4966359f4` |
| `agents/codex` | `8d3f0ef9de98` | `09f14cb3afab` |
| `agents/cua` | `3ba6c9dff63e` | `be69a6faf0de` |
| `agents/mini-swe-agent` | `04d809ceab9d` | `eea7bc9f9c5e` |
| `agents/opencode` | `ebb8e752bbd4` | `32b6188ec477` |
| `agents/pi` | `867444aa64f6` | `968e93846bea` |
| `agents/t3code` | `32b4ca1e3f47` | `2066100e12fa` |
| `agents/tau` | `b7ccbb00941b` | `0fb7f9ca2f9d` |
| `compilers/craftinginterpreters` | `4a840f70f69c` | `a0b077c8e8a7` |
| `inference/flash-attention` | `a135446e42dc` | `928cdea0aaa9` |
| `inference/llama.cpp` | `59b716523f1b` | `122db2b140d0` |
| `inference/mlx-lm` | `3c5fda5c25b7` | `bd0c171d51c5` |
| `inference/nanochat` | `d5759400f967` | `92d63d4e8bb4` |
| `inference/sglang` | `f5ae9ecbab62` | `491a8120f8d7` |
| `inference/vllm` | `90db80ed04f7` | `5e2296e447b9` |
| `linux/bash-course` | `7456ac0d74c9` | `32a7026f1f01` |
| `linux/omarchy` | `ac2690cd7be4` | `ce72105dcd52` |
| `mcp/inspector` | `2069a1a4d8c7` | `635d44578c62` |
| `mcp/specification` | `e1effa02221f` | `fb2bcf7ed6be` |
| `mcp/typescript-sdk` | `5ee54ee30ddc` | `67bff625f7b4` |
| `skills/addyosmani-agent-skills` | `57d90c8b288b` | `702dac3bb228` |
| `skills/cursor-plugins` | `dd030dda751e` | `200f83121db3` |
| `skills/emilkowalski-skills` | `f2a50de0df80` | `82d613b20ae1` |
| `skills/mattpocock-skills` | `58af1d77d729` | `688f28b1fffc` |

### Verification and limits

The link pass covered 518 distinct external targets across the course and dated research, counting each URL once without fragments. Of these, 514 returned HTTP 200 after redirects. The three RabbitMQ guides and the OMG UML specification refused the automated request but opened separately in web research. The old Stanford slide URL returned 404 and its replacement served a PDF.

The audit checked the 24 default checkouts and sampled the eight on-demand sources remotely, including Codex descriptions, feature flags and patch code, vLLM scheduling and cache code, and the other repositories’ READMEs. It checked public links for reachability and reviewed selected primary sources for changing claims. A successful response can still lead to a login, a changed page or a different edition. No full upstream test suites, private course content, live model calls, cluster deployments or hardware benchmarks were validated.

To repeat the offline checks, initialize the default submodules and run `python3 scripts/check_course.py` from the repository root. After a pin update, stage the gitlinks first. The check covers inline local links and heading targets, the online reading index, Git pins against the catalog, milestone references and workload totals. It excludes the verbatim provenance copies. Before teaching, verify the actual installed version, the named symbol and any permission or rollout assumptions. Revisit the affected exercise when they differ.

---

**Historical version records follow.** “Current”, “latest”, local installation state and line numbers below refer only to their entry dates. The December 3 nanochat hold and earlier MCP error guidance have been superseded.

## Pinned sources refreshed — December 3, 2026

At the student's request ("refresh the pin" for Cua, then "update the other repos i had in this course"), every pinned source moved to its upstream default-branch head as of December 3, 2026. Pi and Omarchy moved to their newest release tags instead, so lessons still cite published versions. Seven pins already matched upstream: nanocode, mini-swe-agent, System Design Primer, System Design 101, Grokking OOD, nano-vllm and Crafting Interpreters. One pin was held back (below).

| Source | Before | After | Commits |
|---|---|---|---:|
| learn-claude-code | `0dcafa2ae053` | `448c75bb5969` | 19 |
| Pi | `4a080252f06c` (v1.4.0) | `867444aa64f6` (v1.8.0) | 3,335 |
| Tau | `55df51608b8b` | `b7ccbb00941b` | 64 |
| Claude Code public repository | `c017428c8c27` | `310ef75bcc81` | 298 |
| T3 Code | `c3b40b97f751` | `32b4ca1e3f47` | 8,285 |
| mattpocock/skills | `49dd158d1076` | `58af1d77d729` | 34 |
| addyosmani/agent-skills | `aeac41d4d005` | `57d90c8b288b` | 255 |
| cursor/plugins | `cdb3c41c9f2f` | `dd030dda751e` | 320 |
| emilkowalski/skills | `2d228630ba14` | `f2a50de0df80` | 16 |
| humanlayer/skills | `653b6411c1f7` | `4d69d20f6e9b` | 4 |
| MCP specification | `ccaf9102ec5e` | `e1effa02221f` | 161 |
| MCP TypeScript SDK | `39ae8e6192cf` | `5ee54ee30ddc` | 6 |
| MCP Inspector | `0cac110a809e` | `2069a1a4d8c7` | 454 |
| You Don't Know JS | `044120ef5556` | `7a83c851af26` | 2 |
| YSAP Bash course | `0fb288afb1a3` | `7456ac0d74c9` | 1 |
| Omarchy | `f0020448ca87` (v4.0.0) | `ac2690cd7be4` (v4.5.0) | 1,402 |
| Codex *(on demand)* | `e16b631d08cd` | `8d3f0ef9de98` | 2,326 |
| OpenCode *(on demand)* | `86ce19d96ecc` | `ebb8e752bbd4` | 2,422 |
| Cua *(on demand)* | `1cb7b6fb2415` | `3ba6c9dff63e` | 2,975 |
| vLLM *(on demand)* | `06e172b5cf88` | `90db80ed04f7` | 2,809 |
| FlashAttention *(on demand)* | `98c1cee0ed59` | `a135446e42dc` | 68 |
| llama.cpp *(on demand)* | `8ca4060b7e30` | `59b716523f1b` | 1,027 |
| MLX LM *(on demand)* | `f39c4aa2af5d` | `3c5fda5c25b7` | 13 |
| SGLang *(on demand)* | `610a74d64855` | `f5ae9ecbab62` | 3,010 |

**Held back: nanochat stays at `d5759400f967`.** Upstream commit `da32e1d` deleted `scripts/chat_web.py`. M6 uses that file as its single-host serving reference, and M9 contrasts it with continuous batching. Moving the pin would remove required material. Choose a replacement before moving this pin.

**Rechecked against the new pins.** Every repository-relative link from a course page into `materials/sources/` resolves. So does the one heading anchor, Pi's `mcp.md#control-tool-exposure`.

- learn-claude-code added an environment prompt above the s01/s02 loops, with no change to loop logic. [M1](../course/modules/agent-tool-cycle.md) line numbers moved by 9 (s01) and 10 (s02).
- Tau's `_execute_tool_call` is unchanged, now at lines 356–413. Line numbers were updated in M1 and [M3](../course/modules/typed-agent.md).
- Pi v1.8.0 changed the tool contract: `Tool` and `AgentTool` take `TParameters extends object` rather than a TypeBox `TSchema`. Arguments are validated against any JSON Schema through `pi-schema`, which coerces them first, so a `"42"` string can become a number before the tool runs. M3's ranges were updated, and the row now names the coercion. The truncated-call handling (`runLoop`, lines 273–279) is unchanged. M4 and M19 now name v1.8.0.
- T3 Code pruned its internals documentation. `overview.md` became `01_architecture.md` (which now states that the server owns terminals), and `connection-runtime.md` became `09_connection-runtime.md`. `terminal-runtime.md` was deleted, so its link was dropped. [M4](../course/modules/agent-harnesses.md) and the [M17 source map](agentic-linux.md) were updated.
- Codex still marks `code_mode` as under development and off by default, and `CodeModeOnly` still exists. The `exec` description is now three constants, and there are several new code-mode flags. M4.9's permalinks and line numbers now point at `8d3f0ef`. The [`apply_patch` trace](../research/codex-edit-tools-2026-10-16.md) remains a dated review at `e16b631`.
- The MCP `2026-07-28` schema received post-release corrections. Notably, invalid tool *arguments* are now documented as tool execution errors with `isError: true`, not JSON-RPC `InvalidParams`. M19 does not currently teach that distinction; use the corrected text when it comes up. The MCP repositories' license is mid-transition from MIT to Apache-2.0 (documentation CC-BY-4.0), as it already was at the old pins. The [sources table](README.md#source-repositories) now says so.
- Cua: see the [recheck section](../research/cua-course-fit.md#recheck-at-the-december-3-2026-pin) of its fit review. The starter task, the agent package's status and the sandbox manifest all changed.
- M18 skill repositories: all 20 skills the [source review](../research/agent-skills-review-2026-10-16.md) recommends or cites still exist, at the same paths. Skill counts are Matt Pocock 38 → 40, pstack 57 → 62, HumanLayer 7 → 7, Emil Kowalski 15 → 21 and Addy Osmani 25 → 26. The recommended Matt and pstack skills changed by a single line each. HumanLayer's `rpi` added a `references/prose.md`, and Emil's three changed modestly. Addy's four changed most (+284/−39 lines) and gained new supporting files, including an executable script, `constraint-driven-development/scripts/quality-gate.mjs`; read it before adopting that skill. The review's permalinks stay at the October 16 commits it studied.
- The cited YDKJS chapters and YSAP notes changed little or not at all; YDKJS changed only its sponsorship README.

Not rechecked: the content of on-demand repositories beyond the Codex and Cua files the course cites; vLLM, FlashAttention, llama.cpp, MLX LM, SGLang and OpenCode are cited only by commit. Re-read any assigned section at lesson preparation, as before. Dated research notes keep their original permalinks. [teaching/SESSION-01.md](../teaching/SESSION-01.md) records a September 11 session at its own commit, so its line numbers were left as they were.

## Herdr and Orca checked — December 3, 2026

Neither tool is a pinned source. The course uses Herdr as a terminal runtime and names Orca as a team-tool candidate.

- **Herdr:** Homebrew has installed client **0.9.5**, which is the [latest stable upstream release](https://github.com/herdrdev/herdr/releases/tag/v0.9.5) (October 14, 2026). The repository license is Apache-2.0. `herdr --session terminal-practice status` reports protocol 22, no restart needed and no stale server binary. No server was running, so the next start uses 0.9.5. Nothing was installed, stopped or restarted. The 0.9.0 notes below describe the October upgrade.
- **Orca:** the latest release is v1.4.288. The claims the course relies on (experimental orchestration, permission-bypass launch defaults, Pi and OMP support) still hold; see the [recheck](../research/omp-orca.md#recheck--december-3-2026) and the [resource catalog](resource-catalog.md).

## Pi updated to v1.4.0 — October 27, 2026

At the student's request Pi moved from `71dca871bc80` (coding-agent 0.85.1, September 11) to the **v1.4.0** release tag, `4a080252f06c` (October 22), because M19 needs Pi's built-in MCP and Codemode (first shipped in 0.99/1.0). The pin is the release tag rather than main's head so lessons cite a published version.

Rechecked against v1.4.0: M3's Pi contract, validation and loop line ranges were updated in [typed-agent](../course/modules/typed-agent.md); every Pi file the M4 guide links still exists except `packages/server`, which v1.4.0 removed with the other experimental server/client packages, so [agent-harnesses](../course/modules/agent-harnesses.md) now uses RPC mode as the worker interface; [M19](../course/modules/mcp.md) now links Pi's local MCP docs, extension, client and conformance harness. The September 11 notes below describe the earlier revision. `~/Self-learn/pi` was not updated.

## Pinned submodules — October 27, 2026

The seven Mac-only shortcuts into `~/Self-learn` were replaced by Git submodules under [sources/](README.md#source-repositories), so a fresh clone gets the same files. Each was pinned to the commit verified on September 11 (unchanged since): tau `55df51608b8b`, pi `71dca871bc80`, learn-claude-code `0dcafa2ae053`, You Don't Know JS `044120ef5556`, System Design Primer `ae9bbd7b02d9`, System Design 101 `b28380a4710c`, Grokking OOD `ba7927f641f2`. The `~/Self-learn` checkouts were not modified.

Repositories the course already cited at a fixed commit were added at that commit: nanocode `b009d3dbedf1`, mini-swe-agent `04d809ceab9d`, Claude Code public repository `c017428c8c27`, the five M18 skill repositories, Codex `e16b631d08cd`, Cua `1cb7b6fb2415`, YSAP Bash course `0fb288afb1a3` (September 10 check) and nanochat `d5759400f967`. Repositories the course linked without a pin were pinned to their default-branch head on October 27 (T3 Code, MCP specification/TypeScript SDK/Inspector, nano-vllm, Crafting Interpreters, OpenCode, vLLM, FlashAttention, llama.cpp, MLX LM, SGLang); Omarchy was pinned to the `v4.0.0` release the M17 map cites. Those new pins establish reproducibility, not that the pinned revision matches every statement in the course; recheck the assigned section before teaching.

Grokking OOD's case-only `README.md`/`readme.md` collision still applies on case-insensitive filesystems: after checkout Git reports one modified file. Both originals remain in [provenance/grokking-ood-case-collision](provenance/grokking-ood-case-collision/README.md).

## Verified upstream refresh — September 11, 2026

Ran `git pull --ff-only --no-rebase --no-recurse-submodules --no-autostash` for all seven linked repositories. Then compared each HEAD with `git ls-remote`: all seven match their upstream branch, which is also the remote default branch, as of `2026-09-11T22:03:42.885246+00:00`. Source versions are recorded in [the machine-readable pull report](provenance/refresh-2026-09-11.json).

| Material | Branch | Before | After | Incoming commits |
|---|---|---|---|---:|
| tau | `main` | `55df51608b8b` | `55df51608b8b` | 0 |
| pi | `main` | `d12cd92e45e3` | `71dca871bc80` | 7 |
| learn-claude-code | `main` | `0dcafa2ae053` | `0dcafa2ae053` | 0 |
| you-dont-know-js | `2nd-ed` | `044120ef5556` | `044120ef5556` | 0 |
| system-design-primer | `master` | `ae9bbd7b02d9` | `ae9bbd7b02d9` | 0 |
| system-design-101 | `main` | `b28380a4710c` | `b28380a4710c` | 0 |
| grokking-ood | `master` | `3d35276091bc` | `ba7927f641f2` | 25 |

All pre-existing untracked files were hash-checked and preserved. Six worktrees retain their prior clean/untracked-only state. **Grokking OOD has an upstream case-only filename collision:** its Java airline example tracks both `README.md` and `readme.md`. This Mac cannot materialize both at once, so Git reports one modified file after the pull. [Both original blobs are preserved separately](provenance/grokking-ood-case-collision/README.md). No reset, stash or local commit was used.

Pi's updates do not change our selected agent-loop or extension readings. The three selected Grokking OOAD/class/sequence readings are unchanged. Grokking adds implementations, tests and design documents, so the earlier blanket description of its examples as non-executable is no longer sufficient. The root README retains that warning while the new library-example README describes an executable implementation; those implementations/tests were not run by this refresh. Optional reading placement remains appropriate.

The immediate learn-claude-code assignment is unchanged: `agent_loop()` remains at lines 87–117. Git pull updates source; it does not verify learning completion or install/update executable tools. Boot.dev, Node documentation, YSAP, LFS101 and other web-only references have no local Git checkout to pull. Use their live pages; publisher lesson versions were not audited in this Git refresh.

## Historical refresh — September 10, 2026

**Location update — September 11:** Tau and Pi were extracted to `~/Self-learn/tau` and `~/Self-learn/pi`. Complete file/symlink manifests and Git HEADs matched across the move; both repositories remained clean. The generated agent-learning parent, chapters and mini-agent were then deleted as requested. The September 10 observations below describe that earlier inspection; the linked locations have been updated.

Fetched all six existing Git repositories and fast-forwarded their current upstream branches. Each HEAD matches its fetched upstream; each branch is also the remote default. No tracked local edits existed. Existing untracked `.DS_Store` files were preserved and hash-checked.

| Material | Branch | Before | Current | Incoming commits |
|---|---|---|---|---:|
| [Tau](<sources/agents/tau>) | `main` | `5b00d95` | `55df516` | 240 |
| [Pi](<sources/agents/pi>) | `main` | `351efc8` | `d12cd92` | 1488 |
| [learn-claude-code](<sources/agents/learn-claude-code>) | `main` | `ec9ea87` | `0dcafa2` | 123 |
| [System Design Primer](<sources/design/system-design-primer>) | `master` | `b02784f` | `ae9bbd7` | 10 |
| [System Design 101](<sources/design/system-design-101>) | `main` | `b28380a` | `b28380a` | 0 |
| [You Don’t Know JS](<sources/javascript/you-dont-know-js>) | `2nd-ed` | `e3f784b` | `044120e` | 2 |

Tau’s current package declares **0.4.2**; Pi’s coding-agent package declares **0.85.1**. These are source checkouts; no dependencies or executable installations were changed by Git updates. This verifies freshness, not passing upstream tests or complete pedagogical accuracy.

## Course references affected

- learn-claude-code changed from the previously inspected 20-chapter track to **17 current root-level chapters**, with English as the default README. The old 12-lesson transition track remains separate. Use the current index for later chapters: tasks s10, background s11, cron s12, teams/worktrees s13, MCP s14, integrated harness s15, workflow runtime s16, goal loop s17.
- Tau’s tool-dispatch helper is now `_execute_tool_call`; the loop and event interfaces have changed significantly. Re-read the current function when teaching it.
- The generated `agent-learning` parent folder is not a Git repository and has no upstream to pull. Its prose remains outside the required syllabus.

## Linked materials without a local checkout

Checked these upstream default heads using `git ls-remote --symref`; no local copies were created:

- [SDE interview roadmap](https://github.com/aasthas2022/SDE-Interview-and-Prep-Roadmap): `81efbbf5c1b106bc824395c3b14f36ad8251ed04`.
- [YSAP Bash course](https://github.com/bahamas10/bash-course): `0fb288afb1a3bf96d5ffd4e33603047a22f55048`.

Boot.dev JS/TS, LFS101 and Effect are live course/documentation sites in this project, not local Git checkouts. Their URLs continue to serve current material; they have no local version to pull. Git freshness does not establish whether a course publisher has revised a particular lesson.

## Herdr 0.9.0

The Homebrew-installed client was already **0.9.0**, matching the [latest stable upstream release](https://github.com/herdrdev/herdr/releases/tag/v0.9.0) and [Homebrew formula](https://formulae.brew.sh/formula/herdr). No reinstall was needed. The named `terminal-practice` server was still **0.8.0** with an incompatible private protocol.

After explicit user approval to stop its pane processes, backed up saved session state and global config under `/tmp/herdr-terminal-practice-before-0.9.0`, stopped only that named server using Herdr, and started it with the installed 0.9.0 binary. Verified:

- Client 0.9.0; named server 0.9.0, running.
- Endpoint compatible: yes; private protocol 22, compatible: yes.
- Restart needed: no; server binary stale: no.
- No other named server was running when checked; no remote server was upgraded.

The server was started headlessly. Attach from a terminal with `herdr --session terminal-practice`. Previous shell processes were stopped as approved; this was not a live handoff. UI attachment, restored pane layout and new-feature exercises have not been verified in this update.

Relevant 0.9 changes to study later: saved SSH machines in one client, independent multi-client navigation, and improved client/server update compatibility. These are [release-note claims](https://github.com/herdrdev/herdr/releases/tag/v0.9.0), not newly completed exercises.

## Node.js learning references — added September 10, 2026

Official [Node.js Learn](https://nodejs.org/learn/getting-started/introduction-to-nodejs) and [API documentation](https://nodejs.org/api/) are now required live references. No local source checkout was created. The unversioned API site may describe a different release from the installed runtime; choose matching versioned docs when running the labs. No runtime/package-manager upgrade was performed.
