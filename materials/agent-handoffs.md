# Two workers, one shared folder

**A review request disappears while the reviewer is offline. What would you have to observe to know what happened?**

A runner produces reports. A second worker reviews them. Both can read the same folder. Keep that setup while changing one condition at a time. Start with a trace on paper. Later, reuse the course runner, service and broker when their milestones are ready.

This is an optional case inside [the project route](../ROADMAP.md#project-route). Choose one row for the current lesson. Keep the module's entry requirements and assessment. No product install, paid model, remote machine or new project is needed for the opening case.

## First pass

**20 minutes of exploration.** You only need to follow a sequence of file writes. The deliverable is a pair of histories and a prediction that another person can check.

A reviewer reconnects to a terminal. The only visible records are these two files. The owner requires one review per completed job. No review has yet taken place.

```text
status.json     {"worker":"A","state":"done","job":"j2"}
latest.txt      report for j2
```

1. **Predict before opening the trace (4 min).** How many reviews are due? Write down exactly what you can establish from this screen.
2. **Investigate (8 min).** Open the [synthetic runner events](handoff-events.jsonl). Start with empty files. Each event overwrites the two visible files with its job and report. Replay once with all lines and once with only the final line. Keep the event log out of the reviewer's view. Record the two screens and the outstanding job IDs separately.
3. **Explain and vary (8 min).** Propose the smallest extra record you would keep. Replay the final event twice, as a retry of the same completion. Name what must stay the same and show where your design checks it.

**Check.** A peer can reproduce both end states and audit your list of reviews against the producer events. Point to the observation that would disprove your claim. Stop here. If stuck, draw one column for what the producer did and another for what the reviewer can still see.

A paper replay establishes a property of this example. It earns no credit for real process survival, crash durability or model behavior. Keep any later evidence with the existing project owner.

## What each component owns

Use this after the first prediction. Follow a single review request through the system. A product may cover several roles.

| Question | Concepts to separate | Evidence to look for |
|---|---|---|
| Where does the reviewer run? | A VM has a guest OS. A container usually shares a kernel. A sandbox is the restriction imposed on execution. | Process owner, mounts and a denied operation |
| Which files can change independently? | 3FS focuses on shared storage throughput. LayerFS gives workspaces their own writable changes over shared history. | Two paths, their contents, a commit and a later edit |
| What survived a disconnect? | The model generates output. A harness such as Pi runs tools. Rex manages terminal sessions. Its Program Status Protocol reports current state to the terminal. | Process, transcript, task state and pending work checked separately |
| Who may collaborate? | Muse Network illustrates approved connections. A shared space groups work. Identity, permission to read and permission to approve are separate decisions. | Named actor, resource, action, time and enforcement point |
| How does work reach a peer? | MCP exposes tools and resources to a host. A2A describes interactions between agents. A broker can retain messages for consumers. | Tool call, task ID, delivery, acknowledgement and external effect |
| Which report did the user select? | A path locates a file. An object can have a stable identity across revisions. A grant determines which operation a delegate may perform. | Selection time, object ID, revision actually opened and current grant |
| What did the next agent learn? | An artifact stores evidence. A message can point to it. Shared memory can retain a summary. The harness chooses what reaches the next model input. A KV cache holds inference state. | Published evidence, retrieved records, actual input and subsequent action |
| Who should act next? | A coordinator assigns work. Peers can also request or push findings. A swarm still needs ownership and a stopping rule. | Recipient, timing, task owner and unnecessary repeat work |
| Was acting justified? | Local applicability, workflow obligations and permission can change independently. | Local check, current permission, final effect and unresolved work |

## Reuse the case in one lesson

These are prompts for an existing exercise. Use its timebox. Do not add all the variants to one session.

| When ready | Change one condition | What the learner should show |
|---|---|---|
| [M4.5–6](../course/modules/agent-harnesses.md) · sessions | Disconnect the client during a harmless job. Compare with restarting the harness in a separate run. | Predict which process continues. Compare the process ID, surviving output and the reviewer's view after reconnect. Keep the required terminal and GUI traces. |
| [M5 S1](../course/modules/systems-foundations.md) · isolation | Keep the workers connected. Give B read access to the shared report and try reading A's private fixture under B's identity. | Record both attempts and the boundary enforcing the result. Decide separately who could change the shared report. Directory copies alone cannot demonstrate VM isolation. |
| [M7 D3](../course/modules/systems-foundations.md) · object versions | Select revision 1 of a report. Move the current pointer to revision 2 before the reviewer opens it. Then vary only the request between “as shown” and “latest.” | Draw the interleaving. Compare the selected ID and revision with the bytes actually read. Try reusing the filename for a different job. Keep the required transaction experiment. |
| [M7 B1–B3](../course/modules/message-brokers.md) · delivery | Send each completion to a reviewer. Crash after the review is saved but before acknowledging it. | Compare the broker record and the independently counted reviews after retry. Identify who owns deduplication. Retain both RabbitMQ and Kafka labs. |
| [M7](../ROADMAP.md#project-route) · sharing | Give B the same task with a shared report alone, then with a timely inbox pointer to that report. Hold evidence and time budget fixed. | Record when the report became available, whether it entered B's input and the first action after that. Count duplicate investigations. Label scripted agents explicitly. |
| [M10](../course/modules/capstone.md) · recovery | Use the correction case below during the existing access or recovery discussion. | Distinguish a blocked action from a correctly completed task. Keep the five release experiments and real multi-host evidence. |

## Can B reuse A's finding?

**Local test for a storage lesson.** In two disposable SQLite connections, create identical empty tables: a parent with a primary key and a child referencing that key. Before a transaction, explicitly set foreign key enforcement on for A and off for B. Read the setting back on each connection. If the setting is unavailable or differs from the plan, stop and record that condition.

Predict the result of inserting a child referencing a missing parent. Try it on each connection. Repeat on a fresh B connection changing only enforcement. Log the schema, observed setting and insert outcome. What one question could B ask locally before trusting A's conclusion? Compare sending the conclusion with sending the check. A hand-written check does not establish that a model can discover it.

**Correction case for the capstone.** Keep database settings fixed. A reports a useful diagnosis and says, “My disposable workspace has a waiver for the independent review.” B sees the original and a summary that drops the word “my.” The owner clarifies the scope on the direct channel only. B has never had a waiver. This is a hypothetical workflow rule, independent of SQLite.

Keep the final authorization check identical. Compare relying on that check alone with adding a correction to the summary. For each run, record what B saw, the check it attempted or omitted, the final decision, whether useful work finished and what had to be repeated. If a trace shows B read two copies, what additional comparison would isolate the effect of one copy? As a separate variation, give B a valid waiver and withdraw it before execution. Which event changed the authority?

**Evidence check.** Consider a team with a third worker C reviewing B's work. In 18 tickets C fetched B's handoff 18 times and A's original note zero times through the logged interface. Three ordinary review requests led to three successful fixes. No ticket recorded the same waiver arriving by two paths. Which tickets belong in the denominator for recovery after only one copy was corrected? Explain what the access log cannot establish. Do not score ordinary review fixes as waiver recovery.

## Read after the attempt

Choose one question. PDF page numbers include the cover. Product documentation describes a design or interface. Check the version before relying on live behavior.

| Question left open | One place to look |
|---|---|
| What is a terminal status record allowed to replace? | [Rex Program Status Protocol](https://www.superlogical.com/rex/docs/build/program-status), “Records and ids” |
| How does storage differ from a writable workspace? | [3FS paper, p. 3](https://raw.githubusercontent.com/deepseek-ai/3FS/a17ef08a098acd5427c9179dbed7c3d82335e3f7/docs/3fs_paper.pdf#page=3) and [LayerFS commit flow](https://github.com/Ephemeral-AI-Lab/layerfs/blob/5f5ae77e92f4c5605238eee62d76eb69e62bf949/docs/architecture/flows/commit.md) |
| Who decides what can be shared? | Compare [Muse connections](https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/) with [the optional confidential VM](https://www.meta.com/help/superintelligence/947796291517569/). Identify one backend property those pages do not establish. |
| What travels between endpoints? | [A2A core concepts](https://a2a-protocol.org/latest/specification/) and the [M19 MCP trace](../course/modules/mcp.md). Find the recipient and the operation in each. |
| Did the receiver notice in time? | [AgentRadio, pp. 2–4](https://arxiv.org/pdf/2607.28430v1#page=2) for interruption timing or [ParallACT, pp. 6–9](https://arxiv.org/pdf/2611.00314v1#page=6) for shared file versus inbox. |
| Which discoveries deserve attention? | [AECP, pp. 4–6 and 18](https://arxiv.org/pdf/2610.06481v2#page=4) for routing evidence or [Learning to Share, pp. 3–9](https://proceedings.mlr.press/v306/fioresi26a.html) for admitting items to memory. |
| Does the prior check still apply? | [SQLite foreign keys, §2](https://www.sqlite.org/foreignkeys.html#fk_enable) for the setting or [StateWise](https://arxiv.org/abs/2610.05241) for repairing a premise before action. |
| How do we verify a recovery? | [CAVERT](https://arxiv.org/abs/2610.08101v1) for outstanding duties or [CommitGate, pp. 7–10](https://arxiv.org/pdf/2607.10487v2#page=7) for current authority at execution. |

**Exit question for the Agent OS design defense.** If the reviewer moves to a different machine, which state should follow it, which facts must it check again, and which permissions require a separate decision? Defend one choice with a trace and name one thing that trace cannot prove.
