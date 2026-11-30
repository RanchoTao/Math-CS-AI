# 算子理论

核验日期为 2026-12-01（JST）。

## 成熟实现

- Nonnenmacher 的 Paris-Saclay 讲义从闭算子、伴随定义域到预解、谱和乘法模型。核对 §2.1.1 Example 2.1.8、§2.2.2–§2.2.3 Definition 2.2.10、Example 2.2.14，§4.1 Definition 4.1.1、Lemma 4.1.4、Propositions 4.1.5、4.1.8，§4.2.3 Proposition 4.2.14 与 Example 4.2.18，§5.3 Theorem 5.3.4，§5.5 Proposition 5.5.1、§6.1。[Paris-Saclay 原讲义](https://www.imo.universite-paris-saclay.fr/~stephane.nonnenmacher/enseign/Spectral%20Theory%202023%20chap1-8.pdf)
- MIT 18.102 课程由有界、紧、自伴逐步进入一维例子。核对课程讲义索引 Lectures 20–23 中标题、紧自伴定理和 Dirichlet 条目，并打开 Lecture 22、23 对应资源页。页面采用索引已核对的位置。[MIT 讲次索引](https://ocw.mit.edu/courses/18-102-introduction-to-functional-analysis-spring-2021/pages/lecture-notes-and-readings/)
- Shipman 的 LSU Math 7380 课程涵盖定义域、紧算子和谱，再延伸到 Fredholm、扰动、Banach 代数。核对 Course Description 的 Chapter 2、Chapter 3、Chapter 5、Unbounded self-adjoint operators。[LSU Math 7380](https://www.math.lsu.edu/~shipman/courses_25B-7380.html)
- NIST 核对 §1.18(iii) 的边界项与定义域，§1.18(iv) 的形式自伴微分算子范围和 §1.18(ix) 的 Spectrum of an Operator 枚举。该手册的预解集使用 z−T 记号，页面按主讲义用 T−zI，谱集不随此符号交换改变。[NIST DLMF §1.18](https://dlmf.nist.gov/1.18)

共同核心是区分可逆、核、值域和算子拓扑。Paris-Saclay 讲义将理论放到最大定义域，MIT 从有界紧谱过渡，LSU 延伸到谱的结构，NIST 以微分算子和边界作实物对照。页面有限对角取值、截断与残差均为本项目自编。

待核验条目为空。未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/operator-theory.py` 用标准库精确分数、二阶矩与有限矩阵验证，打印主例与 OPT-E01–E12。主例逆范数 1、截断差 1/7；E01 1/3 与 1/7；E02 移位保范、像中距离平方 2；E03 残差 1/2；E04 两侧差元素 −1/2、−3/4；E05 1/2 与 9/50；E06 投影 (1/5,2/5)；E07 5/2、11/5；E08 5/4、11/25；E09 范数 1/√10；E10 残差平方 1/432；E11 输出 (24,−24)；E12 截断误差 1/11。无限范围的结论另用正文证明。
