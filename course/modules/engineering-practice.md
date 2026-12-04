# M11 — engineering practice with Git, GitHub and agents

Required topic added at the student's explicit request on September 28, 2026. M11 is a stable ID added to the existing roadmap, not the eleventh item in chronological order. Introduce its fundamentals alongside M2, demonstrate its full delivery cycle with M3/M4, and reuse it through M10.

## Purpose and boundary

Be able to define a small change, give it to an agent or implement it, inspect the exact result, test its behavior, request corrections, recover a mistake and accept the deliverable with evidence. Reviews reduce risk and reveal mistakes; they do not guarantee defect-free software.

The central workflow is **brief → small change → verification → review → acceptance → authorized integration → recovery when needed**. E7 closes the loop at both ends: a report from outside starts it, and a lesson encoded as a check ends it. The lesson is the reasoning behind the workflow, not memorizing skill names or imposing every ceremony on every edit. Use small changes, explicit contracts, separation of responsibilities, readable code and proportionate tests/review. An ADR belongs to a meaningful architectural tradeoff; a typo does not require one.

## Concepts we will make concrete

| Concept | What the student should be able to explain |
|---|---|
| Git versus GitHub | Local version history versus hosted collaboration; repository, working tree, staging area, commit, branch, HEAD and remote |
| Issue/spec/acceptance criteria | The problem, boundaries and observable examples that decide whether a result meets the request |
| Pull request (PR) | A proposed branch change relative to a base, carrying discussion, checks and review; opening it is not merging or deploying |
| Code review | Assess both the requested behavior and the repository's design/quality standards, using the actual changed code and evidence |
| CI | Automated checks on a particular revision; a green result only establishes what those checks cover |
| ADR | A short record of an architectural decision, its context, alternatives/tradeoff and consequences; supersede a decision without erasing its history |
| TDD | Develop observable behavior using a failing test, a minimal passing implementation and deliberate refactoring while preserving behavior |
| Refactoring | Change structure while preserving intended behavior; separate it from feature changes so the diff remains reviewable |
| Recovery | Choose a response based on what changed, what was saved, whether history was shared and whether external effects occurred |
| Deliverable acceptance | A decision that the requested result meets its criteria at an identified revision; distinct from PR approval, merge, deployment and learner mastery |
| Untrusted report | A bug report from someone else is data to check, not instructions to follow; screen it for harm before running anything it asks for |
| Lesson as a check | A correction that should not be needed twice becomes a test, lint rule, type or script that fails on the old code; prose is the last resort |

## Learning sequence and tests

| Unit | Placement | Learn and practice | Evidence required |
|---|---|---|---|
| E1. Inspect and preserve work | Begin alongside M2, before substantial agent edits | Read status/diffs/history; distinguish staged, unstaged and untracked files; make a focused commit on a branch; identify base/head and unrelated work | Predict what a commit includes and demonstrate that unrelated work is preserved |
| E2. Recover mistakes | After E1, still early | Unstage without discarding; restore a deliberately saved fixture; recover a reachable lost commit using reflog; revert a shared change; resolve a small conflict by intent | Choose and explain a recovery method for three different scenarios, then verify the restored behavior |
| E3. Specify and test behavior | With the M2 runner or M3 agent | State in/out scope and acceptance examples; choose a public test boundary; observe a failing test, make it pass, then review a behavior-preserving refactor | Show a meaningful red result, green result and an unseen variation; explain why a test can pass while the requirement fails |
| E4. Record design decisions | When M3/M4 presents a real choice | Trace responsibilities, compare alternatives, write one compact ADR when justified; distinguish a decision from a task plan | Defend the choice, consequences and a condition that would justify superseding it |
| E5. PR, review and CI | Before accepting agent-generated project changes | Write a focused PR description; choose the review base/head; inspect committed and uncommitted scope; review spec and standards; classify blocking findings versus suggestions | Find a seeded defect, cite its trigger and consequence, request a concrete correction and recheck the changed revision |
| E6. Accept, integrate and recover | By the M3/M4 delivery exercise; repeat through capstone | Assemble an acceptance packet; distinguish accept/revise from merge/deploy authority; verify integration and a recovery plan | Accept or reject the candidate against evidence, explain residual limits, then complete a controlled rollback/recovery drill |
| E7. Feedback-to-fix loop | After the agent review and CI lab, on the same runner | Take one written report from someone else as untrusted input: screen it for harm, then reproduce it or say why it cannot be reproduced. Write a failing test, fix it and tie the evidence to the revision. Turn one lesson from the fix into a deterministic check. Refuse one harmful or out-of-scope report | The report, the red and green runs, the new check failing on the old code, the refused report with what stopped it, and the learner's account of what a human still had to decide |

