# 信息论 审核记录

本页为 L3 标准 v2 草稿。证明限制在有限字母表，课文概率表、编码冲突、练习和项目样本均由本项目编写。

## 来源

六条入页链接初查于 2026-11-29，跨过东京午夜后于 2026-11-30 重开原文与所需定位。`checkedAt` 记录重开当日。当天的直接 HTTPS 请求也全部返回 200，响应均为 PDF 原文。三套独立教学材料是 MIT 6.441 的课程讲义、Stanford EE376A 历史讲义，以及 Carnegie Mellon 大学 Cosma Shalizi 的 36-754 讲义。

- [IT1] MIT 6.441，Polyanskiy 与 Wu。核对 §1.1 Definition 1.1–1.3、Theorem 1.1 第 5 项 Small chain rule 和零项、对数底注，§1.2 Definition 1.4 的离散定义及无穷条件。[第 1 章 PDF](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/2243edffb30f57181ed97dcb77691580_MIT6_441S16_chapter_1.pdf)
- [IT2] MIT 6.441 同讲义。核对 §2.1 Theorem 2.1、§2.3 Definition 2.3 与 Theorems 2.3–2.4，以及 §2.4 Definition 2.4、Theorem 2.5 的条件互信息与数据处理。[第 2 章 PDF](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/184197ca5d5418da2415d37e929860b9_MIT6_441S16_chapter_2.pdf)
- [IT3] Stanford EE376A，Tsachy Weissman，2018-01-25 第 6 讲。§1 式 (1)–(2) 给 Shannon 码长，§2 式 (10) 及其注记给 Kraft 条件，式 (18)–(24) 由归一化码长和散度推出平均码长下界，§3 说明 Huffman 的合并顺序。[第 6 讲 PDF](https://web.stanford.edu/class/ee376a/files/2017-18/lecture_6.pdf)
- [IT4] Stanford 同课程 2018-02-01 第 8 讲。核对 §1 的信息容量最大化和 §1.1 Example I 对二元对称信道的熵分解与均匀输入。[第 8 讲 PDF](https://web.stanford.edu/class/ee376a/files/2017-18/lecture_8.pdf)
- [IT5] Stanford 同课程 2018-02-15 第 12 讲。核对 Definition 6 式 (8) 的信息型率失真公式，§2.2 Theorem 7 对其操作意义的表述及 §3.2 Example I 的 Hamming 失真。正文计算信息型表达式，未展开一般定理。[第 12 讲 PDF](https://web.stanford.edu/class/ee376a/files/2017-18/lecture_12.pdf)
- [IT6] Carnegie Mellon 36-754，Spring 2006，Shalizi。核对 §28.1 式 (28.1)–(28.4) 的单位和条件熵、§28.2.1 Definition 365、Lemma 367 的交叉熵恒等式与非对称说明，以及 §28.3 Definition 371 的互信息。[第 28 章 PDF](https://www.stat.cmu.edu/~cshalizi/754/2006/notes/lecture-28.pdf) · [2026-11-30 打开的课程目录](https://www.stat.cmu.edu/~cshalizi/754/2006/)

三套材料都从熵、联合分布和信息差异出发。MIT 对信息量的定义、链式性质及数据处理比较系统，Stanford 按无损源编码、信道容量和失真约束组织课程，Shalizi 以条件熵、互信息和期望对数似然衔接推断。页面沿用共同的有限分布内容，将各自的连续、渐近和更高级统计部分留在边界。

另于 2026-11-29 打开以下目录与补充原文核对课程覆盖范围。入页内容所用的技术结论都定位到上面六条材料。

- MIT 6.441 Spring 2016 教材目录和对应入口。[讲义目录](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/pages/lecture-notes/) · [第 1 章入口](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/resources/mit6_441s16_chapter_1/) · [第 2 章入口](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/resources/mit6_441s16_chapter_2/)
- MIT 补充核对对应章节首页与目录的小节划分。[第 6 章入口](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/resources/mit6_441s16_chapter_6/) · [第 6 章 PDF](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/67d8e68cd8fda55366e3f9f0a9465c17_MIT6_441S16_chapter_6.pdf) · [第 16 章入口](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/resources/mit6_441s16_chapter_16/) · [第 16 章 PDF](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/f417578e714d472cb08d463825e45f03_MIT6_441S16_chapter_16.pdf) · [第 25 章入口](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/resources/mit6_441s16_chapter_25/) · [第 25 章 PDF](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/5721b7df786b416dadad7c7bb3364d00_MIT6_441S16_chapter_25.pdf)
- Stanford 在 2018–19 目录中保存 Winter 2018 的第 3、6、8、12 讲，年份根据讲义首页核对。[历史课程首页](https://web.stanford.edu/class/ee376a/) · [课程目录](https://web.stanford.edu/class/ee376a/outline.html) · [第 3 讲 PDF](https://web.stanford.edu/class/ee376a/files/2017-18/lecture_3.pdf)
- Carnegie Mellon 10-704 的教学说明同时覆盖信息量、压缩、信道与率失真，作为课程取向对照。[Information Processing and Learning Fall 2016](https://www.cs.cmu.edu/~aarti/Class/10704_Fall16/)

## 出处核对

- 定义「香农熵」「条件熵」对应 [IT1] §1.1 Definition 1.1、1.3 和 Theorem 1.1 第 5 项。比特到奈特的换底、正概率点的自信息与条件零行的处理均用有限表表达。
- 定义「相对熵」对应 [IT1] §1.2 Definition 1.4，[IT2] §2.1 Theorem 2.1 支持非负性与等号条件。正源概率配零模型概率时为无穷，源概率为零的项即使模型同为零也按零处理。
- 定义「互信息」对应 [IT2] §2.3 Definition 2.3 和 Theorems 2.3–2.4。有限联合表的零项沿用 KL 约定，数据处理参照 §2.4 Theorem 2.5。
- 定义「前缀码」、推导与例子核对 [IT3] 第 6 讲 §2 式 (10)、(18)–(24)。讲义讨论更广的唯一可译码，页面自行展开前缀码的有限延伸计数，并保留不满 Kraft 和的精确项和等号条件。三符号概率与对应数值为本页构造。
- 误区分别核对 [IT1] 零项与 Definition 1.4、[IT6] §28.2.1 的方向性、[IT3] §2 的长度存在性及 [IT4] §1、§1.1 对固定输入和最大化的区分。
- 有损例用 [IT5] 式 (8) 与 §3.2 Example I，页面在公平二元源下给出各自的数值和构造。容量例用 [IT4] §1.1 的条件熵分解，问题的翻转概率与固定输入对照由本项目编写。

## 复核

执行 `python -X utf8 docs/content-research/checks/information-theory.py`。概率、码长加权、Kraft 和和有限样本数用 `Fraction` 与整数计算。对数、互信息与换底用 Python `math` 计算，并以独立公式、穷举和误差容差对照。率失真和容量的有限网格检查与课文解析证明相互独立。末行输出 `PASS: information-theory`。

| 项目 | 已复核结果 |
| --- | --- |
| 课文 | `K=1`，`L=3/2`，`H=1.459148`，差 `0.040852`。独立算 KL、换底，并额外复核二进制概率的等号例及 `K=3/4` 的不满码例。 |
| IT-E01 | 自信息 `1,3,3,3,4,4`，熵 `17/8` 比特或 `(17/8) ln 2` 奈特，去掉零格不改变值。 |
| IT-E02 | 四项 KL 为 `+∞,1/2,+∞,0`，同步核对缺失支持时的交叉熵。 |
| IT-E03 | 两边边缘均匀，条件熵 `0.650022`，互信息 `0.349978`，两法一致。 |
| IT-E04 | `Cov=0`，`I=1` 比特。 |
| IT-E05 | `H(X)=1`，`H(Y|X)=0.405639`，`H(X,Y)=1.405639`，跳过概率为零的一行。 |
| IT-E06 | 三个失真水平的信息型 `R(D)` 为 `1,0.278072,0`。对两行翻转率有限枚举并验证约束与下界。 |
| IT-E07 | 两个 `K=1`，第一码表出现 `BA` 与 `AC` 的串冲突，第二译码得到 `ABC`。 |
| IT-E08 | Huffman 合并 `4/16,9/16,1`，平均 `29/16`。上取整平均 `37/16`，Kraft 和 `11/16`。 |
| IT-E09 | 块平均 `87/64`，每符号 `87/128`，独立块熵是单符号的两倍。 |
| IT-E10 | 原表示 `I=1`，只留第二坐标后 `I=0`。 |
| IT-E11 | 均匀模型交叉熵 `1` 比特或 `ln 2` 奈特，正确模型的 KL 为零。 |
| IT-E12 | 容量 `0.456436` 比特每次，均匀输入达到，常量输入为 `0`。33 个输入概率网格点满足上界。 |
| 项目 | 等概率码与偏斜码平均 `2,29/16`，Kraft 和均为 `1`。各通过 `341` 条往返，拒绝未知符号和截断码字。偏斜码的熵与码长差分别为 `1.748999`、`0.063501`。 |

## 待解决

- 入页没有待核验条目。2026-11-29 尝试的 MacKay 作者教材站回绝了网页请求，未采用该候选，核验通过的三套独立课程材料足够覆盖本页。[MacKay 候选教材入口](https://www.inference.org.uk/mackay/itila/book.html)
- 图谱必要前置是概率论与微积分，直接后续包括通信复杂性、编码理论、信息论学习视角和表示学习。正文只使用有限概率、对数和一元导数，不借用连续概率或具体纠错码的结果。未发现需报告的图谱关系疑点。
