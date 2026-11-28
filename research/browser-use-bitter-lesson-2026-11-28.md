# “The Bitter Lesson of Browser Use”: source review

Research date: November 28, 2026. Question: what can a learner in this course take from the post, and which of its claims hold up against primary sources? Disposition: source record for required [M20](../course/modules/computer-use.md), adopted the same day (v1.14). Nothing was installed or run; no benchmark was reproduced.

## The post

[浏览器操控的苦涩教训](https://www.liaocaoxuezhe.com/article/the-bitter-lesson-of-browser-use/), published November 10, 2026 on 潦草学者, written in the first person by the team behind the Tabbit browser. It is a vendor's account and ends with a product invitation. Its figures are the team's own.

The argument: the team spent about eighteen months on a human-like loop (number the page's elements, send a screenshot, let the model pick one action, repeat) and never got past roughly 60% task success. Giving the agent a way to write JavaScript, and then Playwright code, moved speed and reliability more than any of their earlier engineering. They conclude that once a model can observe, act and verify in code, operating a browser is a programming problem.

## What is worth learning

| Lesson | Where the post shows it | Course connection |
|---|---|---|
| An action space is a ladder, not one choice. The post reports that Codex's Chrome extension prefers Playwright locators, then a reduced DOM with node IDs, then screenshots with coordinates, then raw CDP. | The author's unpacking of the extension | M20 CU2 builds three rungs and finds where each fails |
| Code turns many actions into one request. A two-hundred-record admin task was done as a loop instead of two hundred look-click-look steps. | The Codex anecdote | The [M4.9](../course/modules/agent-harnesses.md#checkpoints) code-mode comparison, with a browser as the tool |
| A fixed observation hides things. Canvas tables have no DOM nodes to number, so the old loop fell back to guessing coordinates. | Feishu and Google Sheets examples | M20 CU2's control that defeats a rung |
| Batching actions trades feedback for speed. Good for independent form fields, poor for exploration. | Gemini and Anthropic batch tools | M20 CU2 and CU4 (cancellation inside a batch) |
| A component that scores well alone can contribute nothing in the loop. A small on-device model matched a large one on 165 offline screenshots at about a tenth of the latency, then decided 2 of 118 steps in real tasks. | The small-model section | M20 CU3; the same evaluation habit as M18 AS3 |
| Harness engineering has a shelf life. Work that compensated for a weak model became a constraint on a stronger one. | The whole arc | M4 harness study: ask what each layer assumes about the model |

## What was checked

| Claim in the post | Primary source | Result |
|---|---|---|
| Browser Use moved from Playwright to raw CDP in 2025 for speed and control | [Leaving Playwright for CDP](https://browser-use.com/posts/playwright-to-cdp), August 20, 2025 | Confirmed. The reasons given are a second network hop through a Node relay, state drift and crash handling. |
| In April 2026 Browser Use argued for raw CDP plus letting the agent edit its own tools | [The Bitter Lesson of Agent Harnesses](https://browser-use.com/posts/bitter-lesson-agent-harnesses), April 19, 2026 | Confirmed. It describes about 600 lines in four files and retracts the 2025 post's claim that agents should not need to know CDP. It contains no benchmark. |
| In September 2026 Browser Use settled on a minimal `browser_exec` tool inside an existing agent loop | [The Bitter Lesson of Browser Agents](https://browser-use.com/posts/bitter-lesson-browser-agents), September 15, 2026 | Confirmed. Its one number, a 60–66% drop in tokens with success unchanged, comes from six tasks run three times per model. |
| Anthropic documents batch actions and their limits | [Best practices](https://claude.com/resources/articles/best-practices-for-computer-and-browser-use-with-claude), May 13, 2026 | The article has a batch-tools section. Its text could not be read in full here; reread it before quoting. |
| Gemini computer use can return several actions per turn | [Gemini computer use](https://aistudio.google.com/docs/computer-use) | Confirmed: the page requires a result for each of several parallel calls. The post's reading of this as a house style is its own guess, and it says so. |
| CodeAct argued for code as the action space | [arXiv 2402.01030](https://arxiv.org/abs/2402.01030) | Confirmed: up to 20% higher success than JSON or text actions on its benchmarks. |
| WebMCP lets a site declare tools through `navigator.modelContext` | [Chrome WebMCP](https://developer.chrome.com/docs/ai/webmcp), updated October 7, 2026 | The proposal and its origin trial are confirmed. The API name was not visible on the page read; check it before teaching. |
| Models write Playwright well because it was common in training data | None | The author's inference; the post says it cannot prove it. |
| Tabbit CLI used 49% fewer input tokens per correct answer than Codex's extension | Tabbit's own report, not opened | Unverified vendor figure. |

## Read it critically

- **The headline comparison is one run wide.** The benchmark is 25 tasks run three times per harness, judged by a model. The post itself says its lead over Codex's extension is a single run of 75. Treat the accuracy result as a tie and the token figures as unreplicated.
- **Playwright versus CDP is presented as taste, and the evidence is thin on both sides.** Browser Use reports that Playwright locators cannot see closed shadow roots and add a network hop; Tabbit reports that Playwright is faster for most tasks and still reaches CDP through `CDPSession`. Neither publishes a controlled comparison.
- **Safety is absent.** The post praises reusing the user's signed-in sessions and running generated code in pages, and never mentions prompt injection. The sources it cites treat this as the main risk: Anthropic's guidance calls human confirmation of high-stakes actions the single most effective mitigation, its tool documentation asks for a dedicated container with minimal privileges and an allowlist, and Playwright MCP names its code tool `browser_run_code_unsafe`. Browser Use's posts are equally silent. M20 CU4 exists because of this gap.
- **“Bitter lesson” is used loosely.** Sutton's essay is about search and learning that scale with computation. Handing the model a general programming interface is a related idea, but it still depends on a hand-built interface the model happens to know well. The post's practical point survives without the label.
- **The model and product names date quickly.** Every version-specific statement should be rechecked at lesson preparation.

## Sources read

The post; the three Browser Use posts; Anthropic's [computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) page and best-practices article; Google's Gemini computer-use page; the READMEs of [Playwright MCP](https://github.com/microsoft/playwright-mcp), [Playwright CLI](https://github.com/microsoft/playwright-cli), [browser-use](https://github.com/browser-use/browser-use), [Cua](https://github.com/trycua/cua) and the [Anthropic reference container](https://github.com/anthropics/claude-quickstarts/tree/main/computer-use-demo); [agent-browser's snapshot page](https://agent-browser.dev/snapshots); the CodeAct abstract; [OSWorld](http://osworld-v1.xlang.ai/); Chrome's WebMCP page. Not opened: the Tabbit benchmark report, the two WeChat articles, CursorBench, the Seed 1.8 paper and Chromium's page-content design note.
