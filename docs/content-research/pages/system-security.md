# 系统安全审核记录

2026-11-30（JST）实开一手资料。队列第 145 页，按标准 v2 起草。

## 来源

- **[SYSO] Operating Systems: Three Easy Pieces 第 53 章，Introduction to Operating System Security**。2026-11-30 打开教材作者站点及章节原文，确认本章作者为 Peter Reiher。核对第 53.3 节目标与策略，第 53.4 节设计原则，第 53.5 节虚拟内存、用户态进入系统调用时的检查，以及第 53.6 节策略与机制的区分。<https://pages.cs.wisc.edu/~remzi/OSTEP/> · <https://pages.cs.wisc.edu/~remzi/OSTEP/security-intro.pdf>
- **[SYSS] Jerome H. Saltzer、Michael D. Schroeder，The Protection of Information in Computer Systems 第一部分**。2026-11-30 实开作者出版物目录、论文首页及正文。核对 I.A.1 的保护和认证、I.A.3(b) 默认拒绝、(c) 完全介入和授权变化后重新核验、(f) 最小权限。<https://www.mit.edu/~Saltzer/publications/pubs.html> · <https://www.mit.edu/~Saltzer/publications/protection/index.html> · <https://www.mit.edu/~Saltzer/publications/protection/Basic.html>
- **[SYSA] 同一作者原文第二部分，Descriptor-Based Protection Systems**。2026-11-30 实开。核对 II.C.1 的按对象检查主体及权限位，以及 II.C.5 的并行策略须同时满足，计入同一套教学资料。<https://www.mit.edu/~Saltzer/publications/protection/Descriptors.html>
- **[SYSN] NIST SP 800-53 Rev. 5，Security and Privacy Controls for Information Systems and Organizations**。2026-11-30 实开公布的 PDF，核对第 3 章 AC-3、AC-3(8)、AC-6、AC-25、AU-3、AU-4、AU-5、AU-9、CM-7、SA-8、SC-6、SC-32、SC-39、SI-2 的控制项和相关说明。文中引用指定版本中的控制编号，具体数值和策略均为本项目合成。<https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf>
- **[SYSK] Linux Kernel Documentation，Control Group v2**。2026-11-30 实开。核对 Memory Interface Files 中 memory.high、memory.max、memory.events 的用途，以及 PID Interface Files 中 pids.max、pids.current、pids.events 的含义。<https://docs.kernel.org/admin-guide/cgroup-v2.html>

四套来源从设计原则、教学解释、可审查控制与内核实现四个入口展开。Saltzer 和 Schroeder 强调逐次核验、默认许可条件和最小权限。Reiher 从操作系统机理解释何处落实策略，分别讨论地址空间与系统调用。NIST 把访问、审计、隔离和更新拆成可以查验的控制项。Linux 内核文档说明具体资源控制的边界。共同核心是明确保护对象和主体，再用独立的检查落实许可、隔离和资源要求。本页用合成策略表表达其交集。Linux 只作为实现语义的实例。

## 出处核对

