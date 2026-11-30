# 网络安全审核记录

## 来源

[NS1] NIST 防火墙教学指南、[NS2] ENISA 分区实施指南和 [NS5] Book of Zeek 是三套独立的防守实践材料。它们都将通信的观察和控制落到具体边界或采集位置，并要求用可追溯的信息解释通信。NIST 详细说明规则语义、状态追踪和测试。ENISA 着重解释为何分区、哪些跨区流量应保留以及怎样检查边界。Zeek 逐字段解释实际连接观察的含义，用来区分观察与准入判定。IETF 的两份标准分别落实 TLS 握手和服务身份，CMU SEI 的一手工程材料补充多来源日志对齐、采样和字段差异。本页选取防守层共同需要的区域、端点、方向、授权与证据，使用两份标准明确 TLS 的额外信任条件。

| 来源 | 打开日期（JST） | 核对位置 |
| --- | --- | --- |
| [NS1] [NIST SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf) | 2026-11-30 | §2.1.2 Stateful Inspection、表 2-1 及表后超时说明，§4 Firewall Policy 开头，§5.2.2 Policy Configuration 的顺序求值，§5.2.3 Logging and Alerts Configuration，§5.3 Test。 |
| [NS2] [ENISA Technical Implementation Guidance v1.0](https://www.enisa.europa.eu/sites/default/files/2025-06/ENISA_Technical_implementation_guidance_on_cybersecurity_risk_management_measures_version_1.0.pdf) | 2026-11-30 | §§6.8.1–6.8.3，按保护需求分区、限制必要区内和区间通信、依据变化复核。 |
| [NS3] [IETF RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) | 2026-11-30 | 摘要，§§4.5.1、4.5.1.3、4.5.2、4.5.3，附录 C.2 Certificates and Authentication 和附录 F.1 Handshake 的对端与连接密钥。 |
| [NS4] [IETF RFC 9525](https://www.rfc-editor.org/rfc/rfc9525.html) | 2026-11-30 | §6 Verifying Service Identity 的三步概览，§6.1.1 Rules 的独立参照身份，§6.3 Matching the DNS Domain Name Portion 的 ASCII 匹配。 |
| [NS5] [Book of Zeek，conn.log](https://docs.zeek.org/en/current/reference/logs/conn.html) | 2026-11-30 | 章节导言、Understanding the First conn.log Entry 和 Understanding the Second conn.log Entry 的编号、时刻、两向地址、字节及连接状态说明。 |
| [NS6] [Timothy J. Shimeall，CMU SEI](https://www.sei.cmu.edu/blog/enhancing-security-with-cloud-flow-logs/) | 2026-11-30 | Collecting Cloud Flow Logs，Approaches to Analyzing Cloud Flow Logs 的采样和聚合区别、图 5–7 周围的时钟与格式对齐讨论。 |

同日为版本和地址核对，另打开 [RFC 9846 信息页](https://www.rfc-editor.org/info/rfc9846/)、[RFC 8446 旧正文](https://www.rfc-editor.org/rfc/rfc8446.html) 和 [Zeek 文档旧路径](https://docs.zeek.org/en/current/logs/conn.html)。RFC 9846 的首页明确列 RFC 8446 为已取代的标准，正式引文采用 RFC 9846。Zeek 正式引文采用打开后的文档正文地址。

## 出处核对

- 分区定义、分区误区与变更边界来自 [NS2] §6.8。本文把许可写成源区、目的区和服务的有向三元组，区对计数及业务标签自行构造。
- 默认拒绝由 [NS1] §4 支持。首条匹配是 §5.2.2 说明的一类实现，练习明确固定该规则语义。表 2-1 和 §2.1.2 支持基于许可建表及超时回收的动机。本文略去真实协议状态、采用既定生命周期，对有限事件序列证明的不变量以及展馆例均为原创。
- TLS 证书型握手的信任、持钥证明和握手校验定位到 [NS3] §§4.5.1.3–4.5.3 和附录 C.2。分段误区依据其附录 F.1 对连接会话密钥与端点身份的规定。参照身份和普通 ASCII 域名比较用 [NS4] §§6、6.1.1、6.3。布尔核验练习只汇总事先给出的检查结果。
- [NS5] 两条连接释例支持字段和观察含义。允许与拒绝的判定日志单独用 [NS1] §5.2.3 支持。缺测解释和时钟对齐读 [NS6] 的 Collecting Cloud Flow Logs 和 Approaches to Analyzing Cloud Flow Logs。同一页的测试数据、拒绝计数阈值、人工复核标签和离线变更均为原创。
- 用 [NS1] §5.3 的策略与日志测试目标检查最后一章和项目。练习输入是本地的合成网络区名、事件元组和布尔值，程序只读这些数据。

## 复核

运行 `python -X utf8 docs/content-research/checks/network-security.py`。主例及全部 12 题通过。状态机逐事件运行，独立的反向检索校验开通凭据。用 Python 标准库的集合、整数计数和 `fractions.Fraction` 做精确复算。

| 项目 | 方法与结果 |
| --- | --- |
| 主推导及主例 | 独立枚举较早的开通记录，比较期限 1–6 的全部示例答复。期限 4 时结果依序允许、允许、拒绝、拒绝、拒绝、允许，允许 3 条，拒绝 3 条，剩余编号 z。 |
| NS-E01 | 枚举 12 个有向异区对，3 个有许可，9 个无许可。核对 T→D 的 read 和 G→A 的 read 均被拒绝。 |
| NS-E02 | 调整前命中 R1、R1、R3，均拒绝。调整后 R2、R1、R3，依序允许、拒绝、拒绝。 |
| NS-E03 | 比较集合差，4 项降至 3 项，新增 0 项。既有状态重验要求单列。 |
| NS-E04 | 日志重放得到允许开通、拒绝无状态、允许答复、拒绝到期、拒绝不在策略。 |
| NS-E05 | 期限 2 只通过时刻 1，期限 4 通过时刻 1、2、3，通过数为 1、3。 |
| NS-E06 | 比较大小写归一的名称和三个布尔条件，仅 A 接受。 |
| NS-E07 | 比较每个方案受保护的链路集合，覆盖 1/2 和 2/2。 |
| NS-E08 | 窗口及区计数为 (0,A)=2、(5,A)=1、(5,B)=2，告警键 (0,A)、(5,B)，总体分数 2/3、3/4。 |
| NS-E09 | P、Q 覆盖率为 1、1/2，总体 3/4，Q 缺 1、3。 |
| NS-E10 | 两组 TP、FP、FN、TN 为 (3,1,1,1) 与 (2,0,2,2)，精确率和召回率分别为 (3/4,3/4) 与 (1,1/2)。 |
| NS-E11 | 统一时钟得到 A₁(10)、B₁(11)、A₂(12)、B₂(13)，偏差不定时 B₁ 可能在 [9,13]。 |
| NS-E12 | 保持原始事件，按原版、修改版、恢复原版依次重放，允许数 7→4→7，调整只改变 3 条 A→D publish。 |

## 待核验与图谱

正式引用均已打开并读到指定位置，无待核验条目。图谱必要前置为计算机网络、网络空间安全基础。本页使用前者的分层和 TCP 发起概念及后者的最小权限和风险概念，定义了进一步所需的防火墙状态、TLS 证书信任和日志计数。节点无直接后续，完成标准仅说明同群应用。未发现有证据支持的关系疑点。
