# Message broker and event-stream readings

For [M7 broker study](../course/modules/message-brokers.md). December 23, 2026 reading baseline · [RabbitMQ 4.4](https://www.rabbitmq.com/release-information) and [Kafka 4.4](https://kafka.apache.org/community/downloads/). Check the broker, client and image revisions together before the lab. Match the rolling RabbitMQ pages to that release.

| Source | Reading question |
|---|---|
| [RabbitMQ work queues](https://www.rabbitmq.com/tutorials/tutorial-two-python) | How do competing consumers, manual acknowledgements, persistence and prefetch affect a worker that fails? Translate the example into the learner's chosen supported client rather than requiring a second language course. |
| [RabbitMQ confirms and acknowledgements](https://www.rabbitmq.com/docs/confirms) | Which boundary does each confirmation cover? What remains uncertain after a lost connection? |
| [RabbitMQ dead-letter exchanges](https://www.rabbitmq.com/docs/dlx) | Where do rejected/expired messages go, and how do we avoid a retry cycle? |
| [RabbitMQ quorum queues](https://www.rabbitmq.com/docs/quorum-queues) | Which replication and availability assumptions hold? Distinguish one-node persistence from a replicated deployment. |
| [Kafka introduction](https://kafka.apache.org/intro/) | How do retained records, partitions and independent consumers support replay? |
| [Kafka design](https://kafka.apache.org/44/design/design/) | Read the delivery-semantics and replication sections: where are offsets and effects coordinated, and what does exactly-once cover? |

**Historical development.** MIT’s ZooKeeper reading explains coordination. For the Kafka 4.x lab use [KRaft](https://kafka.apache.org/44/operations/kraft/). Keep ZooKeeper startup commands in older Kafka walkthroughs out of the setup.

**B2 failure question.** After a rejection, which queue still has a copy if the quarantine destination is unavailable? Check the source queue type and policy. Quorum queues default to at-most-once dead lettering. The at-least-once option needs an explicit strategy, a dead-letter exchange and compatible overflow settings such as `reject-publish`. Inspect the destination as well as the source.

Assessment questions and experiment design are our course synthesis. This source selection neither installs a broker nor selects a production transport. A tutorial's happy-path output is not sufficient acceptance evidence.
