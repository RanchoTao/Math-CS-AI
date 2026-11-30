# 代数数论审核记录

## 来源

- [AN1] 2026-11-30（JST）实开 Keith Conrad《Factoring in Quadratic Fields》。核对 §1 对二次数域的定义，§2 式 (2.3)、定义 2.1 和定理 2.2，§3 例 3.3、定理 3.4、3.5 与 3.9，§6 定理 6.3、6.4，§7 定理 7.10、7.12，以及 §8 定理 8.3 和推论 8.4。[作者讲义](https://kconrad.math.uconn.edu/math5230f12/handouts/quadraticgrad.pdf)
- [AN2] 2026-11-30（JST）实开 MIT 18.785 Fall 2021 全部讲义 PDF。核对第 5 讲推论 5.27 和定义 5.29，第 6 讲 §6.4 命题 6.12 与注 6.13、§6.5 定理 6.14 及其商环同构、推论 6.33 与注 6.34，以及第 7 讲定义 7.7、7.10 和 7.16。[MIT OCW 讲义](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_full_lec.pdf)
- [AN3] 2026-11-30（JST）实开 J. S. Milne《Algebraic Number Theory》3.08。核对第 2 章 Discriminants 定义、引理 2.23 和注 2.25，第 3 章 The ideal class group 的分式理想、定理 3.20 与 Cl(A) 定义，第 4 章定理 4.3 及第 5 章定理 5.1。[作者教材](https://www.jmilne.org/math/CourseNotes/ANT.pdf)
- [AN4] 2026-11-30（JST）实开 Oxford B3.4 Algebraic Number Theory (2020–21)。核对公开的 Course overview、Learning outcomes、Course synopsis，涉及二次域、整基、理想因子、类数和 Minkowski 定理陈述。[牛津数学系课程](https://courses.maths.ox.ac.uk/course/view.php?id=4421)

共同核心为整数环、整基与范数、理想唯一分解和单生成理想的限制。Conrad 用二次域直接算素理想。MIT 从 Dedekind 域与局部代数建立范数、分解和 Frobenius。Milne 补足格点界及单位定理。牛津课程也把类数计算列为学习目标。页面用二次域贯穿全程，将单位定理留作阅读。

## 出处核对

- 模素数三分的推导从 [AN2] 定理 6.14 的商环出发，以范数和覆盖全部上方素理想确定指数。解析区分整数环的幂整基和真子序生成元，也核对了由指数整除导致失效的例子。
- 主例的算术不从讲义抄题。其理论依据为 [AN1] 的主理想范数、范数可乘性和二次根分解。先用同态核定位素理想，再用范数确认乘积的理想相等。没有范数 2 和 7 的元素是主例的具体证据。
- 判别式、分式理想群、Minkowski 界和单位的引用分别指向 [AN3] 已打开的章节。[AN4] 只作为正式课程范围的独立对照。

## 复核

运行 `python docs/content-research/checks/algebraic-number-theory.py`。标准库 Fractions、整数理想格、有限环枚举交叉验证。

- 主例基判别式 −40。在素数 2、3、7 上得到分歧、惰性、分裂；理想范数 2、7、7，元素范数 14。三条理想等式均经整格相等检查，范数 2 与 7 的生成元候选皆为空。
- AN-E01–E03 探查迹、范数、整基指数和理想范数。关键结果为判别式 17 与 68、指数 2、两个元素范数 14 与 41、乘积范数 574。
- AN-E04–E06 检查模 7 根 2 与 5、模 3 的九元素剩余域及有限域逆元，再逐一校验六个素数的分解数据、次数和范数。
- AN-E07–E09 核对范数 3 的非主理想及其平方、范数 49 的主理想定位、整基换元在模 2 时分解判定的变化。
- AN-E10–E12 验证 11 的两个主素因子，Minkowski 界中的可用范数 1、2、4，以及剩余域立方映射在全部九个元素上与共轭相符。证明题的代数推导另逐行审阅。

## 待解决

待核验条目无。未发现需要报告的图谱关系疑点。
