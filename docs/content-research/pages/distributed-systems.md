# 分布式系统审核记录

## 来源

本轮于 2026-11-30（东京时间）查读 Cambridge Computer Science Tripos、MIT 6.5840 与 Washington CSE 452 三套独立教学实施。三者都从部分故障、通信或 RPC 过渡到状态复制、一致性与共识。Cambridge 以形式语义区分故障和一致性模型，MIT 用逐阶段实现训练选举、日志复制及持久化，Washington 将 RPC、主备、逻辑时序和共识分开实验，强调可重放的错误执行。本页按固定成员、崩溃恢复和有限日志轨迹写作，Raft 的具体规则用原论文逐条核对。

- [DS-C] Cambridge 的 2025/26 Distributed Systems 讲义，核对 §1.4 RPC、§2.3–2.4 崩溃与超时、§3.3–3.4 因果与 Lamport 时钟、§5.1–5.3 重试法定集合和有序复制、§6.2 线性一致性、§7.1 共识和 Chapter 8 最终一致性。另读 2020–21 课程资料安排用于对照。2026-11-30。[2025/26 讲义](https://www.cl.cam.ac.uk/teaching/2526/ConcDisSys/dist-sys-notes.pdf) · [2020–21 课程材料](https://www.cl.cam.ac.uk/teaching/2021/ConcDisSys/materials.html)
- [DS-R] Ongaro 与 Ousterhout 的 Raft 扩展论文，核对 Figure 2 稳定投票字段、Figure 3 Election Safety、§5.2 一票和多数、§5.3 日志、§5.4.1 末条任期比较、§5.4.2 Figure 8 的旧项提交限制、§5.6 时序和活性、§8 客户请求去重。2026-11-30。[论文原文](https://raft.github.io/raft.pdf)
- [DS-M] MIT 6.5840 Spring 2026 Lab 3: Raft，核对 Introduction 的副本状态机与按序应用和 Part 3A 的故障选举。2026-11-30。[课程实验](https://pdos.csail.mit.edu/6.824/labs/lab-raft1.html)
- [DS-S] MIT 6.5840 Spring 2026 Schedule，核对从 RPC、Raft 到键值服务的实验安排。2026-11-30。[日程](https://pdos.csail.mit.edu/6.824/schedule.html)
- [DS-U] Washington CSE 452 Spring 2026 Schedule，核对 Fault Models、More RPC、Primary-Backup、Virtual Clocks、Linearizability、State Machine Replication 以及共识材料。2026-11-30。[日程](https://courses.cs.washington.edu/courses/cse452/26sp/calendar/calendar.html)
- [DS-W] Washington CSE 452 Intro Lecture，核对 Project Mechanics 的 RPC、主备和 Paxos，以及 Project Tools 的可重放与状态枚举。2026-11-30。[开课讲义](https://courses.cs.washington.edu/courses/cse452/22wi/lecture/L1/)

## 出处核对

- 崩溃与消息故障、法定集合、线性一致性、共识术语分别定位 [DS-C] §2.3–2.4、§5.2、§6.2、§7.1。线性一致性定义在本页限定只有已完成调用的历史，符合题目条件。
- 复制状态机定义用 [DS-M] Introduction 的日志与应用顺序。达到同一前缀和同时到达这一前缀是两个条件。
- 本页多数交集推导与原创投票算例定位 [DS-R] §5.2、Figure 2 的持久投票和 Figure 3。恢复单票关系是安全假设，证明不扩张到任期之间的日志安全。
- 超时、旧日志多数限制和分区活性用 [DS-R] §8、§5.4.2、§5.6。最终一致性误区用 [DS-C] Chapter 8 与 §6.2 对照。

## 复核

运行 `python docs/content-research/checks/distributed-systems.py`。脚本在本地使用有理数、集合枚举及确定性事件状态。

- 主例保留稳定票后 A 三票、D 两票，重启的 C 拒绝同任期换候选。对成员数 1–8 的 4,713 个有序最小多数对验证交集下界。
- DS-E01 时间标号 A 为 [1,2,3,4,7]，B 为 [1,4,5,6]。DS-E02 三种更新终值 9、8、6，去重返回 6 两次。DS-E03 不重叠读失败，重叠读可在 8/5 生效而写在 9/5 生效。
- DS-E04 的交集为空集或 {C}。DS-E05 七成员门槛 4，重启仍拒绝加入 e，只有 a 当选。DS-E06 有 35 个名单和 1,225 个有序对，最小交集 1。
- DS-E07 比较结果是 [是,否,是,否]。DS-E08 的提交索引先为 4，当前任期拿到多数后到 6。DS-E09 分别得到状态与索引 (15,3)、(15,3)、(22,4)。
- DS-E10 仅三成员侧满足数量条件。DS-E11 交换命令后轨迹由 [3,6,5] 变为 [0,3,2]。DS-E12 故障四轮成功率 1/2，基线为 1。
- 项目自测清除模拟的持久票后，两个候选都得三票，测试检测到双当选。重复应用测试保持同一已提交状态和索引。

## 待核验

- 正文无待核验条目。全部故障执行、节点和时间数据为本页构造的本地模型。

## 图谱与边界

- L4，必要前置为操作系统、计算机网络与数据库系统。对云计算、可靠性、分布式数据库和流处理等后续节点，本页提供崩溃模型与一致性的共同约定。未发现图谱关系疑点。
