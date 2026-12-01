# 数据可视化｜data-visualization

## 来源

以下一手内容和位置均于 2026-11-30（JST）实际打开并核对。三套教学实现为 Munzner 的教材与课程、华盛顿大学的互动课程材料，以及 Wilke 的开放教材。

| 实现 | 已打开来源与侧重 |
| --- | --- |
| [DVM] Tamara Munzner《Visualization Analysis and Design》 | [作者教材目录](https://www.cs.ubc.ca/~tmm/vadbook/)、[UBC CPSC 436V 课程页](https://www.students.cs.ubc.ca/~cs-436v/21Jan/)、[Task Abstraction 讲义](https://www.cs.ubc.ca/~tmm/courses/436V-20/slides/tasks-4x4.pdf)与 [CPSC 436V 复习讲义](https://www.cs.ubc.ca/~tmm/courses/436V-20/slides/midterm-review-4x4.pdf)。先把领域问题转成数据和任务，再说明标记、通道以及多视图和交互选择。 |
| [DVU] University of Washington Visualization Curriculum | [课程目录](https://idl.uw.edu/visualization-curriculum/)、[数据类型、标记与通道](https://idl.uw.edu/visualization-curriculum/altair-marks-encoding/)、[数据变换](https://idl.uw.edu/visualization-curriculum/altair-data-transformation/)、[比例尺、轴和图例](https://idl.uw.edu/visualization-curriculum/altair-scales-axes-legends/)、[多视图](https://idl.uw.edu/visualization-curriculum/altair-view-composition/)和[交互](https://idl.uw.edu/visualization-curriculum/altair-interaction/)。用可运行笔记本串起字段类型、汇总、编码与选择，分别演示高亮和过滤。 |
| [DVW] Claus O. Wilke《Fundamentals of Data Visualization》 | [作者站点](https://clauswilke.com/dataviz/)、[第 4 章颜色](https://clauswilke.com/dataviz/color-basics.html)、[第 16 章不确定性](https://clauswilke.com/dataviz/visualizing-uncertainty.html)、[第 17 章比例编码](https://clauswilke.com/dataviz/proportional-ink.html)。按图形所承担的任务比较位置、长度、面积、颜色及区间的读法。 |

共同核心是先说清要回答的任务及数据，再选择标记和通道，并核对比例尺和汇总。Munzner 侧重抽象与验证层次，UW 侧重可实现的变换和交互，Wilke 侧重视觉误读的对照。本文把这些做法约束在单个读图任务、简单多视图和基本选择状态。

## 出处核对

- “标记与视觉通道”核对 [DVU] Data Types, Graphical Marks, and Visual Encoding Channels 的开头及 Encoding Channels。条形、点和线是元素，位置、形状与大小是可绑定字段的通道。数据及任务的读法同时对照 [DVM] 第 2、3、5 章及 Task Abstraction 讲义中 Abstraction: Data & task 和 Task abstraction: Actions and targets。
- “比例尺、定义域和输出范围”核对 [DVU] Scales, Axes, and Legends 的 Configuring Scales and Axes 节。例子明确说明数值域与像素范围之间的映射。本文把正向线性尺度写作仿射式，并直接提供反算题。
- “线性柱图的基线”、透过长度读数量的误区、完整比值偏差证明和例子的出处是 [DVW] §17.1 Figures 17.1–17.2 及其后关于点位置与参考差值的对照。来源提供读法，式中参数约定与 92、108 的数值均为本页编写。面积一题另对照 §17.3。
- “联动高亮与交叉过滤”及自动改总数的误区核对 [DVU] Interaction 的 Brushing & Linking, Revisited 和 Cross-Filtering。前者可用条件编码改变外观，后者可用相同选择作过滤条件。题内将清空选择和显式空区间赋予不同语义。
- 独立尺度误区核对 [DVU] Multi-View Composition 的 Facet，原文展示独立域与共同域的差别。区间误区核对 [DVW] §16.2、Figure 16.7 后对误差棒重叠的警告。DV-E07 的数据为合成数据。
- [DVU] Data Transformation 的 Histograms、Aggregate 两处分别核对先分箱再计数以及分组汇总生成新表。题内不等宽分箱以面积归一化，文档示例中的等宽计数仅作为入门对照。配色阅读定位在 [DVW] §4.1–§4.2。对照任务与验证层次定位在 [DVM] 第 4 章，DV-E11 的配对数字与复验流程为本页编写。

## 复核

运行 `python -X utf8 docs/content-research/checks/data-visualization.py`。位置、比例、直方图密度使用有理数核对。区间、联动、缺失、排序和明度的任务数据按明示规则检查。

| 项目 | 复核结果 |
| --- | --- |
| 主讲 | 两个轴域的柱长为 184、216 和 72、168。比值 27/23 与 7/3，差 80/69。两图分别用像素差 32、96 和各自的尺度反算，均得原值差 16。 |
| DV-E01 | 调换数字标识后，类别与两个日期对应的时长不变，合计 20 秒。 |
| DV-E02 | 值 25 对应像素 75。位置 150 在两种定义域中分别对应 50 与 200/3。 |
| DV-E03 | 三圆半径为 4、6、8，面积比 4:9:16。线性给半径时面积比 16:81:256。 |
| DV-E04 | 分层比例分别为 90%、80% 和 50%、40%。各自合并 A=54%、B=76%，共同等权 A=70%、B=60%。 |
| DV-E05 | 每箱计数 2、3、3，宽度 2、3、4，相对密度 1/8、1/8、3/32。面积依次为 1/4、3/8、3/8，合计 1。 |
| DV-E06 | 明度严格按 90、65、40 递减。移除颜色后，题设的两种线型和点形仍各不相同。 |
| DV-E07 | 区间宽度 6、4，重叠 [15,18]，点估计差 2。该计算只核对图中位置和标注。 |
| DV-E08 | 已观测三天均值为 9，误将缺失补零时为 27/4。周二缺失和周三零值的索引可区分。 |
| DV-E09 | 窗口 [1,3) 选中 a、b、c，分组的数量与和为 A=(1,20)、B=(2,10)。清空保留五条，空区间保留零条，翻转输入不会改变分组值。 |
| DV-E10 | 独立轴都把各自两个值放到 0、100。共轴时是 5、10 和 50、100，数据差为 2 和 20。 |
| DV-E11 | 配对用时差 4、7、3、7 秒，中位数 5.5。准确率均为 3/4。仅复算题设的合成记录。 |
| DV-E12 | A、B、D 聚合比例为 4/6、2/4、1/2，位置 80、60、60。并列的 B 先于 D，C 输出为缺失，逆序输入得到相同输出。 |
| 项目 | 选中 a、b、c 后高亮仍保留五条，过滤的分组计数为 1、2。清空后恢复 A=3、B=2。 |

## 待解决

- 页面无待核验条目。UW 的[旧入口](https://uwdata.github.io/visualization-curriculum/)实际重定向到已核对的课程目录，正文使用规范地址。
- 未发现图谱疑点。数理统计对应比例、分布和统计区间，人机交互对应任务、交互状态和评价。可视分析保留为后续节点，正文没有借用更复杂的分析工作流。
