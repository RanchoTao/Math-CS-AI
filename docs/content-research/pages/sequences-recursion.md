# 数列与递推 审核记录

页面 `content/pages/sequences-recursion.json`，标准 v2，状态为 `draft`。核验日期为 2026-11-29（东京）。

## 来源

- [SR1] OpenStax《College Algebra 2e》§9.1。核对 Sequence、Writing the Terms of a Sequence Defined by an Explicit Formula、Recursive Formula 及递推例 5、6，确认下标和一项或两项初值的约定。https://openstax.org/books/college-algebra-2e/pages/9-1-sequences-and-their-notations
- [SR2] OpenStax《College Algebra 2e》§9.2。核对 Recursive Formula for an Arithmetic Sequence、Explicit Formula for an Arithmetic Sequence。https://openstax.org/books/college-algebra-2e/pages/9-2-arithmetic-sequences
- [SR3] OpenStax《College Algebra 2e》§9.4。核对 Using Summation Notation、Using the Formula for Arithmetic Series 及 Using the Formula for Geometric Series 的有限项部分。https://openstax.org/books/college-algebra-2e/pages/9-4-series-and-their-notations
- [SR4] 滑铁卢大学 CEMC《Lesson 3: Geometric Sequences》。核对 The General Term、例 5、6 和 Summary of Arithmetic and Geometric Sequences 的 Description、Recursion Formula、General Term 三行。https://courseware.cemc.uwaterloo.ca/45/assignments/1216/2
- [SR5] Oscar Levin《Discrete Mathematics: An Open Introduction》第 4 版 §4.1。核对 §4.1.2 Sequences and Formulas、书中用一般下标检验递推再回查初值的做法。https://discrete.openmathbooks.org/dmoi4/sec_seq_intro.html
- [SR6] Levin 第 4 版 §4.2。核对 §4.2.2 Arithmetic Sequences 与 §4.2.3 Geometric Sequences 的固定差和固定倍数。https://discrete.openmathbooks.org/dmoi4/sec_seq-growth.html

三套实现是 OpenStax 的代数教材、滑铁卢大学 CEMC 的中学课程和 Levin 的离散数学教材。共同核心是整数下标、递推与通项之间的转换、用相邻项之差或比描述增长，以及有限项求和。OpenStax §9 先介绍记号再按关系分类，CEMC 从逐期应用引出公比并列两种模型，Levin 通过生成规则和增长方式衔接数学论证。正文只取共同的入门核心，有限前缀反例和题目数据均为本项目编写。

本轮也打开了以下补充来源，用于交叉核对和确定边界。

- OpenStax §9.3 Geometric Sequences，核对用乘法定义后项，以及相除判断公比的分母条件。https://openstax.org/books/college-algebra-2e/pages/9-3-geometric-sequences
- CEMC 课程目标 PDF 第 13 页，核对该单元第 2–6 课的顺序、递推公式及有限求和目标。https://cemc.uwaterloo.ca/sites/default/files/documents/2024/AllLessonsWithGoals.pdf
- Levin 第 4 版作者入口、第 4 章目录和 §4.4。核对版本、节编号和有限等比和在 §4.4 的位置。https://discrete.openmathbooks.org/dmoi4.html · https://discrete.openmathbooks.org/dmoi4/ch_sequences.html · https://discrete.openmathbooks.org/dmoi4/sec_seq-exponential.html
- CEMC `/45/assignments/1216/5` 返回同一课标题的较长内容，选用已核对的 `/2`。https://courseware.cemc.uwaterloo.ca/45/assignments/1216/5

## 出处核对

- 定义「数列」对应 [SR1] §9.1 的 Sequence。原书以正整数为主，页面保留首项为 `a₁` 的默认记法，并按 [SR5] §4.1 中从 `a₀` 开始的实例说明可以平移下标。
- 定义「递推关系与初值」对应 [SR1] §9.1 的 Recursive Formula 与紧随其后的问答。原文区分只依赖前一项和依赖前两项所需的初值数量，页面将规则限定为每步已有足够项且结果唯一。
- 定义「等差数列与等比数列」对应 [SR4] 第 3 课末的 Summary of Arithmetic and Geometric Sequences 表。表中两条递推均从第 2 项起算。页面把等比陈述限定于首项、公比非零，以保证相邻项相除有定义。
- 推导「等差数列倒序配对求和」对应 [SR3] §9.4 Using the Formula for Arithmetic Series。核对正序、倒序、同列相加与除以二的次序，并补出一般位置的配对恒等式。奇数项数时中项在两行各出现一次。
- 例子「固定增量与固定比例何时交叉」使用 [SR4] 第 3 课末对照表的递推式和通项。两种寄件柜的数值、比较任务和逐项校验由本项目编写。
- 误区一对应 [SR2] §9.2 Explicit Formula for an Arithmetic Sequence 中的 `n−1`。误区二对应 [SR1] §9.1 Recursive Formula 对初值的要求。误区三由 SR-E10 的两条规则反证。误区四对应 [SR3] §9.4 Using Summation Notation 和有限等差和。误区中的数值反例为本项目编写。

