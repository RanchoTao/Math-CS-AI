# 函数式编程基础审核记录

页面状态为 `draft`，核验日期 2026-11-29（东京）。

## 来源

- [FP1] Python *Functional Programming HOWTO*。实际阅读 Introduction 的函数式风格与副作用、Iterators 的消费和 Built-in functions 的 `map`、`filter`。 [官方 HOWTO](https://docs.python.org/3/howto/functional.html)
- [FP2-M] Cornell CS 3110 开放教材 §4.2 *Map*。实际读到 `transform` 的空表、首尾分支和函数参数化。 [§4.2 Map](https://cs3110.github.io/textbook/chapters/hop/map.html)
- [FP2-F] 同一教材 §4.4.4 *Fold Left*、§4.4.5 *Fold Left vs. Fold Right*。核对初值、参数位置、累积与方向。 [§4.4 Fold](https://cs3110.github.io/textbook/chapters/hop/fold.html)
- [FP3] *How to Design Programs, Second Edition* 第三部分。实际打开并核对 §14.4 *Functions Are Values*、§14.5 *Computing with Functions*、§16 *Using Abstractions* 及 §17 *Nameless Functions*。 [Part III](https://htdp.org/2022-8-7/Book/part_three.html)
- [FP4] *The Racket Guide* §2.3.1 *Predefined List Loops*、§2.3.2 *List Iteration from Scratch*。核对列表的结构分支与迭代。 [§2.3](https://docs.racket-lang.org/guide/Lists__Iteration__and_Recursion.html)

Python、Cornell 和 HtDP 三套独立体系都把函数作为值，用高阶操作抽象序列处理。Python 用单次消费的迭代器帮助分解管道；Cornell 在严格列表上细拆递归、参数和折叠方向；HtDP 从相似函数提取抽象后练习复用。Racket 官方指南补充列表递归的空与首尾情形。页面以 Python 运行案例为主，正文证明明确限定有限输入和比较完整输出值，避免将 OCaml 列表的求值行为直接套到 Python。

## 出处核对

- 纯函数 → [FP1] Introduction。对照纯变换、读取状态和副作用的说明，陈述显式面向调用者可观察结果。
- 高阶函数 → [FP3] §14.4–14.5。实际核对把函数作值、传作参数的内容，页面加上返回函数的小实现。
- 序列映射 → [FP2-M] §4.2 中 `transform` 定义。核对空表和非空首尾构造，Python 延迟消费另由 [FP1] Built-in functions 支撑。
- 映射合并 → [FP2-M] §4.2 `transform f` 的逐元素方法。合并等式是本页推导，已逐位置核对，两条路径空输入一致；它未断言求值时间一致。
- 两条路线例子 → [FP1] Built-in functions 中 `map()` 的介绍和生成器表达式。引用支持运算语义，实例数据原创。

## 复核

执行 `python docs/content-research/checks/functional-programming.py`。标准库脚本直接运行并打印结果。

| 校对项 | 运行结果 |
| --- | --- |
| 课文例子 | 中间值 `(−1,4,6)`，双映射和合并映射均为 `(1,16,36)`，逆序 `(11,6,18)`，原输入不变，另测试 781 个短序列。 |
| FP-E01 | 共享列表的两个名字看到 `[2,4,6]`，改用构造元组时两者仍为 `[2,4]`。 |
| FP-E02 | 两个工厂结果为 `(2,5)`、`(−3,0)`，复跑第一个结果不变。 |
| FP-E03 | `(3,−1,8)`，空输入为空。 |
| FP-E04 | `(−4,−2,0,4)`，另排除两个边界。 |
| FP-E05 | 左折叠 −3、右折叠 −7，空序列回到 10。 |
| FP-E06 | 混合输入 5，空和纯负数均为 0。 |
| FP-E07 | 活引用 `([1,2,3],9)`，快照 `((1,2),9)`。 |
| FP-E08 | 两条管道分别为 `(3,2)`、`(2,)`。 |
| FP-E09 | 证明分步核对，例子两边均为 −15，空序列为 0。 |
| FP-E10 | 两个输入的组合结果 `(9,0)`，逆序 `(23,2)`。 |
| FP-E11 | `((A,A,C),9)`，空及全排除均为 `((),0)`。 |
| FP-E12 | 同一迭代器两次消费为 `(1,4,9)`、`()`，缓存与重建均能再次读取三个值。 |

## 待解决

本轮没有待核验条目。入门使用程序设计基础的函数、返回值和遍历，递归的空与首尾分支在本页第一次构建；通用递归和分治技巧另有节点。未发现该节点图谱关系疑点。
