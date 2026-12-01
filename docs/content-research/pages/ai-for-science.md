# AI for Science（ai-for-science）

- 阶段与范围。L6，安全、可信与 AI for Science。强调物理表征、代理预测、独立评估及候选关系验收。所有习题采用公开方法和自拟中性数学数据。
- 共同核心。GraphCast、FNO 与 Matbench 都显式声明科学输入、预测目标和独立参考。AI Feynman 用可计算规则补充符号候选。共同练习关注误差、域和基线。
- 主要差异。GraphCast 重预测时距与信息可用性，FNO 重函数空间和离散分辨率，Matbench 评估带标签的物性任务，WeatherBench 2 将地区和时距显式输出。AI Feynman 关注有限数据能否辨别候选公式。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [SC-G · Lam 等，GraphCast 作者 HTML](https://arxiv.org/html/2212.12794) | 2026-12-01 | §2.1–2.2，§3.1 自回归，§5.1–5.3 切分、对照和纬度加权式 (20) |
| [SC-F · Li 等，Fourier Neural Operator](https://arxiv.org/pdf/2010.08895) | 2026-12-01 | 引言的函数映射、离散基线与 §5.4 的分辨率对照 |
| [SC-M · Dunn 等，Matbench](https://arxiv.org/pdf/2005.00707) | 2026-12-01 | 引言的结构和数据来源，Methods 的嵌套交叉验证 |
| [SC-Y · Udrescu 与 Tegmark，AI Feynman](https://arxiv.org/pdf/1905.11481) | 2026-12-01 | Introduction 与 §II 的单位、对称和可分离条件 |
| [SC-W · WeatherBench 2 Evaluation Quickstart](https://weatherbench2.readthedocs.io/en/latest/evaluation.html) | 2026-12-01 | 开头的参考定义，结果的 region 与 lead_time 维 |
| [GraphCast 作者项目介绍](https://deepmind.google/research/publications/22598/) | 2026-12-01 | 工作题名和作者入口 |

## 待核验

- GraphCast 和 WeatherBench 2 的候选 PDF 超出本轮抓取大小。采用已读正文的 GraphCast 作者 HTML 和 WeatherBench 2 工程文档。 [GraphCast PDF](https://arxiv.org/pdf/2212.12794) · [WeatherBench 2 PDF](https://arxiv.org/pdf/2308.15560)
- 另一候选材料研究的出版商页面跳往身份验证，未用于页面。 [Nature 候选](https://www.nature.com/articles/s41586-023-06735-9)

## 复核

运行 `python docs/content-research/checks/ai-for-science.py`。用分数递推重新生成轨迹，用准确分数核算面积、覆盖、成本及参照差异。RMSE 的平方根在输出中数值化。主例与 12 题均打印。

| 项目 | 结果 |
| --- | --- |
| 主例 | 三步误差 0.2、0.35、0.4625，恰达到界 |
| SC-E01–E04 | 面积 3/4 m²；距离平方 25；加权 RMSE 约 1.914854；识别窗口 6 交叠 |
| SC-E05–E08 | 六步界 0.4；相对误差均 0.1；62 项起严格省时；守恒残差 0.07 与 0 |
| SC-E09–E12 | 两域覆盖差 0.35；收益比最高 B；验证点的两个候选分别给 9、15；对模拟与观测的 MAE 为 1/10 与 1/3 |

## 图谱关系

必要前置为科学机器学习与基础模型，直接后续为自主科研系统。本轮未发现须报告的疑似错误。
