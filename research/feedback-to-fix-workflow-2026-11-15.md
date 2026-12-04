# Feedback-to-fix workflows: how agent-built projects turn a public report into a shipped fix

Source review, November 15, 2026. Question: **what has to be true before an agent can take a bug report from the public, fix it and ship it without a human reading the code, and which sources teach those parts?** This page is research; required coursework is whatever the [roadmap](../ROADMAP.md) says, and the proposal below was adopted on November 16.

## The workflow in one picture

```text
public report (reply, issue, chat message)          ← untrusted input
  → intake: screen for harm, reproduce, name the class of bug
  → fix by an agent inside constraints it cannot talk its way around
      (architecture, types, lint rules, tests)
  → verification evidence at the exact revision (runs, screenshots, model checks)
  → merge and release, with the reporter credited
  → nightly review of what had to be fixed twice → a new rule or check
```

The visible part, a bot that answers a comment with a fix, is the thin outer loop. Both projects below say the same thing about it: the outer loop is only as good as the inner one. Automating a loop that produces poor code produces more poor code.

## Sources

### 1. Talk — "All Code Is Slop (Except Mine)", Lauren Tan

[YouTube, AI Engineer channel](https://www.youtube.com/watch?v=O_zcc6Xl12g), published November 14, 2026, 17 min 31 s. Read from the page description, chapter list and automatic captions; the captions garble product names, so names below follow the description.

| Chapter | Claim to test in your own work |
|---|---|
| 2:03 Trust pyramid | Spend effort in this order: the codebase itself (API design, architecture), then lint rules, types and tests, then runtime and formal verification, and only last prose such as rules, skills and `AGENTS.md`. The first layers are deterministic; prose needs judgment. |
| 3:01 Codebase as input | Agents copy what is already there, so a workaround left in the code spreads. A correction should become a deterministic check, not another line of instructions. |
| 5:00 Enforceable architecture | Ban what needs nuance to use well (their example: `useEffect` in product code). Put boundaries in the directory structure and forbid imports across them with a dependency checker. |
| 6:56 Comments to lint rules | Agents use comments and docs to justify not doing the right thing, and comments cannot be enforced. Their team bans most comments and writes lint rules whose error message tells the agent the root-cause fix. |
| 9:40 Runtime verification | Review shrinks to reading verification artifacts: videos, screenshots, diagrams. A **feature map** names every feature from the user's side so the agent and the human share vocabulary. Custom CLIs make the driver reusable and testable. |
| 10:50 Formal methods | TLA+ model checking for multi-device flows, Lean for an algorithm, property-based UI testing. Described as promising and experimental, not a cure. |
| 11:51 Where tokens go | Most of the speaker's token use goes to verification; she cites another engineer at about 70%. |
| 13:32 Results | Reported for one month: about 11,000 pull requests merged by the team, 227 contributors, a revert rate near 0.5%, roughly one stable release a day, and performance that improved. These are the speaker's figures; nothing here checks them. |
| 15:11 Order of work | Foundations first. On each release their bot fuzzes the build, opens a fix PR per bug and merges it, which she says works only because PRs are good by default. |

### 2. pstack — the same author's skills

Pinned in this course at `cdb3c41c9f2f` ([source](../materials/sources/skills/cursor-plugins/pstack/README.md)) and already surveyed skill by skill in the [October 16 review](agent-skills-review-2026-10-16.md). The parts that carry this workflow:

| Read | Why |
|---|---|
| [Guide 6: verify and ship](../materials/sources/skills/cursor-plugins/pstack/docs/guide/06-verify-and-ship.md) | Proving behavior on the running app before a PR, and driving the PR to merged |
| [Guide 7: overnight](../materials/sources/skills/cursor-plugins/pstack/docs/guide/07-overnight.md) | "Trust before loops": the contract and decision log for unattended runs |
| [Guide 9: make it yours](../materials/sources/skills/cursor-plugins/pstack/docs/guide/09-make-it-yours.md) | Turning your own repeated corrections into skills, and testing a skill change |
| [`correct`](../materials/sources/skills/cursor-plugins/pstack/skills/correct/SKILL.md) | Mines history for classes of mistake and fixes each at the highest level that works: architecture, then types, lint and CI, then tests, with docs last |
| [`principle-encode-lessons-in-structure`](../materials/sources/skills/cursor-plugins/pstack/skills/principle-encode-lessons-in-structure/SKILL.md) | The rule from the talk in six lines |
| [`create-verification-skill`](../materials/sources/skills/cursor-plugins/pstack/skills/create-verification-skill/SKILL.md) | Generates a project-local verify skill with a feature map; a worked example lives at [poteto/verification-skill-example](https://github.com/poteto/verification-skill-example) |
| [`make-bot-ui`](../materials/sources/skills/cursor-plugins/pstack/skills/make-bot-ui/SKILL.md) | The intake side: a page whose buttons wake a bot over a webhook |

The pin predates at least eight later pstack commits. The statechart tooling named in the talk was ported on October 27 and the latest change is `bf0c7cd` (November 15); neither is in the pin. Moving the pin is a recorded material change in [versions](../materials/versions.md).

The author's public GitHub activity for November 1–15 is almost entirely pstack pull requests in `cursor/plugins`. Her day-to-day work is not public, so the talk and the skills are the evidence, not the contribution graph.

### 3. magpie — a public project run this way

[yetone/magpie](https://github.com/yetone/magpie), read at `8814975` (November 15). Its README says the repository takes no outside pull requests: you describe the problem and the maintainers' agents build it. Four files show how that is kept safe:

| File | What it shows |
|---|---|
| [`LESSONS.md`](https://github.com/yetone/magpie/blob/881497507c0aeeb2756f61b590b76a77131cedcf/LESSONS.md) | Opens with: the code "is written, reviewed, merged and released by agents." Each night the day's commits are reviewed for what had to be fixed again. Each lesson is a rule, the reason and the evidence, and a lesson seen on three separate days moves into the code standards. |
| [`docs/code-standards.md`](https://github.com/yetone/magpie/blob/881497507c0aeeb2756f61b590b76a77131cedcf/docs/code-standards.md) | Acceptance criteria, review rules and commit rules that graduated from the lessons file |
| [`docs/contributors.md`](https://github.com/yetone/magpie/blob/881497507c0aeeb2756f61b590b76a77131cedcf/docs/contributors.md) | "Look for harm first": what stops a review before any code runs (workflow files, new network addresses, credential access, new dependencies). An agent may only propose blocking an author; the maintainer decides. Also how a reporter is credited. |
| [`AGENTS.md`](https://github.com/yetone/magpie/blob/881497507c0aeeb2756f61b590b76a77131cedcf/AGENTS.md) | The short entry point that sends an agent to the three files above before it changes code |

Observed in the history: commit subjects and code comments name the reporter ("… on X"), commit bodies list what was run and at which revision, and 884 releases were published between November 8 and 15. Also observed: the lessons file exists because this pace produces mistakes. It records fixes that needed a second try, tests that passed on the old code and releases tagged past a red test.

Not verified: how replies on the project's X account reach an agent. That intake service is not in the public repository, and the account was not read for this review.

## What this adds to the course

Most of the inner loop is already required. The new material is the outer loop and the habit that connects them.

| Part of the workflow | Already in the course | Gap |
|---|---|---|
| Behavior contract, failing test first | [M11](../course/modules/engineering-practice.md) E3 | none |
| Checks, separate review, bounded repair, human acceptance | [Agent review and CI lab](../course/projects/agent-review-ci-lab.md) | none; its closing question, when less inspection is justified, is the question these projects answer at scale |
| Verification skill and feature map | [M18](../course/modules/agent-skills.md) AS2/AS3 can use it as the authored skill | optional |
| A report from a stranger as untrusted input | [M19](../course/modules/mcp.md) MC4 boundaries, M5 access control | not yet applied to bug reports |
| A correction becomes a check, with a promotion rule | mentioned through pstack `correct` | **not practiced** |
| Report → reproduce → fix → evidence → credit, as one loop | [pipeline proposal](autonomous-job-pipeline-plan.md) has the job contract | **no intake step** |

### Proposed placement

One new M11 unit, **E7 — feedback-to-fix loop**, 4–6 hours, after the review and CI lab, on the same runner:

1. Take one written report as untrusted input. Reproduce it, or say why it cannot be reproduced.
2. Failing test, fix, and verification evidence tied to the revision.
3. Encode one lesson from the fix as a deterministic check, and record the rule, reason and evidence.
4. Refuse one report that asks for something harmful or out of scope, and explain what stopped it.

Evidence: the report, the red and green runs, the new check failing on the old code, the refused report, and the learner's account of what a human still had to decide. A public bot, a hosted webhook and automatic merging stay out of scope: they need separate authorization and add no mechanism the local loop lacks.

Estimated effect if adopted: M11 12–18h → 16–24h. No dates.

Adopted November 16, 2026 as [M11 E7](../course/modules/engineering-practice.md#feedback-to-fix-loop-e7) in curriculum v1.13. The module guide now owns the unit; this page stays as the dated source record.

### A first two hours

Usable as exploration before anything is adopted:

1. Before watching, write down which you expect to matter most for trusting an agent's change: better instructions, better tests or better architecture. Then watch the talk and compare.
2. Read the first 90 lines of magpie's `LESSONS.md` and pick one lesson. State the rule, then name the cheapest check that would have caught it.
3. Read pstack guide 7 and list what the overnight contract requires before a loop may run.

## Cautions

- The headline numbers are self-reported by people who build or sell these tools.
- Both projects are run by experienced engineers who built the constraints by hand first. The talk puts that at six months.
- A public intake is an attack surface: a report can carry instructions aimed at the agent. magpie's harm screen exists for that reason.
- magpie's lessons file documents real regressions that reached users. High release volume and a low revert rate are not the same as few defects.
