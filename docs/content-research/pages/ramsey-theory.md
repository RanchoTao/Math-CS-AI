# Ramsey 理论

核验日期为 2026-12-01（JST）。

## 成熟实现

- Conlon 的图 Ramsey 理论课程从邻域归纳进入非对角数与高维推广。核对 Lecture 1 的 Lemma 1、Theorem 2 以及 r(3,3)、r(3,4) 讨论，另打开 Lecture 2 Theorem 1 和 Lecture 4 Theorem 1 的逐对稳定构造。[Lecture 1](https://www.its.caltech.edu/~dconlon/RamseyLecture1.pdf) [Lecture 2](https://www.its.caltech.edu/~dconlon/RamseyLecture2.pdf) [Lecture 4](https://www.its.caltech.edu/~dconlon/RamseyLecture4.pdf)
- Zhao 的 MIT 18.226 讲义突出随机着色的并集界、显式构造难点与删点法。核对 §1.1 Theorem 1.1.2、Remarks 1.1.4–1.1.5 和 Theorem 1.1.6。[MIT OCW](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec01-02.pdf)
- Diestel 的教材从团与独立集的补图关系和嵌套候选集推出有限 Ramsey 定理。核对 §9.1 Theorem 9.1.1、Figure 9.1.1 与证明后的高维着色定义。[Graph Theory](https://www.maths.tcd.ie/EMIS/monographs/Diestel/en/GraphTheoryII.pdf)

三套实现共同关注所有着色都逃不开的结构。Conlon 侧重递推与三元组提升，Zhao 侧重随机下界，Diestel 从原始有限定理引到一般着色。Conlon Lecture 1 的 Lemma 1 反证开头有与随后下标不一致的 s、t 记号。页面采用讲义随后显示的 s+1、t+1 阈值，并由两个邻域独立重推。八顶点下界使用八环加对径边的显式构造。

待核验条目为空。未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/ramsey-theory.py` 使用标准库。主例核验 K₉ 反例的红度若成立必须全是 3、度数和为奇数，并穷举验证 K₈ 见证的红团和蓝团最大分别为 2、3。RA-E01 得 2、4；RA-E02 得 2、4；RA-E03 阈值为 9；RA-E04 得 35、70；RA-E05 枚举两个奇偶类；RA-E06 计 46 种；RA-E07 得 99/64；RA-E08 得 495/64、99/128、1089/128；RA-E09 期望 231/256 并保证 11 点；RA-E10 最大班的最小值为 6；RA-E11 核验四个三元组及其最早对子；RA-E12 计数 210、814、512。
