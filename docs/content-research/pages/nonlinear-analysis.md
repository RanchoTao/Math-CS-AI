# 非线性泛函分析

核验日期为 2026-12-01（JST）。

## 成熟实现

- Mondino 的讲义从压缩进入 Brouwer、Schauder 与积分形式，再处理微分、单调算子和变分不等式。核对 §1.1.1–§1.1.2 含误差界，§1.2.1、§1.3.1 Theorems 1.15、1.17，以及 §3.1–§3.3 的 Definition 8、Theorems 3.3、3.5。课程页确认讲师与讲义来源。[Oxford C4.6 课程页](https://courses.maths.ox.ac.uk/course/view.php?id=170) · [已读 PDF](https://courses.maths.ox.ac.uk/pluginfile.php/22783/mod_resource/content/1/lecture-notes-2022.pdf)
- Badran 以直接法、极小极大和拓扑方法组织。核对 Lecture Notes 日期表的 10.10、17.10、24.10、14.11、21.11 和 28.11。页面只使用已读的课程表内容作范围比照。[ETH Zürich 课程页](https://metaphor.ethz.ch/x/2024/hs/401-4355-74L/)
- IIT Bhubaneswar 的 MA7L020 以不动点、单调算子和 Banach 微分为核心，核对课程正文的 strictly monotone、strongly monotone 和变分不等式。[IIT Bhubaneswar 大纲](https://www.iitbbs.ac.in/cur/msc/MA7L020.html)
- Yan 以变分问题连接临界点与方程，核对 §4.5.1 Palais–Smale、§4.5.2 Theorem 4.24 的路径最小最大构造。[MSU Math 890 讲义](https://users.math.msu.edu/users/yanb/yan-lecture.pdf)

共同点是先确定拓扑与假设，再用不动点、单调性或能量获取解。Oxford 强调算子方程和不等式，ETH 强调直接法与极小极大，IIT 进一步列出近似与互补问题，Yan 的临界点证明用于支撑本页山路一章。本文的积分方程、反例和二维地形由项目自编。

## 待核验

- ETH 的 Minmax 和 The Direct Method 手写 PDF 超过浏览工具的文档大小限制，已改用同页有日期的课程表，以及上列已经逐段打开的 MSU 讲义。[Minmax 候选](https://metaphor.ethz.ch/x/2024/hs/401-4355-74L/notes/2.4%20Minmax.pdf) · [Direct Method 候选](https://metaphor.ethz.ch/x/2024/hs/401-4355-74L/notes/2.2%20The%20Direct%20Method.pdf)
- Teschl 维也纳旧 PDF 返回 404，Chalmers 旧讲义镜像重定向后无法访问。Tübingen 课程页定向取正文超时，KIT 旧讲义跳转到了研究组首页。未将这些位置写入页面。[Vienna 候选](https://radon.mat.univie.ac.at/~gerald/ftp/book-nlfa/nlfa.pdf) · [Chalmers 候选](https://www.math.chalmers.se/Math/Grundutb/GU/MMA120/A14/lecture%20notes/Teschl%20G.%20Nonlinear%20functional%20analysis%20%28lecture%20notes%2C%20web%20draft%2C%202004%29%2874s%29.pdf) · [Tübingen 候选](https://www.mathematik.uni-tuebingen.de/user/schaetz/veranstaltungen/vor/vor-ss26/vor-ss26.html) · [KIT 候选](https://www.math.kit.edu/iana2/lehre/vm2024w/media/lew_calcvar.pdf)

未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/nonlinear-analysis.py` 以标准库有理数复算多项式卷积、积分、迭代、差商和有限地形；打印并断言主例与 NLA-E01–E12。主例 u₂(1)=466/375、先验 9/50、实际末点误差 11/1500；E01 33/128 与 1/48；E02 后验 8/125；E03 5/64；E04 固定点 0、1 与距比 7/4；E05 距离平方 2；E06 余项 61/1000；E07 斜率 1/4；E08 逆变化率 1/8；E09 比值 1/4、1/16、1/64；E10 解 0、2；E11 能量 2、4；E12 山路值 1。无限维和全路径断言由正文证明。
