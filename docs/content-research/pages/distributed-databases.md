# 分布式数据库审核记录

## 来源

- [DB-C] 2026-11-30（JST）实开 CockroachDB 分布层文档，核对 Range descriptors 和 Range splits，以及路由元数据更新。[CockroachDB 分布层](https://docs.cockroachlabs.com/docs/stable/architecture/distribution-layer)
- [DB-D] 同日实开 Riak 文档中转载的 DeCandia 等 Dynamo 原文。核对原论文 §4.4 Data Versioning、Figure 3、§4.5 的 R/W 阈值及 §4.6 的临时副本。页面只采用论文正文，Riak 附注作为镜像来源说明。[Dynamo 论文正文](https://docs.riak.com/riak/kv/2.2.3/learn/dynamo/index.html)
- [DB-G] 同日实开 CMU 课程镜像的 Gray、Lamport 论文，核对 §3.1 协调协议和 §3.3 的阻塞情形。[两阶段提交论文](https://www.cs.cmu.edu/~15721-f24/papers/Paxos_and_2PC.pdf)
- [DB-S] 同日实开 MIT 6.5840 的 Spanner 论文镜像，核对 §4.1.2 的时间戳和外部一致性，以及 §4.2.1 的两阶段提交和组内 Paxos 日志。[Spanner 原论文](https://pdos.csail.mit.edu/6.5840/papers/spanner.pdf)
- [DB-L]、[DB-T] 同日实开 Google Cloud 的多分片写入说明和 TrueTime 文档，核对写入步骤 9–11、协调组的决定、副本多数，以及快照和外部一致性。[读写流程](https://docs.cloud.google.com/spanner/docs/whitepapers/life-of-reads-and-writes) [时间戳和一致性](https://docs.cloud.google.com/spanner/docs/true-time-external-consistency)

CockroachDB 展示范围目录和分片拆分，Dynamo 从副本选择和并发版本入手，Gray–Lamport 把提交写成独立的协议，Spanner 将组内复制、跨组提交和事务时间戳结合起来。本页从这些材料组织布局、协调和一致性三部分。算例使用人工键和虚拟库存，没有调用真实数据库。

## 出处核对

- 固定成员交叠下界为本页的容斥推导。Dynamo 正文明确允许临时替代节点，因此另设失去固定成员的反例。
- 主例在本地更新前持久记录提交，区分逻辑提交与各组应用进度。若已准备参与方无可验证的决定，客户端没有依据确认半边状态。
- 快照示例按统一时间戳取版本。严格的事务实时顺序要由系统的隔离和时间戳规则共同保证。

## 复核

运行 `python docs/content-research/checks/distributed-databases.py`。用 Python 标准库枚举集合、按时间选择快照并模拟决定重放，打印主例和 12 题。

- 主例各三副本的多数是 2。模拟 B 延迟后恢复，最终库存 (9,11)、合计 20，重复消息未增加库存。
- DB-E01–E04 核对分段和边界、扩容时的 9 个迁移键、交叠下界以及 50 对组合中的交叠分布。
- DB-E05–E07 核对两侧的数量阈值，构造名义成员表外写入造成的旧读，并验证并发向量时钟合并为 (2,3)。
- DB-E08–E10 验证反对票后的库存 (7,5)、相同的 PREPARED 证据能够对应不同终局，以及跨时点拼接的 (9,7) 不属于三个合法快照。
- DB-E11 两组次序统计量分别为 (30,31)、(31,60) 毫秒。DB-E12 验证两次重复提交不生效，中止事务没有应用，最终库存 (7,5)。

## 待解决

- Dynamo 的 Amazon Science PDF 返回 404，旧 MIT 路径也返回 404。Spanner 的 Google 静态 PDF 抽取失败，Gray–Lamport 论文的 Berkeley 镜像返回 502。上述入口标为待核验，正文采用可完整读取的原文镜像。[Amazon 候选](https://assets.amazon.science/ac/1d/eb50c4064c538c8ac440ce6a1d91/dynamo-amazons-highly-available-key-value-store.pdf) [MIT 旧入口](https://pdos.csail.mit.edu/6.824/papers/dynamo.pdf) [Google 静态入口](https://static.googleusercontent.com/media/research.google.com/en/us/archive/spanner-osdi2012.pdf) [Berkeley 镜像](https://db.cs.berkeley.edu/cs286/papers/paxoscommit-tods2006.pdf)
- 未发现需要报告的图谱关系疑点。
