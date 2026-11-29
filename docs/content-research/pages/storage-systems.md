# 存储系统｜storage-systems

## 来源

以下材料及所列定位均于 2026-11-30（JST）实际打开。

| 实现 | 实开地址与侧重 |
| --- | --- |
| MIT PDOS 教材 | [ST-X xv6 RISC-V 正文第 10 章](https://pdos.csail.mit.edu/6.S081/2025/xv6/book-riscv-rev5.pdf)。按设备、缓存、日志、inode、目录、路径分层，给出崩溃原子性和日志实现。 |
| University of Waterloo CS 350，Spring 2014 | [ST-W Operating Systems Course Notes Part 2](https://student.cs.uwaterloo.ca/~cs350/S14/notes/CS350-Course-Notes-S14Part2.pdf)。比较连续布局、文件索引与不同元数据访问，并用多块更新说明崩溃问题。 |
| Remzi 与 Andrea Arpaci-Dusseau | [ST-O Operating Systems: Three Easy Pieces 第 43 章](https://pages.cs.wisc.edu/~remzi/OSTEP/file-lfs.pdf)。从连续追加到 inode map、段清理和崩溃恢复。 |
| UIUC CS 341 | [ST-I Filesystems](https://cs341.cs.illinois.edu/coursebook/Filesystems)。对照局部磁盘访问、预读、日志、条带和镜像。 |
| Rosenblum 与 Ousterhout | [ST-L 日志结构文件系统原论文](https://web.stanford.edu/~ouster/cgi-bin/papers/lfs.pdf)。HTTPS 直连后以 pdftotext 打开，核对 §3.2–3.4 的段重写及成本。 |
| Ghemawat、Gobioff、Leung | [Google Research 出版入口](https://research.google/pubs/the-google-file-system/)与 [ST-G MIT PDOS 课程托管的同一篇 GFS 原文](https://pdos.csail.mit.edu/6.824/papers/gfs.pdf)。核对元数据与数据路径、机架级放置、版本与校验。 |
| Linux 内核官方文档 | [ST-E ext4 Journal (jbd2)](https://docs.kernel.org/filesystems/ext4/journal.html)，开头说明默认保护范围，§3.6.8 说明日志的完成标记。 |

MIT、Waterloo 和 Illinois 都从文件内容、名字或块访问引入持久数据，并用多块写入说明日志动机。MIT 给出四个持久阶段，Waterloo 先讲各类访问布局再对照故障，Illinois 补充本地磁盘组织。OSTEP 和原论文解释文件布局本身沿日志推进时的空间回收，GFS 原论文讲不同机器间的分块和副本。本页的共同主干是映射、持久顺序、恢复和冗余。具体延迟与故障脚本采用可完全枚举的合成模型。

## 出处核对

- [ST-X] §10.1 图 10.1 与随后磁盘布局段核对块、缓冲、日志、inode 和逐级路径；§10.8、10.11–10.12 提供结构。与 [ST-W] File Systems 印刷页 23、26、27、29 的索引节点、目录、硬链和路径转换交叉核对。
- [ST-X] §10.4 说明先写日志和提交标记、恢复只重做完整事务；§10.5、10.6 核对日志头和 write_log → write_head → install_trans → 清标记。教材代码与正文分开时各用实际符号。本页用单事务、原子块、写序成立和独占恢复作为明示模型，例子与断点场景原创。
- [ST-E] §3.6 开头核对 ext4 默认元数据日志与数据模式，§3.6.8 核对提交块。正文不把教学实现的整块回放范围当作 ext4 默认策略。
- [ST-O] §43.1 的顺序追加、§43.9–43.11 的垃圾回收、段摘要和比较当前指针用于判活；§43.12 对照恢复。[ST-L] §3.2–3.4，尤其 §3.4 式 (1) 解释读、活块重写和应用新增写的不同项。ST-E07 从给定块数计算，区分只计写与计入读的两种分子。
- [ST-I] 实际查看 read-ahead 段与 RAID - Redundant Array of Inexpensive Disks。模型的 2 ms 和每块 0.04 ms 是题设，非设备测量。镜像与分条配置采用独立块号和故障组合。
- [ST-G] §2.3–2.5 核对元数据位置查询和分块、末块按需占用，§2.7 核对一致状态与版本/错误约束，§4.2–4.3 核对跨机架和重新复制，§5.2 核对校验与有效副本恢复。习题的 MiB、版本 4 和两份确认数是本页模型，确认数不是 GFS 写协议。
- 所有断电边界为内存状态机的持久动作前缀。没有使用真实文件系统来制造中断或将模型时间外推到具体设备。

## 复核

运行 `python -X utf8 docs/content-research/checks/storage-systems.py`。标准库模拟块状态机和单点、两次断电边界，以 Fraction 计算块级成本，并穷举镜像和机架的失效组合。校验通过 crc32 计算两个不同的合成字节串，不把校验和视为版本证据。

| 项目 | 实跑结果 |
| --- | --- |
| 主例 | 八动作九断点。k=0–3 返回旧状态，k=4–8 返回新状态，共 4 旧、5 新、0 混合。恢复后重复调用保持同一结果。 |
| ST-E01 | 三个物理块 7、21、22 的局部范围分别 [4093,4096)、[0,4096)、[0,4)，总计 4103 字节。 |
| ST-E02 | 路径 2→11→38→57，经三段查找。两个失败分别为缺少目录项、非目录中间组件。 |
| ST-E03 | 连续 2.32 ms，分开 16.32 ms，慢速倍数 204/29。 |
| ST-E04 | 断点 2、4、6、8 的标记分别无、有、有、无；恢复结果依次旧、新、新、新。 |
| ST-E05 | 四块同一事务共写 10 块，逐个独立事务共写 16 块。 |
| ST-E06 | 直接覆盖轨迹 10、13、13，相对增量轨迹 10、13、16。 |
| ST-E07 | 扫描 16、复制 7、净空与新增写 9，写放大 16/9，总 I/O 比 32/9。 |
| ST-E08 | 活块地址为 37、42，活块比例 2/5。 |
| ST-E09 | 可用 4 TiB；第 11 块在 D2、D3 均为位置 5，六对双盘故障中四对仍保留所有数据。 |
| ST-E10 | 各分块有效长度 64、64、22 MiB，副本有效载荷 450 MiB。逐机架离线时每个块均余两个副本。 |
| ST-E11 | 校验结果 A 失败、B 和 C 通过，版本过滤后只有 C 合格，两份确认要求未达到。 |
| ST-E12 | 直接覆盖有 1 旧、1 新、2 混合；日志单点有 4 旧、5 新、0 混合；20 个再断电轨迹最终都为新。 |

## 待解决

- 正式引文无待核验项。历史 [GFS 下载地址](https://research.google.com/archive/gfs-sosp2003.pdf) 转到 [Google 静态文件候选](https://static.googleusercontent.com/media/research.google.com/en//archive/gfs-sosp2003.pdf) 后工具返回不可访问，正文使用已读的 MIT 课程托管原文。[ST-L] 网页 PDF 章节定位曾超时，已用同网址直接请求并实际读到正文的段清理章节。
- 未发现图谱关系疑点。操作系统和数据库系统分别支撑文件抽象和基本持久化语义，图谱无直接后续。分布式协议和事务并发调度作为邻近分工。
