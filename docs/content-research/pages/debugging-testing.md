# 调试与测试基础审核记录

图谱节点 `debugging-testing` 为 L1 练习节点。本页为 v2 草稿，使用可直接执行的 Python 小程序。

## 来源

以下十条 HTTPS 地址均于 2026-11-30（JST）打开并按所列位置核对正文，直接 HTTPS GET 均返回 200。

- [DT1] MIT 6.102 Spring 2023，Reading 9 `Debugging`。核对 `Reproduce the bug`、`Find the bug using the scientific method`、`Delta debugging`、`3. Experiment`、`Fix the bug` 与 `Summary`。这些段落说明复现条件、用实验区分候选原因、缩小输入、采集有针对性的观测，以及将失败例写成回归测试。<https://web.mit.edu/6.102/www/sp23/classes/09-debugging/>
- [DT2] MIT 6.102 Spring 2023，Reading 2 `Testing`。核对 `Choosing test cases by partitioning`、`Include boundaries in the partition`、`Unit and integration testing`、`Automated regression testing`。<https://web.mit.edu/6.102/www/sp23/classes/02-testing/>
- [DT3] Software Carpentry，《Programming with Python》的 `Debugging`。核对 `Know What It’s Supposed to Do`、`Make It Fail Every Time`、`Make It Fail Fast` 与 `Change One Thing at a Time, For a Reason`，确认从预期与观测比较、检查中间状态、缩小问题到单次更改复测的步骤。<https://swcarpentry.github.io/python-novice-inflammation/11-debugging.html>
- [DT4] Cornell CS3110，《OCaml Programming: Correct + Efficient + Beautiful》§8.4，特别是 §8.4.2 `Debugging` 中的缺陷和失败、可重复实验、最小输入与独立测试模块。<https://cs3110.github.io/textbook/chapters/correctness/test_debug.html>
- [DT5] Python 标准库文档 `pdb`，`Debugger commands` 中的 `b(reak)`、`n(ext)`、`p expression` 和 `c(ont(inue))`。核对暂停、当前函数中的下一行或返回、表达式求值及继续执行。<https://docs.python.org/3/library/pdb.html>
- [DT6] Python 标准库文档 `unittest`。核对 `Basic example` 的 `assertEqual`、`assertRaises`，`Organizing test code` 的测试独立性，以及 `Test cases` 中的异常断言对错误类型的处理。<https://docs.python.org/3/library/unittest.html>
- [DT7] Python `Logging HOWTO`。核对 `Logging Levels` 的等级顺序和 `Handlers` 下的两处 `setLevel()` 说明，确认给定 `Logger` 与 `Handler` 的过滤门槛。<https://docs.python.org/3/howto/logging.html>
- [DT8] Python 语言参考 §7.3 `The assert statement`，核对正常模式、`__debug__` 与编译期优化模式省略断言。<https://docs.python.org/3/reference/simple_stmts.html>
- [DT9] Cornell CS3110，§8.5.1 `Black-box Testing`，核对从规格选择代表输入、边界以及约定异常。<https://cs3110.github.io/textbook/chapters/correctness/black_glass_box.html>
- [DT10] Software Carpentry，《Programming with Python》的 `Defensive Programming`，核对 `Assertions` 中如何将执行过程中可检查的假设写入代码。<https://swcarpentry.github.io/python-novice-inflammation/10-defensive.html>

## 成熟实现比较

- MIT 6.102 把调试视为可复现的实验，用假设缩小范围，重视针对性的观测；其测试讲义独立说明如何划分输入、兼顾边界并保留回归例。
- Software Carpentry 从初学者能运行的 Python 出发，用失败前的行为预测、可重跑的输入以及每次只改一个因素组织调试，配合运行过程里的断言。
- Cornell CS3110 从满足规格的程序正确性切入，在 OCaml 语境中区分失败和缺陷，要求可重复的实验，并把规格划分、边界检查与更深入的测试策略放在后续章节。
- 三套实现的共同核心是先明确预期与观察，再用可复现的小输入收集证据，并通过预期独立的测试验收。三者分别强调工程化回归、本地操作方法和基于规格的验证。Python 文档为调试器、日志及测试框架的具体行为提供补充。

## 出处核对

