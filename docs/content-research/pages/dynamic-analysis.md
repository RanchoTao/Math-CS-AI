# 动态程序分析审核记录

## 三套教学实现

- 华盛顿大学 CSE 503（2019 春季）从观察点、需执行的输入和结论边界分析实际程序。华盛顿大学 Daikon 的示例手册让学习者进一步比较已观察性质与新增样本。
- 吕贝克大学的运行时验证教学以性质和轨迹为输入。Martin Leucker 的教程区分闭合与增长的观测，并说明如何把监测器接入原程序。
- MIT 6.172（2018 秋季）在性能工程中结合剖析、插桩与测量。第 10 讲从同一程序的性能数据出发，处理测量波动和对照。
- 三套实现都会说明观测位置、执行范围和如何解释所得证据。UW 强调观测和程序分析的关系，吕贝克强调性质及判定的边界，MIT 强调性能测量误差。Coverage.py 和 Python 官方文档用于核对工具指标和口径。

## 来源

下列六个网址于日本时间 2026-11-30 通过网页读取打开正文并直接定位。另用终端直接 HTTPS 复查，DA1–DA4 返回 200。DA5 和 DA6 的本机直连超时，两条均可通过网页阅读全文并打开具体段落。

| 标签 | 实际打开的原文 | 打开日期 JST | 核对位置 |
| --- | --- | --- | --- |
| DA1 | [Martin Leucker：Tutorial on Runtime Verification and Runtime Reflection](https://phmsociety.org/wp-content/uploads/2011/08/Tutorial_slides_Leucker.pdf) | 2026-11-30 | 第 9/74 页 Definition (Runtime Verification)，第 26–27/74 页 LTL on finite, but not completed words，Monitoring LTL on finite but expanding words 和 Monitoring Systems/Logging: Overview |
| DA2 | [Coverage.py：Branch coverage measurement](https://coverage.readthedocs.io/en/latest/branch.html) | 2026-11-30 | How to measure branch coverage 与 How it works，计数机会、源目标转换、单独的语句和分支比例 |
| DA3 | [Python 3.14：The Python Profilers](https://docs.python.org/3.14/library/profile.html) | 2026-11-30 | Instant User’s Manual 中的 ncalls、tottime、cumtime，What Is Deterministic Profiling? 与 Limitations |
| DA4 | [MIT 6.172 第 10 讲：Measurement and Timing](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/4d7f4bb31bf1ed90c669a11867d36d36_MIT6_172F18_lec10.pdf) | 2026-11-30 | 第 27 页 Basic Performance-Engineering Workflow，第 28–29 页重复观测及背景噪声问题 |
| DA5 | [The Daikon Invariant Detector User Manual](https://plse.cs.washington.edu/daikon/download/doc/daikon.html) | 2026-11-30 | 第 1 节 Introduction、§3.1.1 StackAr example、§3.1.3 Understanding the invariants、§9.1.15 Bigger traces cause invariants to appear |
| DA6 | [UW CSE 503：Static and dynamic analysis](https://courses.cs.washington.edu/courses/cse503/19sp/lectures/lecture01-static-dynamic.pdf) | 2026-11-30 | 第 9 页 Dynamic analysis，第 10 页 What to measure?，第 11 页 Choose good tests 与第 12 页 Dynamic analysis recap |

同日打开 [UW CSE 503 教学主页](https://courses.cs.washington.edu/courses/cse503/19sp/)、[吕贝克 Runtime Verification and Testing 课程页](https://www.isp.uni-luebeck.de/courses/ss-2019/runtime-verification-and-testing) 和 [MIT 6.172 教学日程](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/pages/calendar/)，对照教学范围和讲次。Leucker 的 [Teaching Runtime Verification](https://isp.uni-luebeck.de/sites/default/files/publications/Leucker_-_Teaching_Runtime_Verification-RV11.pdf) 网页正文可读，本机直连遇到 TLS 握手错误。因此选用直连复查成功的同作者讲义作为页面引文。

## 出处核对

| 页面条目 | 原文定位 | 核对结果 |
| --- | --- | --- |
| 运行轨迹与插桩 | DA1 第 9/74 页和 Monitoring Systems/Logging: Overview | 核对针对具体运行的判断和插桩及日志的不同接入方式。选择代码事件点和记录字段是本文合成模型的一部分。 |
| 分支覆盖率 | DA2 How to measure branch coverage 与 How it works | 原文以行间转换收集分支。本文例题对已声明的决策结果单独计算分支覆盖，报告同时说明工具可把语句和分支机会合计。 |
| 运行时监测 | DA1 第 9/74 页以及第 26–27/74 页 | 检查器从有限轨迹给出结论。完整闭合、还在增长、无法再满足顺序性质有不同判定条件。 |
| 自身时间与累计时间 | DA3 Instant User’s Manual，tottime、cumtime | 核对两栏是否计入嵌套调用。示例固定计时单位并使用无递归树。 |
| 候选不变式 | DA5 第 1 节和 §3.1.3 | 核对从观测值报告样本内性质，以及分析程序点需要分别处理。 |
| 完整推导 | DA1 第 26–27/74 页与 Monitoring LTL on finite but expanding words | 核对前缀流式判定背景。本文自编活动集合规格和归纳证明，附独立投影检查。 |
| 原创主例 | DA1 Monitoring LTL on finite but expanding words | 原文展示逐步更新监测器状态。任务字母、顺序和数字都是本文自编。 |
| 覆盖率满就遍历所有路径 | DA2 How it works | 原文计算经过的转换，本文另用两个布尔标志构造路径组合覆盖不足的反例。 |
| 先看到结束就一定是程序错误 | DA1 第 9/74 页和 Monitoring Systems/Logging: Overview | 结论以选定轨迹与边界为条件。跳号的合成例区分观察不足和顺序属性。 |
| 累计时间合计就是总时间 | DA3 Instant User’s Manual，tottime、cumtime | 父子累计时间覆盖同一段执行。用自编调用树复核数值。 |
| 样本内条件直接成为程序定理 | DA5 第 1 节、§9.1.15 | 新增轨迹可否定先前候选性质，源文也解释观察不足会漏掉其他性质。 |

活动集合证明的观测假设是从空状态开始、源事件完整且与状态转移同序、闭合信号有效。有限短轨迹额外用正则匹配投影作交叉检查。固定相位和输入类别权重题的数值完全由题设给定。开销题第 12 题使用虚拟成本，各种观测均在自编本地合成程序上定义。

## 复核

从仓库根目录运行 `python docs/content-research/checks/dynamic-analysis.py`。标准库脚本用精确分数、枚举和本地事件程序断言以下结果。

| 条目 | 复核方式与结果 |
| --- | --- |
| 主例 | 依次更新活动集合，大小为 1、2、1、2、1、0，峰值 2，闭合通过。改变第 4 项后在位置 4 违反，此前只有 B 活动。另穷举两编号、至多 5 个事件的 1365 条迹，监测器与逐编号正则投影一致，有 63 条合法开放前缀和 11 条合法闭合迹。 |
| DA-E01 | 运行四个给定整数并收集决策事件，覆盖从 3/4 到 4/4，结果 multiple、multiple、negative、other。 |
| DA-E02 | 统计两次运行的决策序号和真假，四项分支结果全见到，组合只见两项。补 (假,真)、(真,假) 后四项全见到。 |
| DA-E03 | 开放为继续观测，闭合为未完成，活动编号为 3，峰值为 2。 |
| DA-E04 | 两次连续开始在第 2 项违反。按序复用、空闭合迹均通过。扩展的双编号交织复用也通过，只含结束的记录在第 1 项违反。 |
| DA-E05 | 对同一查询的编号范围做集合差，内部缺失是 2，有结束计数时发现尾部缺失 4。不知道结束计数时，收到的前三项内部没有跳号。 |
| DA-E06 | 递归折叠调用树，根、parse、convert、save 累计值为 30、10、7、11。convert 调用 2 次，其余 1 次。累计列合计 58，根累计为 30。 |
| DA-E07 | 对周期下标取模，定相位比例 (1,0,0)，全相位 (1/2,1/3,1/6)，X 偏差 +1/2。 |
| DA-E08 | 差值列表 [12,12,17,8,15]，差中位数 12，基线中位数 100，比率 3/25。 |
| DA-E09 | 用开始与结束时标按编号配对，A=5、B=4、C=2，中位数 4，合计 11，整段跨度 8。 |
| DA-E10 | 实跑四个文本的 strip 和 len，输出 1、2、1、0，最后一个否定候选式。 |
| DA-E11 | 枚举原样本耗时，合计 300、550 ms，原均值 3、11/2 ms，共同权重给 3、19/10 ms。 |
| DA-E12 | 实现详细、汇总两种记录模式，两个输入的返回值都为 4、0。记录数合计 7、2，虚拟成本 28、8，差 20。 |

## 待解决

- 所有已登记链接都读到了实际来源正文。个别终端直连情况在来源节注明。
- 图谱简报列出系统程序设计和软件测试两个必要前置，无直接后续。已对照软件测试页，覆盖率用于解释采集得出的执行证据，输入生成、断言设计和测试质量主要由软件测试展开。无图谱关系疑点。
- 已在暂存工区预检 schema 与拟登记摘要的 11 项。正式登记和浏览器复查属于批次集成。
