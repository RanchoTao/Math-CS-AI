# 科学机器学习（scientific-ml）

- 阶段与范围。L5，安全、可信与 AI for Science。重点为物理残差、函数到函数的解映射、可微步进和科学验证。模型和数据均用合成热方程及标量常微分方程说明。
- 共同核心。Raissi 等、Kovachki 与 Li 等、Hu 等将科学问题写为未知函数、算子或可微程序，再由物理关系、观测和测试定义损失与误差。MIT 讲义给离散梯度和连续敏感度的关系。
- 主要差异。PINN 近似一个给定实例的状态或由数据反演参数，神经算子拟合问题族共同的函数映射，可微仿真对已有数值步进求梯度。固定网格、参考解误差、优化误差和样本外泛化需要各自核实。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [SML-R · Physics Informed Deep Learning, Part I](https://arxiv.org/pdf/1711.10561) | 2026-11-30 | Continuous Time Models，式 (3)–(4)，输入导数、初边值和有限配点误差 |
| [SML-P · Raissi 等的 PINNs 作者页](https://maziarraissi.github.io/PINNs/) | 2026-11-30 | Data-driven Discovery 中的 Continuous Time Models，带参数的方程及从测量估计 |
| [SML-N · Neural Operator](https://www.jmlr.org/papers/volume24/21-1524/21-1524.pdf) | 2026-11-30 | Discretization-Invariant Models 三个要求，Definition 4 与 §9.2 的离散一致性 |
| [SML-F · Fourier Neural Operator](https://arxiv.org/pdf/2010.08895) | 2026-11-30 | Figure 2 的频域层和点态支路，附录 A.2 Spectral Analysis 的高频说明 |
| [SML-D · DiffTaichi](https://openreview.net/pdf/6d9976c7113eb4ad907e38be6d4797388ff35a3b.pdf) | 2026-11-30 | two-scale automatic differentiation 与 Figure 2，核内变换、反向记录和检查点 |
| [SML-A · MIT Matrix Calculus Lecture 9](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/mit18_s096iap23_lec09.pdf) | 2026-11-30 | 讲义末尾的连续伴随、逆序递推及两种微分和离散顺序 |

## 待核验

- PINN 期刊落地页返回 403，物理信息机器学习综述的出版社页面重定向到无法访问的认证入口。页面横向比较采用作者正文、原论文和公开讲义。 [PINN 期刊页](https://www.sciencedirect.com/science/article/pii/S0021999118307125?trk=article-ssr-frontend-pulse_little-text-block) · [物理信息机器学习综述](https://www.nature.com/articles/s42254-021-00314-5)

## 复核

运行 `python docs/content-research/checks/scientific-ml.py`。脚本对解析状态和残差使用三角、指数运算，离散迭代和损失使用有理数。离散反向梯度与中心差分对照，步长变化用独立前向敏感度递推，频域题实际计算 DFT 和逆变换。结果覆盖主例和全部 12 题。

| 项目 | 结果 |
| --- | --- |
| 主例 | 状态 1/4，残差 0，错指数的残差 −1/8 |
| SML-E01–E04 | 残差 −1/4、29/100；联合损失 13/4；最优 8/13、损失 5/13 |
| SML-E05–E08 | 系数 ln 2/π²；梯度 −3/16 与中心差分一致；细化终态至 243/256、导数 −81/128；高频放大 −3/5 或 −7/5 |
| SML-E09–E12 | 模态系数 (1,−1/16)；截断能量比例 1/25；误差 0.5、0.1；严格成本拐点为 51 次 |

## 图谱关系

必要前置为深度学习、数值分析及偏微分方程，直接后续为 AI for Science。本轮未发现须报告的疑似错误。
