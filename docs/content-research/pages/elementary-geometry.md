# 初等几何审核记录

页面为 `content/pages/elementary-geometry.json`，采用标准 v2，状态为 `draft`。本轮于 2026-11-29（东京）打开一手来源并核对正文和章节。下列七个入页 URL 均取得 HTTPS 200，CIMT 练习册的实际 PDF 另经 `pdftotext` 展开核对标题和段落。

## 来源

- EG1，OpenStax《Contemporary Mathematics》10.3。核对 Identifying Triangles 的内角和、Congruence（Example 10.17）、The Congruence Theorems 的 SSS、SAS，以及 Similarity（Example 10.20）和相似的测量应用。 [10.3 Triangles](https://openstax.org/books/contemporary-mathematics/pages/10-3-triangles)
- EG2，同书第 10 章 Key Concepts。核对 10.2 角、平行线与截线，10.4 多边形的边界与圆周长，10.6 面积公式，10.7 直棱柱的体积和表面积。 [Chapter 10 Key Concepts](https://openstax.org/books/contemporary-mathematics/pages/10-key-concepts)
- EG3，Illustrative Mathematics 7 年级课程。核对 Unit 1 Scale Drawings、Unit 3 Measuring Circles、Unit 7 Angles, Triangles, and Prisms。Unit 7 把试作三角形与直棱柱的面、截面、面积及体积放在同一单元。 [Grade 7 Narrative](https://im.kendallhunt.com/MS/teachers/2/narrative.html)
- EG4，Illustrative Mathematics 8 年级课程。核对 Unit 1 Rigid Transformations and Congruence、Unit 2 Dilations, Similarity, and Introducing Slope 与 Unit 8 Pythagorean Theorem and Irrational Numbers。Unit 8 的 Lesson 11 对应坐标平面两点间距离。 [Grade 8 Narrative](https://im.kendallhunt.com/MS/teachers/3/narrative.html)
- EG5，Illustrative Mathematics Grade 8 Unit 8 Lesson 7。核对 7.2 Adding Up Areas 中两种面积分割、Lesson 7 Summary 的斜线段方格图，以及 Glossary Entries 中的 hypotenuse。 [A Proof of the Pythagorean Theorem](https://im.kendallhunt.com/MS/students/3/8/7/index.html)
- EG6，CIMT Mathematics Enhancement Programme Year 7 交互教程目录。核对 3.4 Coordinates、5.1–5.6 Angles、9.1–9.5 Areas & Perimeters、19.1–19.3 Scale Drawing 和 22.1–22.3、22.6 的体积条目。 [Year 7 Interactive Tutorials](https://cimt.org.uk/projects/mepres/book7/book7int.htm)
- EG7，CIMT MEP Year 8 Practice Book A。核对 3.1 Pythagoras’ Theorem、3.2 Calculating the Length of the Hypotenuse 的矩形对角线例及 3.5 Constructions and Angles 的逆向判断。 [Unit 3 练习册 PDF](https://cimt.org.uk/projects/mepres/book8/bk8_3.pdf)

另打开了 OpenStax 的第 10 章入口、面积和立体章节，确认教材把平面测量、立体测量、直角三角形的计算列为相邻部分。 [第 10 章入口](https://openstax.org/books/contemporary-mathematics/pages/10-introduction) · [10.6 Area](https://openstax.org/books/contemporary-mathematics/pages/10-6-area) · [10.7 Volume and Surface Area](https://openstax.org/books/contemporary-mathematics/pages/10-7-volume-and-surface-area)

另打开了 CIMT 的 Year 8 交互教程目录，以及同机构 Year 7 目录和 Year 8 练习册的 `www` 地址。目录部分活动依赖旧浏览器技术，本页的必做步骤只需要纸笔与已核对的网页正文。 [Year 8 交互教程目录](https://www.cimt.org.uk/projects/mepres/book8/book8int.htm) · [Year 7 目录 www 入口](https://www.cimt.org.uk/projects/mepres/book7/book7int.htm) · [Year 8 PDF www 入口](https://www.cimt.org.uk/projects/mepres/book8/bk8_3.pdf)

### 三套实施体系的共同核心和差异

- OpenStax 按量的类型组织教材，从点、线与角进入三角形、周长、面积和空间测量，同时附有与几何相邻的三角函数内容。
- Illustrative Mathematics 用画图、比例尺和变换组织活动。7 年级通过作图比较哪些条件确定三角形，8 年级从全等与相似通往斜率，再用拼图、方格和直角三角形的例子解释勾股关系。
- CIMT 把内容分散在可逐项练习的测角、图形面积、比例图和直棱柱教程中，另在 Year 8 练习册用单元集中训练勾股正向计算与逆向判断。

三套体系重复使用图与测量量之间的对应，并分别处理角与边、直角三角形的缺边、平面面积和立体体积。本页把这部分收在同一条任务线上。全等和相似判据以 OpenStax 与 IM 的明确阐述为主，坐标只保留格点距离及斜率，避免提前讲直线和圆的方程。

## 出处核对

| 教学部分 | 原文定位与核对结果 |
| --- | --- |
| 直觉 | 来自 EG5 7.2 的同面积拼图思想。房间和剪纸的叙述由本项目编写。 |
| 定义「三角形全等」 | EG1 10.3 的 Congruence（含 Example 10.17）以等角和等边说明可重合。EG4 Unit 1 的刚体变换补充反射和朝向。 |
| 定义「三角形相似」 | EG1 10.3 的 Similarity（含 Example 10.20）比较等角和对应边比例。本页明确固定顶点对应及缩放方向。 |
| 定义「斜边」 | EG5 Grade 8 Unit 8 Lesson 7 的 Glossary Entries: hypotenuse 定义它正对直角且是最长边。 |
| 推导「比较两种排法的空地面积」 | EG5 7.2 Adding Up Areas 与 Lesson 7 Summary 用两只边长相同的大正方形比较小正方形面积。本文把两个长方形各切一刀，并补写斜放四边形的直角论证。 |
| 例子「在方格图上量出一条斜线」 | EG5 Lesson 7 Summary 从横竖格数建立直角三角形，来源例的两直角边为 24、7。页内坐标、5+5 复核与折线路程比较由本项目编写。 |
| 误区 1 | EG1 10.3 的 Congruence、Similarity 支持区分等角与等长，二倍缩放反例为自编。 |
| 误区 2 | EG7 3.1 Pythagoras’ Theorem 先识别直角和斜边，3.5 Constructions and Angles 再依据三边检验直角。 |
| 误区 3、4 | 自编单位方格反例和示意图读数说明。用边长三倍覆盖九格的精确计数核对面积反例。 |

## 复核

在仓库根目录运行 `python docs/content-research/checks/elementary-geometry.py`。用 Python 整数、`fractions.Fraction`、`math.isqrt`、坐标面积计算和逐项枚举交叉核对，保留根式及 π 的符号，不引入浮点舍入。脚本所有断言通过。证明题另按原条件逐步复核。

| 部分 | 独立复算和结果 |
| --- | --- |
| 推导 | 复查两个边长 a+b 的框可各拆出同样四个三角形。中部各边为 c，每个角和两块锐角组成平角。另取 a=5、b=8 验坐标实例，用鞋带公式验得余部面积 89，四条边的平方均为 89，相邻边点积为零，四块面积 80 和外框面积 169 一致。此数值只是一般证明的抽查。 |
| 例子 | 检查位移 8、6 给出长度平方 100，直线距离 10、横竖路程 14。中点 (1,5) 的两段长度平方都为 25，且各坐标为端点平均。 |
| EG-E01 | 逐次从 180° 扣除相邻角，四角 127°、53°、127°、53°，和为 360°。 |
| EG-E02 | 48°+67°=115°，内角 65°，延长边处外角 115°；内错角来自两条不同的截线。 |
| EG-E03 | 枚举每个可能整数并检验三角不等式，可行 5–17 cm，共 13 个；4 和 18 均退化。 |
| EG-E04 | 核对顶点对应 A↔D、B↔E、C↔F，已知两边的共同端点只有 B、E，61° 是夹角，故 SAS 给出 AC↔DF。 |
| EG-E05 | 精确分数得到缩放 3/2、新边 21/2 cm、新周长 33 cm、面积 63 cm²，面积比例 9/4。 |
| EG-E06 | 两影比例 7/2，旗杆高 21/5 m，对应高除以影长都为 2/3。 |
| EG-E07 | 9²+40²=1681=41²，另有 42²=1764，第二个三角形无法有直角。 |
| EG-E08 | 用六个边界格点独立做鞋带面积得 106 m²，六边长依次 14、5、5、4、9、9 m，总计 46 m。 |
| EG-E09 | 分别跟踪 π 的系数，面积 33π dm²，外缘加孔缘为 22π dm。 |
| EG-E10 | AB²=52，斜率 2/3，BC 的增量恰为 AB 的一半，且 ABC 坐标面积为零。BD 横增量为零、纵增量非零。 |
| EG-E11 | 底面面积 24 cm²，五面面积 24、24、66、88、110 cm²，总表面积 312 cm²。按 11 个单位厚度叠加得体积 264 cm³。 |
| EG-E12 | 枚举八顶点两两距离平方，最大 269，底面对角线为 13 cm；16²<269<17²。最大值的普遍上界由各方向的差距分别受盒边限制推出。 |

## 待解决

- 页面没有标为待核验的来源。CIMT 的 `www` 请求与部分尝试曾返回 403 或 TLS 握手失败，实际收录的是 `cimt.org.uk` 上已成功下载并复核正文的两个地址。早期 Plymouth 主机名的备选 URL 没有收录。
- 图谱把「解析几何」列为本节点的核心主题提示，同时单列 L1 解析几何为直接后续。按教学内容分工，L0 的坐标部分限于格点、距离和斜率，曲线与方程留给后续；未发现必要前置或后续边错误。目录与图谱字段由批次登记步骤处理。
- M1–M5 的作者核对见上，M6 的维护者抽查待完成。
