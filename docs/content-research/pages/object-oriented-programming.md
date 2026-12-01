# 面向对象程序设计 审核记录

本页为 L1 标准 v2 草稿，使用 Python 讲实例状态、封装、组合和多态。储物箱推导、题目数据、接口实现和验收样例均由本项目编写。

## 来源

下列来源与补充页面均于 2026-11-29（东京）打开正文。入页的十个 HTTPS URL 均再次 GET 并返回 200。独立来源体系有四套：Harvard CS50P、University of Helsinki 的 Python Programming MOOC、Python Software Foundation 的 Python 官方文档，以及 Oracle 的 Java 官方教程。前三套支撑主要教学序列，Oracle 用于访问控制对照。

- [OO1] Harvard CS50P Lecture 8。核对 Classes、Decorators 里的 `Student.house` getter/setter 和 `_house` 约定，以及 Inheritance 的 `Wizard`、`Student` 和 `Professor` 示例。[Lecture 8 手记](https://cs50.harvard.edu/python/notes/8/)
- [OO2] University of Helsinki Python Programming MOOC 2025 Part 8。核对 §§2–4 的章节入口，逐节阅读类与对象、用 `__init__` 初始化属性、通过 `self` 更新实例属性。[Part 8 目录](https://programming-25.mooc.fi/part-8/) · [§2 Classes and objects](https://programming-25.mooc.fi/part-8/2-classes-and-objects/) · [§3 Defining classes](https://programming-25.mooc.fi/part-8/3-defining-classes/) · [§4 Defining methods](https://programming-25.mooc.fi/part-8/4-defining-methods/)
- [OO3] University of Helsinki Part 9 §3。核对开头的对象完整性与 `Student.add_credits`，Encapsulation 里的 `CreditCard` 存款、取款和余额读取，Getters and setters 的 `Wallet` 校验，以及 `Diary` 公开接口不依赖内部存储的说明。[§3 Encapsulation](https://programming-25.mooc.fi/part-9/3-encapsulation/)
- [OO4] University of Helsinki Part 10。核对 §1 Class hierarchies、§2 Access modifiers 与 §3 Object oriented programming techniques 的分工。§3 的运算符重载、字符串表示和迭代器留在本页范围以外。[Part 10 目录](https://programming-25.mooc.fi/part-10/) · [§2 Access modifiers](https://programming-25.mooc.fi/part-10/2-access-modifiers/) · [§3 Object oriented programming techniques](https://programming-25.mooc.fi/part-10/3-oo-programming-techniques/)
- [OO5] Python Software Foundation 官方教程第 9 章。核对 §9.1 同一对象的多个名称、§9.3.2–§9.3.5 对象初始化、方法绑定和可变类属性、§9.5 继承及重写、§9.6 非公开命名约定。[9. Classes](https://docs.python.org/3/tutorial/classes.html)
- [OO6] Oracle Java 官方教程。核对 Controlling Access to Members of a Class 中 Access Levels 表的 `private`。原页说明教程针对 JDK 8，正文只比较这一语言访问级别和 Python 命名惯例。[Controlling Access to Members of a Class](https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html)
- [OO7] University of Helsinki Part 9 §2。核对对象属性可以引用另一个对象，以及 A list of objects as an attribute of an object 的组合示例。[§2 Objects as attributes](https://programming-25.mooc.fi/part-9/2-objects-as-attributes/)
- [OO8] Python Software Foundation 官方术语表。核对 `duck-typing` 条目中直接使用所需方法或属性、允许多态替换的说明。[duck-typing 条目](https://docs.python.org/3/glossary.html#term-duck-typing)
- [OO9] University of Helsinki Part 9 §5。核对 Class variables 里类属性在实例之间共享及由类引用的示例。[§5 Class attributes](https://programming-25.mooc.fi/part-9/5-class-attributes/)
- [OO10] University of Helsinki Part 10 §1。核对 Inheritance、Inheritance and scope of traits，以及 `PlatinumCard` 重写 `calculate_bonus` 后通过 `super()` 调用 `BonusCard` 实现的示例。[§1 Class hierarchies](https://programming-25.mooc.fi/part-10/1-class-hierarchies/)
- 同日打开 Helsinki 课程首页与 Part 9 目录，核对课程归属、进阶课程 BSCS1002 和 Part 9 小节顺序。两页也通过 HTTPS GET。[2025 课程首页](https://programming-25.mooc.fi/) · [Part 9 目录](https://programming-25.mooc.fi/part-9/)

三套 Python 材料的共同核心是从类和实例方法开始，分清对象的状态，再通过方法组织访问并用继承重用行为。Harvard 用调用者可见的属性和 setter 贯穿一讲，Helsinki 把状态约束、组合和继承放在不同部分，Python 文档适合查方法绑定、类属性和名称惯例的精确定义。页面沿用它们的共同顺序，用储物箱状态把封装和可检验性连起来，用计费例说明共同方法的调用。Oracle 的材料专用于最后一章的语言对照。

## 出处核对

- 定义「类与实例」及「实例方法」对应 [OO5] §9.3.2 Class Objects、§9.3.3 Instance Objects 与 §9.3.4 Method Objects。限制在本页普通类及普通实例方法，能从实例调用还原出首实参。
- 定义「封装」和推导对应 [OO3] 开头以 `Student.add_credits` 保持对象完整性的段落。课文明确适用条件，并逐个验证读取、拒绝、放入和取出后状态仍合法。库存的双侧界限和任意有限次数的论证是本项目推导。
- 定义「多态」对应 [OO8] 的 `duck-typing` 条目。课文用签名与行为契约说明同名方法的调用条件。定义「方法重写」对应 [OO10] 的 `BonusCard` / `PlatinumCard` 单继承例。
- 例子的出处是 [OO3] Encapsulation 中对 `CreditCard.deposit_money`、`withdraw_money`、`retrieve_balance` 的调用。共同点是通过公开方法读写并在拒绝时保持状态。储物箱容量、两实例的测试、操作序列和数字为本项目编写。
- 四个误区分别查 [OO5] §9.1、§9.3.5、§9.6 及 [OO8] 的 `duck-typing` 条目。OO-E11 的 Python 实验复现直接写入，Java 部分以 [OO6] 的 Access Levels 表核对。

## 复核

执行 `python -X utf8 docs/content-research/checks/object-oriented-programming.py`。脚本以实际类、整数算术、身份检查和异常类型覆盖课文、全部习题和项目。独立库存模型先计算候选库存，再判断区间。Bin 则在改动前检查数量与可用库存或空位。状态不变量的证明来自课文逐步推导。

| 项目 | 已复核结果 |
| --- | --- |
| 课文 | 返回 `True,False,True,False,True`，a 库存含初值为 `4,7,7,2,2,9`，b 保持 `1`。独立模型同结果，成功更新的账目为 `4+3−5+7=9`。 |
| OO-E01 | 返回 `5,3`，状态依次 `(5,5)` 和 `(5,3)`。 |
| OO-E02 | 状态 `(5,5,1)`，两项对象身份比较为 `True,False`。 |
| OO-E03 | 共享列表为 `['m','n']`，修复后各为 `['m']` 和 `['n']`，再追加仍相互隔离。 |
| OO-E04 | 返回 `True,False,False,True,False,False,False,False`，库存 `5,5,5,0,0,0,0,0`。零容量拒绝两种操作，非法构造抛 `ValueError`。 |
| OO-E05 | 新快照从 `['m']` 到 `['m','n']`，原快照保持 `['m','ghost']`。 |
| OO-E06 | 两次追加返回 `True,False`，各箱为 `3`，总数 `6`。索引 `2`、负索引和布尔索引抛 `IndexError`，总数保持。 |
| OO-E07 | 普通与周末规则分别得到 `(0,20)` 和 `(3,23)`。 |
| OO-E08 | 单项 `7,3,1`，汇总 `11`，空输入为 `0`。 |
| OO-E09 | 原箱和偶数箱的结果分别为 `(True,3)`、`(False,2)`。 |
| OO-E10 | 两个单元素列表分别触发 `AttributeError`、`TypeError`，正确输入仍为 `11`。 |
| OO-E11 | 公开调用得到 `(False,2)`，刻意直接写属性后读得 `99`。Java 部分根据一手教程核对。 |
| OO-E12 | 固定序列返回 `True,False,True,False,True`，库存 `0,0,4,4,0`。独立模型和实现逐步比较全部 `10×8³=5120` 条序列。 |
| 项目 | 用直接记录库存和记录空位的两种箱分别执行验收。前三项均为 `True,False,True`，总量为 `3`，坏索引失败后总量仍为 `3`。 |

## 待解决

- 入页来源均已核验，待核验项为空。供合并前手动抽查，页面状态为 `draft`。
- 节点简报显示唯一必要前置是程序设计基础，直接后续是编程语言原理。课文在普通函数、分支、列表之上解释类语法与状态契约，类型系统和继承解析留给后续。未发现需要报告的图谱关系疑点。
