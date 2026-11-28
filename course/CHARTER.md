# Distributed AI Agent Systems — course charter

Adopted September 28, 2026. This is the current teaching agreement. The [roadmap](../ROADMAP.md) defines curriculum; [decisions](CHANGELOG.md) records why it changes.

## Destination and scope

Learn to design, build, evaluate and operate reliable distributed AI agent systems, and explain the model-serving layer they depend on. The main practical goal is to publish an agent-first Linux distribution for several remote VPS nodes with limited resources, accepted October 4, 2026. Its [project direction](projects/agentic-linux-distribution/README.md) connects the course through Rust, easy remote SSH, distributed systems, safety and lightweight operation. The final architecture remains open; each module contributes a component, experiment or design decision, and M10 integrates the result. Required M17 provides dedicated T3 Code and Omarchy Quattro study; M10 retains distributed-system evidence and adds release criteria. The program has four stages: foundations, reliable single-host systems, distributed systems and integrated capstone. Applied graduate-level depth means understanding mechanisms, reading selected authoritative sources, conducting controlled experiments and defending choices. Foundations are taught when needed; rigor is demonstrated at assessment rather than assumed from the course title.

Protected core: computer use through browser and desktop action spaces, with verification and containment (M20, added November 28); Model Context Protocol integration and security (M19, added October 17); agent-skill design/evaluation/maintenance (M18, added October 16); agent-desktop architecture and distribution integration (M17, added October 4); engineering practice (Git/GitHub, review, testing, design decisions, recovery and acceptance); programming/agent internals; programming paradigms and design (M16 functional programming, object-oriented design and comparative practice); computer organization, data structures/algorithms and discrete mathematics (M13–M15, added by explicit agreement September 30); compiler construction and Rust systems foundations; operating systems/Linux; networks/VPS operations; containers/Kubernetes; model inference/serving; distributed state, coordination and reliability, including local storage/transaction foundations, security boundaries, message brokers and event streaming (RabbitMQ/Kafka). These topics can evolve through an explicit agreed revision. A new tool or interesting project alone does not displace them.

Kernel development, implementing a complete network stack, Python native extensions, embedded/no_std systems and model pretraining are optional specializations. M13–M15 are required assessed foundations using selected depth; finishing entire university courses is not implied. [M16](modules/programming-paradigms.md) now requires functional programming, object-oriented design and a shared comparative exercise; full paradigm-specific courses and design-pattern catalogs remain optional. Practical system design is required throughout. Research/source reading supports learning outcomes; finishing every linked resource is not a graduation condition. Retain existing language-course completion goals separately from capability assessments.

## Workload and teaching rhythm

Total capacity is **15 focused hours/week**, normally 10 core study/labs, 3 course-project work and 2 exploration. Assessments and review are included. Count shared work once. Unused exploration time returns to core work. No additional build lane is implied.

Keep one primary learning module and one active course project. A lab may be the practical work of that module, not a second independent project. Two milestones that grow the same artifact can run as one **paired track** when the roadmap's dependency table allows it, as M2 and M3 do: the pair counts as the one primary module, its hours are split inside the same budget and never added, and each milestone keeps its own criteria, assessment and evidence. Observe any global project limits in the learner's own planning system as well. Each execution project must have a useful deliverable within 21 calendar days at its allocated capacity. A three-hour/week project slot supplies at most nine hours across three weeks; split larger proposals instead of giving them implausible dates. A milestone or stage may contain several projects.

At the weekly review, inspect actual evidence and hours, pick the next core question, project slice and exploration, and name displaced work. At milestone boundaries, assess mastery and review the forecast. Detailed near-term assignments follow observed prerequisites; later stages remain forecasts. Existing deadline changes require the review below. There is no agreed finish date for the expanded program. The [workload forecast](WORKLOAD.md) supplies provisional effort ranges; actual evidence and hours refine them.

### Project-first teaching — adopted October 6, 2026

Teach through useful project increments: define observable behavior → learner predicts and attempts → inspect output or failure → explain the needed mechanism → learner revises and tests → demonstrate and reflect. Most normal session time goes to building, debugging or experiments. Select short readings to answer the current question; dedicated theory, proofs and source study remain where their assessment needs them.

