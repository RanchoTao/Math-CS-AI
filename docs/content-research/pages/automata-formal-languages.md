# 自动机与形式语言审核记录

## 来源

- [AF1] John Watrous 的 Waterloo CS 360《Introduction to the Theory of Computing》。2026-11-30（JST）实开课程目录和合并 PDF。核对 §1.3 字母表与字符串、§2.2 DFA、§3.1–3.2 NFA 的分支与含空边的子集构造、§4.4 正则表达式、§7.1–7.2 CFG、§8.1–8.2 语法树与歧义、§11.1–11.3 PDA 与 CFG、§12.1–12.3 图灵机与停机。[讲义目录](https://cs.uwaterloo.ca/~watrous/ToC-notes/) [全册讲义](https://cs.uwaterloo.ca/~watrous/ToC-notes/ToC-notes.pdf)
- [AF2] Jeff Erickson 的 Illinois Models of Computation 第 3 讲。2026-11-30（JST）实开作者目录和讲义，核对 §3.6 乘积构造与 Lemma 3.1 的扩展转移归纳、§3.9 用共同的后缀区分前缀。[作者目录](https://jeffe.cs.illinois.edu/teaching/algorithms/index.html) [有限状态机讲义](https://jeffe.cs.illinois.edu/teaching/algorithms/models/03-automata.pdf)
- [AF3] Michael Sipser 的 MIT 18.404J 2020 秋季第 4 讲。2026-11-30（JST）实开教师讲次目录和课程幻灯片。核对 PDA – Formal Definition 的栈顶操作和终态接受、Converting CFGs to PDAs、后部的等价定理。幻灯片详细构造正向，反向定理证明指向教材，本页将反向论证阅读指到 [AF1] §11.3。[教师目录](https://math.mit.edu/~sipser/18404/Lectures_Fall_2020/index.html) [第 4 讲幻灯片](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/a22fce6f6824c53dbb79a0da786966a6_MIT18_404f20_lec4.pdf)
- [AF4] 同一课程第 5 讲。2026-11-30（JST）实开 MIT OCW 讲稿，核对最后部分对状态、读写纸带、接受、停机拒绝、不停机和判定器的逐项讨论。[第 5 讲讲稿](https://live.ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/12409362e93748137502be876e72f9b3_IycOPFmEQk8.pdf)
- [AF5] Illinois Models of Computation 第 6 讲。2026-11-30（JST）实开讲义，核对 §6.2 Formal Definitions 的有限控制、纸带符号、头的位置和读写单步。[图灵机讲义](https://jeffe.cs.illinois.edu/teaching/algorithms/models/06-turing-machines.pdf)

三套独立教学实现都按有限自动机、上下文无关结构、可改写纸带逐步引入更多记忆。Waterloo 逐章给形式定义和等价证明，Illinois 尤其详述乘积和后缀可区分性，MIT 通过栈与文法转换引入下推自动机，并对照图灵机的三种运行结果。本页在有限状态部分给出乘积构造的归纳证明，再用同一个语言演示文法推导、下推识别和非正则性。

## 出处核对

- 字母表与 DFA 定义对应 [AF1] §1.3、§2.2。空串和空集分开定义；DFA 的接受在消耗全部输入后判断。NFA 至少一个接受分支即可，转移闭包核对 §3.1–3.2。
- CFG 和歧义对应 [AF1] §7.1 Definition 7.1、§8.1–8.2。最左推导用于区分两棵真正不同的语法树。AF-E07 的二倍计数语言及 AF-E08 的冒号文法与两条推导均由本项目编写。
- 下推机与等价定理对应 [AF3] 的形式定义和构造、[AF1] §11.3。同一机器采用空栈说明算法，再用 ε 边和显式栈底标记说明怎样转成终态接受；输入仍须耗尽。
- 图灵机采用 [AF1] §12.1 的双向无界纸带，进入接受或拒绝状态即停止。交叉核对 [AF5] §6.2 的逐格转移。按 [AF4] 的讲稿区分停机拒绝和不停机，两者都不产生接受结果。有限预算模拟把超时另列。
- 乘积推导对应 [AF2] §3.6 Lemma 3.1；正文用向右追加符号的归纳写法重推。初态、逐分量转移和接受集均明确；例题的两个筛选条件及四条输入为本项目编写。[AF2] §3.9 支持 AF-E05 的共同后缀判别，项目自写二倍计数语言的碰撞论证。

## 复核

运行 `python -X utf8 docs/content-research/checks/automata-formal-languages.py`。Python 标准库按转移表模拟有限机、枚举最左推导、记录栈高，并在双向稀疏纸带上逐格推进图灵机。

- 例题。1001 的五个状态依次为 EN、EY、ON、EN、EY；101、100、ε 的终态依次为 OY、EN、EN。用 511 个长度不超过 8 的二进制串，把乘积机结果和两个直接布尔条件逐个比对。
- AF-E01。枚举长度为 0、1、2 的所有串，数量为 1、2、4，总数 7。三个候选集合都是合法子集。
- AF-E02。轨迹为 ABCBBC、A、ABBCA。短串穷举与后缀检查一致。
- AF-E03。五个终态依次为 EN、ON、EY、EN、EY，第三、第五项接受。
- AF-E04。实际生成 3 个可达子集 A、AB、AC，完整转移与正文相符。aab、aba 的终态为 AC、AB；另对长度不超过 7 的所有串逐一核对末尾。
- AF-E05。对指数 0 至 20 的 210 个不同前缀对执行相同补串，都是一侧接受、一侧拒绝。任意规模的结论由正文碰撞证明给出。
- AF-E06。匹配结果依次为否、是、否、否、是，四位结果是 aabb、abbb、babb、bbbb。
- AF-E07。程序重放 3 步最左推导，样例成员结论为是、否、是。进一步把长度不超过 8 的全部短串和直接计数条件比对。
- AF-E08。枚举 o:o:o 的两条最左推导，和改写文法的一条最左推导。再检查由 1 至 6 个 o 拼成的列表，改写文法各只生成一条最左推导。
- AF-E09。复算四个输入的全部栈高变化，接受、拒绝、拒绝、接受。穷举长度不超过 8 的串，对照 AF-E07 的计数条件。
- AF-E10。111 用 4 步，头在 4，纸带为 1111。ε 用 1 步，头在 1，纸带为 1。
- AF-E11。5 步预算的四个结果为接受 3 步、拒绝 2 步、未停机 5 步、未停机 5 步。最后一串恰在第 6 步接受；11 继续到 20 步仍未停机，正文另用空白格不变条件证明它永不停止。
- AF-E12。按七个非停机状态的纸带规则检查 1093 个长度不超过 6 的输入，均在预算内停机，只接受 ε、abc、aabbcc。另验证 aaaabbbbcccc 接受、abcc 拒绝。

## 待解决

- 页面来源均已核验，待维护者抽查。同日打开 Cornell 2025 春季课程日程与 Illinois 第 5 讲的候选 PDF，用于对照课程编排。第 5 讲 PDF 的特定段落检索有时返回无正文，正文的歧义定义改用已直接核对 [AF1] §8.1–8.2。[Cornell 日程](https://www.cs.cornell.edu/courses/cs4810/2025sp/schedule.htm) [Illinois 第 5 讲](https://jeffe.cs.illinois.edu/teaching/algorithms/models/05-context-free.pdf)
- 图谱未见须报告的关系疑点。必要前置为基础离散结构与数学证明。编程题给出操作步骤和测试数据，可先手工模拟。可计算性理论展开归约和不可判定性，编译原理展开词法及语法分析器。
