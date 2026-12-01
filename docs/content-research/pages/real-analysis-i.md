# 实分析 I 审核记录

## 来源

- [RA1] Jiří Lebl《Basic Analysis: Introduction to Real Analysis》第一卷 6.3。2026-11-30（JST）实开作者发布页及 PDF。下载并提取 PDF 正文，核对版本为 6.3。查阅 §1.2–1.3 实数最小上界与 Archimedes 性质、§2.1 和 §2.3–2.4 数列与 Cauchy 条件、§3.2–3.4 连续及闭区间性质、§5.1–5.2 Darboux 夹逼与有间断时的可积性。[作者发布页](https://jirka.org/ra/) [第一卷 PDF](https://jirka.org/ra/realanal.pdf) [网页版目录](https://www.jirka.org/ra/html/ra.html) [§1.2](https://www.jirka.org/ra/html/sec_setofreals.html) [§1.3](https://www.jirka.org/ra/html/sec_absval.html) [§3.2](https://www.jirka.org/ra/html/sec_cont.html) [§3.4](https://www.jirka.org/ra/html/sec_unifcont.html) [§5.1](https://www.jirka.org/ra/html/sec_rint.html) [§5.2](https://www.jirka.org/ra/html/sec_rintprop.html)
- [RA2] UC Davis，John K. Hunter MATH 125B 第 1 章。2026-11-30（JST）实开，核对 §1.4 Theorem 1.14 的 Darboux 可积判据，以及 §1.9.1 Theorem 1.61 的一致极限可积与积分极限。[Riemann 积分讲义](https://www.math.ucdavis.edu/~hunter/m125b/ch1.pdf)
- [RA3] 同作者《Introduction to Analysis》第 9 章。2026-11-30（JST）实开作者的完整讲义目录与章节，核对 Definitions 9.1、9.8、§9.3 的一致极限连续性、Theorem 9.22 的 Weierstrass M 判别法。另开作者第 11 章核对 Riemann 积分章节的编排。[讲义目录](https://www.math.ucdavis.edu/~hunter/intro_analysis_pdf/intro_analysis.html) [第 9 章](https://www.math.ucdavis.edu/~hunter/intro_analysis_pdf/ch9.pdf) [第 11 章](https://www.math.ucdavis.edu/~hunter/intro_analysis_pdf/ch11.pdf)
- [RA4] MIT 18.100A 秋季 2020，Casey Rodriguez 全课程讲义。2026-11-30（JST）实开，核对 Lectures 7、9、10 的序列极限、子列、Cauchy（Definition 106、Theorem 110），Lectures 16–17 的最大最小、介值与一致连续（Definition 193），以及 Lecture 19 Theorem 218 的中值定理。[课程讲义索引](https://ocw.mit.edu/courses/18-100a-real-analysis-fall-2020/pages/lecture-notes-and-readings/) [完整讲义](https://ocw.mit.edu/courses/18-100a-real-analysis-fall-2020/mit18_100af20_lec_full.pdf)
- [RA5] William F. Trench《Introduction to Real Analysis》。2026-11-30（JST）实开 Trinity University 的作者书目和 LibreTexts 的署名正文 §4.1。核对单调列用确界逼近的证明及实数列误差控制。同日查阅第 4 章目录与积分章目录，确认其总体编排。[大学书目](https://digitalcommons.trinity.edu/mono/7/) [LibreTexts 教材主页](https://math.libretexts.org/Bookshelves/Analysis/Introduction_to_Real_Analysis_(Trench)) [第 4 章](https://math.libretexts.org/Bookshelves/Analysis/Introduction_to_Real_Analysis_(Trench)/04:_Infinite_Sequences_and_Series) [§4.1 正文](https://math.libretexts.org/Bookshelves/Analysis/Introduction_to_Real_Analysis_(Trench)/04:_Infinite_Sequences_and_Series/4.00:_Sequences_of_Real_Numbers)
- [RA6] Lebl 第一卷网页版 §6.2。2026-11-30（JST）实开，核对 Theorem 6.2.4 的一致收敛及 Riemann 积分交换，也查看同书 §6.1 Definition 6.1.6 的一致收敛定义。[交换极限](https://www.jirka.org/ra/html/sec_liminter.html) [逐点与一致收敛](https://www.jirka.org/ra/html/sec_puconv.html)

Lebl、Hunter 和 Trench 三套独立教学实现都用实数完备性建立数列极限，再用严格误差控制分析函数、积分与函数列。Lebl 以 Darboux 和开篇定义积分，Hunter 把可积判据和积分交换定理分开推导，Trench 则在先介绍微分和积分后，用数列和函数列回看相关结果。MIT 18.100A 提供额外的讲次与定理定位，其课程采用过 Lebl 教材，故不将两者重复计为独立教材。

## 出处核对

- 上确界及单调收敛对应 [RA1] §1.2–1.3 和 Theorem 2.1.10，[RA5] §4.1 复查最小上界如何逼近。数列、Cauchy 和子列对应 [RA4] Lectures 7、9、10。正文 Cauchy 截止值按任意两个大下标的差计算。
- 局部连续与一致连续对应 [RA1] §3.2–3.4 和 [RA4] Lecture 17，闭区间最大最小值及介值用 [RA4] Lecture 16。差值界使用 Lecture 19 Theorem 218，保留闭区间连续、内部可微两个条件。
- Darboux 定义和判据核对 [RA1] §5.1、[RA2] §1.4 Theorem 1.14。主推导按每个小区间估计上下和，用有界性和可积判据获得极限函数的可积性，再用积分单调性得到误差。定理出处为 [RA2] Theorem 1.61 和 [RA6] Theorem 6.2.4，具体夹逼常数与次序由正文给出。
- 逐点和一致收敛核对 [RA3] Definitions 9.1、9.8。一致收敛积分交换采用有限闭区间条件。正文用压低的三角峰作正例，RA-E11 另用带平台的分段线性函数构造仅逐点收敛的反例。M 判别法来自 [RA3] Theorem 9.22。

## 复核

运行 `python -X utf8 docs/content-research/checks/real-analysis-i.py`。脚本用 `Fraction` 作精确有理计算，以分段线性端点或拐点得到精确面积及 Darboux 上、下界。有限复算核对数值，证明由正文提供。

- 推导与例题。对 n=1 至 25 用精确分段数据核对面积、峰高及主推导的 Darboux 和差估计。n=5 的峰高 1/5、实际积分 1/50、统一误差界 2/5。
- RA-E01。第一项 11/2，最小严格截止值 N=30，n=29 时误差恰为 1/10。
- RA-E02。精确迭代和闭式误差 2⁻ⁿ 一致，极限固定点 3/2。第 6、7 项误差为 1/64 和 1/128，首个合格下标 7。
- RA-E03。前 100 个实际部分和对照望远镜式。极限 1/6，N=24 的尾界 1/102。
- RA-E04。分奇偶对照精确修正项，去掉修正后的两值为 −2、2。
- RA-E05。在有理网格逐对对照 3/4 的系数和严格误差条件。最小、最大值 3/5、3/2，δ=2/15。
- RA-E06。精确重算两点距离和函数值差，验证距离为 1/(3n(3n+1))，输出差恒 1。
- RA-E07。成对重算差值上下界，端点函数值 3/8、−3/8，割线斜率 −3/4。
- RA-E08。由每个分割实际求和，得到 10−4/n 与 10+4/n。积分 10，n=80 的差恰为 1/10，需至少 81 段。
- RA-E09。对四种 h 逐段求上、下和，下和 5/3，差为 4h。在 h=1/9 时差 4/9。
- RA-E10。每个顶点样例 x=1/n 的值精确为 1/2；固定点估计和全区间上界分开核对。
- RA-E11。对 n=1 至 25 的四个拐点和零尾段积分，得到每项面积 2，逐点极限函数面积 0。
- RA-E12。精确重算三点总和 −1/4、0、1/2。余项上界在 x=2 取到，1/(2·3⁶)<1/1000≤1/(2·3⁵)，所以 N=6。

## 待解决

- v1 占位稿替换为 v2，保留 slug `real-analysis-i`、文件名、别名与 draft 状态。旧稿泛列三本待核验教材，改为有准确章节的开放来源。一般度量空间移到实分析 II 的范围，正文保留实直线上的闭区间性质。
- 页面所列来源均已核验。Trinity 下载地址返回 403，作者旧站 PDF 地址打开超时，因此采用同日实际读取的 LibreTexts 署名正文。Lebl 作者站网页版的根路径没有展开正文，具体节与可访问目录均通过作者站直接核验。[Trinity 下载地址](https://digitalcommons.trinity.edu/cgi/viewcontent.cgi?article=1006&context=mono) [Trench 旧 PDF 地址](https://ramanujan.math.trinity.edu/wtrench/texts/TRENCH_REAL_ANALYSIS.PDF)
- 图谱未见须报告的关系疑点。必要前置为一元微积分、数学证明、集合与映射。一般度量空间和 Lebesgue 收敛定理按各自节点展开。
