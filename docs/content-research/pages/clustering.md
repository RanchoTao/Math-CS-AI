# 聚类审核记录

图谱节点 `clustering` 为 L2 课程节点。以下核验使用 2026-11-30（JST）打开的来源正文。页面为 v2 草稿。

## 来源

- [CL1] Stanford CS229，Andrew Ng《The k-means clustering algorithm》。核对第 1 页分配和质心更新公式，第 2 页 distortion function 和交替最小化，以及第 3 页关于全局最优、等损失情形和多次初始化的末段。<https://cs229.stanford.edu/notes_archive/cs229-notes7a.pdf>
- [CL2] CMU CMSACamp，Ron Yurko《K-means and hierarchical clustering》，讲义日期 2020-06-09。核对 `What is clustering (aka cluster analysis)?` 的欧氏距离与单位说明、`K-means clustering` 的初值讨论、`Hierarchical clustering` 的自底向上结构、例子中 `cutree` 的高度选项，以及 `Need to choose a linkage function!`。<https://www.stat.cmu.edu/cmsac/sure/2020/materials/lectures/slides/06-intro-clustering.html>
- [CL3] Cornell CS4780《Clustering & the K-means algorithm》。核对 `What is clustering?`，`The K-means algorithm` 内的 `The data assignment procedure` 和 `The centroid computation procedure`，以及 `K-means as a Coordinate Descent Algorithm`、`How to pick K?` 的 K=n 反例与损失曲线。<https://courses.cs.cornell.edu/cs4780/2023fa/slides/clustering_annotation.pdf>
- [CL4] Ester、Kriegel、Sander、Xu《A Density-Based Algorithm for Discovering Clusters in Large Spatial Databases with Noise》，KDD 1996。核对 §3 Definitions 1–6、Figure 2 的核心和边界例子，以及 §4 DBSCAN 的 `ExpandCluster` 伪代码。<https://cdn.aaai.org/KDD/1996/KDD96-037.pdf>
- [CL5] scikit-learn 用户指南《Clustering》。核对 §2.3.1 算法对比表、§2.3.2 K-means 目标及假设、§2.3.6–2.3.6.2 层次聚类和三种连接准则、§2.3.7 DBSCAN 参数与 Implementation 中的共享边界归属，以及 §2.3.11.5 轮廓系数的公式和 Drawbacks。<https://scikit-learn.org/stable/modules/clustering.html>
- [CL6] scikit-learn DBSCAN API。核对 Parameters 的 `eps` 和 `min_samples`，其中后者明确包含点自身。<https://scikit-learn.org/stable/modules/generated/sklearn.cluster.DBSCAN.html>

以上六条地址也分别直接 HTTPS GET，均返回 200。[CL5] §2.3.7 有一句把 `min_samples` 写成邻域内的其他样本数，与 [CL6] 参数说明及 [CL4] Definition 1–2 的闭邻域集合不一致。页面的邻域计数采用 [CL4] 和 [CL6] 的定义。对 [CL5] §2.3.7 仅取阈值影响和 Implementation 的访问顺序说明。

## 成熟实现比较

- Stanford CS229 用无标签向量引出 K 均值，在同一个平方误差目标下交替分配和更新，并指出多初值只能在候选结果中选较好者。
- CMU CMSACamp 以同一组特征对照 K 均值与凝聚树，强调单位选择、重启以及按指定树高截取结果。课程用 R，本页保留算法和验证方法，习题使用 Python。
- Cornell CS4780 用距离解释分配，从目标函数比较两次条件最小化，并用 K=n 的零误差说明单凭训练集的组内损失无法选簇数。
- 三者都把未标注样本、距离选择、质心更新和候选结果比较放在课程起点。凝聚聚类以 [CL2] 与 [CL5] 互证，DBSCAN 的邻域、核心扩张及噪声由 [CL4] 与 [CL6] 互证。混合分布估计及谱方法不纳入本页核心。

## 出处核对

