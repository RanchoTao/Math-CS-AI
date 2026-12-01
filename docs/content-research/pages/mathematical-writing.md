# 数学写作｜mathematical-writing

## 来源

下列原文均于 2026-11-30（JST）实际打开并核对。

| 来源 | 核对位置与教学侧重 |
| --- | --- |
| [MWS] Stanford CS103 [Proofwriting Checklist](https://web.stanford.edu/class/archive/cs/cs103/cs103.1244/proofwriting_checklist) | 课程清单按常见失误逐项讲解。开头的已知与待证、变量引入和反例措辞对初次审稿尤其有用。 |
| [MWT] University of Toronto CSC165 [Mathematical Expression and Reasoning for Computer Science](https://www.teach.cs.toronto.edu/~heap/165/F19/Notes/notes.html) | 将可读的证明拆分成开头和正文。先按量词顺序给出变量和假设，再针对每个推论核对依据与方向。 |
| [MWP] Bjorn Poonen [Practical Suggestions for Mathematical Writing](https://math.mit.edu/~poonen/papers/writing.pdf) | §1 从读者角度处理推理出处、分解长证明、量词歧义和引用的定位粒度。后半包含研究文章写作，本页取适用于短证明的部分。 |
| [MWH] Richard Hammack [《Book of Proof》第三版 PDF](https://richardhammack.github.io/BookOfProof/Main.pdf) | §5.3 以成对的好坏例说明句子、标点、符号使用与新变量说明。另打开[作者目录](https://richardhammack.github.io/BookOfProof/)核对版次与目录。 |

四套实现均要求读者能定位对象、前提和推理依据，并把正确的公式放回可读的句子。Stanford 强调批改场景中的常见问法，Toronto 给出按量词构造开头的流程，Poonen 将原则延伸到分引理和可定位的学术引用，Hammack 关注符号和句子的局部改写。大纲保留声明范围、交代见证、组织推导、按条件调用引理和同伴复核这些共同做法。暂不延伸到论文投稿格式和研究写作的体例。

## 出处核对

- 定义“量词作用域与见证”核对 [MWT] 的 Proof header: setting up the proof。该节明确要求按量词顺序引入变量，并区别任取与选择存在变量，可以据此判断哪个见证能依赖前面确定的对象。
- 定义“证明开头与证明正文”核对 [MWT] 的 Proof header: setting up the proof 与 Proof body: the chain of reasoning。后者列出假设、定义、先前推论与外部已知结果等可用依据。
- 定义“引理与引用”核对 [MWP] §1 第 (1)、(5)、(8)、(9) 条。依次对应指出依据、把局部论证抽成引理、表明假设的使用之处及用定理号或页码定位外部结果。
- 主讲推导核对 [MWT] 的 Proof header: setting up the proof 与 Writing reasons and deductions。命题、系数、推导步骤与数值例均为本页独立编写。例子的符号核对沿用 [MWS] 的 Scope and Properly Introduce Variables 所述的任意选择、存在性引入和主动指定的区别。
- 第一条误区对应 [MWS] 的存在变量段落，第二条对应 [MWP] §1 第 (1)、(2)、(8) 条。第三条核对 [MWS] 的 Distinguish Between Proofs and Disproofs，第四条核对 [MWH] §5.3 第 2–4 条对标点、数学表达间的文字与符号使用的说明。
- 大纲亦核对 [MWT] 的 The direction of a proof，那里明确区分从前提推出结论和倒推目标的草稿过程。课程自己对作业格式的约束只供比较，本页练习允许用符号写命题，并要求在证明正文中写出理由。

## 复核

运行 `python -X utf8 docs/content-research/checks/mathematical-writing.py`。脚本用整数算术、有限枚举和 JSON 格式断言打印主讲、每道练习和项目的结果。适用于任意整数或实数的论证由正文的代数恒等式、量词依赖或分支覆盖保证。

| 项目 | 复核方式与结果 |
| --- | --- |
| 主讲 | 以独立整数见证生成满足两项假设的输入，核对代换恒等式。样例分别得 k=−3、ℓ=1、q=−3，目标值为 −12。 |
| MW-E01 | 取整除商并直接算目标差。两个见证为 2、−1，目标差为 5，见证为 1。 |
| MW-E02 | 检查构造 m=n+2 给出 −4、2、10。对任一候选共同见证，合法输入 n=m 使严格不等式为假。 |
| MW-E03 | 核对两项分别为 6·14 和 6·(−3)，和为 66，见证为 11。 |
| MW-E04 | 代入 −5 与 5 验证方程，只保留正根 5。实数根的穷尽性由正文的因式分解与零积性质给出。 |
| MW-E05 | 检查整数系列中的展开与余数。样例 n=−4 有 k=−2，平方为 16，商为 5、余数为 1。 |
| MW-E06 | 对多组负数、零及正数 N 枚举小范围整数对。偶数恰有一对，奇数无解，−8 对应 (−3,−5)。正文另证任意整数 N 的结论。 |
| MW-E07 | 展开验证用引理后得到的因式。样例 x=6，平方 36，引理见证为 9，目标值 20，目标见证为 5。 |
| MW-E08 | 对有正有负的 n 用除法余数检验分支和相应的偶数见证。样例积为 10 与 4。 |
| MW-E09 | 按 t 生成输入并检查 3n(t+1)=n(n+2)。样例积 0、24。反向的 n=3 得 15，但余 0。 |
| MW-E10 | 分别检查条件与结论的真假。1、4 为成功输入。2 满足 3∣3 但不满足 3∣1，是反例。 |
| MW-E11 | 用代入与展开核对因式和边界。n=−7 时 k=−2，目标值 50，见证为 10。 |
| MW-E12 | 对独立的 u、v 检查和与积的两个见证。样例和 4、积 −96，见证分别为 1、−6。 |
| 项目 | 枚举多组整数 u、v，比较两侧布尔值。样例 (18,−6) 的 x+3y=0、u+v=2，两侧均成立。(12,−6) 的 x+3y=−6、u+v=1，两侧均失败。 |

## 待解决

- 正文与资源清单没有待核验条目。Tavily 提取尝试遇到服务额度限制，以上链接由直接打开原文完成核验。
- 未发现图谱疑点。必要前置的数学证明支撑论证方法和读题自检。本节点无直接后续，正文的数论与实分析只作为技能应用场景。
