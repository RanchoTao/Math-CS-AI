# 过程式编程审核记录

## 来源

- [PP1] MIT 6.0001 秋季 2016 第 4 讲。2026-11-30（JST）实开，核对讲义第 9–12 页的分解、抽象、文档字符串与调用，第 14–18 页的独立作用域，第 19–20 页的隐式 `None` 及返回与打印。[MIT 讲义](https://live.ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/6ba59859535f1566dd57a7279aeba5d1_MIT6_0001F16_Lec4.pdf)
- [PP2] MIT 6.0001 秋季 2016 第 5 讲。2026-11-30（JST）实开，核对第 5 页元组返回，第 11 页 `append`，第 17、19–22 页的共享列表、切片复制、原地操作和嵌套对象。[MIT 讲义](https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/1776670e271578eeb99fc25975f20586_MIT6_0001F16_Lec5.pdf)
- [PP3] Allen B. Downey《Think Python》第 3 版第 3 章。2026-11-30（JST）实开，核对 §3.1–3.3 定义和调用、§3.5 局部参数及 §3.6 Stack diagrams 的调用帧和返回路径。[作者教材](https://allendowney.github.io/ThinkPython/chap03.html)
- [PP4] 同教材第 4 章。2026-11-30（JST）实开，核对 §4.5 Refactoring、§4.7 A development plan 及接口和实现的区分、§4.8 Docstrings 和 §4.9 Debugging 中的前后置条件及副作用。[作者教材](https://allendowney.github.io/ThinkPython/chap04.html)
- [PP5] University of Helsinki Python Programming MOOC 2026 第 4 部分第 2 节。2026-11-30（JST）实开，核对 Formal vs actual, parameter vs argument 和 Using return values from functions 的实参求值与返回复用示例。同日打开第 3 部分第 4 节核对其由定义、参数逐步进入调用的课序。[More functions](https://programming-26.mooc.fi/part-4/2-more-functions/) [Defining functions](https://programming-26.mooc.fi/part-3/4-defining-functions/)
- [PP6] 同课程第 6 部分第 4 节。2026-11-30（JST）实开，核对 Local variables 和 Passing data from one function to another, revisited 中的局部绑定与调用数据流。[Local and global variables](https://programming-26.mooc.fi/part-6/4-scope-of-variables/)
- [PP7] 同课程第 7 部分第 5 节。2026-11-30（JST）实开，核对开头的模块导入例子及 Main function code in a module 的顶层执行与主程序守卫行为。[Creating your own modules](https://programming-26.mooc.fi/part-7/5-creating-modules/)
- [PP8] Downey 同教材第 6 章。2026-11-30（JST）实开，核对 §6.1–6.2 返回值与 `None)，§6.4 的小步实现、逐步检查和中间量。[作者教材](https://allendowney.github.io/ThinkPython/chap06.html)

三个独立教学实现都把函数调用描述为参数、执行主体、结果以及作用域的关系。MIT 连续两讲用内存图对照函数作用域和列表别名。Downey 用调用帧、文档字符串和逐步重构说明怎么拆出接口。Helsinki 从小函数逐步扩到输入、计算和展示分工，并用导入例子检验模块边界。本页用一个有限口令过程串起接口与状态更新，补上可逐轮比较的契约。

## 出处核对

- [PP1]、[PP3]、[PP5] 支持独立调用帧与实参、返回值和打印的区别。PP-E01 至 PP-E03 的函数、数值、帧顺序和输出为本项目编写。
- [PP2] 支持元组多结果、列表同一性和浅复制。PP-E04、PP-E05 对一层整数列表分别核验对象身份和内容。本文把局部名字重新赋值与修改同一对象区分开。
- [PP4] §4.5、§4.7–4.9 支持抽取、契约与可见行为。调音范围、越界时点、原循环和一步更新是本项目的例子，正文用初态和每一个步骤保持相等解释所有有限前缀。
- [PP6] 用参数和返回值说明数据怎样穿过函数。本文让调用者显式持有两个整数状态，PP-E09 通过不同容量暴露隐藏读取，PP-E10 说明分批后如何保留所有状态。
- [PP7] 的模块导入与守卫支撑 PP-E11 预期。脚本为演练构造两个临时文件，三次分别启动解释器。[PP8] §6.4 支持 PP-E07、PP-E08、PP-E12 的逐步检验。

## 复核

运行 `python -X utf8 docs/content-research/checks/procedural-programming.py`。仅使用 Python 标准库、整数运算和本地临时目录。所有函数和数字为本项目教学用例。

- 推导。枚举 cap 取 1 至 5、所有允许起点、长度 0 至 4 的口令及每条 −3 至 3，核对 56020 个输入。旧循环与抽取步骤的版本在所有前缀上的状态完全一致，输入列表保持原值。例题的 raw 为 `[9,12,-3,2,0]`，终态 `(0,2)`，逐项核对五组状态。
- PP-E01。调用顺序与各实参逐条比对，`mix(4)` 返回 10，`boost(mix(1))` 返回 7。
- PP-E02。将标准输出截取为字符串。首次打印 7 且返回 `None)，修改后的外层打印 14。
- PP-E03。外层 6、独立返回 4 和 4、串联后的第二次为 2。
- PP-E04。调用者两个名字共享 `[2,5,8]`，结果为独立列表 `[13]`。
- PP-E05。保留原列表 `[4,7]`，输出 `[9,7]`。空输入及返回值均空，但对象不同。
- PP-E06。三组输入符合前置条件，结果依次为 `(9,2)`、`(9,3)`、`(0,2)`。
- PP-E07。比较六项轨迹与题解，末态 `(1,2)`，空输入只含 `(3,0)`，原列表保持原序。
- PP-E08。错误结果 `(6,0)`，修复后 `(6,1)`。刚到边界的结果仍是 `(6,0)`。
- PP-E09。错误结果 `[True,False]`，修复后 `[False,True]`，补核需求等于容量的情况。
- PP-E10。第一批 `(6,1)`，正确最终 `(3,1)`，重置全部、重置计数两错版得到 `(1,1)`、`(3,0)`。对照一次处理与空批次。
- PP-E11。两个文件直接执行分别输出 L4、L1，第三个独立进程仅导入时输出为空。
- PP-E12。另写两个错误条件，验证两输入上的三种结果向量互异。

## 待解决

- 页面无待核验条目，等维护者审核。
- 图谱核对未见需改关系。必要前置的程序设计基础已介绍函数语法、列表和模块。本页从语法转向跨函数状态、契约和可观察行为，复习项只在自检和误区处使用。节点没有直接后续，三级门槛给出的继续阅读明确属于同群选择。对象、递归、函数式范式和系统化测试各留给相应节点。
