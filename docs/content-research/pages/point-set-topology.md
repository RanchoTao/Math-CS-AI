# 点集拓扑审核记录

## 来源

- [PTU1] Romyar Sharifi《Point-Set Topology》第 1 章：Topological spaces。2026-11-30（JST）打开。§1.1 拓扑、开集、开邻域和闭集定义；§1.2 子空间；§1.3 拓扑基；§1.4 内部、闭包、边界以及子空间备注 1.4.15。 [原文](https://math.ucla.edu/~sharifi/notes/topology-ch01.html)
- [PTU2] Romyar Sharifi《Point-Set Topology》第 2 章：Continuous functions。2026-11-30（JST）打开。§2.1 的开集逆像、引理 2.1.12、定义 2.1.13 及其后例子；§2.2 有限积与分量连续性；§2.3 商映射定义、商拓扑及定理 2.3.11。 [原文](https://math.ucla.edu/~sharifi/notes/topology-ch02.html)
- [PTU3] Romyar Sharifi《Point-Set Topology》第 3 章：Connected and compact spaces。2026-11-30（JST）打开。§3.1 连通与道路连通；§3.2 定义 3.2.2、例 3.2.3、命题 3.2.6、引理 3.2.7、命题 3.2.8–3.2.9、定理 3.2.10 和推论 3.2.11。 [原文](https://math.ucla.edu/~sharifi/notes/topology-ch03.html)
- [PTC] J. P. May：An Outline Summary of Basic Point Set Topology。2026-11-30（JST）打开。§1 定义 1.1、1.3、1.11、1.13、1.15 和 Hausdorff 条件；§2 定义 2.1、2.10；§4 定义 4.1、命题 4.5；§5 定义 5.1、命题 5.4、定理 5.3、5.7。 [原文](https://math.uchicago.edu/~may/FINITE/REUNotes2010/Topology10.pdf)
- [PTM] MIT 18.901 Introduction to Topology：Readings。2026-11-30（JST）打开。第 6–7 课连续函数与积，第 10 课商拓扑，第 11–14 课连通性与紧致性的阅读安排。 [原文](https://ocw.mit.edu/courses/18-901-introduction-to-topology-fall-2004/pages/readings/)
- [PTG] MIT 18.901 补充讲义 G：Normality of quotient spaces。2026-11-30（JST）打开。补充讲义 G 第 1 页开头的商空间分离问题与定理 G.1 的额外假设。 [原文](https://ocw.mit.edu/courses/18-901-introduction-to-topology-fall-2004/534f34d4acff6e5733e89234c5e397bf_notes_g.pdf)

### 三套教学实现的比较

- UCLA Romyar Sharifi 的《Point-Set Topology》将开集与拓扑基、连续与积商、紧致与连通编成连续三章，尤其细分了不同空间的开集判据与连续关系。后面才讲更细的可数性、分离公理和同伦。 [教材首页](https://math.ucla.edu/~sharifi/notes/topology.html)
- 芝加哥大学 J. P. May 的讲义把子空间、积与商放在空间定义之后，通过紧凑的命题说明怎样检查新的映射和反例，并以实直线和度量空间作为比较。 [讲义](https://math.uchicago.edu/~may/FINITE/REUNotes2010/Topology10.pdf)
- MIT 18.901（2004 秋季）的阅读表以 Munkres 第二版为线索，先安排连续、积及商，再安排两周的连通与紧致。补充讲义另给商空间分离性的附加条件，并用长线说明一般空间上的某些紧致性区别。页面只用基础阅读顺序和第 G 讲的商空间条件提醒。 [课程大纲](https://ocw.mit.edu/courses/18-901-introduction-to-topology-fall-2004/pages/syllabus/) · [阅读安排](https://ocw.mit.edu/courses/18-901-introduction-to-topology-fall-2004/pages/readings/) · [补充讲义 C](https://ocw.mit.edu/courses/18-901-introduction-to-topology-fall-2004/e319b3a36ca774261b6b8c45e11804c2_notes_c.pdf)

课程页、教材目录及选段均于 2026-11-30（JST）打开。三套实现都使用开集逆像定义连续，考察开覆盖与连通性，并用这些性质辨认同胚以及积、商构造。学习顺序上把通用证明放在前面，把按定义逐项检验的有限例子与实区间例子放在章后。未把长线、可度量化、无限积紧致性或同伦编入核心。

## 出处核对

- 「拓扑、开集和闭集」核对 [PTU1] §1.1 的拓扑公理、开邻域与补集定义；[PTC] 定义 1.1 的条件相同。
- 「连续映射与同胚」核对 [PTC] 定义 2.1、2.10。区分任意函数的集合逆像与双射的反函数。
- 「紧致空间和 Hausdorff 空间」核对 [PTC] §1 的点分离、§5 定义 5.1 及命题 5.4 的子空间开覆盖解释。
- 「连通与道路连通」核对 [PTC] §4 定义 4.1 与道路定义。没有非平凡开闭集和不存在非空开分离等价。
- 「商拓扑」核对 [PTU2] §2.3 的商映射、商拓扑定义，使用源空间逆像而非任意开集的像判定。
- 主推导按 [PTU3] §3.2 命题 3.2.6、引理 3.2.7、命题 3.2.8–3.2.9、定理 3.2.10、推论 3.2.11 逐步核对。有限子覆盖用于证明紧致像是闭集，反函数取逆像时用双射性。
- 主例通过 [PTU2] 引理 2.1.12 拼接闭段，再用定理 2.3.11 向商空间分解。[PTU3] 推论 3.2.11 提供紧致到 Hausdorff 的判定。三角形坐标、三段参数、采样值与半开变式均为原创。
- 「有限交」的误区对照 [PTU1] §1.1 公理，实数区间例子另直接用任意非零点可取足够大的 n 排除来验证。
- 「连续双射」的误区对照 [PTU2] §2.1 的同胚定义、连续双射与开映射比较。PT-E05 缺少 Hausdorff 条件，PT-E07 缺少紧致条件。
- 「有界紧致」的误区对照 [PTU3] §3.2 例 3.2.3。习题用指定整数序列和任意有限下标的一个精确遗漏点重做。
- 「商映射即开映射」的误区对照 [PTU2] §2.3 的定义和例子，实际枚举 PT-E11 小空间检验失败的开集。

## 复核

运行 `python docs/content-research/checks/point-set-topology.py`。有限集合族用标准库穷举，区间与参数的数值检查用 `Fraction`。无限集合与全称命题仍按定义手证，程序只重算写出的指定数值和有限结构。

| 项目 | 复核结果 |
| --- | --- |
| 主推导 | 闭集覆盖补上补集后有限化；将像的覆盖原路拉回；对分离邻域只取有限交；用反函数逆像闭集判据收尾。 |
| 主例 | 四端点值为 (0,0)、(2,0)、(0,1)、(0,0)，三中点为 (1,0)、(1,1/2)、(0,1/2)，两个拼接处两式相同。三边的线段交会位置独立用端点和方程检查。 |
| 开集无限交反例 | 对任意 t≠0，取 n>1/abs(t)，则 t 不在 (−1/n,1/n)；0 在每项，所以交为 {0}。 |
| PT-E01 | 枚举两两并交。τ₁ 是拓扑，τ₂ 缺少交集 {b}。 |
| PT-E02 | 并集枚举出六个开集。A={b} 的内部 {b}、闭包 {b,c}、边界 {c}。 |
| PT-E03 | 子空间开集是 ∅、{a}、{a,c}；两空间的闭包分别为 {a,b,c}、{a,c}。 |
| PT-E04 | 精确求逆像端点 0、2，代回核对 f 与 g 复合以及端点取舍。 |
| PT-E05 | 双向枚举逆像，反向遇到 {2} 失败。枚举离散三点空间的覆盖，验证每个覆盖至多取三项。 |
| PT-E06 | 指定三个下标的最大值 6，遗漏点为 1/16，在三项的左端点之下。任意有限子族同样按最大下标给出反例。 |
| PT-E07 | 逐项代入 F(3−1/n)=(0,1/n)，核对这些点在纵边并趋于横边原点。半开源覆盖的有限批次可用最右端之后的点作反例。 |
| PT-E08 | 两侧开集按符号分离。线段道路 γ(t)=−1+3t 在 t=1/3 经过 0，实区间道路有效，删去 0 的集合中连续道路不可跨越。 |
| PT-E09 | 交叉核对矩形并和两个切片各取一个开集，均为 9 个不同开集。U 开，D 不开。 |
| PT-E10 | 将绝对值不等式分正负两侧与第一坐标区间相交，精确区间为 (−2,−1)∪(1,2)。 |
| PT-E11 | 对八个候选商子集逐一判断逆像，得到 ∅、{P,Q}、{P,Q,R}；q({a})={P} 不开。 |
| PT-E12 | 枚举纤维上的取值。原函数连续分解，只改 b 后有分解但不连续，只改 c 后无分解。 |
| 项目 | 另一划分的开集为 ∅、{P}、{P,Q}、全集，两种划分相应开闭集均按逆像核对。两商均连通且均非 Hausdorff。 |

## 待解决

- 所列六个来源本机 HTTPS 请求均返回 200。另尝试打开 Sidney A. Morris 的 [《Topology Without Tears》作者版 PDF](https://www.topologywithouttears.net/topbook.pdf)，浏览工具超时，未将其列为页面已核验来源。
- 未发现图谱关系疑点。集合逆像、等价类来自集合与映射，实区间连续性、介值性质及上确界论证使用实分析 I。平面仅用两个实坐标的积与子空间，不需要预先学习流形或代数拓扑。