## 复核

在仓库根目录运行 `python docs/content-research/checks/sequences-recursion.py`。脚本逐项输出例子与练习，用整数与 `fractions.Fraction` 精确比较，已通过。有限范围测试用于交叉验证通项和证明中的数值，文中仍给出一般的代数推导。

| 对象 | 复核方式与结果 |
| --- | --- |
| 例子 | 独立从初值更新得到 `(28,16)、(35,24)、(42,36)、(49,54)`。乙减甲为 `−12、−11、−6、5`，首次严格超过在第 4 天。 |
| 等差和推导及误区 | 核对首项、公差各取 `−3` 到 `3`、项数取 `1` 到 `20` 的 980 组，所有反序配对都等于首末之和。误区数值分别核到第三项 `18`、两组第二项 `3、9`、三期合计 `18`。 |
| SR-E01 | 分别用从 0 起和从 1 起的公式计算，前四项均为 `−2、1、10、25`。 |
| SR-E02 | 模拟二阶递推获新项 `13、11、37、59`，第二初值改为 `0` 时第三项为 `14`。 |
| SR-E03 | 精确解得公差 `−4`、首项 `27`、第 7、8 项 `3、−1`，第 4、9 项回代得 `15、−5`。 |
| SR-E04 | 甲全差为 `−3`，最早两比为 `2/3、1/2`；乙全比为 `−1/3`，最早两差为 `−72、24`；丙的差为 `1、2、3`，最早两比为 `3/2、5/3`。 |
| SR-E05 | 公比 `−5/2`，首项 `8`，再生的五项 `8、−20、50、−125、625/2`。 |
| SR-E06 | 逐排列值并正倒序配对，末排 `74`，每对 `100`，两行 `1700`，总量 `850`。 |
| SR-E07 | 逐项乘公比，并将直接加总与有限公式比较。五项依次为 `48、36、27、81/4、243/16`，和为 `2343/16`；公比 1 时为 `240`。 |
| SR-E08 | 甲第 3、4 项为 `30、36`，绝对、相对变化为 `6、1/5`；乙为 `32、128/3`，绝对、相对变化为 `32/3、1/3`。 |
| SR-E09 | 比较逐项累加与通项的前 100 项，初值 `1`、第五项 `81`，一般验证通过文中的多项式差恒等式。 |
| SR-E10 | 附加因子在前四点全为零，第五点为 `24`，两式第五项为 `16、40`。 |
| SR-E11 | 代数推导要求 `d²=0`。对正整数中项 `1` 到 `20` 所允许的整数公差交叉验证，只有公差 `0` 的三项有相同比值。反例 `(3,6)` 的公差、公比分别为 `3、2`。 |
| SR-E12 | 逐期算得甲的累计 `35、75、120、170、225` 和乙的累计 `20、50、95、325/2、1055/4`，末期用有限和式交叉核对。严格交叉在单周第 `4` 周和累计第 `5` 周。 |

## 待解决

- 入页六条来源均能打开正文，页面无待核验来源。CEMC 的 `1216/0`、`1216/4` 本轮未返回可读讲义，`1216/1` 转到登录页，这三条未入页。课程范围同时以官方目标 PDF 和已核验的第 3 课核对。https://courseware.cemc.uwaterloo.ca/45/assignments/1216/0 · https://courseware.cemc.uwaterloo.ca/45/assignments/1216/1 · https://courseware.cemc.uwaterloo.ca/45/assignments/1216/4
- 入门自检限于初等代数。教学不使用极限、无限级数、渐近记号、形式化归纳或编程递归。未发现需报告的图谱疑点。
- 页面保持 `draft`，待维护者抽查后再决定发布状态。
