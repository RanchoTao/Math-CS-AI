# 程序设计基础 审核记录

页面 `content/pages/programming-fundamentals.json` 为标准 v2 草稿。本轮沿用试写版的九章课程和原创练习，新增一份可连续读完的课文、出处定位和随仓库运行的复核脚本。课程范围为从未编程者可以用 Python 3 完成的短程序。

## 来源

下列链接于 2026-11-29（东京）打开，直接 HTTPS GET 均返回 200。Harvard、赫尔辛基大学和 Downey 教材是三套独立入门实现，Python 官方教程用于确认语言语义。

- [PF1] Harvard CS50P 第 0–6 周。核对函数、变量、分支、循环、异常、库、测试、文件输入输出的顺序，课程以每周题组和项目组织实践。[课程目录](https://cs50.harvard.edu/python/)
- [PF2] 赫尔辛基大学 Python Programming MOOC 2025，入门课 BSCS1001 使用 Parts 1–7。核对官网所属系、课程号、教材分段，2025 版用于阅读和练习。[课程首页](https://programming-25.mooc.fi/)
- [PF3] Allen B. Downey《Think Python》第 3 版。核对第 2–11 章和第 13 章的目录及笔记本组织方式，分章讨论函数、接口、返回值、迭代、列表与字典。[教材目录](https://allendowney.github.io/ThinkPython/)
- [PF4] Python 3 官方教程。核对第 3–8 章目录，按需查阅表达式、控制流、容器、模块、输入输出和异常。[教程目录](https://docs.python.org/3/tutorial/index.html)
- [PF1-L0] Harvard CS50P Lecture 0。核对 Variables、Def、Returning Values 原文，可看到给名称赋值和把计算结果交给调用方的区别。[第 0 讲](https://cs50.harvard.edu/python/notes/0/)
- [PF3-C7] 《Think Python》第 7 章。核对 §7.3 Updating variables 的先求值再绑定与 §7.4 Looping and counting 的两变量计数示例。[第 7 章](https://allendowney.github.io/ThinkPython/chap07.html)
- [PF4-C4] Python 3 官方教程第 4 章。核对 §4.1 的分支顺序、§4.2 的列表遍历顺序及 §4.8 的函数定义与 `return` 原文。[第 4 章](https://docs.python.org/3/tutorial/controlflow.html)
- [PF4-C6] Python 3 官方教程第 6 章。核对 §6.1.1 Executing modules as scripts 的 `__name__` 入口。[第 6 章](https://docs.python.org/3/tutorial/modules.html)

同日补充打开以下定位页，核对课程大纲细目：

- Harvard CS50P 第 2 讲的 Loops、While Loops、For Loops、More About Lists、Dictionaries，以及第 5 讲的 `assert`。[第 2 讲](https://cs50.harvard.edu/python/notes/2/) · [第 5 讲](https://cs50.harvard.edu/python/notes/5/)
- 赫尔辛基大学 Part 1 第 2–4 节的输入、变量和算术，Part 2 第 2–3 节的条件，Part 3 第 1、3、4 节的循环和函数，Part 4 第 1–4、6 节的调试、函数、列表和确定迭代。[Part 1](https://programming-25.mooc.fi/part-1/) · [Part 2](https://programming-25.mooc.fi/part-2/) · [Part 3](https://programming-25.mooc.fi/part-3/) · [Part 4](https://programming-25.mooc.fi/part-4/)
- 赫尔辛基大学 Part 5 第 2–4 节的引用、字典、元组，Part 6 第 1、3 节的读文件和错误处理，Part 7 第 1、5 节的模块和自编模块。[Part 5](https://programming-25.mooc.fi/part-5/) · [Part 6](https://programming-25.mooc.fi/part-6/) · [Part 7](https://programming-25.mooc.fi/part-7/)

三套实现反复使用表达式、分支、循环、函数、简单容器和文本输入输出。Harvard 把异常、库和测试分周，赫尔辛基大学让学习者通过大量短题逐步过渡到文件和自编模块，Downey 则以笔记本把函数分解和迭代连起来。课文选用“遍历时更新两项状态”串起共有内容，新增例题使用原创输入和计数加总约定。

## 出处核对

- 定义「赋值」对应 [PF3-C7] §7.3 Updating variables。正文先取右侧值再更新绑定，并以读到未定义名称抛错说明顺序。课文限定简单名称，对象内成员赋值不在此定义范围内。
- 定义「条件分支」对应 [PF4-C4] §4.1 `if` Statements。原文例子按 `if`、`elif` 到可选的 `else` 处理。课文说明同一链上只执行第一个命中分支。
- 定义「顺序遍历」对应 [PF4-C4] §4.2 `for` Statements。核对列表或字符串按次序访问，课文限定未在遍历中修改且无提前退出的列表。
- 定义「返回值」对应 [PF4-C4] §4.8 Defining Functions。原文明确空 `return` 和走到函数体末尾都返回 `None`。
- 推导「遍历后为什么得到合格记录的计数和总量」对应 [PF3-C7] §7.3–7.4 的状态更新和条件计数。以已处理前缀为对象逐轮检查两个累加器的含义。求和规则与证明步骤由本项目编写。
- 例子「验收一组入库数量」对应 [PF3-C7] §7.4 的两个累加量和条件更新。例题用门槛筛选练习计数加总，数据与预期结果为原创。
- 常见误区 1 对应 [PF3-C7] §7.3 的 `x = x + 1`。误区 3 对应 [PF4-C4] §4.8 的 `return` 说明。误区 4 对应 [PF1-L0] Returning Values 的打印与返值区别。误区中的计数和返值反例由本项目运行核对。

## 复核

在 Python 3.13.9 执行 `python -X utf8 docs/content-research/checks/programming-fundamentals.py`。脚本只使用标准库，复算新增课文、12 道练习及其附带用例。练习包含 9 道可运行 Python 编程题、1 道可运行调试实验和 2 道逐行追踪题。

| 项目 | 执行结果 |
| --- | --- |
| 课文推导与例子 | 逐轮得到 `(1, 3)、(1, 3)、(2, 8)、(2, 8)、(3, 13)`。空输入为 `(0, 0)`，门槛调为 0 得 `(5, 15)`。枚举 2,046 组短列表和门槛，用独立筛选、长度和求和核对每个前缀。 |
| 课文误区 | 重新赋值得到 3。逐轮清零仅得计数 1，而正确为 2。把返值缩进到循环体内导致 `[0, 3]` 得 `(0, 0)`，正常得 `(1, 3)`。只打印 13 的函数返回 `None`。 |
| PF-E01 | 输出 `5:12`。按现值重算乘积得 15，原小计仍为 12。 |
| PF-E02 | 对 0、3661、90061、3599、3600 秒分别返回 `(0, 0, 0)、(1, 1, 1)、(25, 1, 1)、(0, 59, 59)、(1, 0, 0)`。另核对 100,000 次单位换算的重组及分钟、秒范围。 |
| PF-E03 | 六个边界依次返回 0、200、200、500、500、800 分。 |
| PF-E04 | 四个输入依次返回 `(3, 11)、(0, 0)、(0, 0)、(2, 2)`。 |
| PF-E05 | 返回 `(3, 33)、(0, 30)、(3, 30)`，轨迹为 19、26、33。另核对 630 组首次达标性质。 |
| PF-E06 | 捕获两行 `21` 和 `None 21`，两倍金额为 42。 |
| PF-E07 | 得 `['a1', 'b2', 'a1']`，空输入为空列表，原输入和重复项保留。 |
| PF-E08 | 得 `{'A': 5, 'B': 4, 'C': 0}`，空输入返回空字典，计数总和相等。 |
| PF-E09 | 五种输入依次返回 3、0、`None`、`None`、`None`。 |
| PF-E10 | 子进程直接运行分别输出 `qty=0` 和 `invalid`，关闭标准输入后导入无输出。 |
| PF-E11 | 临时 UTF-8 文件返回 `(3, 5, 2)`。空文件和空白行文件均返回 `(0, 0, 0)`。 |
| PF-E12 | 同一组测试修复前得到 `[None, 0, 1, 0]`，修复后得到 `[0, 3, 1, 0]`。原本通过的两例仍通过。 |

## 待解决

- 本轮入页材料均打开并核对正文，待核验来源为零。2025 版赫尔辛基课程沿用已存档的教学内容，页面只提供阅读和练习入口。
- 未发现需要单独报告的图谱疑点。入门自检可以用纸笔完成，练习从数据与控制流开始。容器实现、递归、面向对象和系统化测试由其他节点展开。
