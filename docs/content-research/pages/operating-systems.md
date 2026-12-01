# 操作系统（operating-systems）v2 审核

2026-11-30（日本时间）核对原文。现有操作系统稿是 v1 draft，只有两个未核验资源和两条练习提要。本次保留原文件、slug、清单条目和 draft 状态。补齐分层地址翻译讲解、七章正文、十二道原创题、数值脚本和可验收项目。

## 三套教学实现

- 《Operating Systems: Three Easy Pieces》把虚拟化、并发与持久化分作三组，从调度、分页和 TLB 到锁、条件变量、文件系统与日志。正文采用其机制与代价逐步连接的方式，分页部分用可手算的地址映射。[作者目录](https://pages.cs.wisc.edu/~remzi/OSTEP/)
- MIT 6.1810（2025 年秋）以 xv6 的可运行实现学习系统调用、页表、缺页和文件系统，并把内核和具体 RISC-V 硬件放在同一训练路径。本页使用该书 §3.1 核对页表概念，练习采用更小且公开给定的映射模型。[课程日程](https://pdos.csail.mit.edu/6.1810/2025/schedule.html) [RISC-V xv6 教材](https://pdos.csail.mit.edu/6.1810/2024/xv6/book-riscv-rev4.pdf)
- Stanford CS111 先经 Unix 文件系统和崩溃恢复进入进程、管道和线程，再讲调度、同步和动态地址转换。课程的公开实验也安排文件系统与虚拟内存。正文采用不同教学次序，并结合三套共同出现的单机资源管理机制。[课程和练习入口](https://web.stanford.edu/class/cs111/)

三套实现共同处理进程和线程的执行、内存翻译和存储。OSTEP 更重视抽象与代价，MIT 以教学内核贯穿实现，Stanford 先展开文件系统再接到执行与虚拟内存。正文在单机机制内给出调度、同步、地址转换、目录与日志的最小实例。跨主机一致性和实际部署问题留给后续节点。

## 打开的原文与引用定位

下列原文在 2026-11-30 打开并查看。此前曾预读部分页面，当日重新核对采用的内容。

| 标签 | 位置与核验内容 |
| --- | --- |
| OS-O | 官方公开目录确认第 7 章调度、第 22 章置换策略、第 28、30 章锁和条件变量、第 39、40、42 章文件、实现和日志。[教材目录](https://pages.cs.wisc.edu/~remzi/OSTEP/) |
| OS-P | 第 18 章的开头定义页和页框，Figure 18.2 图示同尺寸虚拟、物理分块。Figure 18.3 前后明确拆分虚拟页号与偏移、替换为物理页框号，再保留原偏移，支撑推导、例题方法和最后一个误区。两进程地址全部为本项目自编。[Paging: Introduction 原文](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf) |
| OS-T | 第 19 章第一段叙述地址翻译缓存。Figure 19.1 区分 TLB Hit/Miss，命中检查 CanAccess，未命中再读和检查 PTE。定义和两个 TLB/权限误区引用这里。[TLB 原文](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-tlbs.pdf) |
| OS-M | 日程核对 LEC 1 Introduction、LEC 2 C in xv6、LEC 5 Page tables、LEC 8 Page faults 和实验链接，可由入口按讲次深入。[课程原文](https://pdos.csail.mit.edu/6.1810/2025/schedule.html) |
| OS-X | §3.1 Paging hardware 实见 Figure 3.1 的页表逻辑阵列与 Figure 3.2 多级结构。正文写物理页号、保留低地址位，并说明每个进程可用自己的地址空间。支持页表定义和进程映射误区。[原书 PDF](https://pdos.csail.mit.edu/6.1810/2024/xv6/book-riscv-rev4.pdf) |
| OS-S | 课程主页的讲次菜单显示第 2–6 讲的文件系统、崩溃恢复，第 8、12 讲的进程和线程，第 13–14 讲的锁与条件变量，第 17–19 讲调度到抢占，以及第 21–22 讲虚拟内存和动态地址翻译。[课程原文](https://web.stanford.edu/class/cs111/) |
| OS-R | OSTEP §7.7 Round Robin 和 Figure 7.7 说明时间片轮转，用作 OS-E02 的方法参照。[Scheduling: Introduction 原文](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched.pdf) |
| OS-J | 第 42 章开头列出崩溃一致性问题，引入预写日志。OS-E10 明示已提交后才能更新原位、重放幂等的简化假设。[Crash Consistency: FSCK and Journaling 原文](https://pages.cs.wisc.edu/~remzi/OSTEP/file-journaling.pdf) |

## 复核

从仓库根目录运行 python docs/content-research/checks/operating-systems.py。脚本只用标准库，运行离散状态、定宽整数、精确有理数和缓存模型。Windows 主机运行 POSIX 硬链接模型的状态测试，脚本在 POSIX 另可用临时文件实际验证删除目录名后的句柄读取。

| 对象 | 方法与结果 |
| --- | --- |
| 正文例题 | 对两页表直接翻译 2789，得到 6885 和 4837。逆向商和余数为 (6,741)、(4,741)。3120 对应页 3、偏移 48，映射缺失。另对四种页大小核对整数余数和二进制掩码。 |
| OS-E01 | 状态模型由 T1 阻塞转为 T2 可运行。唤醒 T1 后是就绪，T2 仍可处于运行。 |
| OS-E02 | 队列模拟的完成时间 A/B/C 分别 9/8/5，等待 4/5/4，平均 13/3。 |
| OS-E03 | 构造两个相反的等待边，比较禁止递减取锁时保留的边。 |
| OS-E04 | FIFO 状态输出 OK、OK、WAIT、A、OK、B、C、WAIT。 |
| OS-E05 | 独立 divmod 和地址计算得到页号 6、偏移 7、物理地址 2311 或 0x0907。 |
| OS-E06 | 读 272 到 1296，写 272 权限失败，读 530 映射缺失。 |
| OS-E07 | FIFO 只在第 4 次命中，缺页 8；LRU 在第 4、6 次命中，缺页 7。两者最后顺序均为 4、2、3。 |
| OS-E08 | 用 Fraction 计算，命中 94 ns、未命中 184 ns、加权 103 ns。 |
| OS-E09 | 间接地址 64 个，数据块共 67 个，最大 17152 字节。偏移 1000 在间接索引 0、块内 232。 |
| OS-E10 | 检查提交前状态保持空、提交后重放产生 n，重复重放状态相同。 |
| OS-E11 | 链接数 2、1、0，已打开句柄仍可读，关闭后原句柄失效。 |
| OS-E12 | 两种策略返回物理地址 6885、6896、4837、4848、6885。进程标记的末次访问命中，换进程清空时未命中。 |
| 项目 | 两种策略对同一轨迹得到一致地址和权限/未映射失败，带标记和清空分支分别查页表 3、4 次。 |

## 待核验与图谱

- 本轮采用的原文均可阅读，无待核验条目。v1 只有书名的《Operating System Concepts》候选条目未继续使用。
- 必要前置是系统程序设计与计算机组成原理。本页将用户态接口当作已学案例，并引入 OS 侧机制；没有发现具体图谱关系疑点。
