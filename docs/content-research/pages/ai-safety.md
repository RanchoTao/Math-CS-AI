# AI 安全审核记录

队列第 152 页，按标准 v2 起草。原文实开日期为 2026-11-30（JST）。

## 来源

- **[AISN] NIST AI RMF 1.0**。2026-11-30 实开 NIST AI 100-1 正文。核对第 1.1 节风险、影响和后果，第 1.2.1 节度量的局限，第 3.2 节 Safe，第 5.3 节 Measure 及表 3 MEASURE 2.1、2.3–2.6、3.2，表 4 MANAGE 1.4、2.1、2.3–2.4、4.1。<https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf>
- **[AISP] Google People + AI Guidebook，Errors + Graceful Failure**。2026-11-30 实开原章。核对 ➀ Define “errors” & “failure”、➁ Identify error sources、➂ Provide paths forward from failure，及其输入、预测、相关性和系统协调等说明。<https://pair.withgoogle.com/chapter/errors-failing/>
- **[AISM] Microsoft HAX Toolkit，Guideline 10**。2026-11-30 实开工具包条目及其研究论文。核对 Guideline 10 Scope services when in doubt、G10-A 与 G10-C，以及论文表 1 中 G9 与 G10 的对应。<https://www.microsoft.com/en-us/haxtoolkit/guideline/scope-services-when-in-doubt/> · <https://www.microsoft.com/en-us/research/wp-content/uploads/2019/01/Guidelines-for-Human-AI-Interaction-camera-ready.pdf>
- **[AIST] Breck 等，《The ML Test Score: A Rubric for ML Production Readiness and Technical Debt Reduction》**。2026-11-30 实开作者机构的出版物索引及全文。核对第 III 节 Model 2、Model 6，第 IV 节 Infra 4、6、7，第 V 节 Monitor 2、3、7。<https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/> · <https://storage.googleapis.com/gweb-research2023-media/pubtools/4156.pdf>
- **比较材料**。2026-11-30 实开 Amodei 等《Concrete Problems in AI Safety》摘要及正文。第 1 节按目标、监督与环境变化组织事故类型。本文采用与当前节点及合成工作流贴合的 [AISN]、[AISP] 和 [AIST]，更深入的目标与反馈研究由 AI 对齐处理。<https://arxiv.org/abs/1606.06565> · <https://arxiv.org/pdf/1606.06565>

三套独立体系提供不同的证据。NIST 把运行条件、风险后果、剩余风险和监测放进统一框架。Google PAIR 从使用情境解释错误与继续路径，Google 工程团队补充模型切片、上线前验证和运行监测。Microsoft HAX 把证据不足时的限制、澄清和替代策略写成可用于界面设计的准则。页面把重复出现的评测、控制、复核、监测和恢复概念写成合成分流，但每项数值与区间均来自本项目的固定假设。

## 出处核对

| 页面内容 | 已核对位置及结果 |
| --- | --- |
| 失效模式 | [AISP] ➀ 与 ➁ 核对错误来源及使用情境的影响。[AIST] 第 III 节 Model 2、第 V 节 Monitor 2–3 补充代理指标、输入与组件衔接。页内的条件、症状、后果和证据是教学记录格式。 |
| 风险及覆盖 | [AISN] 第 1.1 节以事件可能性和后果程度描述风险，表 4 MANAGE 1.4 说明残余风险。第 1.2.1 节、表 3 MEASURE 2.1、2.3、2.5、3.2 支持记录评测工具、运行范围和证据限制。 |
| 弃权、复核、降级 | [AISM] Guideline 10、G10-A、G10-C 说明澄清及替代路径，[AISP] ➂ 支持为失败后继续任务保留路径。三个执行分支由项目自行构造。 |
| 运行监测和回退 | [AIST] 第 IV 节 Infra 7 支持保留可回退版本，第 V 节 Monitor 2、Monitor 7 支持追踪输入变化及晚到标签。[AISN] MANAGE 2.3–2.4、4.1 对照恢复、停用和上线后监测。 |
| 主证明和主例 | [AISN] 第 1.1 节、MEASURE 2.3、2.5、2.6、MANAGE 1.4 与 2.1 确立要区分覆盖、残余及资源。[AISN] 对该教学例的损失权重和三分支公式没有作出规定。样本、分数、公式和缺失区间全部自行写作。 |
| 误区一和二 | [AISN] MEASURE 2.3–2.6 核对部署条件与外推局限，第 5.3 节和 MANAGE 2.1 核对人机组合和资源因素。[AIST] Model 6 查看重要切片。 |
| 误区三和四 | [AIST] 第 V 节 Monitor 7 直接讨论线上标签可能迟到，第 IV 节 Infra 6–7 和第 V 节开头分别讨论受控验证、回退与持续观察。 |

