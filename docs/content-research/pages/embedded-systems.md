# 嵌入式系统｜embedded-systems

## 来源

以下一手材料于 2026-11-30（JST）实际打开。按课程和作者归并成三套独立成熟教学实施。

| 实现 | 打开的地址与侧重 |
| --- | --- |
| [EST]、[ESA]、[ESI] UT Austin Valvano 与 Yerraballi 的嵌入式教材及课程 | [ECE319K 教师课程页](https://users.ece.utexas.edu/~valvano/Volume1/EE319KF22.html)、[第 15 章 Complete Embedded System](https://users.ece.utexas.edu/~valvano/Volume1/E-Book/C15_CompleteEmbeddedSystem.htm)、[第 14 章 ADC, Data Acquisition and Control](https://users.ece.utexas.edu/~valvano/Volume1/E-Book/C14_ADCdataAcquisition.htm)、[第 12 章 Interrupts](https://users.ece.utexas.edu/~valvano/Volume1/E-Book/C12_Interrupts.htm)、[第 11 章 Serial Interfacing](https://users.ece.utexas.edu/~valvano/Volume1/E-Book/C11_SerialInterface.htm)及[第 11 章配套互动页](https://users.ece.utexas.edu/~valvano/Volume1/E-Book/C11_Interactives.htm)。按具体外设展示计时、同步、采样、FIFO 和消费阻塞。 |
| [ESC]、[ESU] Cornell ECE 4760 教师课件 | [教师课程档案](https://people.ece.cornell.edu/land/courses/ece4760/)、[Time／PIC32 Timers](https://people.ece.cornell.edu/land/courses/ece4760/PIC32/index_Timers.html)和 [Serial using UART](https://people.ece.cornell.edu/land/courses/ece4760/PIC32/index_UART.html)。对照时钟来源、预分频、周期匹配、定时触发以及串行实际时间。 |
| [ESB] Berkeley Lee 与 Seshia《Introduction to Embedded Systems》第二版 | [作者主页](https://ptolemy.berkeley.edu/books/leeseshia/)、[下载页](https://ptolemy.berkeley.edu/books/leeseshia/download.html)与[核验的第二版 PDF](https://ptolemy.berkeley.edu/books/leeseshia/releases/LeeSeshia_DigitalV2_3.pdf)。用输入输出、原子性和任务模型描述设备时序，不依赖特定寄存器实现。 |

共同主干是先明确外设、时钟与软件的交互，再检查相邻事件怎样传递及何时服务。UT 用采样和缓冲把通用机制连成实例，Cornell 把时钟与接口放在微控制器实验里，Berkeley 提供独立的任务模型与截止期表述。本页将这些做法放在合成的光照采样器中。

## 出处核对

- 计时定义与主例定位 [ESC] PIC32 Timers 的 Timers 和 Type B Timer configuration，[EST] §15.6 Periodic Interrupt using Timer 2A，[ESB] Chapter 10 的 Basics: Timers 侧栏。资料各用自己的计数寄存器，题内 0 到 N−1、分频与相位是本页设定，不据此推定任何具体芯片的计数模式。
- 采样与幅度量化核对 [ESA] §14.1 Data Acquisition and Control Systems、§14.2 The Analog to Digital Converter。作者的实际 ADC 校准示例使用端点间隔，本题另定义半开等宽码区间，所以分母由题内的区间数 1024 得到。UART 复核 [ESU] 中 baud rate 与 no parity、1 stop-bit 的串行设置，以及 UT 第 11 章。ES-E04 的速率、报头和每帧位数直接由本页给定。
- 中断服务、启动等待与原子性核对 [ESB] §10.2.1 Interrupts and Exceptions、§10.2.2 Atomicity、§10.2.3 Interrupt Controllers，[ESI] §12.2 Interthread Communication and Synchronization 中的 mailbox 展示状态与数据传递。ES-E05 的事件与轮询时刻由本页编写。
- FIFO 定义、容量证明、主例和平均速率误区核对 [EST] §15.8 First-In-First-Out (FIFO) Queue 的生产者、消费者与等待实例。原文双索引示例预留一槽，本页 Python 用明确计数刻画可用槽数。半开区间的精确最坏容量、丢弃策略及样本值均为本页编写。
- 调度与响应核对 [ESB] §12.1.1 Scheduling Decisions、§12.1.2 Task Models、§12.1.3 Comparing Schedulers。按该处的抢占与不可抢占规则逐次核对 ES-E08、ES-E09，时间和截止期数值为本页编写。ES-E10–ES-E12 的服务配额、RAM 预算与计时轨迹均为本页合成，模型未赋予实际外设耗时。

## 复核

运行 python -X utf8 docs/content-research/checks/embedded-systems.py。用 Fraction 和整数复算频率、时间与内存，再用离散事件脚本核对 FIFO 和调度。主证明手查任意相位的间距上界、可取到的相位及无消费窗口内部的占用。

| 项目 | 实跑结果 |
| --- | --- |
| 主推导及主例 | 分频后 1 MHz，4000 步，终值 3999。在 [3,14) 到达 5、9、13，前序占用 1，4 槽无丢失，3 槽拒收最后样本 106。 |
| ES-E01 | 250 kHz，1500 步，终值 1499，多一步时周期 6004 μs。 |
| ES-E02 | 模差 13 步，对应 26 μs；完整回绕周期 512 μs。 |
| ES-E03 | 理想量化宽 2.5 mV，码 401，区间 [1.0025,1.005) V，中点误差 0.75 mV。 |
| ES-E04 | 30 位线上数据，25/16 ms，周期占比 25/64。 |
| ES-E05 | 下一次检查在 2、2、3 ms，等待 0.98、0.30、0.99 ms，单标志对应两次读取为真。 |
| ES-E06 | 写 44 拒绝，读出顺序 11、22、33、55，随后为空。 |
| ES-E07 | 已知相位三次到达，需要 5 槽；最坏相位四次到达，需要 6 槽，右端 14 不计。 |
| ES-E08 | I 完成时刻 1、5、9，W 完成 4、10。响应分别全为 1 和 4，窗口内全部按时，周期请求比 3/4。 |
| ES-E09 | 总占用 1/2，不可抢占时高任务于 4 完成、错过 3 的截止期。允许抢占时于 2 完成。 |
| ES-E10 | 相同 12 条生产下，配额 3 的处理、剩余、丢弃数为 9、3、0；配额 2 时为 6、4、2，拒收时刻 32 与 44 ms。 |
| ES-E11 | 有效样本区 312 字节，可放 52 紧凑槽。取 2 的幂后容量 32，使用 392，余 120。 |
| ES-E12 | 延迟 0、1、0、2 ms；开始间隔 5、3、6 ms；相对偏差 +1、−1、+2，平均间隔 14/3 ms。 |
| 项目 | 对 1088 组整数周期、窗口长度和起点枚举相位，均得到主证明的最坏到达数。其余用例检查模型的守恒和截止期。 |

## 待解决

- 正文无待核验项。Tavily 提取返回 432，随后直接打开原始教材和课件。Cornell 的 [OCW 总入口](https://ocw.ece.cornell.edu/courses/ece-4760-designing-with-microcontrollers/)及 [Lecture Notes 入口](https://ocw.ece.cornell.edu/courses/ece-4760-designing-with-microcontrollers/ece-4760-lecture-notes-and-handouts/)返回 502，使用教师在 Cornell 原站提供的课程档案与讲义。
- 未发现图谱疑点。计算机组成原理和操作系统分别提供外设及调度先修，边缘智能是直接后续。实时系统是此节点的核心主题之一。正文涵盖单 CPU 的有限时间线和资源检查，完整实时调度分析、操作系统内核、处理器层次结构以及实际端侧推理分别有自己的范围。
