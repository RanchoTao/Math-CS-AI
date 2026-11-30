# 递归与分治思维 审核记录

本页为 L1 标准 v2 草稿。区间负数计数的推导、样例与习题均针对本项目编写。运行复核使用 Python 标准库。

## 来源

以下一手页面均于 2026-11-29（东京）打开核对。独立教学实现包括 John DeNero 的《Composing Programs》、MIT 6.0001、Brad Miller 与 David Ranum 的 Runestone 教材，以及 Allen Downey 的《Think Python 2e》。Python 官方文档补充说明异常的触发条件。三页 Runestone 原文均可通过网页工具读取，另一次未经浏览器的脚本 GET 返回 403。其余入页 URL 的脚本 GET 返回 200。

- [RE1] 《Composing Programs》§1.7。核对 §1.7.1 的基例、子问题与归纳段落，§1.7.3 从调用两侧跟踪输出的方法及 §1.7.4 的分支递归与重复子问题。[作者教材 §1.7](https://composingprograms.com/pages/17-recursive-functions.html) · [跳转入口](https://www.composingprograms.com/pages/17-recursive-functions.html)
- [RE2] MIT 6.0001，Fall 2016，Lecture 6。核对幻灯片 6 的递归条件、9 的基例及规模缩减、11–12 的局部作用域，14–17 的终止、归纳及代码例。讲次页注明讲者 Eric Grimson。[第 6 讲幻灯片 PDF](https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/876348c652c5353daccc96e1b7d577bb_MIT6_0001F16_Lec6.pdf) · [讲次页](https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/resources/lecture-6-recursion-and-dictionaries/) · [官方讲义目录](https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/pages/lecture-slides-code/) · [幻灯片资源页](https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/resources/mit6_0001f16_lec6/)
- [RE3] Runestone《Problem Solving with Algorithms and Data Structures》第 3 版 §4.4。核对基例、缩小输入和再调用自身的三条条件，及列表长度的示例。[§4.4 The Three Laws of Recursion](https://runestone.academy/ns/books/published/pythonds3/Recursion/TheThreeLawsofRecursion.html)
- [RE4] Downey《Think Python 2e》第 5 章。核对 §§5.8–5.10 递归、栈图与未到达基例三段，特别是 Figure 5.1 中参数分别在各帧。旧示例的异常名称与现代 Python 的命名差异由 [RE8] 校正。[第 5 章原文](https://greenteapress.com/thinkpython2/html/thinkpython2006.html)
- [RE5] Runestone 同教材 §4.6。核对 ActiveCode 4.6.1 后的栈帧、局部参数和回传段落。[§4.6 Stack Frames: Implementing Recursion](https://runestone.academy/ns/books/published/pythonds3/Recursion/StackFramesImplementingRecursion.html)
- [RE6] 《Composing Programs》§2.3.6。核对每个分支也是一个树的递归定义，以及 `count_leaves` 从分支结果汇聚的例子。本文的整数或纯嵌套列表有自己的输入约定。[§2.3.6 Trees](https://composingprograms.com/pages/23-sequences.html#trees)
- [RE7] Runestone 同教材 §5.11。核对开头的空与单项基例、左右拆分、子结果合并，以及 Figure 10、Figure 11 和 ActiveCode 1 前对奇数长度的说明。[§5.11 The Merge Sort](https://runestone.academy/ns/books/published/pythonds3/SortSearch/TheMergeSort.html)
- [RE8] Python 官方 Built-in Exceptions，核对 `RecursionError` 对最大递归深度的说明和版本注记。[RecursionError 当前条目](https://docs.python.org/3/builtins/exceptions.html#RecursionError) · [旧入口](https://docs.python.org/3/library/exceptions.html#RecursionError)

四套教材或课程都先给基例，再用更小的同类输入描述计算，并解释调用怎样返回。《Composing Programs》和 MIT 从归纳角度解释结果正确，Think Python 从几层参数和回溯定位错误，Runestone 把同一原则用在栈帧和二分合并。页面采用区间计数与嵌套整数统计贯彻这些共同点，把排序、复杂度和树接口留给相应主题。

## 出处核对

- 「基例与递归情形」对应 [RE1] §1.7.1 的基例与缩小问题段落，覆盖多个可直接返回的情况。
- 「递减量」对应 [RE3] §4.4 第二条和按列表长度缩小的例子。页面把该准则写成严格下降的非负整数，并要求每帧的局部工作和分支数有限。
- 「调用帧」对应 [RE4] §5.9 与 Figure 5.1，[RE2] 幻灯片 11–12 也展示局部绑定与回传。
- 「分治」对应 [RE7] §5.11 开头和两个拆分与合并图。页面用半开区间数负数，两个分支不会重复计数。
- 推导参考 [RE2] 幻灯片 14 Inductive Reasoning 与 17 Relevance to Code?。将单子调用的归纳方法推广为两个更短合法区间，每段的非重叠及覆盖在课文展开。
- 例子的模式对应 [RE7] §5.11 的分半与合并，具体数组、区间、叶值和结果由本项目编写。四个误区分别在 [RE3] §4.4、[RE4] §5.9、[RE5] §4.6 与 [RE8] 条目核对。[RE5] 用现代栈术语比对同一时刻的活跃调用。

## 复核

执行 `python -X utf8 docs/content-research/checks/recursion.py`。脚本记录下标、调用深度和回传顺序。整数结果用循环、独立计数或逐项枚举交叉核验，另比较两种项目实现。末行输出 `PASS: recursion`。

| 项目 | 已复核结果 |
| --- | --- |
| 课文 | 五个叶值 `0,1,0,1,0`，两子段都返回 `1`，整段返回 `2`。额外核对全部调用区间和深度。 |
| RE-E01 | 参数按 `3,2,1,0` 进入，按 `5,11,23,47` 回传。 |
| RE-E02 | 原奇数路径取前五项为 `5,3,1,−1,−3`。修复后的 `hops(5)=3`、`hops(4)=2`、`hops(0)=0`，并与循环比较 0–11。 |
| RE-E03 | `m=1`，右边仍是 `[1,2)`。加入单项停止条件后，整段结果 `1`。 |
| RE-E04 | 前四项奇数个数 `2`，给定列表的所有前缀与循环相同。 |
| RE-E05 | 四个子结果依次为 `(1,4),(0,0),(3,5),(1,−3)`，合为 `(5,6)`。空与零叶严格区分。 |
| RE-E06 | 两次引用同一子列表，结果 `(4,−6)`。自引用用对象身份判断，未进入无界遍历。 |
| RE-E07 | 实际捕获七行 `30,20,10,stop,11,21,31`，函数返回 `None`。 |
| RE-E08 | 0–20 各长度的计数符合公式。长度 `6` 访问 `11` 次，空表访问 `1` 次。 |
| RE-E09 | 长度 `9` 的分治最长分支 `9,5,3,2,1`，峰值 `5` 帧，逐项递归 `9` 帧。 |
| RE-E10 | 返回 `27`，总调用 `9` 次。参数 `2,1,0` 各出现 `2,3,2` 次。 |
| RE-E11 | 区间合并得 `(−5,9)`，重复元素得 `(4,4)`，空表得 `None`，输入保持。 |
| RE-E12 | 中点跳过版本返回 `0`，正确为 `1`。364 条有限输入与循环一致。 |
| 项目 | 递归和循环版对主例均为 `(2,8,3)`，对空、单叶、共享子列表与仅嵌套空列表输入均一致。 |

## 待解决

- 入页来源已核验，待核验项为空。候选的 CS 61A 文章未读到正文，采用同类的作者教材页面。MIT 原始代码资源页能打开，原始 Python 文件网页提取提示内容类型不支持，正文只引用已读幻灯片。[CS 61A 候选](https://cs61a.org/articles/recursion/) · [MIT 第 6 讲代码资源页](https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/resources/lec6_recursion_dictionaries/) · [MIT 原始代码链接](https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/706228e592761d9c7c1c073f8ba7a6cc_lec6_recursion_dictionaries.py)
- 图谱只列程序设计基础和数学证明为必要前置，直接后续为数据结构。本页用现有 Python 基本语法与小规模归纳写递归，数列与递推的通项和算法设计中的一般代价分析各属相邻主题。未发现需报告的图谱关系疑点。
