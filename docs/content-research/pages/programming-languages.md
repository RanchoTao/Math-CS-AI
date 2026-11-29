# 编程语言原理（programming-languages）v2 审核

2026-11-29（日本时间）核对。页面为 L3 草稿。原创例题以词法闭包为主线，随后用参数求值、可变存储和堆可达性练习同一种检查方式，逐条写出解释器实际使用的规则。

## 三套一手实现

- Cornell CS 3110 的公开教材以 OCaml 为例，从环境求值的尝试进到词法作用域、闭包、应用规则和解释器。本页借用环境判断的顺序，用 Python 实现更小的表达式集。[第 10.4 节](https://cs3110.github.io/textbook/chapters/interp/environment.html)
- Brown 的《Programming Languages: Application and Interpretation》2012 年课程版本把代换、环境、闭包、存储和内存管理分到独立章节。它提供环境保存、盒子和可达回收相互衔接的实现。本页手算引用图，并把控制流和类型判断保留为独立规则。[教材目录](https://cs.brown.edu/courses/cs173/2012/book/)
- 《Structure and Interpretation of Computer Programs》比较版在 Scheme、JavaScript 两种语言之间对照环境模型，用解释器分别呈现严格求值、延迟实参和缓存。它将过程创建与调用帧分开描述。本页采用相同的两阶段区分，再加入 Python 中可记录求值次数的原创输入。[第 3.2 节](https://sicp.sourceacademy.org/chapters/3.2.html) [第 3.2.1 节](https://sicp.sourceacademy.org/chapters/3.2.1.html) [第 4.2.1 节](https://sicp.sourceacademy.org/chapters/4.2.1.html) [第 4.2.2 节](https://sicp.sourceacademy.org/chapters/4.2.2.html)

三套实现反复出现名字绑定、闭包与函数应用。Cornell 对照代换与环境取值，Brown 加入存储模型与回收，SICP 用解释器检查调用求值时机。课程章节使用相同的环境主线，通过具体取值、运行结果、变量遮蔽、缓存和可达集合来检验解题结果。

## 核验链接和正文位置

以下都在 2026-11-29 查阅原文。

| 标签 | 核验的章节及所支撑的内容 |
| --- | --- |
| PL-C | §10.4.1 的环境模型供章节阅读。§10.4.2 对照词法和动态作用域，供定义和第一个误区。§10.4.3 明示闭包包含先前环境，匿名函数规则保存环境，应用规则让两个子表达式在 env 中求值并在扩展后的 defenv 中求函数体，供定义和推导。§10.4.4 是解释器模型的延伸阅读。[原文](https://cs3110.github.io/textbook/chapters/interp/environment.html) |
| PL-B | 教材入口实见第 6 章代换到环境、第 7 章函数、第 8 章可变状态、第 11 章内存管理的目录。[原文](https://cs.brown.edu/courses/cs173/2012/book/) |
| PL-F | §7.3 Implementing Closures 对照保存定义环境和使用应用环境。正文例题的数字和表达式独立设计，使用原章的求值方法。[原文](https://cs.brown.edu/courses/cs173/2012/book/higher-order-functions.html) |
| PL-G | §11.3.2 Reference Counting 说明入引用计数与环的限制。§11.4.1 Overview 明示从根集合沿引用遍历。定义和两个回收误区均引用这两处。[原文](https://cs.brown.edu/courses/cs173/2012/book/Memory_Management.html) |
| PL-M | §8.1.4 Understanding the Interpretation of Boxes 以可变存储单元说明环境捕获与内容变化，给 PL-E08 阅读。[原文](https://cs.brown.edu/courses/cs173/2012/book/mut-struct-vs-var.html) |
| PL-S | §3.2.1 The Rules for Evaluation 里调用规则的总结说明新帧怎样绑定形参与实参、怎样接到函数值保存的环境。随后赋值规则沿外层查找第一个绑定。[原文](https://sicp.sourceacademy.org/chapters/3.2.1.html) |
| PL-E | §4.2.1 Normal Order and Applicative Order 的 strict 和 non-strict 段落说明何时求实参，支持未用实参误区。[原文](https://sicp.sourceacademy.org/chapters/4.2.1.html) |
| PL-L | §4.2.2 An Interpreter with Lazy Evaluation 说明强制求值、保存缓存值和再次读取。脚注 [3] 明确将带缓存的延迟求值与 call-by-name 对照，供 PL-E06、E12 阅读。[原文](https://sicp.sourceacademy.org/chapters/4.2.2.html) |

## 复核

在仓库根目录执行 python docs/content-research/checks/programming-languages.py。使用 Python 标准库。程序以环境帧和引用图计算结果，按值、传名、传需共享同一输入，输出每一道题和例题的结果。

| 对象 | 复核方法及结果 |
| --- | --- |
| 正文例题 | 运行手写 Python 工厂闭包和独立小语言解释器，词法值均为 13。替换父帧后为 35，两次实参都为 5。 |
| PL-E01 | 固定代码和按值策略，切换父帧得到 13、26。 |
| PL-E02 | 两个解释器闭包分别捕获 10 和 4，依次得 7、6，差为 1。 |
| PL-E03 | 编程测试内外帧、缺失和零值，依次返回 4、8、NameError、0。 |
| PL-E04 | 正确结果 97，调用现场实参 93。只改体内环境得 183，只改实参环境会得 11。 |
| PL-E05 | 按值抛出 ZeroDivisionError，传名与传需都返回 7。 |
| PL-E06 | 使用两次时结果 12，三个模式计数 1、2、1。未使用时结果 9，计数 1、0、0。 |
| PL-E07 | 条件式返回 9，严格投影函数在外层调用产生 ZeroDivisionError。 |
| PL-E08 | 用地址表和内存列表复核共享写入、重绑定。读取先为 (9,9,4)，再为 (9,2,4)。 |
| PL-E09 | 实现根可达遍历，根 A 标记 A、B、C、D，可回收 E、F、G。E、F 的内部入度各为 1，根改 E 时只标记 E、F。 |
| PL-E10 | P/Q 环在根 R 下可达，S 可回收。空根时四个对象都可回收。重复 R 无影响。 |
| PL-E11 | 静态程序报非整数加法，直接运行返回 5。 |
| PL-E12 | 分别记录 (13,26)、(ZeroDivisionError,7) 和 ((12,2),(12,1))，最后一对用结果与步数区分传名和传需。 |
| 项目 | 附加缺失名字输入，三种模式均产生 NameError。前面各题完整覆盖遮蔽、返回闭包、跳过除零及缓存计数。 |

## 待核验与图谱

- Crafting Interpreters 的正文和目录在本轮抓取时返回 HTTP 400。垃圾回收页在页面以待核验列出，无精确引用。[目录](https://craftinginterpreters.com/contents.html) [正文候选](https://craftinginterpreters.com/garbage-collection.html)
- Brown 另一本 Programming and Programming Languages 2020 版入口在本轮尝试时超时，未用于章节或引文。[候选入口](https://papl.cs.brown.edu/2020/)
- 核对图谱必要前置为函数式编程基础、面向对象程序设计和基础离散结构，正文的环境和存储部分可从这些前置接续。未发现具体关系疑点。
