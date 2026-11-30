# 数据抽象与接口审核记录

图谱节点 `data-abstraction` 为 L1 课程节点。页面是 v2 草稿。

## 来源

六条页面地址均在 2026-11-30（JST）打开并阅读所列正文，直接 HTTPS GET 均返回 200。

- [DA1] MIT 6.102 Spring 2023 `Reading 7: Abstraction Functions & Rep Invariants`。核对 `Rep invariant and abstraction function`、`Checking the rep invariant`、表示泄漏，以及 `Documenting the AF, RI, and safety from rep exposure`。确认课程主页所用课程号为 6.102，URL 沿用 6.031 路径。<https://web.mit.edu/6.031/www/sp23/classes/07-abstraction-functions-rep-invariants/>
- [DA2] Cornell CS3110《OCaml Programming: Correct + Efficient + Beautiful》§8.3 `Module Documentation`。核对 §8.3.1 的抽象函数、§8.3.3 `Commutative Diagrams` 的抽象与操作对应、§8.3.4–8.3.5 的表示不变量及实现约束。<https://cs3110.github.io/textbook/chapters/correctness/module_docs.html>
- [DA3] John DeNero《Composing Programs》§2.2 `Data Abstraction`。核对 §2.2.1 的构造与查询约定、§2.2.3 `Abstraction Barriers` 及 §2.2.4 `The Properties of Data` 的可替换构造规则。<https://composingprograms.com/pages/22-data-abstraction.html>
- [DA4] Cornell CS3110《OCaml Programming》§8.1 `Specifications`。核对首段的模块契约、前置与后置条件，以及边界输入、异常和可替换实现。<https://cs3110.github.io/textbook/chapters/correctness/specifications.html>
- [DA5] MIT 6.102 Spring 2023 `Reading 8: Defining ADTs with Interfaces, Generics, Enums, and Functions`。核对 `Interfaces` 段公开成员与内部表示的区别。<https://web.mit.edu/6.031/www/sp23/classes/08-interfaces-subtyping/>
- [DA6] Cornell CS3110《OCaml Programming》§5.4 `Encapsulation`。核对 §5.4.1 `Opacity` 中接口隐藏具体表示与保留公开操作的要求。<https://cs3110.github.io/textbook/chapters/modules/encapsulation.html>

## 成熟实现比较

- MIT 6.102 用具体例子区分抽象空间、表示空间、不变量以及表示泄漏，讨论如何把这些条件写在实现旁并用检查及时发现错误。
- Cornell CS3110 将契约写在模块接口，借操作前后的对应图说明具体实现何时符合抽象操作，再用不变量划定内部合法输入和输出。
- 《Composing Programs》从构造函数、选择函数及抽象屏障引入接口约定，用更换表示后客户端复用的例子说明分层。
- 三套实现重合于公开操作的行为约定、可替换的内部记录、由抽象层验证实现和约束内部访问。MIT 与 Cornell 对 AF、RI 的解释更正式，《Composing Programs》提供以少量 Python 函数建立屏障的学习路径。本页采用函数接口与不可变整数记录，暂不需要特定语言的接口语法。

## 出处核对

| 部件 | 原文位置与核对结果 |
| --- | --- |
| 定义「抽象数据类型与操作契约」 | [DA4] §8.1 说明接口注释约定客户端输入和实现输出，明确边界及异常；[DA3] §2.2.4 从公开构造、查询的关系定义数据行为。|
| 定义「表示不变量」 | [DA2] §8.3.4–8.3.5 说明只要求实现接收合法表示并仍产生合法表示。页内用编号不重复、布尔表长度等作具体约定。|
| 定义「抽象函数」 | [DA1] `Rep invariant and abstraction function` 区分表示空间、抽象空间及多种表示落在同一抽象值的可能。|
| 定义「表示独立性」 | [DA3] §2.2.3–2.2.4 说明只用公开构造与选择函数即可替换其实现。本页将相同标志、异常和快照作为允许观察的条件。|
| 推导 | [DA2] §8.3.3 与 §8.3.4 分别要求具体操作后再抽象与抽象操作一致，以及操作保留不变量。页内用原创预约抽象、整数元组与布尔槽位证明成功与失败的两个分支。|
| 课内例子 | [DA3] §2.2.3 给出跨表示调用的同一原则。预约顺序、数据和两种具体表示由本页编写并执行复核。|
| 接口签名就足够的误区 | [DA4] §8.1 指明契约限定行为，包括异常和边界，不仅是可调用的类型。|
| 快照顺序必须等同内部顺序的误区 | [DA1] `Rep invariant and abstraction function` 允许多份合法具体记录解释为同一个抽象值，本页增加顺序反例。|
| 下划线能阻止别名泄漏的误区 | [DA1] 的表示泄漏例子及 `Documenting the AF, RI, and safety from rep exposure` 明确从可变引用和防御性复制的实际效果说明。|
| 检查不变量即验证契约的误区 | [DA2] §8.3.3–8.3.4 区分抽象行为的正确性和内部值合法性；本页用错误成功标志验证二者可分离。|

