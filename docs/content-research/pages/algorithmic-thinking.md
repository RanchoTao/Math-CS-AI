# 算法思维（algorithmic-thinking）v2 审核

2026-11-30（日本时间）打开一手课程、讲义及作者文档。L1 页把直接扫描、枚举、贪心选择和小状态表放在同一入门流程里。例题及十二道练习的输入由项目编写。

## 三套独立实现

| 实现 | 核对内容与取舍 |
| --- | --- |
| Harvard CS50x | Lecture 0 用 Algorithms 与 Pseudocode 建立可执行描述，Lecture 3 演示顺序搜索、二分和排序。本页采用写步骤和逐项排除的入门路径，用 Python 处理非负等待时间和下标。[Lecture 0](https://cs50.harvard.edu/x/notes/0/) [Lecture 3](https://cs50.harvard.edu/x/notes/3/) |
| John DeNero《Composing Programs》 | §1.5 用 Python 串联条件、局部状态、迭代与测试。正文用这一层的循环和返回约定，不引入高级算法的数据表示。[§1.5 Control](https://composingprograms.com/pages/15-control.html) |
| University of Tennessee CS302 | James S. Plank 的 The Coin Problem 用小输入找出较短目标的递推，随后把缓存改为从低到高迭代。本页取最少段数这一小模型，重写证明确立下界与可行性，并把递归实现的深入分析留给相邻页。[原始讲义](https://web.eecs.utk.edu/~jplank/plank/classes/cs302/Notes/DynamicProgramming/html/Coins.html) |

三套实现共同强调把问题写成精确输入、以明确的语句执行并核对结果。Harvard 从搜索问题演示，DeNero 强调控制流与测试，Tennessee 展开子问题和填表。Burkardt 的算法说明补充贪心可能失效的条件，使用者自查本页的纸带数据和步骤。[作者说明](https://people.math.sc.edu/Burkardt/f_src/change_making/change_making.html)

## 打开的原文及精确定位

下列位置均于 2026-11-30 查阅。三套入页实现的链接也在上一节。

| 标签 | 原文定位 |
| --- | --- |
| AT-H0 | Lecture 0 的 Algorithms 和 Pseudocode 标题实见。该页说明伪代码写给人读，给正文第一个定义和 AT-E01 阅读。[原文](https://cs50.harvard.edu/x/notes/0/) |
| AT-H3 | Lecture 3 的 Linear Search 用逐项检查与找到／未找到分支。本文自行使用零起始下标和 −1 失败约定。[原文](https://cs50.harvard.edu/x/notes/3/) |
| AT-P | §1.5.4 Conditional Statements、§1.5.5 Iteration 和 §1.5.6 Testing 在作者教材实见。采用循环与逐项核对的阅读入口。[原文](https://composingprograms.com/pages/15-control.html) |
| AT-U | 题头为 Example Program #2: The Coin Problem。Step One 的正文把候选写成较短目标的最少数量加一，Step 3 明确从低到高建 cache。本页的动态规划定义、推导、例题方法和两条误区按这里核对。[原文](https://web.eecs.utk.edu/~jplank/plank/classes/cs302/Notes/DynamicProgramming/html/Coins.html) |
| AT-B | CHANGE_MAKING 开头比较无限用量与有上限找零，给出取不超过余量的最大币值规则，并指出可行与最优都可能因参数失败。定义和贪心误区引用此前段落。[原文](https://people.math.sc.edu/Burkardt/f_src/change_making/change_making.html) |

另开 MIT 6.0001 讲次和 6.0002 优化题入口作范围对照，正文引用以上五个链接。CS50x 的带 2026 路径转写到同课程正式讲义；DeNero 的 www 入口跳转至作者站无 www 的同一课文，正文登记实读地址。[MIT 6.0001](https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/pages/lecture-slides-code/) [MIT 6.0002](https://ocw.mit.edu/courses/6-0002-introduction-to-computational-thinking-and-data-science-fall-2016/pages/lecture-slides-and-files/) [Harvard 2026 第 0 讲](https://cs50.harvard.edu/x/2026/notes/0/) [Harvard 2026 第 3 讲](https://cs50.harvard.edu/x/2026/notes/3/) [DeNero www 入口](https://www.composingprograms.com/pages/15-control.html)

## 复核

从仓库根目录运行 python docs/content-research/checks/algorithmic-thinking.py。使用标准库循环、组合枚举与精确整数。最少段数另以各段使用次数的逐项枚举交叉核对。

| 对象 | 核对方式与结果 |
| --- | --- |
| 例题 | 贪心 5、1、1、1，表格最优为 4、4。独立枚举的可行数量为 2、4、5、8，最后一段候选成本 4、2、4。 |
| AT-E01 | 精确阈值出现在下标 1。空列表及没有匹配时都返回 −1。 |
| AT-E02 | 比较轨迹到下标 3 停止，共 4 次，后一个 7 未检查。空列表无访问。 |
| AT-E03 | 使用 0 初始化返回 0，用首项取最大返回 −2。 |
| AT-E04 | 整除项为 −3、0、9，计数 3，列表不变。 |
| AT-E05 | 枚举 i<j 得 (0,1) 和 (2,3)，第一对是 (0,1)。 |
| AT-E06 | 贪心 4、2、1，独立枚举的最短长度也是 3。 |
| AT-E07 | 例子贪心 5 段，填表和枚举均为 2，回溯为 6、6。 |
| AT-E08 | 长度 0 到 9 为 0、无解、1、无解、2、1、3、2、4、3。 |
| AT-E09 | 错初值给长度 2、4 的结果 2、3，正确为 1、2。 |
| AT-E10 | 长度 12 取 4、4、4，长度 3 无解时返回 None。 |
| AT-E11 | 总检查 24，段长合格数为 8、5、4，合计 17。 |
| AT-E12 | 四个测试的最优/贪心结果为 (0,0)、(无解,无解)、(2,4)、(3,3)。 |
| 项目 | 三套段长上遍历 0–12，枚举与填表在 39 个条件上逐一相同，每份见证的总长度和段数均自洽。 |

## 待核验与图谱

- 采用的正文来源都实际打开，无待核验条目。
- 必要前置是程序设计基础，正文先给简单的 Python 循环和条件，再引入填表。本节点简报未列直接后续，页面只交代同群分工。未发现需要报告的图谱关系疑点。
