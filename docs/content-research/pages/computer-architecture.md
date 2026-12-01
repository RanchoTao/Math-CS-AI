# 计算机体系结构审核记录

## 三套教学实现

- MIT 6.823（2005 秋季）讲多级内存、寄存器重命名、超标量乱序发射与恢复。课程按数据和控制依赖展开微架构，给出按序提交与精确异常的构造。
- CMU 18-447（2024 春季）组织性能、存储和虚拟内存部分，并在第 20 讲引入指令级并行。其性能讲义强调时间、吞吐率与分母，页表讲义将转换、缺页与缓存访问放进访存层次。
- Berkeley CS 152/252A（2026 春季）用 Lab 2 的存储层次和 Lab 3 的乱序处理器考察可观测性能。实验分别改动参数，用同一测试采集延迟、周期或提交指令数。
- 共同核心是把架构语义与微架构时序分开；依赖会限制实际并行；内存层次的各项代价和工作负载共同决定耗时。MIT 适合看机制，CMU 适合核对指标与翻译层次，Berkeley 适合读对照实验。页面采用固定时序的原创建模与实验，未采用学校的作业要求。

## 来源

下列八个 URL 均于日本时间 2026-11-30 打开并核对正文。直接 HTTPS GET 均返回 200。页码为从 1 起算的 PDF 页码。

