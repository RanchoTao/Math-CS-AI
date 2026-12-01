# 计算社会科学｜computational-social-science

## 来源

下列原始站点、作者教材和校方课程于 2026-11-30（JST）实际打开，归为四套独立教学实施。

| 实现 | 打开的地址与侧重 |
| --- | --- |
| [CSD]、[CSE] Matthew J. Salganik《Bit by Bit》 | [出版社目录](https://press.princeton.edu/books/paperback/9780691196107/bit-by-bit)、[原站第 2 章](https://www.bitbybitbook.com/en/1st-ed/observing-behavior/)、[§2.2](https://www.bitbybitbook.com/en/1st-ed/observing-behavior/data/)、[§2.3.4](https://www.bitbybitbook.com/en/1st-ed/observing-behavior/characteristics/incomplete/)、[§2.3.6](https://www.bitbybitbook.com/en/1st-ed/observing-behavior/characteristics/non-representative/)、[§2.3.8](https://www.bitbybitbook.com/en/1st-ed/observing-behavior/characteristics/algorithmically-confounded/)、[§2.3.10](https://www.bitbybitbook.com/en/1st-ed/observing-behavior/characteristics/sensitive/)、[第 4 章](https://www.bitbybitbook.com/en/1st-ed/running-experiments/)、[第 6 章](https://www.bitbybitbook.com/en/1st-ed/ethics/)、[§6.6.2](https://www.bitbybitbook.com/en/1st-ed/ethics/dilemmas/info-risk/)及[§6.6.3](https://www.bitbybitbook.com/en/1st-ed/ethics/dilemmas/privacy/)。从记录如何产生进入社会解释，并单列信息风险和用途语境。 |
| [CSH] Miguel A. Hernán 与 James M. Robins《Causal Inference: What If》 | [作者页](https://miguelhernan.org/whatifbook)、[作者给出的 PDF 下载](https://miguelhernan.org/s/hernanrobins_WhatIf_19aug26.pdf)，实际重定向到[同一 PDF 的托管地址](https://static1.squarespace.com/static/675db8b0dd37046447128f5f/t/6a86cf7ecfcb6b4ca8eea5cb/1787219838424/hernanrobins_WhatIf_19aug26.pdf)。围绕目标效应、随机和分层设计逐项写出识别条件。浏览提取超出大小限制后从同一作者 URL 读取 PDF 并提取正文。 |
| [CSN]、[CSS] David Easley 与 Jon Kleinberg《Networks, Crowds, and Markets》 | [Cornell 作者章节目录](https://www.cs.cornell.edu/home/kleinber/networks-book/)、[第 3 章](https://www.cs.cornell.edu/home/kleinber/networks-book/networks-book-ch03.pdf)、[第 4 章](https://www.cs.cornell.edu/home/kleinber/networks-book/networks-book-ch04.pdf)、[第 19 章](https://www.cs.cornell.edu/home/kleinber/networks-book/networks-book-ch19.pdf)。从连接的局部结构与同质性读法进入基于阈值的扩散过程。 |
| [CSU] UMass Amherst DACSS | [正式技术课程目录](https://www.umass.edu/public-policy/dacss-academics-and-advising/dacss-technical-courses)，核对 DACSS 690AB、DACSS 695N、DACSS 790N 的课程正文。分别训练主体建模、网络描述和网络推断，强调初值、尺度、设计与结构如何影响模拟。 |

共同做法是先说明观测或模型怎样产生可计算数据，再把统计比较与机制解释连起来。Salganik 强调实际记录与研究所需的变量可能不同，Hernán 与 Robins 集中写清因果识别，Easley 与 Kleinberg 从局部邻居规则推导网络过程，UMass 课程把网络与主体模拟组织成可操作的实验。本页用合成邀请和边表分别练习这些判断。

## 出处核对

- 观察单位与数字痕迹、覆盖误区核对 [CSD] §2.2 Big data、§2.3.4 Incomplete、§2.3.6 Nonrepresentative。§2.3.8 Algorithmically confounded 用于说明系统的记录机制会改变所见行为。题中资格名单、重复日志和分类器标签为本页生成。
- 潜在结果及平均效应核对 [CSH] §1.1 Individual causal effects、§1.2 Average causal effects。分层标准化、主推导及主例核对 §2.3 Standardization、§3.1 Identifiability conditions、§3.2 Exchangeability、§3.3 Positivity、§3.4–3.5 Consistency。六步推导用全期望、可交换性和一致性逐项替换，正值性保证条件有定义。主例两个街区的计数、权重与比较均为合成。
- [CSH] §2.1 Randomization 和 §1.5 Causation versus association 分别支撑分配与观察关联的区别。CSS-E04 的固定结果和枚举由本页设计，CSS-E05 的潜在结果两表为构造见证。CSS-E08 用指定邻居规则演示干扰，条件估计的无干扰要求已在主推导明示。
- 网络描述定位于 [CSN] 第 3 章 §3.1 Triadic Closure 的 clustering coefficient 段。网络同质性核对第 4 章 §4.1 Homophily 的 Measuring Homophily 和 §4.2 Mechanisms Underlying Homophily: Selection and Social Influence。原文用其自身的基线说明同质性，题中固定标签总数后不放回置换的基线是本文约定。
- 阈值模型定位于 [CSS] §19.2 Modeling Diffusion through a Network，尤其阈值判断和 Figure 19.3 周围的逐步扩散。§19.3 Cascades and Clusters 支持对传播与局部结构的进一步阅读。[CSU] DACSS 690AB 说明初始条件的敏感性及设计实验，DACSS 790N 的选连和相互影响问题用于分界。本页五点实例、同步与顺序的比较、独立测试的做法均明确写在题内。
- 隐私误区和 CSS-E11 的披露讨论核对 [CSE] §6.6.2 Understanding and managing informational risk、§6.6.3 Privacy 的 contextual integrity，并读 [CSD] §2.3.10 Sensitive。题列只演示两个合成聚合数造成的差分披露。删除其中一张表的效果只在该题的已知条件下成立。

## 复核

运行 python -X utf8 docs/content-research/checks/computational-social-science.py。所有输入均在脚本中按题构造，不含真实个人数据。比率和概率用 Fraction，分配、图标签和路径按全集枚举或逐步更新。

| 项目 | 复核结果 |
| --- | --- |
| 主推导与例子 | 手查分层识别的每个条件。计算粗两率为 9/16、7/16，差 +1/8，两层各差 −1/12。同一目标权重给标准化率 11/24、13/24，差 −1/12。 |
| CSS-E01 | 去重合计 20 人，日志合计 25 行。两区与整体覆盖率为 3/5、2/5、1/2，解释仅限是否有记录。 |
| CSS-E02 | 等权差 +1/20，权重 1/4、3/4 时为 −1/40。 |
| CSS-E03 | H 无邀请格无观测。固定邀请率 3/8，令缺失风险在 [0,1] 取值，对照率为 [1/4,3/4]，差范围为 [−3/8,1/8]。 |
| CSS-E04 | 六种分配，三种统计量 −1、0、1 的频数为 1、4、1，右尾 1/6，双尾 1/3。 |
| CSS-E05 | 两表逐行按实际邀请选取均得 (1,0,1,0)，平均潜在结果差分别 +1/2、−1/2。 |
| CSS-E06 | 五点度数 2、2、3、2、1，平均度 2，密度 1/2，C 聚类系数 1/3。 |
| CSS-E07 | 十种标签分配均已枚举，观测值 4/5，基线均值 2/5，达到或超过观测的比例 1/10。 |
| CSS-E08 | C 个人受邀值不变，邻居暴露为 2/3、1/3，指定模型的响应为 1、0。 |
| CSS-E09 | q=1/2 时 A→AB→ABC→ABCD→ABCDE。q=2/3 时第一轮无新增。 |
| CSS-E10 | 第一轮顺序从正向改为逆向后，活动点从 5 个降为 2 个。 |
| CSS-E11 | 总数 12 单独允许 A=0 或 1，同时公开 B=11 只允许 A=1。 |
| CSS-E12 | 合并准确率 5/8、精确率 3/5、召回率 3/4，H 的精确率和召回率为 2/3、1，L 为 1/2、1/2。 |
| 项目 | 同图、阈值 1/2，种子 A、E 分别到达 5、2 个点。同步轨迹各活动集合均包含前一集合，直至停稳。 |

## 待解决

- 正文无待核验项。Tavily 返回用量上限 432 后通过原站正文完成核验。Salganik 的 [卷次根路径](https://www.bitbybitbook.com/en/1st-ed/)和未带连字符的 [Nonrepresentative 旧路径](https://www.bitbybitbook.com/en/1st-ed/observing-behavior/characteristics/nonrepresentative/)返回 404，使用作者站已经核验的具体章节。[旧 Harvard PDF 入口](https://www.hsph.harvard.edu/miguel-hernan/wp-content/uploads/sites/1268/2024/04/hernanrobins_WhatIf_26apr24.pdf)重定向至个人页，使用作者下载地址。另打开 [Michigan SOC 295 大纲](https://um-css.github.io/pages/syllabus.html)作课程编排对照，未列入正文。
- 未发现图谱疑点。数理统计支撑条件均值和有限随机化，数据挖掘支撑日志清洗和代理指标检查，图论支撑边及邻接计算。潜在结果记号、标准化与阈值机制均在页内给出。此节点无直接后续，正文举研究场景和学习方向。