## 复核

在仓库根目录运行 `python docs/content-research/checks/data-abstraction.py`。脚本仅用标准库，真正运行两种独立表示和同一个公开客户端。每个穷举用例还以直接的集合增删作参照，比较布尔标志、快照、未约数和旧值是否改变。

- 推导与例子：按预约 4、重复预约 1、取消 3 执行。标志为 `True、False、True`，快照依次 `(1,3,4)、(1,3,4)、(1,4)`，最终未约数 3，初始快照仍 `(1,3)`。最终两份具体记录分别为 `(1,4)` 和 `(False,True,False,False,True)`，均满足各自 RI。
- DA-E01：双实现运行四个操作，得 `True、False、False、True`，最终空表和剩余 4。
- DA-E02：两份无重复且合法的排列均查到 `(0,2)`，布尔表也给同样结果和剩余 3；重复值与编号 5 的两个输入均不满足 RI。
- DA-E03：由集合 `{0,2}` 取消两次，标志为 `False、True`，最后是 `(0,)`，剩余 3。穷举另覆盖所有合法删除分支。
- DA-E04：两种查询均给 `(0,3,5)` 和剩余 3，编号元组的储存顺序经前后查询保持原状。
- DA-E05：执行真实的 Python 别名写入，得到越界 `[2,7]` 和重复 `[2,2]` 两个反例。复制输入并使用元组快照后，仍查到 `(2,)`。
- DA-E06：调用序列分别得到 `ValueError、ValueError、True、ValueError`，最后保留 `(0,)` 与剩余 3。
- DA-E07：同一客户端使用两份函数表，逐步快照和布尔标志一致，最后 `(1,5)`，剩余 4。
- DA-E08：遍历空表上的所有合法首次预约，错误实现此时无法区分；重复预约 1 则在第二次返回值发生分歧，两个最终快照仍都是 `(1,)`。
- DA-E09：`16×4×2=128` 个单步用例均同时核对两个实现、新旧记录的表示不变量、全部公开观察和独立集合参照。
- DA-E10：第一批失败且保留 `(1,3)`，第二批完成得到 `(0,1,3,4)`、剩余 1；增加 `[2,2]` 批次，确认失败未保留部分更新。
- DA-E11：三个指定输入返回 `2、None、None`，另核对容量 2 的空表返回 0。
- DA-E12：`(4,1)` 与 `(1,4)` 的集合相同，直接返回内部元组未达到公开顺序，排序后按元组和值的断言均通过。
- 项目抽查：两份实现均得到一条完全一致的六步轨迹，过程中包含重复预约、批次失败、取消、越界和成功批次。最终 `(1,3)`、未约数 2，所有中间预期值都有断言。

## 阶段、边界与待解决

- 已核对必要前置 `programming-fundamentals`，直接后续 `api-design`。页面用函数、元组、循环和少量集合操作进行比较，无需类、语言接口声明或跨进程机制。未发现图谱关系疑点。
- 正式来源无待核验项。初查 MIT Fall 2020 阅读页与 Cornell 猜测的 AF 单独页无法获取，随后定位至实际存在的 [DA1]、[DA2]。同日打开 MIT 课程首页核对正式课号，教材地址采用已核对正文的规范网址。<https://web.mit.edu/6.031/www/sp23/>
- 页面保持 `draft`，由维护者完成合并前的人工核验。