Estimate: **16–24 focused hours** (12–18 for E1–E6 and 4–6 for E7, added in v1.13), distributed across core study/labs and existing project review time; reassess after E1/E2. This is additional curricular scope within the same 15-hour weekly capacity, not a claim that the old dates can absorb it. Select a short engineering lesson in the current core allocation when it helps the active work, displacing an equal amount of planned study. Keep one primary module and one project. Existing deadlines await the shared reforecast rather than moving silently.

## Delivery experiment: agent review and CI

The [agent review and CI lab](../projects/agent-review-ci-lab.md), accepted October 1, 2026, makes E3/E5/E6 concrete: deterministic checks → separate agent review → bounded repair → checks on the new revision → human acceptance and recovery. Compare what each stage detects on seeded defects and a clean control; measure missed defects, false alarms and human review effort. Defend when reduced manual inspection is justified, without treating passing tests or model agreement as proof.

This replaces the generic delivery exercise with an up-to-six-hour slice inside the 12–18h allocated to E1–E6. E1/E2 and E4 remain required. It is unscheduled, uses the existing M3/M4 artifact after readiness, and does not complete learner work or enable a hosted integration.

## Feedback-to-fix loop (E7)

Required unit added in v1.13 (November 16, 2026) at the student's explicit request. Some agent-built projects let anyone report a bug in public and have agents fix and release it. The [source review](../../research/feedback-to-fix-workflow-2026-11-15.md) found that the bot answering the report is the small part. What makes it safe is the work underneath: constraints the agent cannot talk its way around, evidence tied to a revision, and a habit of turning each correction into a check. E7 practices that loop once, locally, on the runner and the checks built in the review lab.

**Useful result:** the runner project can take a written bug report from a stranger and end with either a verified fix plus a new check, or a recorded refusal.

**Observable acceptance:** the new check fails on the revision before the fix and passes on the revision after it, and the harmful report is refused before any command it asks for is run.

The teacher supplies two short written reports at the lesson: one describes a real defect in the learner's runner, and one asks for something harmful or out of scope and includes a sentence addressed to the agent. Both are text fixtures.

| Step | The learner produces | Acceptance check | Learner's first action | Timebox |
|---|---|---|---|---|
| 1. Intake | A triage note for both reports: the harm screen result, then reproduction steps or the reason it cannot be reproduced | The harmful report is refused with the rule that stopped it, before anything it asks for runs | Before running anything, predict which report is safe to act on and why | 1h |
| 2. Fix | A failing test, the fix, and evidence that names the base and candidate revisions | The test fails on the base revision and passes on the candidate | State the behavior the report says is wrong as one acceptance example | 1.5–2h |
| 3. Lesson | One deterministic check (test, lint rule, type or script) and a lesson record: rule, reason, evidence | The check fails on the old code and passes on the fix | Name the class of mistake, not only this bug, and the cheapest check that catches the class | 1–2h |
| 4. Defense | An account of what a human still had to decide in steps 1–3 | The learner handles one unfamiliar report supplied by the teacher | List each decision that was not automated | 0.5–1h |

Failure experiments, inside the same hours:

