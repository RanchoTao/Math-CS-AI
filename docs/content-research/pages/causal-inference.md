# 因果推断审核记录

## 来源

- [CI-H] 2026-11-30（JST）实开 Hernán 与 Robins 的作者发布页，沿原入口下载 19 Aug 2026 版全文并提取实际页面。核对 §§1.1–1.2 的个体和平均效应、§2.3 的标准化、§2.4 Technical Point 2.2 的权重定义与逆概率期望，以及 §§3.2–3.4 的可交换性、正性和一致性。浏览提取服务的体积上限无法载入该 PDF，原文件请求返回 200，直接读取后核对正文。[作者发布页](https://miguelhernan.org/whatifbook) [作者版 PDF](https://miguelhernan.org/s/hernanrobins_WhatIf_19aug26.pdf)
- [CI-P] 2026-11-30（JST）实开 Judea Pearl《Causal inference in statistics: An overview》作者站 PDF。核对 §§3.1–3.2 的结构方程、§3.2.1 干预、Definition 1 的 d-分离、§3.2.3 Corollary 1、§3.3.1 Definition 3 与 §3.4 Definition 4 的单位级反事实。[UCLA 作者稿](https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf)
- [CI-N] 2026-11-30（JST）实开 Brady Neal 的课程讲义和课程目录。核对 §§2.3.3–2.3.5、Theorem 2.1 及其 §2.4 证明，第 3 章的碰撞点，§4.3 Proposition 4.1 截断分解，§4.4 Theorem 4.2 后门调整，以及 §5.2 的随机化与可交换性。[教师讲义](https://www.bradyneal.com/Introduction_to_Causal_Inference-Sep1_2020-Neal.pdf) [课程目录](https://www.bradyneal.com/causal-inference-course)

三套实现都把因果结论建立在干预定义和明确假设上。Hernán 与 Robins 先用分层随机和标准化建立目标人群比较，再给权重。Pearl 从因果图、机制替换和图准则推断可识别关系。Neal 并列潜在结果与图模型的识别公式。本页让同一虚构提醒情境贯穿三种表达，并用独立生成机制展示失败情形。

## 出处核对

- §2.4 调整推导逐次区分全期望、可交换性、正性与一致性，另从截断分解检查相同边际权重。权重采用目标总体人数分母。
- 本页每道数值题均使用虚构数据，零支持用区间说明额外假设的作用。碰撞点与中介分别由两组简单结构方程解释。
- 单位级反事实固定同一外生状态。没有把识别总体均值的条件扩展到识别每个人的结果。

## 复核

运行 `python docs/content-research/checks/causal-inference.py`。用标准库 Fractions、联合分布枚举与分层表计算，脚本打印主例和全部题号。

- 主例粗差 −31/330。标准化和 IPW 都给 33/50 与 14/25，加权成功数 660 与 560，差 1/10。
- CI-E01–E04 复核 ATE 1/6、同观测分布的干预差 1 和 0、图上的两条相关路径，以及零支持层的效应界 [−1/10,2/5]。
- CI-E05–E07 的随机样本差为 1/5、比为 3/2，小分层例粗差 3/10、调整差 3/20，高权重变量方差 199/4。
- CI-E08–E10 的碰撞选择差 −1/2、个体异或反事实 0、中介总效应 1/2 与控制直接效应 0 均通过精确枚举。
- CI-E11 复现两种估计并验证零支持触发错误。CI-E12 的四格人数为 300、300、200、200，两层都按 1/2 随机分配。

## 待解决

- 旧 Harvard PDF 入口本轮跳转到教师简介。教材引用改用作者发布页的可读版本。[旧 PDF 入口](https://www.hsph.harvard.edu/miguel-hernan/wp-content/uploads/sites/1268/2024/04/hernanrobins_WhatIf_26apr24.pdf)
- Pearl 的另一个 PMC 条目及 eScholarship 入口显示验证页面，均待核验。正文使用实读的 UCLA 作者 PDF。[PMC 候选](https://pmc.ncbi.nlm.nih.gov/articles/PMC2836213/) [eScholarship 候选](https://escholarship.org/uc/item/6d71p32b)
- 未发现需要报告的图谱关系疑点。