| 页面内容 | 核对位置及结果 |
| --- | --- |
| 认证与授权 | [SYSS] I.A.1 核对认证确认请求者身份，I.A.3(b) 核对正向许可条件。[SYSA] II.C.1 核对主体和动作都在请求判定中使用。三元组是本页的有限表达。 |
| 完全介入与引用监控器 | [SYSN] AC-25 核对每次介入、防篡改和小到可分析三项条件，AC-3(8) 要求按已定时点规则撤销。与 [SYSS] I.A.3(c) 的缓存撤销提醒一致。 |
| 隔离域和信任边界 | [SYSO] 53.5 的虚拟内存和系统调用段落核对地址与跨接口检查。[SYSN] SA-8、SC-32、SC-39 分别补充边界设计、分区和进程执行域。 |
| 最小权限与最少功能 | [SYSN] AC-6 按职责限制主体访问，CM-7 按用途限制可用功能。 |
| 审计记录 | [SYSN] AU-3(a)–(f) 确认记录类型、时间、位置、来源、结果和相关身份。AU-3(1) 支持记录规则等附加字段，AU-4、AU-5、AU-9 分别核对存储容量、日志失败响应和日志保护。 |
| 主推导与主例 | [SYSN] AC-3、AC-25、SC-6、SC-39 分别支持执行授权、完整检查、资源与进程域，AC-3(8) 支持将撤销纳入模型。[SYSA] II.C.5 有多个策略同时满足的例子。三层集合公式、收紧证明和全部主例数据由项目自行写作。 |
| 误区一与二 | [SYSS] I.A.1 和 I.A.3(b) 支持分开判断身份与动作授权。[SYSN] SC-39 和 SC-6 支持分开讨论地址隔离与配额。 |
| 误区三与四 | [SYSN] AU-3(e)、AU-3(1) 支持为不同事件保留结果及必要关联字段。[SYSK] Memory Interface Files 区分高水位节流与硬限制，并明确内存用量在特定条件下可暂时超过硬限制。 |
| 修复回归 | [SYSN] SI-2(a)–(d) 核对修复、安装前有效性和副作用测试，以及与配置管理衔接。源记录与两组回归结果是项目编写的离线示例。 |

## 复核

运行 `python -X utf8 docs/content-research/checks/system-security.py`，退出码 0。脚本仅运算内存中的合成表、集合与整数，不查询主机状态。推导通过集合双包含和子集单调性独立复推。

| 项目 | 复核方法与结果 |
| --- | --- |
| 主例 | 逐条重放六个元组，许可向量 `(真,真,假,假,假,真)`。三项拒绝原因依次是超配额、域不允许、缺少授权。 |
| SYS-E01 | 枚举两主体、三对象、读写的笛卡尔积，共 `12` 项，`5` 项获授权，三层取交后 `4` 项准入。 |
| SYS-E02 | 按对象投影并反向合并，三个列表长度 `1,2,2`，精确重建五条许可。 |
| SYS-E03 | 删冗余项后 `4` 个准入且保留全任务，删必需项后 `3` 个准入。另对五项授权的所有保留组合检查单调性。 |
| SYS-E04 | 将版本 `8,9,9` 与三条结果相联，结果依次允许、拒绝、允许。 |
| SYS-E05 | 父级剩余 `2`，本级剩余 `3`。第一次申请准入并将用量记为 `(6,12)`，第二次拒绝且计账不变。 |
| SYS-E06 | 用集合交、差及频数核对 `3/5=60%` 覆盖，缺 `43,44`，重复 `42`，额外 `46`。 |
| SYS-E07 | 离线判定器在主例六行加未知主体的一行上输出七项一致的结果和原因。 |
| SYS-E08 | 精确计算 `600` 秒、`15,600,000` 字节原始量，计划 `18,720,000` 字节，剩余 `1,280,000` 字节。 |
| SYS-E09 | 合成提交规则在四行上的结果为 `(真,假,假,假)`，一项通过、三项拒绝。 |
| SYS-E10 | 集合差得多放行 `{3,6}`、多拒绝 `{4}`，匹配比例 `5/8`。 |
| SYS-E11 | 按三列证据核对四快照，仅 S1 通过。其余分别缺应用回归、修复回归或包来源。 |
| SYS-E12 | 穷举 `12` 条页访问，共 `6` 条允许，双方只读共享页且均无对方私有页的映射。 |

知识页 schema 零错误，C01–C11 共 11 项预检通过，其中 C10 以内存中的拟登记摘要对照实际节点。

## 待解决

- 已采用的五份资料均实开并核对到对应位置。Tavily 检索返回 432，随后走官方链接。OSTEP 第 55 章的候选链接初次可读扉页，其后查节次请求超时。本页 ACL 依据采用实开的 [SYSA]。<https://pages.cs.wisc.edu/~remzi/OSTEP/security-access.pdf>
- 图谱必要前置为网络空间安全基础、操作系统和系统程序设计，直接后续为可信执行与硬件安全。与软件安全和网络安全的现有页面对照后，本页保留单主机执行域、资源和审计。未发现图谱疑点。
