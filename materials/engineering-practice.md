# Git, GitHub and engineering-practice readings

For [M11](../course/modules/engineering-practice.md). Sources inspected September 28, 2026. Selections and exercises are the course's design; exact commands and repository rules are checked at the lesson. Read a narrow selection, perform the related exercise, then explain it.

| Material | Assigned use |
|---|---|
| [Pro Git: Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things) and its linked basics/branching chapters | E1/E2: index versus working tree, focused changes and deliberate undo; avoid treating all recovery operations as interchangeable |
| [Git revert](https://git-scm.com/docs/git-revert) | E2: reverse a recorded change through a new commit; distinguish correction from rewriting history |
| [Git reflog](https://git-scm.com/docs/git-reflog.html) | E2: inspect local reference history and its limits in recovering a saved commit |
| [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow) | E5: branch, focused commits, PR, review and merge as distinct steps |
| [GitHub pull request reviews](https://docs.github.com/en/pull-requests/reference/pull-request-reviews) | E5/E6: comment, approve and request changes; review state and applicable repository rules |
| [Google: what to look for in code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html) | E5: inspect design, behavior, complexity, tests and clarity; connect findings to concrete consequences |
| [Michael Nygard: Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) | E4: retain decision context and consequences so future changes can be reasoned about |
| [Martin Fowler: Test Driven Development](https://martinfowler.com/bliki/TestDrivenDevelopment.html) | E3: understand the small feedback cycle and distinguish it from writing tests after implementation |
| [Matt Pocock's engineering skills](https://github.com/mattpocock/skills/blob/main/skills/engineering/README.md) | Map the workflow to its concepts; compare installed instructions with upstream rather than assuming they are identical |

## Installed examples inspected

The follow-up [Matt Pocock workflow survey](../research/matt-pocock-skills-course-fit.md) inspects eleven upstream skill bodies at a pinned revision and confirms that all eleven installed copies match. It maps the workflow to M11 and explains a composition hazard: review before committing can miss the implementation when the review only compares committed `...HEAD` changes. Use this as an E5 exercise in checking the exact review scope.

- [TDD skill](sources/skills/mattpocock-skills/skills/engineering/tdd/SKILL.md): behavioral tests through agreed public boundaries; small red/green slices; refactoring assigned to review in the pinned version.
- [Code-review skill](sources/skills/mattpocock-skills/skills/engineering/code-review/SKILL.md): specification and standards as distinct review axes, using a named comparison base.
- [Domain-modeling skill](sources/skills/mattpocock-skills/skills/engineering/domain-modeling/SKILL.md): precise vocabulary and sparing use of ADRs for meaningful tradeoffs.

These are reading references for this curricular update, not invocations of their implementation/review procedures. During a real exercise, honor the applicable repository instructions and the selected skill's actual scope. Running a skill does not establish that its prerequisites were met or its output was accepted.

## Agent review and CI experiment

The [M11 delivery lab](../course/projects/agent-review-ci-lab.md), accepted October 1, tests what deterministic checks, a separate agent reviewer and human inspection actually catch. Selected reading is included in its six-hour budget, not a second reading assignment.

| Source | Focus and use |
|---|---|
| [Google review guidance](https://google.github.io/eng-practices/review/reviewer/looking-for.html) | Tests, functionality and review scope: can a test pass while the requirement fails, and what needs inspection? |
| [Claude Code GitHub Actions](https://code.claude.com/docs/en/github-actions) | Concrete example of an agent inside an event-driven workflow. Inspect current setup, permissions and execution limits when preparing the lab; the provider is replaceable. |
| [Existing GitHub automation investigation](../research/claude-github-automation-research.md) | Distinguish trigger, runner, deterministic checks, review feedback and repair; historical research does not prove an integration is installed. |
| Optional: [Reviewable agent changes](https://github.com/FlorianBruniaux/claude-code-ultimate-guide/blob/71b37871e142dd4e3ef618fce5f4a386938e8a58/guide/workflows/reviewable-agent-changes.md), Claude Code Ultimate Guide at `71b3787`, read November 28, 2026 | Why a diff alone under-informs a reviewer and what an agent's rationale note records. Compare with the human review effort measured in the lab; read its “What is not established” section first. Community source, CC BY-SA 4.0. |
| [Matt Pocock workflow study](../research/matt-pocock-skills-course-fit.md#two-important-composition-checks) | Explain how reviewing the wrong diff can miss the candidate, then ensure the experiment reviews the revision actually tested. |

## Feedback-to-fix loop

For [M11 E7](../course/modules/engineering-practice.md#feedback-to-fix-loop-e7), added November 16, 2026. The [source review](../research/feedback-to-fix-workflow-2026-11-15.md) explains each selection and what was not verified. Reading is included in E7's 4–6 hours; read the passage a step needs, not the whole list first.

| Source | Focus and use |
|---|---|
| [“All Code Is Slop (Except Mine)”, Lauren Tan](https://www.youtube.com/watch?v=O_zcc6Xl12g), 17 min, published November 14, 2026 | Before step 1: write down whether better instructions, tests or architecture matter most for trusting an agent's change, then watch 2:03–9:40 and compare. The reported team figures are the speaker's own and unchecked. |
| magpie [`docs/contributors.md`](https://github.com/yetone/magpie/blob/881497507c0aeeb2756f61b590b76a77131cedcf/docs/contributors.md), “Look for harm first” | Step 1: a worked harm screen for reports and contributions from strangers. Compare its stop conditions with the learner's own triage note. |
| pstack [`correct`](sources/skills/cursor-plugins/pstack/skills/correct/SKILL.md) and [`principle-encode-lessons-in-structure`](sources/skills/cursor-plugins/pstack/skills/principle-encode-lessons-in-structure/SKILL.md), pinned | Step 3: fix a class of mistake at the highest level that works, with prose last. Read as a workflow example; running the skill is not the exercise. |
| magpie [`LESSONS.md`](https://github.com/yetone/magpie/blob/881497507c0aeeb2756f61b590b76a77131cedcf/LESSONS.md), first 90 lines | Step 3: the rule, reason, evidence format and a promotion rule. Pick one lesson and name the cheapest check that would have caught it. |
| pstack [guide 7: overnight](sources/skills/cursor-plugins/pstack/docs/guide/07-overnight.md), pinned | Step 4: what must be true before a loop runs unattended. E7 stops before that point; use it to name what is still missing. |
| Optional: pstack [`create-verification-skill`](sources/skills/cursor-plugins/pstack/skills/create-verification-skill/SKILL.md) and [`make-bot-ui`](sources/skills/cursor-plugins/pstack/skills/make-bot-ui/SKILL.md) | A feature map for runtime verification, usable as the [M18](../course/modules/agent-skills.md) authored skill, and the intake side of a bot. Deploying an intake page is outside E7. |

The magpie links are permalinks to the commit read on November 15. The pstack pin predates the statechart tooling named in the talk; E7 does not need it. Recheck the video and the magpie files at lesson preparation, because that project changes many times a day.

Primary Google and Claude pages were checked October 1 in the course discussion. Pin the selected action/model and record the actual configuration at execution; do not infer current runtime behavior from this reading map.
