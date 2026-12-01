# 概率方法（probabilistic-method）

- 阶段与范围。L5，数论与组合。通过指标、一阶矩、修补法、二阶矩、局部引理和条件期望处理有限构造。
- 共同核心。MIT 讲义、Matoušek 与 Vondrák 讲义、华盛顿大学讲义和 McGill 课程都从有限组合对象的取样、期望和存在性出发。先明确基本随机变量，再检查依赖，最后证明对象达到要求。
- 主要差异。Matoušek 与 Vondrák 详细推导删点独立集。Lee 给出割和条件期望。Zhao 系统发展二阶矩及不同局部引理形式。Norin 的课程把这些方法与着色、随机图及高围长示例联系起来。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [PMT-M · Zhao, Probabilistic Methods in Combinatorics](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec_full.pdf) | 2026-11-30 | §1.1 随机染色和并集界，§4.1 Corollary 4.1.7 和 Theorem 4.1.11，§6.1 依赖图及 Theorems 6.1.7、6.1.9 |
| [PMT-V · Matoušek 与 Vondrák, The Probabilistic Method](https://www.cs.cmu.edu/afs/cs.cmu.edu/academic/class/15850-f20/www/handouts/matousek-vondrak-prob-ln.pdf) | 2026-11-30 | §3.1、§3.3 的指标和图划分，§4 Lemma 4.0.2、§4.1 Independent Sets 的逐边删点论证 |
| [PMT-U · Lee, CSE 525 Lecture 1](https://homes.cs.washington.edu/~jrl/teaching/cse525sp19/notes/lecture1.pdf) | 2026-11-30 | Linearity of expectation，Tool 2.1、图割例和 The method of conditional expectation |
| [PMT-G · Norin, MATH 594](https://www.math.mcgill.ca/snorin/math594W21.html) | 2026-11-30 | Lecture notes 1 月 18、25、27 日及 2 月 15 日的题录，Topics 第 1–5 条 |

## 待核验

- McGill 的 1 月 25 日、27 日手写讲义超过网页读取的大小上限，未能核对正文。课程目录用于核对主题和讲次，具体公式已在 [PMT-V] 与 [PMT-M] 定位。 [1 月 25 日讲义](https://www.math.mcgill.ca/snorin/math594w21/Lecture5.pdf) · [1 月 27 日讲义](https://www.math.mcgill.ca/snorin/math594w21/Lecture6.pdf)

## 复核

运行 `python docs/content-research/checks/probabilistic-method.py`。脚本用有理数和有限枚举验证主例和 12 题，并分别用条件下的补全枚举和游程计数核对割与环染色。仅涉及常数 e 的两项用浮点复算到六位小数。

| 项目 | 结果 |
| --- | --- |
| 主例 | 枚举给期望 7、7/2，独立集存在界 4；给定取样余 {2,5,8,12} |
| PMT-E01–E04 | 二染色成功下界 3/8；最大割 4；加权固定点期望 15/4；条件期望终值 4 |
| PMT-E05–E08 | 取样最优 p=5/12；五点路径 Markov 上界 1/2、精确 9/32；两三角形下界 1/5、精确 7/32；零和二值例等号 |
| PMT-E09–E12 | 环的局部引理参数约 0.552151；两两独立例三重交集 1/9；三星避免概率下界 128/375；六环合格数 20 |

## 图谱关系

必要前置为概率论和组合数学，暂无直接后续。同群应用只作学习路径参考。本轮未发现须报告的疑似错误。
