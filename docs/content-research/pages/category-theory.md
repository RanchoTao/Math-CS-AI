# 范畴论审核记录

## 来源

- [CT-L] 2026-11-30（JST）实开 Tom Leinster《Basic Category Theory》。核对 §§1.2–1.3 的函子和自然变换，§§2.1–2.2 的伴随与三角恒等式、Example 2.2.7，§§4.1–4.2 的可表函子和 Theorem 4.2.1 的反变 Yoneda 证明。[作者公开 PDF](https://arxiv.org/pdf/1612.09375)
- [CT-R] 2026-11-30（JST）实开 Emily Riehl《Category Theory in Context》。核对 §1.4 的自然性，§2.2 Theorem 2.2.4 与 Corollary 2.2.8，§3.1 Definitions 3.1.9、3.1.23，以及 §4.1 Definition 4.1.1、§4.2 Definition 4.2.5 与 Theorem 4.2.7。另实开教师的 MATH 161 syllabus 核对范围。[作者公开 PDF](https://emilyriehl.github.io/files/context.pdf) [教师 syllabus](https://math.jhu.edu/~eriehl/161/syllabus.pdf)
- [CT-A] 2026-11-30（JST）实开 Samson Abramsky 与 Nikolaos Tzevelekos 的《Introduction to Categories and Categorical Logic》。核对 §1.1.2 Definition 3、§1.1.4 的偏序及幺半群例，以及 free monoid 段和 Proposition 28 的单词延伸。[作者公开 PDF](https://arxiv.org/pdf/1102.1313)
- [CT-O] 2026-11-30（JST）实开 Oxford C2.7 (2026–27)，核对 Course synopsis 中自然变换、可表性、Yoneda、积余积与伴随的范围。另实开 Gibbons 等人的原文 §2，核对自然性和对偶 Yoneda 作为跨学科对照。[Oxford 课程](https://courses.maths.ox.ac.uk/course/view.php?id=6636) [What You Needa Know about Yoneda](https://www.cs.ox.ac.uk/jeremy.gibbons/publications/proyo.pdf)

独立实现均从态射复合进入自然变换与泛性质。Leinster 的完整反变证明适合追踪箭头方向。Riehl 并列双向可表性、极限和伴随的两种定义。Abramsky 与 Tzevelekos 用偏序和自由对象落实结构，再延伸到逻辑。Oxford 的范围提供课程深度对照。页面优先用有限对象手算自然性。

## 出处核对

- [CT-L] Theorem 4.2.1 的两个互逆映射都写为分量，并额外检查对 A、F 的自然性。主例用自拟映射核对反变方向。
- [CT-R] 的两个 Yoneda 方向支撑 CT-E06、E07。用态射唯一分解解释积和余积，先检查箭头方向再算基数。
- [CT-A] 给自由幺半群的有限词扩展方法。[CT-R] 给单位和余单位的三角式。本页以自拟字母、余数和词分别检验两条式子。
- 有限枚举只核对题设的输入范围。自然性、Yoneda 和伴随的任意对象结论由正文的恒等式或泛性质证明。

## 复核

运行 `python docs/content-research/checks/category-theory.py`。脚本全部使用标准库和整数。

- 主例两条路线都得 {p,r}，在恒等态射处恢复 {b,c}。
- CT-E01 检查全部 27 个三箭头结合式。CT-E02 给两个方向的自然变换数 1、0。CT-E03 检查两条复合得到不同置换。CT-E04 的 Hom 集基数为 8、4，预复合结果为 (0,1)。
- CT-E05 对角投影的像含 3 个元素。CT-E06 有 4 个自然变换，所选分量给 (5,2)。CT-E07 的反变与协变计数为 9、8。
- CT-E08 核对积 2、余积 30。CT-E09 给模 5 的求值 2 和同态数 25。CT-E10 的单位与余单位复合恢复原词和元素。
- CT-E11 通过全部 60 张函数和 142 次值比较，并得到分量反例 (1,1) 对 (1,0)。CT-E12 逐对检查 12 个序关系，右伴随的值为 (0,0,1,2)。

## 待解决

待核验条目无。未发现需要报告的图谱关系疑点。
