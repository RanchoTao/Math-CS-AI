# 事务处理审核记录

## 来源

三套独立成熟教学实施是 MIT 6.830、UC Berkeley CS 186 和 Carnegie Mellon 15-445/645。三者都以事务为单位定义正确状态，再用并发读写顺序、隔离和故障后的日志决定可见结果。MIT 将锁、业务事务和磁盘持久边界放在一条主线上。Berkeley 细拆冲突等价、依赖图与充分条件。CMU 分讲锁协议、缓冲写出和 ARIES 的三阶段。另用 PostgreSQL 和 SQLite 的维护方文档核对快照语义，SQLite 只在本机临时合成库中实跑。

| 来源 | 打开日期（JST） | 核对位置 |
| --- | --- | --- |
| [TX1] [MIT 6.830 秋季 2010 第 10 讲](https://ocw.mit.edu/courses/6-830-database-systems-fall-2010/10b223dc3daf6fda4001272799b153a0_MIT6_830F10_lec10.pdf) | 2026-11-30 | PDF 第 1–2 页的 ACID、串行化、两阶段锁、持锁至事务结束及 waits-for 讲解。 |
| [TX2] [UC Berkeley CS 186 春季 2023 Transactions and Concurrency I](https://cs186berkeley.net/resources/static/notes/n11-Xact1.pdf) | 2026-11-30 | Transactions、Conflict Serializability、Conflict Dependency Graph，核对冲突条件、相对顺序及无环判据。 |
| [TX3] [CMU 15-445/645 秋季 2024 第 17 讲](https://15445.courses.cs.cmu.edu/fall2024/notes/17-twophaselocking.pdf) | 2026-11-30 | §§1–3，S/X 兼容、增长和收缩、Strong Strict Two-Phase Locking、Deadlock Handling。 |
| [TX4] [MIT 6.830 秋季 2010 第 12 讲](https://ocw.mit.edu/courses/6-830-database-systems-fall-2010/f8656ba4421eb5f58cd138b085d89a72_MIT6_830F10_lec12.pdf) | 2026-11-30 | PDF 第 3 页 Disk-intact recovery，核对撤销、重做、steal、no force 与 WAL 顺序。 |
| [TX5] [CMU 15-445/645 秋季 2024 第 21 讲](https://15445.courses.cs.cmu.edu/fall2024/notes/21-recovery.pdf) | 2026-11-30 | §1 三项 ARIES 概念，§2 WAL Records 和图 1，§3 Normal Execution 的提交与 CLR，§§4–5 的脏页表、Fuzzy Checkpoints、Analysis、Redo、Undo。 |
| [TX6] [PostgreSQL 18 §13.2 Transaction Isolation](https://www.postgresql.org/docs/18/transaction-iso.html) | 2026-11-30 | 表 13.1、§§13.2.1–13.2.3，核对普通 SELECT 的读提交视图、事务级快照、串行化异常和重试。 |
| [TX7] [SQLite，Isolation In SQLite](https://www.sqlite.org/isolation.html) | 2026-11-30 | Isolation And Concurrency 的 WAL、读快照保持和两连接示例。 |
| [TX8] [CMU 15-445/645 秋季 2024 第 20 讲](https://15445.courses.cs.cmu.edu/fall2024/notes/20-logging.pdf) | 2026-11-30 | §2 Buffer Pool Management Policies、§5 Write-Ahead Logging，核对 STEAL、NO-FORCE 及日志先于对应数据。 |

## 出处核对

- [TX1] 的 ACID 和串行化解释支持业务不变量与数据库保证的分工。展柜挂件数量与转移是原创。[TX2] 支持冲突图判据。
- [TX3] §§1–2 支持锁兼容与两阶段规则。[TX1] PDF 第 2 页陈述两阶段锁定理。正文以互斥区间和最后授锁时刻推出冲突边严格前进，原创调度把等待请求和实际获锁区分。未将普通 2PL 扩展到题设之外的谓词与升级。
- [TX3] §§2–3 支持普通 2PL 可能未提交读和等待环、严谨 2PL 避免级联。[TX6] §§13.2.1–13.2.3 支持快照边界和串行化异常；展柜灯模型设置二者写不同对象，另枚举两种真实串行的结果。
- [TX4]、[TX8] 支持缓冲策略和磁盘完好的恢复模型。[TX5] §2 的页序号、§3 的日志前缀与提交确认分别落实刷页与提交。[TX5] §§4–5 支持分析、从最小 recLSN 开始的重做和逆向撤销，§3 的 Transaction Abort 支持 CLR 及其接续方式。日志演练为原创，用已给脏页信息和单个未完成事务验证重做、撤销、再启动。页值、日志与补偿记录都用同一明确定义的持久模型。
- [TX7] 提供 SQLite WAL 读事务的可见性。实际跑的是临时单机库两条连接的读取与提交序列。Python 日志模拟用于判断给定断点，实跑由 SQLite 提供的快照观察只覆盖 TX-E12。

## 复核

运行 `python -X utf8 docs/content-research/checks/transaction-systems.py`。Python 3.13.9 的主例及 12 题全部通过。用标准库穷举冲突顺序、重放有限日志，并以 SQLite 3.50.4 的临时本地文件运行快照题。

| 项目 | 方法与结果 |
| --- | --- |
| 主推导和主例 | 锁模型验证等待在事件 5、9，最后获锁分别 1、2、11。两条冲突边的锁点均严格递增，读到 7、12；全部合格序列为 (1,2,3)、(2,1,3)。 |
| TX-E01 | 提交 (4,8)、中止 (7,5)，两者合计 12。部分状态 (4,5) 合计 9。 |
| TX-E02 | 枚举配对得 1→2、1→3、2→3，唯一拓扑序 (1,2,3)。 |
| TX-E03 | 枚举配对得 1→2、2→1，两个候选全序都失败。 |
| TX-E04 | 基本模型早读 8、恢复 3、需连带撤销。严谨模型先等，再读 3。 |
| TX-E05 | 初始等待环为 1→2→3→1。处理 T3 后 T2 获准，边数 3→1，随后 T1 获准，边数 1→0。 |
| TX-E06 | 语句快照两读 10、20，同一事务快照为 10、10。 |
| TX-E07 | 同一旧快照的两写得 (0,0)，串行穷举为 (0,1)、(1,0)。 |
| TX-E08 | 稳定日志到 40 时 P、Q 可刷，R 至少等到 50，提交确认至少等到 60。 |
| TX-E09 | T1、T3 已提交、T2 待撤销。重做 [40,50]，撤销 [40,30]，最终 (4,8,7)。 |
| TX-E10 | 第二次重做仅执行 70，接续撤销 30，最终 (4,8,7)。已持久补偿都可按页面序号跳过。 |
| TX-E11 | 从 35 扫描，实际重做 [65,105]。 |
| TX-E12 | SQLite 3.50.4 实际报告 WAL 模式，旧读事务两读 15、15，新快照读 29。 |

## 待核验与图谱

表中 8 个正式来源均已打开相应位置，无待核验条目。必要前置为数据库系统、操作系统。数据库系统页从简单日志讲重做与撤销，并将更完整并发与恢复留给本节点。存储系统以块级日志、块安装与设备条件为范围；本页处理多个事务的隔离、共享页和数据库日志的事务身份。分布式数据库是直接后续。未发现有证据支持的图谱关系疑点。
