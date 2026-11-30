# 交换代数审核记录

## 来源

- [CA-T] 2026-11-30（JST）实开 Sergey Mozgovoy 的交换代数讲义。核对 §1.2 Definitions 1.14、1.22 所在段与 Lemmas 1.15–1.17、Example 1.33、§3.1 Definition 3.1 与 Theorem 3.10、§5.1 Definition 5.1 和 Lemmas 5.5、5.7、§8.1 Lemma 8.7。[Trinity College Dublin 教师讲义](https://www.maths.tcd.ie/~mozgovoy/data/notes_CA.pdf)
- [CA-C] 2026-11-30（JST）实开 Andrea Bianchi《Lecture Notes for Commutative Algebra》。核对 §9 Definition 9.2、Example 9.3、维数零与 Artinian 条件，以及 §17.1 高度的局部化定义。[Copenhagen 教师讲义](https://andreabianchi.sites.ku.dk/files/2023/03/ComAlg2023.pdf)
- [CA-L]、[CA-S]、[CA-N] 2026-11-30（JST）实开 The Stacks Project 第 10 章索引与指定条目。核对 §10.9 分式关系、Proposition 10.9.3、Example 10.9.8、Lemma 10.9.16，Lemma 10.17.5 的素谱双射和 Lemma 10.20.1 的有限生成提升。另阅读 §10.31 对商和局部化保留 Noether 性的证明。[章节索引](https://stacks.math.columbia.edu/tag/00AO) [局部化](https://stacks.math.columbia.edu/tag/00CM) [素谱对应](https://stacks.math.columbia.edu/tag/00E3) [Nakayama 引理](https://stacks.math.columbia.edu/tag/00DV) [Noether 环](https://stacks.math.columbia.edu/tag/00FM)
- 2026-11-30（JST）另实开 MIT 两版课程目录与 Harvard Math 221 课程页对照教学范围。读到 ETH 学生讲义的若干相关段落，正文精确出处采用教师材料或开放参考书。[MIT 2026 讲次](https://math.mit.edu/classes/18.705/2026fa/lectures.html) [MIT OCW Readings](https://ocw.mit.edu/courses/18-705-commutative-algebra-fall-2008/pages/readings/) [Harvard Math 221](https://people.math.harvard.edu/~bullery/math221/) [ETH 学生讲义](https://people.math.ethz.ch/~sszirnyi/Commutative_Algebra_Lecture_Notes_Szirnyi.pdf)

Trinity 与 Copenhagen 的讲义和 The Stacks Project 都从理想和模走向局部化，再用有限性和素链解释环的结构。Trinity 把有限整代数纳入同一进程，Copenhagen 单列高度与补高度，Stacks 提供精确的分母、理想和局部生成引理。本页用有限模环展示一个带幂零元的维数零例子，再考察多项式环中的正维素链。

## 出处核对

- [CA-S] 的素谱对应在正文用分式等价关系重证，检查扩张为真、素性、反向取原像、保序四个步骤。[CA-L] 支持主例零核的明确消去元。
- [CA-T] 的 Noether 条件、Hilbert 基定理及模有限性用于 CA-E05、E06。[CA-N] 的有限生成提升用于 CA-E07，题中也用模 9 可逆矩阵直接交叉验证。
- [CA-C] 与 [CA-T] 的维数定义、标准一和二维例子支持 CA-E08–E11。正文各链都按严格包含次数计数。

## 复核

运行 `python docs/content-research/checks/commutative-algebra.py`。有限环分式分类使用零判据逐个枚举，有理数和同余使用标准库。一般证明另检查量词、生成元和理想的包含关系。

- 主例在所有模 84 分子及奇数分母上得到四个分式类，消去元 21 有效，单位为 1、3，余域大小 2。
- CA-E01、E02、E04 确认 43/20 的模 3 像为 2，模 12 倒转 2 后有三个类，模 18 的根理想剩余类为 0、6、12。
- CA-E03、E05、E06 的代数证明分别检查局部化核、降次和严格升链，脚本打印有限例证。CA-E07 的两组列向量在模 3 下的张成大小为 3、9，在模 9 下为 27、81。
- CA-E08、E09、E11 核对显示的基本素链长度，维数上界由解析证明。CA-E10 的首一关系代入逐项消去。CA-E12 的收缩只保留模 70 的类 0、35，乘 6 一次即可验证 35 属于收缩。

## 待解决

待核验条目无。未发现需要报告的图谱关系疑点。