| 部件 | 已核验的位置和取舍 |
| --- | --- |
| K 均值目标 | [CL1] 第 1、2 页列出中心、最近中心标签、均值和平方误差总和。 |
| 凝聚层次聚类 | [CL5] §2.3.6 与 §2.3.6.1–2.3.6.2 给出自底向上合并、跨簇点对距离与树状图。[CL2] 的层次例子实际按高度读取树。 |
| 密度邻域与核心点 | [CL4] §3 Definitions 1–6 与 Figure 2 区分闭邻域、核心和边界，以及由核心点作传播起点；§4 的 `ExpandCluster` 只从满足计数门槛的点继续扩张。 |
| 轮廓系数 | [CL5] §2.3.11.5 给出 a、b、s 的定义；本页明确仅计算有其他簇、本簇有同伴、分母非零的实例。 |
| 推导 | [CL1] 第 2–3 页指明交替最小化与 J 不增加；[CL3] `K-means as a Coordinate Descent Algorithm` 互证。均值的唯一性由正文用内积恒等式说明。 |
| 例题 | [CL3] `The K-means algorithm` 的分配与质心规则；坐标、初始中心、标签轨迹及平方和是原创。 |
| 误区 | [CL1] 第 3 页区分终值与全局最优；[CL5] §2.3.6.1 区分连接准则，§2.3.7 的 Implementation 明确共享边界可能随访问顺序改变，§2.3.11.5 的 Drawbacks 说明分数对簇的形状有偏好。 |

## 复核

从仓库根目录运行 `python docs/content-research/checks/clustering.py`，所有断言通过。平方和、均值、轮廓和噪声比例使用 Python 标准库 `fractions.Fraction` 精确复核。另用逐步枚举合并和核心点扩张复核离散结果。

| 范围 | 结果 |
| --- | --- |
| 推导 | 将 x−μ 拆成 (x−m)+(m−μ)，每个坐标的偏差和为零，交叉项消去。候选 μ 的额外损失等于簇大小乘以 ‖μ−m‖₂²。CL-E02 检验一组二维数值。 |
| 例题 | 首轮分组 {0}、{2,5,9,10}，中心 (0,13/2)，两次目标 122、41。第二轮分组 {0,2}、{5,9,10}，中心 (1,8)，两次目标 99/4、16，下一轮标签不变。分界点依次为 1、13/4、9/2。 |
| CL-E01 | P 到 Q、R 的距离平方从 (10,5) 变为 (13,17)，最近项由 R 改为 Q。 |
| CL-E02 | m=(3,3)，目标在均值和候选 (2,4) 处分别为 16、22，差值等于三倍的平方中心距离 6。 |
| CL-E03 | 两种初值得到两个固定分组；终止中心 (0,7)、(2,17/2)，最终目标 18、25/2。 |
| CL-E04 | 等距分给下标 0，标签 (0,0,1,1)，中心 (3/2,8)，目标由 25 到 25/2。 |
| CL-E05 | 样本数 (3,0)，中心 (14/3,1)，目标 65 到 74/3；下一轮点 1 分配给原空簇。 |
| CL-E06 | 单连接高度 2、3、4，在 9/2 处一簇；全连接高度 2、4、9，在 9/2 处两簇，分别为 {0,2} 与 {5,9}。 |
| CL-E07 | 跨簇距离 5、9、3、7 的最小、最大、平均分别为 3、9、6。 |
| CL-E08 | 邻域计数 (2,3,3,2,1)，核心 1、2，边界 0、3，噪声 8。 |
| CL-E09 | 邻域计数 (4,4,4,5,3,5,4,4,4)。0 是唯一的边界点。按正序、反序扩张都得到两个核心簇，分别收下边界点 0 的是左簇、右簇。 |
| CL-E10 | a=2，b=6，s=2/3。 |
| CL-E11 | 穷举 K=2 的三个成员对，平方和为 2、32、18。K=1、2、3 的最小目标为 104/3、2、0。 |
| CL-E12 | 三次扫描的簇数为 1、2、1，噪声比分别为 4/7、1/7、1/7。半径为 4 时，核心点 2、6 的距离为 4，两个簇合并。 |
| 项目 | K=2 从 (0,6) 与 (0,20) 初始化，分别得到 J=1241/12、167/2。切分高度为 2 时，单连接把 {6,8,10} 保留为一组。全连接遇到等距时按固定扫描顺序处理，此处得到 {6,8} 与 {10} 两组。点 20 在两个树切分中均为单独一簇，在 CL-E12 三次密度扫描中均为噪声。 |

## 待核验与图谱

- 页面无待核验条目。候选 UCI 讲义的检索器可读取正文，但直接 HTTPS 返回 403，正文链接采用另一个已正常打开的大学讲义。Penn State 两份候选课程页在网页读取时遇到超时或 502，直接 HTTPS 遇到证书校验错误，未列入页面。
- 图谱的必要前置为机器学习、线性代数，无推荐关联或直接后续。课程以现成数值向量和距离为起点，入门推导只用内积与算术平均。未发现图谱关系疑点。
