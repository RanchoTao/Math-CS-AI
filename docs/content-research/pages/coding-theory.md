# 编码理论｜coding-theory

## 来源

下列一手材料于 2026-11-30（JST）实际打开。以 MIT、Buffalo、Duke 为三套独立教学实施，同一学校核对的多份资料不重复计数。

| 实现 | 打开地址与侧重 |
| --- | --- |
| [CTS]、[CTF] MIT 教学材料 | [18.200 Peter Shor 的 Linear Error-Correcting Codes](https://ocw.mit.edu/courses/18-200-principles-of-discrete-applied-mathematics-spring-2024/mit18_200_s24_lec21-22.pdf)、[6.451 第 8 章 Reed-Solomon Codes](https://ocw.mit.edu/courses/6-451-principles-of-digital-communication-ii-spring-2005/01060b08ba74792ee8d85eb82b9efdb4_chap8.pdf)。前者由系统矩阵推导综合征并给出多项式求值码，后者明示错误擦除混合保证与 Singleton 界。 |
| [CTU] Buffalo CSE 545 与开放教材 | [课程讲次](https://cse.buffalo.edu/faculty/atri/courses/coding-theory/)、[2025 课程日程](https://cse.buffalo.edu/faculty/atri/courses/coding-theory/webpage/spr25/schedule.html)、[教材主页](https://cse.buffalo.edu/faculty/atri/courses/coding-theory/book/)及 [Essential Coding Theory 正文](https://cse.buffalo.edu/faculty/atri/courses/coding-theory/book/web-coding-book.pdf)。由距离、错误和擦除的模型进入计数界、线性码与显式构造。 |
| [CTD]、[CTB] Duke ECE 590.10 | [教师课程页](https://pfister.ee.duke.edu/courses/ece590_ecc/)、[Introduction to Coding](https://pfister.ee.duke.edu/courses/ece590_ecc/coding_intro.pdf)、[Bounds on Code Parameters](https://pfister.ee.duke.edu/courses/ece590_ecc/bounds.pdf)、[Introduction to Reed-Solomon Codes](https://pfister.ee.duke.edu/courses/ece590_ecc/rspoly.pdf)。从信道模型与实际编码参数进入有限长码、打包界和插值。浏览提取 PDF 时超时，随后用原 URL 获取 PDF 字节并用 pdftotext 直接读出正文，未使用搜索摘要核验。 |

共同主干是定义信道和距离，用线性结构计算校验与候选，再比较码率和纠错能力。MIT 的矩阵例便于追踪单错译码，Buffalo 把最坏情形和计数界放在算法前面，Duke 从信道与性能指标组织构造。本页选择一个六位码串联这些内容，再用素数域的短求值码检验同一套距离结论。

## 出处核对

- 分组码与码率对应 [CTU] §1.2 Definitions 1.2.1、1.2.3–1.2.4，[CTD] Definitions 3–4 提供码与距离的另一种表述。Hamming 距离、重量与最小距离定位在 [CTS] §1 Linear Error Correcting Codes 的公式 (2) 及上下文。
- 线性码和系统编码核对 [CTS] §1 的线性编码及 §2 Hamming Code 的 Theorem 1。原讲义用行消息和右乘校验矩阵，本页转置成列消息和左乘 H，因此用 HG=0。综合征定义、主例的单错定位和误纠边界对照 Theorem 1 后 syndrome 段，主例的六列排序、输入和反例均为本页编写。
- 擦除定义与混合保证核对 [CTF] §8.1 Linear codes over finite fields 的 2t+s<d，及 §8.2 The Singleton bound and MDS codes 对擦除的解释。推导另写出了必要性的二源构造。仅检测、仅替换纠错和仅擦除的对应定理对照 [CTU] §1.4 Proposition 1.4.2 与 Remark 1.4.3，偶校验漏检对照 §1.3.1 Proposition 1.3.10。
- 计数界核对 [CTB] §1 Singleton bound、§2 Hamming bound，[CTU] Theorem 1.7.2 以及 [CTF] Theorem 8.1 的删坐标解释。求值码对应 [CTS] §4 Reed-Solomon Codes 的 Theorems 2–3 与 [CTF] §8.3.1 RS codes as evaluation codes。CT-E09 的节点、域与错误观测为本页设计，用候选回代验证。
- 二元对称信道核对 [CTD] 第 3 页的 The binary symmetric channel 段及 [CTS] §1 的随机翻转与最坏错误对照。CT-E11 给定模型下计算的块成功率及位数由本页编写。域上代数的一般定理和真实信道性能超出该计算。

## 复核

运行 python -X utf8 docs/content-research/checks/coding-theory.py。标准库整数和 Fraction 复算，穷举有限码字、错误图样及擦除补全。普遍混合判据另按三角不等式及双来源构造复核。

| 项目 | 实跑结果 |
| --- | --- |
| 主推导与例子 | 六位码 8 个字，全部成对比较得到最小距离 3。101 编为 101101，翻第 5 位得 101111，综合征 010，恢复 101101。1000?0 恰有两个符合一错预算的候选。 |
| CT-E01 | 重量为 3、4，异或 10110，距离 3。 |
| CT-E02 | 011 编成 011110。100110 重量 3，六列非零且互异，排除更轻的非零码字。 |
| CT-E03 | 四位偶校验码距离 2，1001 两位翻转后得到同为合法码的 0101，0001 有多个距离 1 的合法来源。 |
| CT-E04 | 综合征 111 没有对应列，返回 None。穷举最小距离为 2。 |
| CT-E05 | 两位翻转得 000110，综合征 110，译码器把它错误恢复为 100110。 |
| CT-E06 | 穷举至多两个擦除的七位观察，至多两个替换时没有双来源。00???11 在三处擦除下有两个一致的重复码字。 |
| CT-E07 | 球大小 7，二元空间大小 64，码字数上界 9。主例的 8 个球共覆盖 56，漏 8。 |
| CT-E08 | 8 个码字各带零或一错，56 种观察均正确。所有 64 个六位字中有 8 个拒绝。 |
| CT-E09 | 求值码字 (3,5,0,2,4)，49 个字穷举的最小距离为 4。对 (3,?,0,6,4) 仅有一个一错内候选。 |
| CT-E10 | 每对求值坐标都得到 49 个不同投影，达到 7² 的 Singleton 界。 |
| CT-E11 | 成功图样计数为重量 0 时 1 个、重量 1 时 6 个。码的块成功率 177147/200000，直发 729/1000，二者发送 6 位和 3 位。 |
| CT-E12 | 首个观察唯一补成 101101。后一个观察可补成 000000、100110，两种补全恰好穷尽。 |
| 项目 | 总计 120 个两错样本，96 次误纠、24 次拒绝。零错、单错及两种擦除用例另由上述项目覆盖。 |

## 待解决

- 正文无待核验项。Tavily 返回 432 后改用原站核验。另打开 [MIT 18.408 的补充讲义](https://ocw.mit.edu/courses/18-408-topics-in-theoretical-computer-science-probabilistically-checkable-proofs-fall-2022/mit18_408f22_lec2-3.pdf)作对照。尝试打开的 [Technion 课程页](https://ronny.cswp.cs.technion.ac.il/home/courses/ecc/)返回 502，未采用或计入独立实现。
- 未发现图谱疑点。线性代数、概率论、信息论分别对应矩阵求解、独立翻转和信道可靠传输。素数域运算按模定义，不另设先修。节点没有直接后续，文中只举学习用途与阅读方向。
