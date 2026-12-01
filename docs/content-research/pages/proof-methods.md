# 数学证明（proof-methods）v2 审核

2026-11-29（日本时间）核对一手材料。L1 页以直接证明、逆否、反证、构造、反例和归纳为练习主线。

## 三套教学实现

- Richard Hammack 的《Book of Proof》作者 PDF，封面标 Edition 3.4。第 4–6 章分别练习直接证明、逆否与反证，第 7 章处理存在和唯一性，第 9–10 章处理反驳与归纳。其编排按证明目标分方法，对应正文问题选择。[作者教材](https://richardhammack.github.io/BookOfProof/Main.pdf)
- MIT 6.042J，2015 年春。Unit 1 在开头安排证明，第 8 组阅读是 §5.1–5.3，分别训练普通归纳、强归纳及与良序的关系。§5.2.3 作为多个连续初值的教材参照，页面包装问题与数据自编。[阅读安排](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/pages/readings/)
- Ted Sundstrom 的《Mathematical Reasoning Writing and Proof》第 3 版官方存档。目录把逻辑、构造书写证明、归纳分章，公开教学目标点名直接法、反证、归纳、分类和反例。该书还训练数学写作与同伴读证明。正文沿用方法顺序，长证明的写作分给数学写作节点。[大学官方存档](https://scholarworks.gvsu.edu/books/24/)

三套实现共同从命题的假设与结论、直接推导或反驳走向归纳。Hammack 单列存在与唯一性，MIT 用离散数学例子反复检查归纳跨度，Sundstrom 以构造和写作为课程入口。正文统一使用短整数命题，量词照逻辑前置，集合、数论和算法中的专门工具交给各自节点。

## 本次打开的原文与定位

以下实际核验日期均为 2026-11-29。三套实现的入口已在上节逐个列出。

| 标签 | 实际定位与用途 |
| --- | --- |
| PM-H | 目录核对 §2.7–2.10、§4.3、§6.1–6.2、§7.3–7.4、§9.1–9.2、§10.1–10.2。§6.1 正文显示 Outline for Proof by Contradiction，§6.2 将 P 与 ¬Q 同时作为临时前提。§9.1 原文处理反例及前真后假。§7.3 的存在与唯一性分列，供相应误区纠正。[书稿 PDF](https://richardhammack.github.io/BookOfProof/Main.pdf) |
| PM-M、PM-D | 阅读页 Unit 1 的第一次阅读指向 §1.1–1.6，资源页再打开原始 PDF。§1.5.1 的 Method #1 从 P 到 Q，§1.5.2 的 Method #2 为 Prove the Contrapositive。分别核对直接证明定义和逆命题误区。[资源入口](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_session1/) [原文 PDF](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_session1.pdf) |
| PM-I | §5.2.1 看见 Principle of Strong Induction 和 Strong Induction Rule。§5.2.3 Making Change 实见查验多个初值，再调用较早项的证明。强归纳的定义、跨步推导和正文例题引用这些位置。§5.1 的普通归纳供 PM-E08 阅读。[资源入口](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_session8/) [原文 PDF](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_session8.pdf) |
| PM-S | 版本 3 页面实见目录和教学目标。旧版与 2.1 版入口同时查阅，用于辨析版本和对应章节安排。准确的证明规则用另外两套可读原文核对。[版本 3](https://scholarworks.gvsu.edu/books/24/) [旧版](https://scholarworks.gvsu.edu/books/7/) [版本 2.1](https://scholarworks.gvsu.edu/books/9/) |

## 复核

在仓库根目录运行 python docs/content-research/checks/proof-methods.py。标准库整数运算与有限枚举独立输出例题、每道习题和项目的可检查结果。对所有整数的结论由页面给出一般论证。

| 对象 | 复核方式与结果 |
| --- | --- |
| 例题 | 枚举 b 并检查扣除 11b 后的余数。50 到 55 的见证依次为 (1,4)、(3,3)、(5,2)、(7,1)、(9,0)、(0,5)，56 的见证为 (2,4)。49 的五个余量 49、38、27、16、5 均不可被 6 整除。另对 50 到 500 的 451 个整数核对存在。 |
| PM-E01 | 枚举不相同的位置，第一行只找到 (1,3)，第二行为空。 |
| PM-E02 | 对 169 个整数对代入两个展开式，逐项核对。 |
| PM-E03 | 对 41 个奇数输入计算 3n+2，余数均为 1。 |
| PM-E04 | 2 除以 5 余 2，测试范围内同时满足两个整除式的列表为空。 |
| PM-E05 | 两个数与和对 6 的余数依次为 1、5、0。 |
| PM-E06 | 构造代入 m=−3 得 −5、−7，平方差 −24，并对其他正负整数复核。 |
| PM-E07 | 从 n=0 起枚举非负整数对，每个测试 n 恰有一个见证，37 的见证为 (18,1)。 |
| PM-E08 | 逐项求和并核对相邻两次公式之差。n=0 得 0，n=5 得 55。 |
| PM-E09 | 依次核对 (1,2)、(0,3)、(4,0)、(3,1)，18 核对 (2,2)。 |
| PM-E10 | 由 0 反复加 4 得 0、4、8、12 等，1 遗漏。 |
| PM-E11 | 穷举 0 到 7，在每个 u 下恰找到 v=7−u，没有所有 u 共用的 v。 |
| PM-E12 | 枚举四个非零余数经乘 3 后的结果 3、1、4、2，另核对直接证明用的恒等式。 |
| 项目 | 枚举 (5,8) 包装，最早连续五个值从 28 起，见证依次为 (4,1)、(1,3)、(6,0)、(3,2)、(0,4)，27 无见证。 |

## 待核验与图谱

- Hammack 旧 VCU 网页抓取超时，正文使用其已打开的作者 PDF。[旧入口](https://www.people.vcu.edu/~rhammack/BookOfProof/)
- Sundstrom 旧版官方分章 PDF 抓取返回 403，LibreTexts 镜像入口也不可读。未对这些 URL 使用具体章号或核验日期，正文采用已打开的官方版本 3 存档。[证明分章候选](https://scholarworks.gvsu.edu/cgi/viewcontent.cgi?article=1007&context=books&filename=3&type=additional) [归纳分章候选](https://scholarworks.gvsu.edu/cgi/viewcontent.cgi?article=1007&context=books&filename=4&type=additional) [镜像候选](https://math.libretexts.org/Bookshelves/Mathematical_Logic_and_Proof/Mathematical_Reasoning__Writing_and_Proof_(Sundstrom))
- Levin 第 4 版的[教材入口](https://discrete.openmathbooks.org/dmoi4.html)可打开，所试[交互版入口](https://discrete.openmathbooks.org/dmoi4/)、[证明链接](https://discrete.openmathbooks.org/dmoi4/sec_proofs.html)和[归纳链接](https://discrete.openmathbooks.org/dmoi4/sec_seq_induction.html)没有得到可读正文。Fields 的[作者站](https://giam.southernct.edu/)和[书稿 PDF](https://giam.southernct.edu/GIAM/GIAM-v3.1N.pdf)见到入口与书稿，随后定向核对细节超时。两个候选均未用于页面，细节待核验。
- 图谱必要前置为数理逻辑基础。整除与奇偶在正文给出所需定义和简单计算，不引入其他学科依赖。未发现图谱关系疑点。