| 标签 | 实际打开的原文 | 打开日期 JST | 核对位置 |
| --- | --- | --- | --- |
| CA1 | [MIT 6.823 第 14 讲：Advanced Superscalar Architectures](https://ocw.mit.edu/courses/6-823-computer-system-architecture-fall-2005/de5d7f798f868802112e1b6cdbc454cc_l14_superscalar.pdf) | 2026-11-30 | 第 2 页 O-o-O Execution with ROB 的时序和暂存，第 3 页 Unified Physical Register File |
| CA2 | [MIT 6.823 第 8 讲：Cache (Memory) Performance Optimization](https://ocw.mit.edu/courses/6-823-computer-system-architecture-fall-2005/b2b17f5ff9e65c8f9d54b2733ff5987d_l08_caches_2.pdf) | 2026-11-30 | 第 8–10 页串行查找与 Improving Cache Performance，第 25–28 页预取及问题，第 38 页 Memory Hierarchy Example 的在途请求 |
| CA3 | [CMU 18-447 第 5 讲：Performance（春季 2024）](https://users.ece.cmu.edu/~jhoe/course/ece447/S24handouts/L05.pdf) | 2026-11-30 | 第 8–9 页速率与度量单位，第 19 页相对加速，第 20 页 Amdahl’s Law |
| CA4 | [CMU 18-447 第 18 讲：Virtual Memory Page Tables and TLB（春季 2024）](https://users.ece.cmu.edu/~jhoe/course/ece447/S24handouts/L18.pdf) | 2026-11-30 | 第 11 页 Translation Look-Aside Buffer 条目，第 12–14 页实现和页表遍历，第 15 页访存层次与 page fault |
| CA5 | [Berkeley CS 152/252A Lab 3 Directed Questions：Performance Bottlenecks](https://inst.eecs.berkeley.edu/~cs152/sp26/lab/lab3/directed/) | 2026-11-30 | Performance Bottlenecks 下的配置表、同负载采集周期与提交指令数及逐项改动 |
| CA6 | [Berkeley CS 152/252A Lab 2 Open-Ended Questions：访存层次和预取](https://inst.eecs.berkeley.edu/~cs152/sp26/lab/lab2/open/) | 2026-11-30 | Cache Sizes and Access Latency 下用指针追逐测量延迟；Design Your Own Hardware Prefetcher 下的非阻塞 L1 与预取 |
| CA7 | [MIT 6.823 第 12 讲：Out of Order Execution and Register Renaming](https://ocw.mit.edu/courses/6-823-computer-system-architecture-fall-2005/a984df22afeb4bd732058005861a70a4_l12_ooo_pipes.pdf) | 2026-11-30 | 第 9–10 页 Renaming、Register Renaming，第 21–23 页完成、提交与异常，第 24 页 Rollback and Renaming |
| CA8 | [MIT 6.823 第 13 讲：Branch Prediction and Speculative Execution](https://ocw.mit.edu/courses/6-823-computer-system-architecture-fall-2005/3993f2698825866156870dc6196825f2_l13_brnchpred.pdf) | 2026-11-30 | 第 33 页精确异常所需的提交约束，第 34 页 Branch Misprediction Recovery |

同日另打开 [MIT 6.823 讲义目录](https://ocw.mit.edu/courses/6-823-computer-system-architecture-fall-2005/pages/lecture-notes/)、[CMU 18-447 春季 2024 教学日程](https://users.ece.cmu.edu/~jhoe/doku/doku.php?id=18-447_course_schedule_spring_2024) 和 [CMU 超标量乱序教学项目](https://users.ece.cmu.edu/~jhoe/doku/doku.php?id=a_term_project_for_teaching_superscalar_out-of-order) 作为课程结构旁证。项目附属讲稿带有内部草稿标注，未列为已核验教学资源。

## 出处核对

| 页面陈述 | 原文精确位置 | 核对结果 |
| --- | --- | --- |
| 平均每指令周期数与每周期指令数 | CA3 第 8–9 页；CA5 Performance Bottlenecks | GHz 和 IPC 的单位与原文一致。按 Berkeley 所取的提交指令和周期口径直接推得 CPI、IPC 的互为倒数及恒频时间公式。 |
| 寄存器重命名 | CA7 第 9–10 页 | 修正读后写及写后写同名依赖，RAW 必须等待产生者。 |
| 重排序缓冲区与提交 | CA1 第 2 页 O-o-O Execution with ROB | 可执行项由操作数准备情况决定，结果由 ROB 暂存，按队头提交。异常条件另查 CA7 第 23 页。 |
| 平均访存时间 | CA2 第 9–10 页 Improving Cache Performance | 用单层命中时间与额外未命中代价递归两次，得本文两级式。这一展开假定请求逐层串行且 L2 只收 L1 未命中。 |
| 地址转换旁路缓冲 | CA4 第 11 页 Translation Look-Aside Buffer、第 15 页层次图 | 核对页到页框的快表、页表遍历及缺页处理路径。 |
| 完整推导 | CA7 第 22–23 页 In-Order Commit for Precise Exceptions 和 Extensions for Precise Exceptions | 核对提交时才更新架构状态，以及异常项清空的规则。页面在单线程顺序语义假设下独立归纳前缀。 |
| 原创正常与异常算例 | CA1 第 2 页 Basic Operation；CA7 第 23 页 | 先完成的结果暂存，提交与报告异常遵守队头顺序。寄存器、数据、时间和练习均自编。 |
| 误区：重命名后可先算真实依赖 | CA7 第 9–10 页 | 对照就绪标签中的 RAW 条件。 |
| 误区：先完成就先改变架构状态 | CA1 第 2 页 | 在队头等待或异常时，年轻项写物理版本但无架构提交。 |
| 误区：局部统计可直接算全局代价 | CA2 第 9–10 页 | 把单层公式用于 L2 到达流，外部先乘 L1 未命中率。 |
| 误区：同样的未命中数就有同样的时间 | CA6 Cache Sizes and Access Latency、Design Your Own Hardware Prefetcher | 核对指针追逐固定依赖的测量设计及非阻塞缓存的重叠条件。基于给定请求模型的比较由本页自行复算。 |

提交前缀证明假定寄存器来源、存储载入语义及错路恢复都正确，只推导提交规则保存架构状态。这里把单线程普通存储的架构更新放在提交时。真实处理器可在提交后用存储缓冲区延迟全局可见性。内存时序题按题设固定服务延迟、在途容量与依赖逐周期计算。

## 复核

从仓库根目录运行 `python docs/content-research/checks/computer-architecture.py`。标准库脚本用整数、精确分数和事件轨迹断言以下答案。

| 条目 | 复核方式与结果 |
| --- | --- |
| 主例 | 对队头和暂存值运行逐周期模拟。完成顺序及周期为 I₂/2、I₁/4、I₃/5、I₄/6。正常提交为 I₁/5、I₂/6、I₃/7、I₄/8。最终 (r1,r3,r4,M[12])=(11,6,17,17)，与独立的顺序解释结果一致。加载异常分支在周期 5 退出，提交零条，四个值为 (3,0,0,0)。 |
| CA-E01 | 精确除法给 A、B 周期数 3.6×10⁸、3×10⁸，IPC 5/6、1，时间 3/25、3/20 秒，加速比 5/4。 |
| CA-E02 | 比较三路径加权与嵌套公式，权重 4/5、3/20、1/20，两者同为 19/5 ns，全局内存访问率 1/20。 |
| CA-E03 | L2 未命中 60→30，局部 1/4→1/8、全局 1/20→1/40。用 L1 未命中率乘局部值独立核对全局值。 |
| CA-E04 | 先捕获源映射再改写目的映射，得 (p1,p2,p8,5)、(p2,p3,p9,8)、(p9,p8,p10,13)。 |
| CA-E05 | 宽度为 2 的周期模拟得按序和乱序全部完成时刻 7、5。完成标准中另加 B→D 边得到 6 周期，D 在时刻 5 发射、6 完成。 |
| CA-E06 | 恢复分支前映射，去掉值 99 的临时版本，得到恢复后的 6 和正确提交后的 10。 |
| CA-E07 | 队列模拟得到接纳 [2,2,0,0,1]，末尾占用 [2,4,4,4,4]，总接纳 5。 |
| CA-E08 | 并发槽调度得独立访问完成时刻 12、12、24、24，串行链 12、24、36、48，总耗时 24 与 48。 |
| CA-E09 | 有用比例 3/5，开预取后需求未命中 33，总填充 53，相对基线 53/40，需求未命中差 −7、填充差 +13。 |
| CA-E10 | 计数核得命中 950、未命中 50，付费 3500 周期，平均 7/2 周期。 |
| CA-E11 | 用分数计算新时长比例 3/5，总加速 5/3，极限 5/2。 |
| CA-E12 | 对在途上限 1、2、4，事件模拟给独立 [160,80,40]、两链 [160,80,80]、单链 [160,160,160] 周期。除以 8 对应 [20,10,5]、[20,10,10]、[20,20,20]。逐次断言请求数始终为 8 且单个服务延迟始终为 20。 |

## 待解决

- 页面中无待核验条目。Berkeley Lab 2 的 `www-inst` 别名在一次打开时返回 502，登记使用真实打开并复查成功的 `inst` 正文网址。
- 节点简报确认 L4，必要前置为指令集体系结构、流水线与缓存、操作系统。对照同批验收的指令集体系结构与流水线与缓存草稿，本页沿用它们的状态、冒险和缓存概念，集中在重命名、顺序提交、访存重叠与综合性能分析。无须上报的图谱关系疑点。
- 结构及拟登记摘要的 11 项预检在暂存工区完成。批次集成时完成正式登记与浏览器复查。
