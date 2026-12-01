# 软件测试审核记录

## 来源

- [STM] MIT 6.102 Reading 2: Testing。2026-11-30（JST）打开。阅读 Systematic testing、Choosing test cases by partitioning 中 Include boundaries in the partition、Coverage、Unit and integration testing、Automated regression testing、Randomized testing。 [原文](https://web.mit.edu/6.102/www/sp25/classes/02-testing/)
- [STA6] Ammann 与 Offutt《Introduction to Software Testing》第 2 版第 6 章课件。2026-11-30（JST）打开。下载原始 PPTX 后核对第 4–5 页输入域与划分、第 16 页邻点示例，以及第 22–24 页特征组合。 [原文](https://www.albany.edu/faculty/offutt/softwaretest/powerpoint/Ch06-ISP.pptx)
- [STA9] Ammann 与 Offutt《Introduction to Software Testing》第 2 版 §9.2 课件。2026-11-30（JST）打开。下载原始 PPTX 后核对 §9.2 第 6 页 Killing Mutants 的检测定义、等价变体和区分语义。 [原文](https://www.albany.edu/faculty/offutt/softwaretest/powerpoint/Ch09-2-source.pptx)
- [STF] The Fuzzing Book：Introduction to Software Testing。2026-11-30（JST）打开。核对软件测试导论的 Automating Test Execution、Generating Tests、The Limits of Testing。 [原文](https://www.fuzzingbook.org/html/Intro_Testing.html)
- [STH] Hypothesis：Introduction to Hypothesis。2026-11-30（JST）打开。核对 Testing a sorting algorithm 中生成列表并用独立排序结果作参照，以及 Tests with multiple arguments。 [原文](https://hypothesis.readthedocs.io/en/latest/tutorial/introduction.html)
- [STR] Hypothesis：Replaying failed tests。2026-11-30（JST）打开。核对 Replaying failed tests 中使用 @example 保存准确输入和 Inputs from @example do not shrink 的缩减对照。 [原文](https://hypothesis.readthedocs.io/en/latest/tutorial/replaying-failures.html)

### 三套主要教学实现

- MIT 6.102 的 2025 春季教材用规格选择用例，分开讲规范分区、边界、覆盖与单元、集成、回归，补充随机生成的职责。它强调由观察输入到推断全域行为要注明限制。 [课程主页](https://web.mit.edu/6.102/www/sp25/) · [Testing](https://web.mit.edu/6.102/www/sp25/classes/02-testing/)
- Ammann 和 Offutt 的《Introduction to Software Testing》第 2 版以标准化输入模型和覆盖标准组织测试设计，给出每特征至少一块、所有组合等不同成本的方案，另讲代码变体及行为等价。本页通过公开的作者课件核对章号与定义。 [作者教材主页](https://www.albany.edu/faculty/offutt/softwaretest/) · [作者课件目录](https://www.albany.edu/faculty/offutt/softwaretest/powerpoint/)
- Andreas Zeller、Rahul Gopinath、Marcel Böhme、Gordon Fraser 与 Christian Holler 的《The Fuzzing Book》在导论以纯函数把自动判定和大量生成样例连接起来，还展示罕见边界值不易被均匀抽中。页面只用导论中无外部依赖的教学思想。 [软件测试导论](https://www.fuzzingbook.org/html/Intro_Testing.html)

三个实现共同关注先明确应观察的行为，再选输入、运行断言和解释结果。MIT 注重规范、边界和回归的结合，Ammann–Offutt 将组合和变体的分母形式化，《The Fuzzing Book》更强调生成预算和罕见输入。两篇 Hypothesis 官方教程补充多参数生成、独立参考、显式反例与缩减的可执行示例。

## 出处核对

- 「输入空间划分与边界值」对照 [STA6] 第 4–5、16 页；[STM] 说明分区只收录规范对其定义了行为的输入。题设明确定义了 ValueError，因此拒绝域可以进入测试表。
- 「测试判定规则」对照 [STF] Automating Test Execution 与 Generating Tests 的可执行断言，参考结果另对照 [STH] Testing a sorting algorithm。
- 「分支覆盖率」对照 [STM] Coverage 的逐条件真假定义。本页的计费实验固定只统计两个内部条件。
- 「属性测试与生成式测试」对照 [STM] Randomized testing、[STF] Generating Tests 和 [STH] 生成列表并比较参考的例子。生成输入限于本页的本地纯函数，代码保留独立判定表。
- 「变异测试」对照 [STA9] §9.2 第 6 页 Killing Mutants，等价性在有限业务域内直接逐项证明。本文的比例只针对题给可执行变体。
- 主推导的边界取例动机与 [STM] Choosing test cases by partitioning 的 Include boundaries in the partition 一致。阈值 ±1 的差异集合、必要性和充分性按整数不等式独立推导。
- 主例兼用 [STM] 的边界选择与 Coverage 的分支定义；业务域、计费规则、四个变体和未检出的对照用例为原创。
- 覆盖不等于检错效力对照 [STM] Coverage 和有限输入讨论，并以主例的两套测试交叉对照。少见输入的抽样机会对照 [STF] The Limits of Testing。
- 属性不能替代完整规范对照 [STM] Randomized testing，正文的恒零反例由三个可执行属性复核。
- 失败重放对照 [STR] 的显式用例及缩减示例。本页采用直接记录精确失败输入，不依赖特定 Hypothesis 版本或库。

## 复核

运行 `python docs/content-research/checks/software-testing.py`。使用 Python 3.13.9 标准库。用穷举核对有限输入与变体，将原实现和故意改错的候选交由同一 `unittest` 套件，对抽样理论用 `Fraction` 精确复算。随机实验指定每轮先生成完整的输入列表，再判定是否命中。

| 项目 | 方法与结果 |
| --- | --- |
| 主推导和主例 | 用 13 个整数枚举每个可用切点的一格偏移，四个具体变体的不同输出位置依次为 {3}、{4}、{8}、{9}。边界组检测 4 个，区间内组检测 0 个。 |
| ST-E01 | 代表值 −1、0、4、9、13 分别得 ValueError、0、150、300、ValueError。 |
| ST-E02 | 正好六个组合，顺序为同一数量先非会员。总价依次 40、30、80、60、120、90。 |
| ST-E03 | 原函数通过两个测试方法及其子用例。只推迟首阈值版本在 n=4 的子用例失败，断言期望 150、实际 0。 |
| ST-E04 | 记录两个内部条件的真假 4/4。第二阈值推迟后 1、6、11 输出仍为 0、150、300，n=9 由 300 变 150。 |
| ST-E05 | 四格结果依次 False、False、True、False，保持另一字段固定检查两次结果反转。 |
| ST-E06 | 枚举 60 组输入，原实现通过三条性质，恒零前两条通过、第三条有 15 处失败，包括 (2,3)。 |
| ST-E07 | 原始、拆分、双倍数量的结果分别为 29、29、58。 |
| ST-E08 | 五次抽样的理论命中率 122461/371293。本机 seed=2026、1000 轮按 Python 3.13.9 得 341 次；每轮十次的进阶版理论为 75941127625/137858491849，实测 569 次。对同一变体定向检查 4 共 1000/1000 命中。 |
| ST-E09 | 27 次比较，首个差异 (n,k)=(1,2)，候选 0、参考 1。三种 k 的差异数依次 0、4、6，共 10。 |
| ST-E10 | 缩减轨迹 [2,3,2,4]→[2,2,4]→[2,2]，起点正确与错误输出 4、3，最终 2、1，再删任一元素断言都通过。 |
| ST-E11 | 小计、优惠单元结果 150、125。原集成忽略优惠得 150，修复后有券与无券分别为 125、150。 |
| ST-E12 | 用 13 个整数穷举确认等价。排除后窄套件检测率 2/4，加入边界后是 4/4。 |

## 待解决

- 六个登记来源本机 HTTPS 都返回 200。网页阅读工具不解析 PPTX，两个作者课件均通过原始 URL 下载到内存并逐页读取文档 XML。未引用待核验条目。
- 未发现图谱关系疑点。正文以软件工程的接口规范和调试基础的自动断言为起点，覆盖属性测试、生成与回归。全程序动态分析和软件安全各自的方法留给相应节点。
