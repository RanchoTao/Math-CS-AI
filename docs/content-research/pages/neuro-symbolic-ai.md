# 神经符号 AI

核验日期为 2026-12-01（JST）。

## 成熟实现

- DeepProbLog 在查询实例化时将神经输出作为概率选项，先编译查询的布尔事件，再计算查询概率与梯度。核对 §4 DeepProbLog Inference、Figure 1、§5 Learning in DeepProbLog 和 Figure 2。[DeepProbLog 原文](https://arxiv.org/pdf/1805.10872)
- Mao 等对视觉对象表示运行组合式程序，另外留出属性组合、场景规模和问题深度。核对 §3.1 的 Quasi-symbolic program execution、Figure 4(B)、§4.3–§4.4。[NS-CL 原文](https://arxiv.org/pdf/1904.12584)
- Ellis 等从有限规格搜索有用程序，组合神经识别模型与可复用原语。核对 Wake/Sleep Program Learning 的候选排序、抽象和 replay 段、Figure 2、式 (1) 对输入输出似然的解释。[DreamCoder 原文](https://arxiv.org/pdf/2006.08381)
- Badreddine 等对符号赋连续真值，给出可优化的合取、蕴含与聚合。核对 §2.2、§2.4 的未稳定化与稳定化算子、§3.2 的优化。习题用未稳定化定义以便精确手算。[LTN 原文](https://arxiv.org/pdf/2012.13635)

共同核心是用结构化规则或程序解释神经输出，检查连接接口与可验收目标。DeepProbLog 处理查询概率，LTN 以软真值优化约束，NS-CL 显式执行程序并做组合留出，DreamCoder 更侧重候选归纳与重用。页面的形式校验门槛用于解释证据边界。

## 待核验

正式采用的四份原文均打开。初筛两个编号打开后题名分别为 Domination in 3-tournaments 和 Efficient Approximation Schemes for Stochastic Probing and Selection-Stopping Problems，偏离主题且未列来源。[3-tournaments 初筛](https://arxiv.org/pdf/1602.01697) · [Stochastic Probing 初筛](https://arxiv.org/pdf/2007.13121)

未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/neuro-symbolic-ai.py` 用标准库精确枚举、中心差分和有限程序求值，打印并断言主例与 NS-E01–E12。主例查询 3/8、偏导 5/8；E01 只增 (a,c)；E02 5/12；E03 7/10；E04 对 a、z 为 −5/3、−2/5；E05 真值 1/5、2/5；E06 4/5 和 1；E07 计数 2；E08 仅 x+1；E09 120；E10 训练 4 组合；E11 提升 6/25、4/25；E12 三率 4/5、1/2、5/8。
