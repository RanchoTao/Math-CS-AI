# 计算机组成原理审核记录

## 来源

- [CO1] MIT 6.004 春季 2017，第 13 讲 Building the Beta。2026-11-29（JST）实际打开 §13.1。核对第 1–3 张的功能和实现之分，第 5、8–10 张寄存器堆与取指执行，第 13–16 张访存与写回，第 19–20 张选择下一 PC 和第 30 张控制逻辑。[MIT 第 13 讲](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c13/c13s1/)
- [CO2] MIT 6.004 春季 2017，第 14 讲 Caches and the Memory Hierarchy。2026-11-29（JST）实际打开 §14.1。核对第 14–23 张的存储层次、局部性、命中和平均访存时间，第 24–29 张的缓存行、标记、直接映射和冲突。[MIT 第 14 讲](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c14/c14s1/)
- [CO3] Cornell CS 3410 春季 2026，Pipelining & Performance。2026-11-29（JST）核对 Single-Cycle Processors、Pipelined Processors、Performance of Pipelined Processors、Single-Cycle vs. Multi-Cycle vs. Pipelined 及 Hazards。另实际打开官方排期，核对课程的 CPU 模拟、RISC-V、缓存与中断覆盖。[Cornell 流水线讲义](https://www.cs.cornell.edu/courses/cs3410/2026sp/notes/pipelining.html) [Cornell 排期](https://www.cs.cornell.edu/courses/cs3410/2026sp/schedule.html)
- [CO4] UC Berkeley CS 61C，Data Hazards。2026-11-29（JST）核对 §4.3 的两条到 EX 的前递路径和 §5.1 的紧邻加载等待。课程讲义首页说明讲义由课程人员编写，2026 年春开始开发。[Berkeley 数据冒险讲义](https://notes.cs61c.org/content/pipeline-hazards/data-hazards/) [Berkeley 讲义首页](https://notes.cs61c.org/)
- [CO5] UC Berkeley CS 61C，Structural Hazards。2026-11-29（JST）核对 §1.2 Memory：分离取指与数据部件可并行，假设改为单端口时会冲突。[Berkeley 结构冒险讲义](https://notes.cs61c.org/content/pipeline-hazards/structural-hazards/)
- [CO6] MIT 6.004 春季 2017，第 18 讲 Devices and Interrupts。2026-11-29（JST）核对 §18.1 第 1–3 张的设备状态与数据、内存映射和设备中断。[MIT 第 18 讲](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c18/c18s1/)

三套独立课程都把机器指令、实现部件、时序与存储成本联系起来。MIT 从数字电路实现一套 Beta 指令并继续到缓存和设备。Berkeley 的 RISC-V 示例详细讨论寄存器端口、前递路径和加载延迟。Cornell 把 CPU 模拟、汇编、时序和缓存放在系统编程课序中，同篇讲义对照单周期、多周期和流水线。本页抽取寄存器与存储器间的数据流、执行周期和基本地址模型。

## 出处核对

- 指令确定的状态变化与实现速度的区分，与 [CO1] §13.1 第 1–3 张一致。加载和存储的 ALU 有效地址、写回选择与写使能来自第 13–16、30 张。正文的 4 字节对齐拒绝和 CO-E03 的分支目标是教学约定。MIT 的 Beta 分支使用 PC+4 与缩放后的偏移，正文的 BEQ 明定使用当前 PC 与字节偏移。
- 五级填充和排空的 N+4 公式、流水线级间寄存器开销与单周期关键路径均在 [CO3] 的对应性能小节。CO-E08 对两种实现明定不同使用次数的 20 ps 开销，具体数据为本项目原创。
- [CO4] §4.3、§5.1 支持加载的值要在 MEM 之后才可前递到 EX，以及直接消费者等待一周期。正文的输入数值、地址和两条指令顺序是本项目原创。[CO5] §1.2 支持内存端口冲突，题设的 MEM 优先是这里选用的调度规则。
- [CO2] §14.1 第 22 张以命中时间作每次访问的基础加项，缺失率乘的是额外缺失代价。第 24–29 张支持用直接映射的行索引、标记与有效位检验命中。
- [CO6] §18.1 第 1–3 张的设备示例使用状态地址和数据地址，并可由设备事件触发中断。CO-E11 的具体地址、就绪读序列和读数据清除状态是教学设备的自定规则。

## 复核

运行 `python -X utf8 docs/content-research/checks/computer-organization.py`。脚本用标准库实现受限指令解释器、五级时间表和直接映射缓存，采用整数和 `Fraction` 复算成本。

- 推导用独立指令长度 N=1 至 64 检查 N+4 周期。正文算例从 PC=100 计算地址 48，得到 r2=12 与 r3=19，M[48] 保持 12，后继 PC=108。第一条五级周期为 `(1,2,3,4,5)`，第二条第一次译码在第 3 周期并再等一周期，EX/MEM/WB 为 `(5,6,7)`。
- CO-E01。由 6+11 得 r3=17，源寄存器保持，单周期 1、流水线 5。
- CO-E02。地址 92、104、106 的余数分别是 0、0、2，前两个通过。首个字覆盖 92 到 95。
- CO-E03。分支成立的取指轨迹为 `[0,4,16,20]`，否则为 `[0,4,8,12]`。
- CO-E04。独立执行 ADD 写 r3=15，LW 从 84 加载 23，SW 写 M[84]=9 且保留寄存器。
- CO-E05。程序结束 r2=20、r3=29、M[72]=29、PC=12。未对齐 LW 和 SW 均抛出 `ValueError`。
- CO-E06。以有理数算得平均访存时间 5 ns 和 9/2 ns，差 1/2 ns。甲一次缺失共 32 ns。
- CO-E07。IF、EX、WB 三元组为 `(1,3,5)`、`(2,4,6)`、`(3,5,7)`，平均 CPI 为 7/3。第 5 周期的三条指令分别处于 WB、MEM、EX。
- CO-E08。周期为 915、250 ps；一条耗时 915、1250 ps，六条耗时 5490、2500 ps，交叉点最小 N=2。
- CO-E09。原始时序需要 8 周期，独立 ADD 提前后需 7 周期，解释器给出相同最终状态。将末条改成读取 r3 时，脚本另选一组初值，正序输出 r5=17，错序输出 r5=5。
- CO-E10。逐次结果为 `(0,0,缺)`、`(0,0,中)`、`(1,0,缺)`、`(0,1,缺)`、`(0,0,缺)`、`(1,0,中)`、`(0,1,缺)`，共命中 2 次。
- CO-E11。设备读地址依次为 `[240,240,240,244]`，返回 65，状态回到 0。
- CO-E12。独立端口在 `[1,2,3,4]` 有效取指、第 8 周期完成。单端口在 `[1,2,3,5]` 取指、第 9 周期完成，两者前三条时序相同。

## 待解决

- 正文无待核验来源。本轮使用的三个课程实现和六份材料均实际打开。
- 图谱核对未见需更改的关系。入门自检只使用数字逻辑和程序设计基础，正文自带寻址和执行模型。真实指令细节、更完整的流水线和缓存设计、设备软件管理分别留给后续相关节点。页面保留 `draft`，待维护者审核。
