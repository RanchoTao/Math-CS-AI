# 表示论（representation-theory）

- 阶段与范围。L5，代数与结构。以有限群的复表示为主，由矩阵关系、平均、正交和迹完成分解。
- 共同核心。Etingof 等、Teleman、Rezk 与 Ohio State 的课程均从群作用和不变子空间进入完全可约性、Schur 引理及特征标。共同的计算是按群元素或带类大小的共轭类内积求重数。
- 主要差异。Etingof 等用群代数和平均投影构造分解；Teleman 细化交织和域的影响；Rezk 在有限群内给简明演算；Ohio State 的安排从几个等价构造延伸到 Lie 代数。D₄ 的置换分解、矩阵和练习由本页构造。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [RPT-E · Introduction to Representation Theory](https://ocw.mit.edu/courses/18-712-introduction-to-representation-theory-fall-2010/24d8b3fa2ce48e48ee6c2d8d5e3562f6_MIT18_712F10_replect.pdf) | 2026-11-30 | 第 3 章定义，§3.1 Theorem 3.1 与 Proposition 3.2，§3.2–3.3 的迹与张量，§3.5 Theorem 3.8，§3.8–3.9 的表及重数，§4.8 的限制和诱导 |
| [RPT-T · Teleman, Representation Theory](https://math.berkeley.edu/~teleman/math/RepThry.pdf) | 2026-11-30 | §2 Definitions 2.10、2.14；§4 Theorem 4.1、Corollary 4.2 与 Theorem 4.10 |
| [RPT-R · Rezk, A short course on finite group representations](https://rezk.web.illinois.edu/Finite%20Group%20Reps/short-course-finite-group-representations.html) | 2026-11-30 | 讲次 4–5、8–11、14–16、21、23、27 与 29 的题录 |
| [RPT-N · Rezk 课程讲义](https://rezk.web.illinois.edu/Finite%20Group%20Reps/notes-on-finite-group-reps.pdf) | 2026-11-30 | §4 不变子空间和不可约定义、§19–20 的正交证明、§21 正则表示及重数 |
| [RPT-G · Ohio State, Representation Theory: Lecture Notes](https://people.math.osu.edu/gautam.42/Sp24/RT/notes.html) | 2026-11-30 | Lecture 01–04 的题录与课程后半对 Lie 代数的安排 |
| [MIT 18.712 第 3 章单独 PDF](https://ocw.mit.edu/courses/18-712-introduction-to-representation-theory-fall-2010/0abca81c8a50d3d529fa0fc3d3e5319a_MIT18_712F10_ch3.pdf) | 2026-11-30 | 复核平均投影、定理号、特征标表与张量积重数 |
| [Dotsenko, Group Representations I](https://irma.math.unistra.fr/~dotsenko/teaching/MA3416-1415.html) | 2026-11-30 | Learning outcomes，讲次 15、17 的投影及忠实性主题 |

## 待核验

- Rezk 的三份单独幻灯片抽取不到正文，复试有超时或站点验证页，定义和证明用完整讲义。 [Schur 幻灯片](https://rezk.web.illinois.edu/Finite%20Group%20Reps/Schur%20s%20Lemma.pdf) · [特征标幻灯片](https://rezk.web.illinois.edu/Finite%20Group%20Reps/Character%20of%20a%20Representation.pdf) · [正则表示幻灯片](https://rezk.web.illinois.edu/Finite%20Group%20Reps/Regular%20Representation.pdf)
- Ohio State 的手写单页打开后没有可读文本，本页依据 [RPT-G] 的目录定位主题，具体结论使用其他讲义。 [Lecture 01](https://people.math.osu.edu/gautam.42/Sp24/RT/Notes/RT01.pdf) · [Lecture 03](https://people.math.osu.edu/gautam.42/Sp24/RT/Notes/RT03.pdf) · [Lecture 04](https://people.math.osu.edu/gautam.42/Sp24/RT/Notes/RT04.pdf)

## 复核

运行 `python docs/content-research/checks/representation-theory.py`。逐个列举 D₄ 的元素与共轭类，计算置换迹、矩阵迹和正交矩阵。一次性符号用整数或有理数计算，三次单位根按浮点容差复核，F₃ 上枚举全部候选补线。

| 项目 | 结果 |
| --- | --- |
| 主例 | 类大小 (1,1,2,2,2)，置换迹 (4,0,0,2,0)，二维行 (2,−2,0,0,0) 范数平方 1 |
| RPT-E01–E04 | C₆ 核平凡，三次迹 0；C₃ 两次迹 −1；平均投影核 span((1,−1))；F₃ 上无不变补 |
| RPT-E05–E08 | 二维交织只有标量；测试特征标有两个成分；正则重数 (1,1,1,1,2)；陪集迹 (2,2,2,0,0) |
| RPT-E09–E12 | 张量积四个一维成分；复共轭改变 C₄ 的错误内积；循环算子特征值 (4,0,2,2)；最后一个核有 4 元素 |

## 图谱关系

必要前置为抽象代数 I：群论和线性代数，直接后续为 Langlands 纲领与几何深度学习。本轮未发现须报告的疑似错误。
