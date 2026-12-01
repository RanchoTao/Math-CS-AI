# 隐私计算（privacy-computing）

- 阶段与范围。L5，安全与密码学。使用现代密码学和分布式系统前置。范围为多方功能、释放结果、加法共享、差分隐私与联邦协作。
- 共同核心。Evans 等用理想功能限定多方知情范围，NIST 概括可选密码工具。Dwork 与 Roth 用相邻输入的输出分布描述发布保证。McMahan 等与 Bonawitz 等分别提供客户端加权训练与安全聚合。
- 主要差异。MPC 和同态加密分配计算过程中的可见信息，差分隐私约束授权结果的变化，联邦平均仅描述训练协作与权重。安全聚合在说明参与集合、门限及协议假设后才能约束单个更新的可见性。本页均使用纯本地合成输入作数值核对。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [PC-M · A Pragmatic Introduction to Secure Multi-Party Computation](https://www.cs.virginia.edu/~evans/pragmaticmpc/pragmaticmpc.pdf) | 2026-11-30 | §2.2 Definition 2.1、§2.3.1–2.3.3、§3.3 多项式分享及 §3.4 三元组与局部线性运算 |
| [PC-N · NIST Privacy-Enhancing Cryptography Tools](https://csrc.nist.gov/Projects/pec/pec-tools) | 2026-11-30 | Secure Multiparty Computation 与 Fully Homomorphic Encryption |
| [PC-D · The Algorithmic Foundations of Differential Privacy](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf) | 2026-11-30 | §2.3 Definition 2.4、Proposition 2.1、§3.3 Definitions 3.1–3.3 和 Theorem 3.6、§3.5 Theorem 3.16 |
| [PC-F · Communication-Efficient Learning of Deep Networks from Decentralized Data](https://proceedings.mlr.press/v54/mcmahan17a/mcmahan17a.pdf) | 2026-11-30 | §2 The FederatedAveraging Algorithm、Algorithm 1 的本地更新与加权 |
| [PC-A · Practical Secure Aggregation for Privacy-Preserving Machine Learning](https://acmccs.github.io/papers/p1175-bonawitzA.pdf) | 2026-11-30 | §3.1 Secret Sharing、§4 配对掩码、成员退出及双重掩码原理 |
| [Google Research 论文索引](https://research.google/pubs/practical-secure-aggregation-for-privacy-preserving-machine-learning/) | 2026-11-30 | 核对论文名及聚合、掉线的范围；定位以会议 PDF 为准 |
| [NIST SP 800-226 发布记录](https://csrc.nist.gov/pubs/sp/800/226/final) | 2026-11-30 | 打开发布元数据，具体公式使用 Dwork 与 Roth 原文 |

## 待核验

- NIST 指南完整 PDF 与 IACR 的聚合论文候选未能在本轮读到正文，已分别使用作者教材和会议论文完整稿。 [NIST PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-226.pdf) · [IACR PDF](https://eprint.iacr.org/2017/281.pdf)

## 复核

在根目录运行 `python docs/content-research/checks/privacy-computing.py`。完整枚举模 7 的输入与份额以及模 17 的单份分布，执行模重构、素数检查与阈值插值。用有理数复算分布式权重、灵敏度及预算。用密度函数比值在多点验证解析证明，所有角色测试只用合成记录。

| 项目 | 结果 |
| --- | --- |
| 主例 | 两列余数 19、6，总和 25 |
| PC-E01–E04 | 枚举均匀份额和重构通过；整型聚合可用素数 83；乘积余数 9；三角色输出字段按设定分离 |
| PC-E05–E08 | 噪声尺度 4、2；两个密度比 exp(±1/2)；组合 (0.8,3×10⁻⁶)；模 17 的份额 10、14、1，恢复 6 |
| PC-E09–E12 | 联邦权重更新 11/10，对照 2/3，退出时 −4/5；掩码缺项 9；聚合灵敏度 4/5；最多 8 次发布 |

## 图谱关系

必要前置为现代密码学、分布式系统，直接后续为隐私机器学习。本轮未发现须报告的疑似错误。