## 复核

运行 `python -X utf8 docs/content-research/checks/ai-safety.py`，退出码 0。Python 标准库分数计算、集合及有限枚举用于下表，所有记录为本项目合成。

| 项目 | 复核方法与结果 |
| --- | --- |
| 主例 | 逐条计算并按路径相比。基线总分 `15`、残余总分 `6`，两均值 `1.5`、`0.6`。绝对降幅 `0.9`，相对降幅 `60%`，自动覆盖 `50%`。 |
| AIS-E01 | 合成信号核查新格式、吞吐量与合格件数方向不同、必填项缺失和到达超过完成四种现象。因果判断还要按题解收集可反证的分项证据。 |
| AIS-E02 | 枚举严重度大于零的事件，基线 `5/10`，残余 `3/10`。核对复核纠正率按数 `1/2`、按分 `2/3`，以及频率乘条件平均严重度得到总体平均。 |
| AIS-E03 | 仅把分值 `3` 的一条记录改为已纠正复核。自动覆盖 `4/10`、自动错印率 `1/4`、总体 `2/10`，残余严重度 `3/10`，复核量加 `1`。 |
| AIS-E04 | 枚举未评分记录可取的整数分，并用逐条范围复推连续区间，两次均界于 `[1/2,4/3]`、`[5/6,5/4]`，跨过 `1`。 |
| AIS-E05 | 在已知残余分中加一项新错，得到严重度 `9/10`。暂缓成本总计 `1`，同量纲假设下联合均值 `1`。 |
| AIS-E06 | 精确分数核对标准切片 `8%`、少见切片 `40%`、合计 `2/15`，只有少见切片触发 `20%` 阈值。新权重情景为 `16%`。 |
| AIS-E07 | 运行合成路径汇总，已知总分 `5`、未知数 `1`、区间 `[1,2]`。空数据、未知路径、超出范围的分数或缺复核说明会报错。 |
| AIS-E08 | 逐窗队列完成 `2,3,3,3`，积压 `0,2,0,1`，第二窗触发。全程总数守恒。 |
| AIS-E09 | 同分母比较，两版残余错印 `15%,10%`、自动覆盖 `70%,50%`，新方案超容量 `1` 条。 |
| AIS-E10 | 复核率 `10%,40%,45%,5%`，连续达阈的首次触发为第 `3` 窗，待标签合计 `9`。 |
| AIS-E11 | 合格连续长度 `1,0,1,2`，第 `4` 窗结束可恢复。 |
| AIS-E12 | 精确分数计算两个范围 `[0.38,0.63]`、`[0.32,1.32]`，最大未覆盖权重 `3/46`，回代上界恰为 `0.7`。 |

独立复推时先确认三个路径互斥且完备，再用同一批记录及分母相减。人工无新错、暂缓阻断当前动作和统一可加量规是非负降幅的条件。未知分数界使用声明过的有限最大值，而非把缺失样本计为零。例子和练习逐条限于抽象分值、合成馆藏标签与离线状态。

知识页 schema 零错误，C01–C11 共 11 项预检通过。C10 用实际图谱节点和内存中的拟登记摘要核对。

## 待解决

- Tavily 检索返回 432 配额超限，随后通过原站实开原文。四份采用资料均有核验正文与出处。
- 必要前置为机器学习、AI 评测。保留其指标计算和切片观念，展开控制如何改变实际后果、复核负担与运行监测。与 AI 治理的制度性职责和 AI 对齐的目标机制分开。未发现图谱疑点。
