# 神经微分方程（neural-ode）

- 阶段与范围。L5，深度学习与表示。使用深度学习、常微分方程、自动微分的直接前置。聚焦确定性向量场、有限步求解、连续和离散梯度及稀疏观测。
- 共同核心。Chen 等将求解器用作网络计算，Kidger 区分对精确模型与离散程序的梯度，Zhuang 等分析反向重构误差并保存检查点。D2L 给出从残差表达至伴随的教学推导。SciPy 文档明确输出采样点、误差控制和场评估次数的接口。
- 主要差异。原始工作强调无需储存完整前向步骤的连续伴随。Kidger 和 Zhuang 等补充了离散微分和检查点的精度、内存及重算取舍。本页用小型解析模型比对这些方法，未把一个例子的结果推广为训练收益。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [NO-C · Neural Ordinary Differential Equations](https://proceedings.neurips.cc/paper_files/paper/2018/file/69386f6bb1dfed68692a24c8686939b9-Paper.pdf) | 2026-11-30 | §1、式 (2)、Figure 1、§2 Figure 2 和 Algorithm 1、§5.1 不规则观测实验 |
| [NO-K · On Neural Differential Equations](https://arxiv.org/pdf/2202.02435) | 2026-11-30 | §2.4.2、§5.1.1–5.1.2、§5.1.4，含离散微分、连续伴随、检查点、前向灵敏度 |
| [NO-Z · Adaptive Checkpoint Adjoint Method](https://proceedings.mlr.press/v119/zhuang20a/zhuang20a.pdf) | 2026-11-30 | Algorithm 2、§3.2 的反向误差及 Figure 3 |
| [NO-S · scipy.integrate.solve_ivp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) | 2026-11-30 | Parameters 的 method、rtol、atol、t_eval、dense_output，Returns 的 nfev |
| [NO-D · D2L 作者网站](https://d2l.smola.org/chapter_mdl-dynamics/mdl-neural-odes.html) | 2026-11-30 | 页面显示 §29.2；已核对 §29.2.1.1–29.2.1.3、§29.2.2.1–29.2.2.4 和习题 7 的第 (2) 小问 |

## 待核验

- 页面未采用待核验条目。D2L 的章节位置以上面实打开的作者版本为准。

## 复核

在根目录运行 `python docs/content-research/checks/neural-ode.py`。用有理数复核步进、误差刻度和最小二乘。用解析解、离散反传、独立差分及数值积分核对梯度，顺序映射按给定旋转求端点。成本数据为自拟，未作为训练实测报告。

| 项目 | 结果 |
| --- | --- |
| 主例 | z(1)=4，L=1/2，a(0)=2，解析与数值梯度均为 4 |
| NO-E01–E04 | 终点 81/256，误差约 0.051473；欧拉/Heun 终点 1/2、5/8；符号因子 1/5、−7/5、−1；前向灵敏度 2、损失梯度 4 |
| NO-E05–E08 | 离散四步梯度 125/64，精确 e；4、8、16 步差分通过且连续目标误差下降；反解误差约 0.298096；误差刻度 0.002001、0.0000011 |
| NO-E09–E12 | 伴随从 1 跳到 0，梯度 2；旋转后首坐标 −x；场评估比 31/10、误差比 1/50；θ=18/17、最小损失 2/17 |

## 图谱关系

已核对三项前置。本节点无直接后续，连续归一化流等仅作为范围边界。本轮未发现须报告的疑似错误。