Within the existing 10 core/lab hours, normally plan about 7 hours of hands-on attempts, experiments and feedback and 3 hours of focused concepts, reading and explicit resource-completion work. The 3 project hours extend or apply the same learning, except where an existing bounded project such as the terminal pilot owns that allocation; 2 hours remain exploration. Review and assessment fit inside those hours. Adjust the balance to observed gaps without creating extra hours or a second build lane.

Use the roadmap's [project route](../ROADMAP.md#project-route) to select a small deliverable and its required checkpoint. A session brief names the behavior, entry evidence, acceptance check, learner action, timebox and evidence owner. Finish with an observed result (including a useful failure), student explanation and next step. A deliverable can be a component, controlled experiment, proof or design comparison; every subject need not ship in the distribution.

Prepare only the next ready slice. Give scaffolding, hints and requested worked explanations while leaving the learner's exercise and assessment reasoning to them. Preserve required M1–M20 outcomes, explicit course-completion goals and demonstrated credit. The October 4 reduced-scope/early-VPS routes remain separate options; adopting hands-on teaching does not choose a base, retire subjects or move deadlines.

## Who decides

| Decision | Authority |
|---|---|
| Select materials, classify an idea, choose examples, adjust weekly ordering within budget | Teacher; explain the placement and consequences |
| Replace an exercise with an equivalent one | Teacher; preserve the same assessment and prerequisites |
| Propose a milestone, subject, project or changed destination | Student or teacher; evaluate through the change process |
| Add, remove, split, merge or materially change a required milestone; change a core outcome; move an agreed milestone deadline | Student agreement after a concrete impact proposal |
| Assess evidence and prescribe focused revision | Teacher using the shared rubric |
| Spend money, provision infrastructure, publish or deploy | Separate task-specific authorization; a course idea is not authorization |

## Adapting the course

The core is protected from accidental drift, not frozen forever. Any agreed part can be revised deliberately.

1. Capture the request in [IDEAS.md](IDEAS.md), including its intended learning or practical value.
2. Compare it with the current milestone: same outcome with another exercise, an elective, or a change to required scope? Estimate prerequisites, hours, project-slot use and affected deadlines. State uncertainties.
3. For routine substitutions, record the reason and continue. For required-scope or deadline changes, show the concrete before/after impact and obtain agreement once. An explicit student instruction to add a named topic authorizes that scope addition: record the request and implement its placement without asking the same permission again. Ambiguous scope and changes to existing agreed deadlines still require clarification or review.
4. After agreement, update the authoritative roadmap and affected project/material mappings together. Adjust the owning Obsidian schedule only within the agreed change. Preserve annotations, checkboxes, completion records and evidence.
5. Append the decision and its rationale to the decision record. Record old-to-new milestone mapping and any remaining gaps. Existing evidence stays credited for the capabilities it demonstrates; do not erase completion or claim it proves newly added skills.

Milestone IDs are stable references. Add a new ID for a new destination; retire IDs with a pointer rather than reusing them. Small clarifications can keep an ID; material acceptance-criteria changes carry a dated decision. Snapshot replaced plans before structural changes. Large revisions can be discussed with grill-with-docs; everyday ideas use the lightweight intake process.

## Document ownership

| Document/location | Owns |
|---|---|
| This charter | Scope policy, authority, workload and change process |
| [Roadmap](../ROADMAP.md) | Stages, milestone requirements, dependencies and subject boundaries |
| [Assessment](ASSESSMENT.md) | Mastery rubric and reassessment |
| [Projects](PROJECTS.md) | Bounded project options, gates and progress-owner links |
| [Ideas](IDEAS.md) | Intake and curricular disposition, not execution checklists |
| [Materials](../materials/README.md) | Resource roles, source references and historical pins |
| [Teaching](../teaching/README.md) | Lesson preparation, original handouts and decisions |
| [Research](../research/README.md) | Investigations and proposals; inclusion does not make them required |
| Obsidian reading room | Live overview, student readings and annotations |
| Owning Obsidian project notes | Tasks, status, dates, hours and learning evidence |
| Archive | Historical evidence and superseded plans |

The classroom is not a second progress tracker. Each learner reaches current project state through their own progress record. Earlier pages and snapshots are located through [HISTORY.md](../HISTORY.md).
