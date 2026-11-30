# 系统程序设计（systems-programming）v2 审核

2026-11-29（日本时间）。页面聚焦 L2 用户态系统程序。普通文件描述符的偏移和引用关系贯穿讲解，习题再覆盖字节、链接、进程和线程。

## 三套独立课程与教材

- Carnegie Mellon 15-213/15-513/14-513 的公开安排从 Machine Programming、Linking、Dynamic Memory Allocation 进入 Processes and Multitasking、System Level I/O and File Systems，最后涉及线程。正文采用先构建与内存、再接口与并发的课程次序，汇编和内核专题分给其他节点。[课程日程](https://www.cs.cmu.edu/~213/schedule.html)
- Wisconsin–Madison《Operating Systems: Three Easy Pieces》公开目录按虚拟化、并发、持久三个部分组织。取第 5 章进程 API，第 13、14 章地址空间和内存 API，第 26、28 章并发和锁。书中操作系统内部内容留给后续操作系统页。[教材目录](https://pages.cs.wisc.edu/~remzi/OSTEP/) [Process API 原文](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-api.pdf)
- Stanford CS111 官方课程依次给文件系统调用与描述符、进程、管道，再进入线程和调度。第 7 讲和第 10 讲公开 PDF 提供描述符及管道接口的学习入口。讲次安排用于编排顺序，页面的文件内容、调度结果和作业均为原创。[课程主页](https://web.stanford.edu/class/cs111/) [第 7 讲](https://web.stanford.edu/class/archive/cs/cs111/cs111.1272/lectures/7/Lecture7.pdf) [第 10 讲](https://web.stanford.edu/class/archive/cs/cs111/cs111.1272/lectures/10/Lecture10.pdf)

共同核心为地址空间、用户态接口、进程与线程、文件 I/O。CMU 先强调机器和构建层，OSTEP 从操作系统抽象分段，Stanford 以文件描述符、进程和管道组织实践。本页采用用户程序可观察的返回值、偏移、退出码和交错，不展开内核实现细节。

## 打开的原文与精确定位

以下原文均在 2026-11-29 打开。课程入口、进程 API 与讲义 URL 同在上一节。

| 来源 | 核验内容 |
| --- | --- |
| SP-C | 日程实见 Machine Programming、Linking、Dynamic Memory Allocation、Processes and Multitasking、System Level I/O and File Systems。正文的 C 练习链接以日程入口作阅读定位。[公开安排](https://www.cs.cmu.edu/~213/schedule.html) |
| SP-O、SP-OP | 首页公开目录列第 13 章 Address Spaces、第 14 章 Memory API、第 26 章 Concurrency and Threads、第 28 章 Locks。第 5 章 PDF 的 §5.2 和 §5.3 分别说明 wait 及 exec。正文把同一互斥区与分离读写加以区分，用原创六种交错复核。[目录](https://pages.cs.wisc.edu/~remzi/OSTEP/) [第 5 章 PDF](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-api.pdf) |
| SP-S、SP-S7、SP-S10 | 官方页面核对第 7–11 讲编号和题目，第 7、10 讲链接均打开了 PDF。正文的 EOF 和偏移细节由另列的原书与接口原文交叉核对。[课程页](https://web.stanford.edu/class/cs111/) [第 7 讲 PDF](https://web.stanford.edu/class/archive/cs/cs111/cs111.1272/lectures/7/Lecture7.pdf) [第 10 讲 PDF](https://web.stanford.edu/class/archive/cs/cs111/cs111.1272/lectures/10/Lecture10.pdf) |
| SP-X | MIT xv6 教材 §1.1 讲进程与内存，§1.2 给出文件描述符、实际读取字节数和共享偏移，§1.3 的管道例子展示父子分别关闭读写端及 EOF 的条件。正文的读写和管道误区依此。[原书 PDF](https://pdos.csail.mit.edu/6.1810/2024/xv6/book-riscv-rev4.pdf) |
| SP-F | open(2) 的 DESCRIPTION 给出描述符与打开文件描述的关系，NOTES 的 Open file descriptions 区对照 dup、fork 与独立 open，支撑两条定义和原创例题。读到的原文也说明描述符引用对象而非仅保存路径。[接口原文](https://man7.org/linux/man-pages/man2/open.2.html) |
| SP-D | dup(2) 的 DESCRIPTION 说原、新描述符指向同一打开文件描述，偏移和文件状态标志共享，描述符标志不同。定位用同段内的 lseek 例子。另开 close(2) 校对最后引用释放条件。[dup 接口](https://man7.org/linux/man-pages/man2/dup.2.html) [close 接口](https://man7.org/linux/man-pages/man2/close.2.html) |

## 复核

运行 python docs/content-research/checks/systems-programming.py。脚本用标准库在临时目录创建样本。当前以 Windows Python、GCC 实跑字节、目标文件链接、描述符、管道、子程序返回与线程。POSIX 专有的 fork/waitpid 分支也写入脚本，Windows 使用子进程分支核对相同退出值，POSIX 宏的语义根据课程原文和命题假设解释。

| 对象 | 方法与结果 |
| --- | --- |
| 正文例题 | 实际 open 两次并 dup，读取 ki、loH、ki、il，定位返回 1，偏移 (3,3,2)。关闭 b 后 a 读出 o。 |
| SP-E01 | 用 int.to_bytes 和 from_bytes 读写，给出 C6 B4 12 0A 与 0xC6B4120A。 |
| SP-E02 | 运算重算 7，用模型区分局部指针值和分配内容的生存期。 |
| SP-E03 | GCC 分别编译两目标文件。只链接 main.o 时未定义符号 twice，补入 helper.o 后执行输出 42 换行。 |
| SP-E04 | 注入短写顺序，实际传参 ABCDEF、CDEF、DEF，偏移 2、3、6。单独验证零进度报错。 |
| SP-E05 | 真实描述符读 ab、cde、a，偏移 (5,5,1)，关闭 a 后 b 读 f。 |
| SP-E06 | 父样例值 4，子程序返回 7。Windows 实跑 subprocess，POSIX 下脚本另可跑 fork/waitpid。 |
| SP-E07 | 用 os.pipe 实际读回 ki、w、空字节串。 |
| SP-E08 | 枚举六条合法交错，6、7、9 各出现两次。 |
| SP-E09 | 启动并等待两线程，共用同一互斥锁，各完成 37 次更新，最终 78。 |
| SP-E10 | 用元素下标计算 1000、1008、1016，只有前两地址属于数组。 |
| SP-E11 | 注入中断后重试，累计四次读取获得 QRS。另一类异常保持传播。 |
| SP-E12 | 启动三次独立子程序，得到 (2,空)、(0,4 加换行)、(2,空)。 |
| 项目 | 空、含零字节及多块三个样本逐字节相同。输出 0、2、8 字节，读次数 1、2、4，写次数 0、1、3。注入写失败后成功捕获异常，没有写入字节。 |

## 待核验与图谱

- The Open Group 规范的 dup 页抓取返回 HTTP 403，保留待核验。已核对 Linux 手册实现与 xv6 教材中的模型。[待核验的规范页](https://pubs.opengroup.org/onlinepubs/9799919799/functions/dup.html)
- Harvard CS61 2025 课程入口返回 401，未用于已核验条目。CMU Linking PDF 单独请求超时，阅读入口标为课程日程，正文没有使用未见的幻灯片号。Stanford 管道 PDF 首次打开有正文，随后定向检索超时，正文不引用其具体幻灯片。[Harvard 入口](https://cs61.seas.harvard.edu/site/2025/) [CMU Linking PDF 候选](https://www.cs.cmu.edu/~213/lectures/07-linking.pdf)
- 必要前置为程序设计基础、计算机组成原理。语言和系统细节在正文引入，既不假定学习过操作系统，也未发现需要修改的图谱关系。