| 部件 | 原文位置与本页采用的论点 |
| --- | --- |
| 失败复现用例 | [DT1] `Reproduce the bug` 用复现记录受影响的行为；[DT4] §8.4.2 区分观察到的失败与缺陷，强调尽量小的复现。 |
| 单元测试与预期结果 | [DT2] `Unit and integration testing` 将单元测试限定在较小功能单元，`Choosing test cases by partitioning` 从规格推导不同组输入对应的预期。 |
| 断点与诊断观测 | [DT5] `Debugger commands` 的 `b(reak)`、`n(ext)`、`p expression`。具体探针由本页按 [DT1] `3. Experiment` 的原则设计。 |
| 回归测试 | [DT2] `Automated regression testing` 说明修复时加入能抓到该缺陷的测试，并反复运行积累的测试集。 |
| 推导 | [DT1] `Find the bug using the scientific method`、`3. Experiment` 支持用能区分假设的观测设计实验。长度下界与达线计数构造为原创。 |
| 课内例子 | [DT1] `3. Experiment`、`Fix the bug` 支持从观测到修复复验，函数、断点观测及测试输入为原创。 |
| 堆栈位置的误区 | [DT3] `Make It Fail Fast` 说明异常附近可先查中间状态，再向偏离的一段缩小。 |
| 多处一起修改的误区 | [DT3] `Change One Thing at a Time, For a Reason` 比较单变量改动与复测的证据。 |
| 断言始终运行的误区 | [DT8] §7.3 明确 `-O` 时省略 `assert`。 |
| 没有异常即数值正确的误区 | [DT6] `Basic example` 分别使用 `assertEqual` 与 `assertRaises` 验证不同契约。 |

## 复核

在 Python 3.13.9 执行 [debugging-testing.py](../checks/debugging-testing.py)，所有检查通过。可运行 `python docs/content-research/checks/debugging-testing.py` 复现。计数和整数轨迹用独立的期望值核对，环境差异用隔离的 Python 子进程核对，调试器、日志和测试套件实际执行。

| 范围 | 复核结果 |
| --- | --- |
| 推导 | 规格、严格比较、漏末项的预测在 [2,3] 为 (1,0,0)，在 [3,3] 为 (2,0,1)。以 2、3、4 代表阈值前、中、后三类分数，穷举长度 0 与 1 只见至多两个不同的预测。正文另给计数取值范围的证明，适用于任意整数分数。 |
| 例题 | `pdb` 跑到比较行，观测 (0,3,3,False,True)。另在临时目录按正文命令运行 `python -m pdb`，得到相同的两组观测。旧版得 0，修复后得 2，[] 与 [4] 分别得 0、1。 |
| DT-E01 | [1,3,4] 在阈值 3 下的预期为 2，旧版为 1。 |
| DT-E02 | 原输入、[3]、[] 的预期与实际依次为 (2,1)、(1,0)、(0,0)。 |
| DT-E03 | 严格比较与漏末项在 [3,5] 各为 1，在 [5] 分别为 1、0。 |
| DT-E04 | 由初值 3 和 −2、4、−4 得正确轨迹 [1,5,1]，旧轨迹 [5,1,5]。首轮旧程序记录 (−2,3,5)。 |
| DT-E05 | 普通模式下旧空输入抛 AssertionError，`-O` 时抛 ZeroDivisionError，修复后两种模式均抛 ValueError。[2,6] 在两种模式下都得到 4.0。 |
| DT-E06 | 各自使用空初始数据时得到各自的单元素列表。共享列表时第二个测试分别得到 [blue,red] 或 [red,blue]，两个顺序都复现污染。 |
| DT-E07 | 固定表为 []、[4]、[4,6]、[4,6]、ValueError。坏实现只在 n=0、1 与该表不同。 |
| DT-E08 | 运行三项 unittest，旧版只有阈值等于 3 那项断言失败，修复后 3/3 通过。 |
| DT-E09 | 正例为 4.0，两个非法输入均要求 ValueError。坏实现以特定类型断言得到两项错误，以 Exception 捕获时 3/3 通过。 |
| DT-E10 | INFO/INFO 和只把任一处降为 DEBUG 都产生两行；两处均降后在前面增加 `DEBUG:sample`，得到三行。 |
| DT-E11 | 独立标准 [0,99,100,100]，坏输出 [0,99,99,99]。两个规范偏差，复制坏实现为预期会得到零差异。 |
| DT-E12 | 旧版结果 IndexError、None、5，修复后 None、0、5。 |
| 项目 | 旧结果 [None,0,1,2]，修复后 [None,0,0,1]。在 [2,2] 观察到索引 1 的相等值令旧索引从 0 变为 1。 |

## 待核验与图谱

- 待核验条目无。
- 必要前置为程序设计基础，无推荐关联，直接后续为软件测试。本页在已会运行函数、列表和循环的基础上提供局部调试及简单自动测试，不引入覆盖率指标、测试替身、性质测试或跨系统集成测试。未发现需单列的图谱关系疑点。
