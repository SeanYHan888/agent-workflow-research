# M20 — Computer use: let an agent operate a browser and a desktop

Added November 28, 2026 at the student's request: “i want to add a new milestone about computer use”, made while reviewing a [blog post on browser agents](../../research/browser-use-bitter-lesson-2026-11-28.md). Computer use previously appeared only as an optional Cua lab ([course fit](../../research/cua-course-fit.md)). This required, bounded course teaches it through one fixture task done three ways, measured and then contained. It does not build a general browser agent.

**Historical development.** Some browser agents moved from fixed action lists to code execution. Both interfaces remain worth testing. Browser Use replaced its element extractors with one code-execution tool ([April](https://browser-use.com/posts/bitter-lesson-agent-harnesses) and [September 2026](https://browser-use.com/posts/bitter-lesson-browser-agents)), Microsoft's Playwright MCP README now points coding agents to a [CLI](https://github.com/microsoft/playwright-cli), and vendor computer-use tools return several actions in one turn. These are vendor accounts with small published samples; M20 has the learner measure the difference instead of accepting it. Verify current behavior at lesson preparation.

## Useful result

Give an agent one task that has no API: a small local job-status page over the runner's fixture data, with a table of jobs and a form that labels or cancels one. The teacher may supply the page's HTML; the learner owns the task, the measurements and the checks. The learner completes the same task through three action spaces, records what each costs, checks the result independently of the agent, and shows which unsafe requests are stopped and by what.

**Observable acceptance:** the same fixture task succeeds through pixel actions, element references and agent-written code, with model requests, tokens where exposed, time and success recorded over repeated runs. A check outside the agent confirms the final state. A separate challenge variant contains one control that at least one action space cannot operate, and the learner explains why. A page whose text asks the agent for more authority, and one consequential action without approval, are stopped by the container, the harness or a confirmation step, not by a sentence in the prompt. The learner explains which process executed each action.

## Placement and prerequisites

- CU1 needs M1 tool-cycle orientation and M2 processes and JSON. It needs no browser automation knowledge.
- CU2 needs M2 async JavaScript, because the code rung is a short Playwright script, and the [M4.9](agent-harnesses.md#checkpoints) code-mode comparison, which it reuses instead of repeating.
- CU3 needs a small testable fixture and M11 E3 test habits.
- CU4's container, network and permission experiments need the M5 S1 access-boundary checkpoint. It reuses M19 MC4's treatment of untrusted content when that evidence exists.
- M20 is a graduation requirement and contributes one decision to M10. Full M20 is not an entry gate to M3, M4 or early Linux work.

## Course sequence

| Block | Learner build or investigation | Evidence | Hours |
|---|---|---|---:|
| CU1 — Trace one screenshot loop | First play the model by hand: given a screenshot of the fixture page and the action list of one computer-use tool, write the next five actions as JSON and have the teacher or a script execute them. Then run a real model on the same task inside an isolated container. Record each screenshot, action and result. Identify what the model saw, what the client executed, how screen coordinates were scaled, and how many model requests the task took. | Hand-written and recorded traces side by side; a who-executes-what diagram; one prediction that was wrong and why. | 2–3 |
| CU2 — Climb the action ladder | Do the same task three ways with model and fixtures fixed: screenshots and coordinates; an accessibility snapshot with element references; and code the agent writes, run through one execution tool. Add a repetitive variant over about twenty rows and one control that defeats a rung (a canvas widget, or a closed shadow root). Predict the request count for each before running. Three runs per cell. | A results table of requests, tokens where exposed, time and successes; the generated script, annotated; a stated rule for which rung to try first and when to fall back. | 5–7 |
| CU3 — Verify and evaluate | Write a check that reads the fixture's final state without trusting the agent's last message. Reset and repeat. Inject one fault: a slow load, a moved button or an unexpected dialog. Separately test one step in isolation, then inside the loop, and compare. Read one published vendor benchmark and state what its sample size, judge and margins do and do not support. | Check source, repeat-run results, one fault with the agent's recovery or failure, and a one-page critique of the published benchmark. | 3–4 |
| CU4 — Contain it | Treat page content and screenshots as untrusted. Test a fixture page whose text asks for more authority, a consequential action without approval, a site outside an allowlist, a signed-in session the task does not need, and cancellation in the middle of a batch of actions. Decide what the container or operating system enforces, what the harness enforces and what remains unprotected. | Denied-operation evidence, threat notes, proof that no action ran after cancellation, and one unseen attack or change defended by the learner. | 3–4 |
| **Total** | Includes reading, attempts, feedback and assessment. | No duplicated M1 tool-cycle, M4.9 code-mode, M5 isolation or M19 untrusted-content instruction. | **13–18** |

Native macOS or Windows desktop control, managed sandbox fleets, on-device GUI models, training or fine-tuning a GUI model, authoring WebMCP tools for a site and CAPTCHA or two-factor handling are optional depth. Building a general browser agent, an agent browser or a public benchmark is out of scope.

## What the ladder teaches

Three ideas carry the module, and each is checked by an experiment in CU2 or CU3, not asserted.

1. **Observation and action are design choices.** A screenshot loop, an element list and a code tool give the model different things to see and different things to do. A fixed observation can hide a control that is plainly on screen, and a fixed action list cannot express a loop.
2. **One model response can trigger many actions.** For the twenty-row variant, predict how often each design needs fresh observations. Count model requests, actions executed, retries and verification calls separately. If the page changes halfway through a batch, which component can notice and stop? Reuse the M4.9 trace.
3. **A step that works alone can fail in the loop.** Accuracy on isolated screenshots does not predict what an agent does over a whole task. Only an end-to-end run with an independent check measures the task.

## Connection to the distribution

A headless VPS node has no screen, but it can host a virtual display or a headless browser inside a container. That gives the distribution a way to reach a web console that offers no API, at a real cost in memory, image size and attack surface. CU2's measurements and CU4's boundaries decide whether the release ships such a surface, ships it disabled, or leaves it out; M10 records the decision with evidence and keeps it inside the measured resource budget. “No computer use on a node” is an acceptable outcome.

## First session brief — ready after owner review

- **Deliverable:** five hand-written actions for one fixture screenshot, executed, with the resulting screenshots, plus a who-executes-what diagram.
- **Acceptance check:** the learner points to what the model would have received, the action that changed the page, and the process that performed it, and explains one action that missed its target.
- **Learner's next action:** before anything runs, look at the fixture screenshot and write the first action as JSON, including coordinates.
- **Timebox:** 60–90 minutes within CU1. The teacher supplies the fixture page and executes the learner's actions; no agent is run for the learner.
- **Close:** observed trace, the learner's explanation and one question for the real-model run. Record help used.

## Capacity, ownership and activation

This adds **13–18 directed hours** under the 15h/week charter cap. It does not add weekly hours or move existing deadlines. No progress owner exists yet: create or select one at activation, check current capacity and identify displaced work then.

Use at most 6–9 project hours per execution slice, with a useful result within 21 days at the actual allocation. CU2 is the natural first project slice; CU3 and CU4 can form a second. Use the isolated runtime in CU1. Check access and pricing for the chosen model before a run and obtain authorization for any spend. No project, date, installation, account, credential or completion is created by this brief.

## Assessment

Use the [shared rubric](../ASSESSMENT.md). Require CU1–CU4 evidence: a learner-explained trace, a fixed-condition comparison of three action spaces with a defended rule, an independent final-state check with repeat runs, and enforced-boundary experiments. Reuse M1, M4.9, M5 S1 and M19 MC4 evidence for the criteria it already demonstrates. A recorded demo of an agent clicking through a site does not establish mastery. A supported conclusion that a task should use an API, a CLI or no agent at all is acceptable.

## Primary references

Checked November 28, 2026. These products change monthly; recheck versions at lesson preparation. Only Cua is pinned, on demand; pin the tools chosen for CU2 under `materials/sources/` as a recorded material change when that block is prepared.

- [Source review of “The Bitter Lesson of Browser Use”](../../research/browser-use-bitter-lesson-2026-11-28.md): what the post claims, what was checked against primary sources and what it omits. Start here.
- Anthropic [computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool): the action list, the client-side loop, screenshot scaling and security guidance, with the [reference container](https://github.com/anthropics/claude-quickstarts/tree/main/computer-use-demo). [Best practices for computer and browser use](https://claude.com/resources/articles/best-practices-for-computer-and-browser-use-with-claude), May 13, 2026: resolution, click diagnosis, batch tools, context management and prompt-injection defense. CU1 and CU4.
- [OpenAI computer use](https://developers.openai.com/api/docs/guides/tools-computer-use) for CU1/CU2. Compare the observation points in a persistent code session and a structured action loop. Reset browser and interpreter state between trials.
- Google [Gemini computer use](https://aistudio.google.com/docs/computer-use): a second vendor's loop, with normalized coordinates and a confirmation signal. CU1 comparison.
- [Playwright](https://playwright.dev/) with [`CDPSession`](https://playwright.dev/docs/api/class-cdpsession), [Playwright MCP](https://github.com/microsoft/playwright-mcp), [Playwright CLI](https://github.com/microsoft/playwright-cli) and [agent-browser](https://agent-browser.dev/snapshots): the element-reference and code rungs of CU2. Playwright MCP names its code tool `browser_run_code_unsafe`; read why before CU4.
- Browser Use: [Leaving Playwright for CDP](https://browser-use.com/posts/playwright-to-cdp) (August 2025), [The Bitter Lesson of Agent Harnesses](https://browser-use.com/posts/bitter-lesson-agent-harnesses) (April 2026) and [The Bitter Lesson of Browser Agents](https://browser-use.com/posts/bitter-lesson-browser-agents) (September 2026). The second retracts a claim of the first; reading all three is the CU2 design debate.
- [CodeAct](https://arxiv.org/abs/2402.01030), Wang et al., ICML 2024: executable code as the action space. Abstract and results table only.
- [OSWorld](http://osworld-v1.xlang.ai/): tasks scored by execution-based scripts in real operating systems. Read one task and its evaluator for CU3.
- Cua, [pinned on demand](../../materials/README.md#source-repositories), and its [course-fit review](../../research/cua-course-fit.md): an optional sandbox and benchmark route. Its bounded pilot can substitute for CU3's fixture when the host suits it.
- Chrome [WebMCP](https://developer.chrome.com/docs/ai/webmcp), an origin trial: a site declares tools so an agent need not operate its interface. Optional reading that connects M20 to [M19](mcp.md).
- Sutton, [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html), 2019: the one-page essay the posts above borrow their titles from.
