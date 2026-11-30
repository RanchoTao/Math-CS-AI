# 辛几何

核验日期为 2026-12-01（JST）。

## 成熟实现

- Cannas da Silva 的教材将余切丛、Lagrangian 图像、局部标准型和 Hamilton 运动相连。核对 Lecture 2 的典范形式、Proposition 2.1，§3.2 Definition 3.3 与 Proposition 3.4，§7.2 Theorems 7.2–7.3 与 Moser equation，以及 Lecture 18 Definition 18.1、保辛等式和 Hamilton equations。[ETH 作者版教材](https://people.math.ethz.ch/~acannas/Papers/lsg.pdf)
- Meinrenken 的课程强调形式线性代数及同调障碍。核对 Definitions 2.1、3.1，§4.1 Proposition 4.1、Corollary 4.6 和 §5.3 Theorem 5.10。Moser 推导采用 Cannas da Silva 的时间流与收缩号约定，从拉回时间导数直接核对负号。[Toronto 讲义](https://www.math.utoronto.ca/mein/teaching/LectureNotes/symplectic.pdf)
- Utrecht 的 Floer 讲义由时间一映射的不动点转入周期轨道和环路泛函。核对 §1 Eqs. (4)–(8) 与临界点计算。[Floer Homology: Lecture 1](https://webspace.science.uu.nl/~crain101/Floer/fl1.pdf)

共同核心包括保辛流、形式的局部结构和 Hamilton 向量场。Cannas da Silva 详推拉回与局部变形，Meinrenken 强调线性化和全局闭形式的障碍，Utrecht 讲义进一步用作用量解释周期解。页面固定 ι_(X_H)ω=dH 及 {F,H}=dF(X_H)。

待核验候选是 Salamon Floer 讲义的 ETH 历史链接，返回 404，其 Toronto 版本文本提取出现乱码，故由已核对正文的 Utrecht 讲义支持 Floer 边界内容。另打开 ETH Handbook 和两个 Wendl 版本用于线索比较。未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/symplectic-geometry.py` 使用标准库。主例四分之一周期为 (1,−2)、能量 2；SY-E01 行列式样点；SY-E02 体积乘子 1、辛块乘子 2 和 1/2；SY-E03 拉回 −1；SY-E04 动量 4、6 且混合导差零；SY-E05 得 4、3/2、6；SY-E06 得 −10；SY-E07 得 3、0、6；SY-E08 校验收缩号；SY-E09 正根 1/2；SY-E10 积分 2、6；SY-E11 −2π；SY-E12 核对时间一矩阵为恒等。
