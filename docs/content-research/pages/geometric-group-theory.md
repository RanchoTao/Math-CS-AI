# 几何群论（geometric-group-theory）

- 范围。L6，几何与拓扑。Cayley 图、字度量、拟等距、增长、群作用与双曲边界。
- 共同核心。三个实现都用 Cayley 图与群作用联结生成元和几何，并用拟等距描述远尺度。典型例为自由树、整数格和双曲空间。
- 主要差异。Löh 用较多示例给出增长及双曲的准则，Mineh 的前两讲从表示和度量进入轨道映射，Bowditch 给双曲边界及基本样例。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [GT-L · Löh 教师讲义](https://loeh.app.uni-regensburg.de/teaching/ggt_ss22/lecture_notes.pdf) | 2026-12-01 | Definition 2.2.1、Example 2.2.2；§5.1、Corollary 5.2.6；Definitions 6.2.1–6.2.2、Example 6.2.3、Corollary 6.2.13 |
| [GT-M · Mineh Lecture 1](https://lawk-mineh.github.io//files/course/Lecture_1.pdf) | 2026-12-01 | Definition 1.4、Definitions 1.11–1.13、Definition 1.18 与 Lemma 1.23 |
| [GT-A · Mineh Lecture 2](https://lawk-mineh.github.io//files/course/Lecture_2.pdf) | 2026-12-01 | Proposition 1.8 条件、轨道映射及几何路径分段 |
| [GT-B · Bowditch 作者讲义](https://bhbowditch.com/papers/bhb-ggtcourse.pdf) | 2026-12-01 | §6.11.3 Boundaries 的 (B1)–(B4) |

## 待核验

- [Warwick 2025 课程页](https://warwick.ac.uk/fac/sci/maths/people/staff/karen_vogtmann/lectures/ggt_2025/) 可读，Part 2 和 Part 3 的候选 PDF 超过解析大小，未列为正文来源。
- [Ollivier 的候选讲义](https://www.yann-ollivier.org/maths/primer.php) 遇到重定向循环，未引用。

## 复核

运行 `python docs/content-research/checks/geometric-group-theory.py`。用广度优先、自由字约化、精确分数与距离检查复算。有限输出用于复核计算，无界性质以页内证明为准。

| 项目 | 结果 |
| --- | --- |
| 主例 | 相同两整数在两套字度量的距离 11 和 4，尺度 1 和 4 |
| GT-E01–E04 | 循环图直径 3；球计数 5 和 13；约化字 abbA；右平移的共轭不是生成元 |
| GT-E05–E08 | 自由群球大小 187，方格球大小 25；两尺度 2、3；轨道覆盖半径 5/2 |
| GT-E09–E12 | 一点作用塌缩；方格外角厚度 k；三脚架腿 1、1、3；边界方向的有限前缀与分析证明 |

## 图谱关系

必要前置为抽象代数 I：群论和点集拓扑。暂无直接后续。本轮未发现须报告的疑似错误。
