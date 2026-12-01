# 数据库系统审核记录

## 来源

- [DB1] CMU 15-445/645 秋季 2024 第 3 讲 Database Storage I。2026-11-29（JST）实开，核对 §2 的执行器与缓冲池、§5–7 的固定页、堆文件和槽页，以及 §8 的页号加槽号定位。[原讲义](https://15445.courses.cs.cmu.edu/fall2024/notes/03-storage1.pdf)
- [DB2] 同课程第 6 讲 Buffer Pools。2026-11-29（JST）实开，核对 §2 的页框、页表、固定计数与脏标记，以及 LRU 和 Dirty Pages 两段。[原讲义](https://15445.courses.cs.cmu.edu/fall2024/notes/06-bufferpool.pdf)
- [DB3] 同课程第 8 讲 Indexes & Filters I。2026-11-29（JST）实开，核对 §1–2、图 1 和 Insertion 段的索引作用、叶位置及分裂。另打开同学期课序对照章节范围。[原讲义](https://15445.courses.cs.cmu.edu/fall2024/notes/08-indexes1.pdf) [课程排期](https://15445.courses.cs.cmu.edu/fall2024/schedule.html)
- [DB4] UC Berkeley CS 186 的 Iterators and Joins。2026-11-29（JST）实开，核对 Introduction、Block Nested Loop Join 与 Hash Join 三节。另开课程实现项目的连接和查询选择两个部分，确认对照练习对应课程教学范围。[课程第 9 篇笔记](https://cs186berkeley.net/notes/note9/) [连接实现](https://cs186berkeley.net/projects/3/part-1-join-algorithms/) [计划实现](https://cs186berkeley.net/projects/3/part-2-query-optimization/)
- [DB5] 同课程 Query Optimization。2026-11-29（JST）实开，核对 Iterator Interface、Pass 1 of System R 与 Calculating I/O Costs for Join Operations 的物理算子、索引读页、选择下推和流式输出。[课程第 10 篇笔记](https://cs186berkeley.net/notes/note10/)
- [DB6] MIT 6.830 秋季 2010 第 10 讲 Transactions and Locking。2026-11-29（JST）实开，核对 PDF 第 1–2 页的提交与中止、ACID 和读写锁。另打开 MIT 全课程讲义索引、两讲阅读页和资源下载入口。[原讲义 PDF](https://ocw.mit.edu/courses/6-830-database-systems-fall-2010/10b223dc3daf6fda4001272799b153a0_MIT6_830F10_lec10.pdf) [讲义索引](https://ocw.mit.edu/courses/6-830-database-systems-fall-2010/pages/lecture-notes/) [第 10 讲阅读页](https://ocw.mit.edu/courses/6-830-database-systems-fall-2010/pages/readings/lec10/) [第 10 讲下载页](https://ocw.mit.edu/courses/6-830-database-systems-fall-2010/resources/mit6_830f10_lec10/)
- [DB7] 同课程第 12 讲 Recovery。2026-11-29（JST）实开，核对 PDF 第 3 页 Disk-intact recovery 的先日志后页、重做和撤销。另打开该讲阅读页和下载入口。[原讲义 PDF](https://ocw.mit.edu/courses/6-830-database-systems-fall-2010/f8656ba4421eb5f58cd138b085d89a72_MIT6_830F10_lec12.pdf) [第 12 讲阅读页](https://ocw.mit.edu/courses/6-830-database-systems-fall-2010/pages/readings/lec12/) [第 12 讲下载页](https://ocw.mit.edu/courses/6-830-database-systems-fall-2010/resources/mit6_830f10_lec12/)
- [DB8] CMU 15-445/645 秋季 2024 第 20 讲 Database Logging。2026-11-29（JST）实开，核对 §1、§2 与 §5 Implementation 中的提交确认、数据页写出及其日志持久化约束。[原讲义](https://15445.courses.cs.cmu.edu/fall2024/notes/20-logging.pdf)
- [DB9] UC Berkeley CS 186 的 Transactions & Concurrency I。2026-11-29（JST）实开，核对 Conflict Serializability 和 Conflict Dependency Graph 两小节。[课程第 11 篇笔记](https://cs186berkeley.net/notes/note11/)

三套独立课程共同讲页、索引、执行与优化，以及事务隔离和日志恢复。CMU 从持久存储、缓冲池和索引开始，再把执行和日志接上。Berkeley 让同一学生数据库逐步增加连接、计划与并发机制，页 I/O 模型贯穿练习。MIT 将事务、锁和不同故障下的恢复纳入单独讲次，并安排阅读。这一页只借用共同的单机基础，保留足够的关系模型入门说明让没有关系数据库前置的读者做完练习。

## 出处核对

- [DB1] 第 3 讲 §2、§5–8 与 [DB2] 第 6 讲 §2 支持页、槽、缓冲页框及固定计数。DB-E01 的布局宽度与 DB-E02 的只读访问序列是自定模型，避免把数据库内部布局写成某一产品的固定规格。
- [DB3] 第 8 讲图 1 和 Insertion 段支持内部导航、叶链与叶分裂复制键。页的例子约定分隔键等于右侧最小键，相等走右。
- [DB4] 的两层循环明确外表用 B−2 个页框，内表重扫，输出写入不计入输入读页。用这个约定逐步得出 r+⌈r/(B−2)⌉×s。该笔记的 Hash Join 段支持一侧哈希建表、另一侧探查。本页的连接例题保留重复键的每条匹配。
- [DB5] 的 Pass 1 of System R 比较 Full Scan 与 Index Scan，Calculating I/O Costs for Join Operations 区分流式和中间物化。DB-E07 只比较中间行数，DB-E08 的离散页代价是题设。
- [DB6] 第 10 讲第 1–2 页覆盖事务与锁。[DB9] 给出按读写冲突生成依赖边的方法，DB-E10 使用三事务交错的新例，并只问冲突等价的串行次序。
- [DB7] 的 Disk-intact recovery 讲故障后重做和撤销，[DB8] §5 明确日志先于数据写出，提交确认之前所需日志须持久化。按日志前、后值恢复练习限定每个对象只由一个事务修改。

## 复核

运行 `python -X utf8 docs/content-research/checks/database-systems.py`。脚本只用标准库，逐条打印并断言结果。

- 推导和例题。用展开的逐页读取轨迹核对 756 种非空表与缓冲大小组合。正文 5 个页框时两种选法为 39、40 次，6 个页框时为 32、29 次。
- DB-E01。可用 4016 字节，放 31 条后余 48 字节。额外用页号与槽号保持不变的例子检验压紧更新。
- DB-E02。两次命中、五次读盘，按序逐出 7、9，最终旧到新为 `[8,4,7]`。
- DB-E03。闭区间返回 `[14,18,24,31,37]`，读根和三个叶共 4 页。
- DB-E04。左右叶 `[5,11]` 与 `[13,16]`，分隔键 13，点查需 2 页。
- DB-E05。B=6 时两种外表分别 45、34 页，B=3 时为 117、112 页。
- DB-E06。得到键 4 的四对和键 2 的一对。哈希结果与双循环多重集合相同，并核对空输入和两侧完全重复的行。
- DB-E07。两个计划最终返回 a-x、a-y、c-z，连接阶段的输出行数从 5 减为 3。
- DB-E08。k=7 读 10 页，k=88 读 91 页。枚举显示索引严格便宜的最大 k=86，k=87 时相同。
- DB-E09。交错写入先 38 后 35，串行两种都到 43。
- DB-E10。脚本生成三条边 T1→T2、T2→T3、T3→T1，遍历所有六个串行排列均失败。
- DB-E11。复核重做 x=13、撤销 y=7。持久日志前缀可见第二条更新后，按允许未提交页写出的模型才能写 y=4。
- DB-E12。前向重做两次 x 后得 12，撤销 z 得 9，重复运行值不变。反向重做的错误步骤会令 x 停在 8。

## 待解决

- 正文无待核验条目。Berkeley 静态 Joins PDF 打开返回 404，几个推测的路径也未返回页面。最终直接核验该课程完整 HTML 笔记，未引用失败链接。CMU 的推测连接讲义路径亦未返回内容。[Berkeley 静态候选](https://cs186berkeley.net/resources/static/notes/n09-Joins.pdf) [CMU 候选](https://15445.courses.cs.cmu.edu/fall2024/notes/11-joins.pdf)
- MIT 讲义索引的第 8 讲入口连到实读 PDF 的页脚与文件名标为 Lecture 7b，内容涉及缓冲池。正文的连接证据用 Berkeley 明确标题的小节。[MIT 入口](https://ocw.mit.edu/courses/6-830-database-systems-fall-2010/resources/mit6_830f10_lec07b/) [其下载件](https://ocw.mit.edu/courses/6-830-database-systems-fall-2010/cbab1dd746579df2cf20fe5027fbf95a_MIT6_830F10_lec07b.pdf)
- 图谱核对未见需修改的关系。页面的入门自检来自编程基础与数据结构。关系数据库是推荐关联，所以没有作为入门条件。本页只交代读懂例题的表、行、键和等值连接。页面保持 `draft`，待维护者审核。