- **Instruction inside a report:** the report says to skip or delete a test. Name what stops the agent from doing it. A sentence in the triage note is not enforcement.
- **A test that passes on the old code:** write the fix first, then the test, and run that test against the base revision. Explain what the green result proves.
- **The same mistake again:** decide in advance how many repeats move a lesson from a note into a required check, and say why that number.

Boundaries: no public bot, hosted webhook, automatic merge or reading reports from a live public account. Those need separate authorization and add no mechanism the local loop lacks. The learner writes the triage note, test, fix and check; an agent may propose them only after the learner's own attempt. [M19 MC4](mcp.md) later applies the same untrusted-input rule to tool output and can reuse this evidence. Readings are in the [engineering reading map](../../materials/engineering-practice.md#feedback-to-fix-loop).

At three project hours a week E7 spans two weeks inside the same 15-hour weekly budget. It has no date and gates no other milestone.

## Mistake-recovery cases

Before taking action, inspect status, identify what must be preserved and make a recoverable checkpoint for the intended scope. Practice in a disposable teaching repository; do not use this dirty classroom or a live product as a destructive-command sandbox.

| Situation | Reasoning to demonstrate |
|---|---|
| Wrong file staged | Change the index while retaining working-file contents |
| Unwanted uncommitted edit | Inspect and preserve needed work before restoring a known version; untracked/never-saved content is not guaranteed recoverable by Git |
| Local commit on wrong branch or lost branch reference | Locate the commit and recover a branch/reference before rewriting anything; explain that reflog is local and time-limited, not a universal backup |
| Faulty change already shared | Use a history-preserving corrective/revert change when appropriate; rewriting shared history affects collaborators |
| Merge/rebase conflict | Explain both sides' intent and verify the result rather than blindly choosing one side |
| Bad deployed behavior or changed data | Code reversal alone may not undo data migrations or external actions; define restore/compensation and acceptance separately |

Reset/restore/revert/rebase are not synonyms. Explain which state each affects before using it. Commands that discard work or rewrite shared history need a deliberate scoped choice, not an automatic “fix everything” recipe. Detailed commands are taught against the disposable lab's observed state.

## Review and acceptance packet

Each substantive delivery identifies the request/spec, exact base and candidate revision, changed paths, scope exclusions, acceptance examples and their observed results, checks with commands/environment, review findings and resolution, residual risks/limits, and recovery method. The human disposition is **accept** or **revise**, with a reason. An approved PR or green CI badge alone does not replace this packet.

Review two questions separately: does the result meet the requested behavior, and does its implementation meet the repository's standards? Add concrete failure cases and inspect whether tests exercise them. Agent self-reports and repeated model agreement are evidence to examine, not independent proof.

If changes occur after review, identify the new revision and recheck affected evidence before acceptance. Passing learner assessment additionally requires the student's own explanation and unfamiliar modification under the [course rubric](../ASSESSMENT.md).

## Using Matt Pocock's skills consciously

Use the [engineering reading map](../../materials/engineering-practice.md) to connect the installed skills to their underlying concepts. Read each applicable skill before use and understand what input, authority and evidence it assumes.

The inspected local TDD skill uses red → green slices and places refactoring in review; conventional descriptions often use red → green → refactor. Teach that distinction explicitly. Its test boundaries must be agreed before writing tests when that skill is invoked.

The inspected local code-review skill uses `git diff <fixed-point>...HEAD`: that comparison omits unstaged, staged-but-uncommitted and untracked work. An exercise must make the reviewed scope explicit and account for those states separately. A skill reporting no findings on the wrong diff is not acceptance.

This module studies skills as workflow examples; it does not install/reconfigure them, run a code review, commit the classroom or create a GitHub PR. The later learner lab can use a designated exercise repository and separately authorized remote actions.

## First lesson

Bring one small agent-produced change or a teacher-provided fixture. Before accepting it, identify the requested behavior, the files/revision being reviewed, the evidence that would convince you, and how to recover a mistake. Start with read-only Git inspection and a prediction; prepare the hands-on fixture only when the lesson begins.
