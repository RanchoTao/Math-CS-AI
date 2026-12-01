# 格理论与格算法（lattice-theory）

- 阶段与范围。L5，代数与结构。以线性代数与环上整数运算为先修，处理欧氏点格和小型精确、近似算法。参考 UCSD 讲义明确点格与偏序格的区别。
- 成熟实现与共同核心。Fukshansky 从几何数论讲格基、基本体积、Minkowski 凸体定理、二维约化与距离问题；UCSD CSE 206A 从 Gram–Schmidt 与尺寸约化得到近似最短向量；LLL 原始论文以约化作为有理数多项式分解的工具。Vinod Vaikuntanathan 的 CSC 2414 讲义进一步区分最短与最近向量并给近似 CVP。共同核心是保持格不变而改变基，并用投影、长度和误差说明变化。
- 差异与选择。Fukshansky 的低维几何适合手算证明，UCSD 给带 δ 参数的形式，原论文给具体变换算法，CSC 2414 展示最近平面近似。NIST 只用于说明标准与模带误差学习的关系，课内算例没有把二维结论外推到密码参数或安全性。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [LT-F · Fukshansky, Geometric Number Theory](https://www1.cmc.edu/pages/faculty/lenny/papers/GNT_lecture_notes.pdf) | 2026-11-30 | §1.3 的格基和行列式，Theorem 1.4.2、Problem 1.23，§2.3 的 SVP/CVP 和 Gauss-Lagrange Algorithm |
| [LT-I · UCSD CSE 206A Lecture 1](https://cseweb.ucsd.edu/classes/sp07/cse206a/lec1.pdf) | 2026-11-30 | §1 Introduction 对点格和偏序格的区分 |
| [LT-R · UCSD CSE 206A Basis Reduction](https://cseweb.ucsd.edu/classes/fa21/cse206A-a/LecLLL.pdf) | 2026-11-30 | Gram–Schmidt 分解、Definition 1 与首向量近似界；该文件抬头日期和目录路径不同，页内仅引用讲义题名 |
| [LT-L · Lenstra、Lenstra、Lovász 原论文](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf) | 2026-11-30 | §1 的约化条件、(1.15) 算法和最近整数步骤 |
| [LT-P · Vaikuntanathan, CSC 2414 Lecture 4](https://people.csail.mit.edu/vinodv/COURSES/CSC2414-F11/L4.pdf) | 2026-11-30 | §2 Approximating CVP: Babai’s Nearest Plane Algorithm |
| [LT-N · NIST FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) | 2026-11-30 | 摘要的 ML-KEM 与 Module Learning with Errors |
| [MIT 6-854J Lecture 19 课程资料页](https://ocw.mit.edu/courses/6-854j-advanced-algorithms-fall-2008/resources/lattices/) · [对应讲义](https://ocw.mit.edu/courses/6-854j-advanced-algorithms-fall-2008/0bdb770204c2dabe6e94ea981b8a5784_lattices.pdf) | 2026-11-30 | 核对课程页的格基与 LLL 阅读框架，具体算法采用上述精确定位 |
| [Ben Lynn, The Shortest Vector Problem](https://crypto.stanford.edu/~blynn/haskell/svp.html) | 2026-11-30 | 打开并核对整数投影及 SVP 定义，正文用几何数论讲义和 UCSD 讲义 |

## 待核验

- Yale 教师站的年度综述候选 PDF 本轮访问超时，未纳入引用。另一个用于找最近平面的 Washington 候选 PDF 返回 404，正文采用已核验的 CSC 2414 讲义。 [Yale 候选](https://cs-www.cs.yale.edu/homes/kannan/Papers/annualreviews.pdf) · [Washington 候选](https://sites.math.washington.edu/~rothvoss/599-winter-2023/lattices.pdf)

## 复核

在仓库根目录运行 `python docs/content-research/checks/lattice-theory.py`。对 Gram–Schmidt、距离和基本体积使用整数和有理数；有限半径内的最短点用逆基矩阵界独立枚举。

| 项目 | 结果 |
| --- | --- |
| 主例 | 约化基 ((−1,3),(7,1))，面积 22，最短平方长度 10，半径内独立枚举匹配 |
| LT-E01–E04 | 面积 6、点坐标 (3,1) 与 (1/6,2/3)；子格指数 2；投影系数 7/5、正交分量平方范数 16/5；第二组约化平方长度 5 |
| LT-E05–E08 | 正交 CVP 平方距离 5；最近平面 81/50、精确 61/50；三维通过 LLL；初始 1<11，交换与尺寸约化后 8≥3/2 |
| LT-E09–E12 | 近似因子 4、界 [3,12]；模子格指数 5；凸体比较 36 与 64，长度上界平方 32；15 对系数中两非零最短点平方长度 5 |

## 图谱关系

本轮未发现须报告的疑似错误。欧氏点格及模子格衔接图谱给出的后量子密码，偏序格未混入该路径。
