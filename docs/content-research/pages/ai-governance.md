# AI 治理｜ai-governance

## 来源

以下正式及背景材料均于 2026-11-30（JST）实际打开。

| 实现 | 实开地址与侧重 |
| --- | --- |
| NIST | [AG-N AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf?download=true)和 [AI RMF Playbook 入口](https://airc.nist.gov/airmf-resources/playbook/)。核对四项活动、评估与处置表、反复监测及组织岗位安排。正文使用定版 1.0 核对表号与条目。 |
| OECD | [AG-O Advancing accountability in AI](https://www.oecd.org/content/dam/oecd/en/publications/reports/2023/02/advancing-accountability-in-ai_753bf8c8/2448f04b-en.pdf)、[Governing with Artificial Intelligence 的相关章](https://www.oecd.org/en/publications/2025/06/governing-with-artificial-intelligence_398fa287/full-report/enablers-guardrails-and-engagement-for-unlocking-trustworthy-ai_2f817983.html)。核对个人、群体及社会影响、持续记录和独立复查，后一页的 Impact assessments 与 Algorithmic audits 用于对照。 |
| UNESCO | [AG-U Ethical Impact Assessment](https://www.unesco.org/ethics-ai/en/eia)。核对范围问题、原则实施、潜在影响及跨角色参与。 |
| Government of Canada | [AG-C Algorithmic Impact Assessment](https://www.canada.ca/en/government/system/digital-government/digital-government-innovations/responsible-use-ai/automated-decision-making/algorithmic-impact-assessment.html)。用于对照明确适用情境下的影响等级、职责和变更触发。正文只比较该工具网页中可见的制度设计。 |
| Mitchell 等 | [AG-M Model Cards for Model Reporting](https://arxiv.org/pdf/1810.03993)。核对可追踪的模型、预定用途、分组分析和指标选择。 |

NIST、OECD、UNESCO 以及加拿大工具都处理使用场景、影响对象、评估和责任。NIST 用四个相互作用的职能及分项条目，OECD 把问责与影响范围、持续查验和沟通相连，UNESCO 将社会影响与获取相关方意见放进实际执行步骤。加拿大 AIA 展示对明确适用项目按影响等级配置保障，模型卡侧重模型报告。正文采用这些共同线索，并以虚构文化中心场景演练一项内部审批条件。

## 出处核对

- [AG-O] 图 1.1，§5 及 §5.1 的 Monitor and review 核对生命周期、决策留痕与持续复审。[AG-N] 表 1 GOVERN 1.3–1.7、2.1–2.3 核对风险容忍度、岗位职责及退出。该框架在 Executive Summary 自述设计为自愿采用，页面不把它表述为法律约束。
- [AG-U] When should the EIA be conducted?、Structure of the EIA、How to conduct the EIA 第 5 阶段核对利益相关者、用途、采购及活动影响。[AG-C] §2.2 Impact levels、§3 Instructions 核对影响持续性、可逆性、比例适当及功能范围变化。正文没有移植评级分数。
- [AG-N] 表 2 MAP 3.5、5.1–5.2 核对人工监督、影响量级及反馈。表 3 MEASURE 1.1–1.3、2.1 及 3.3 核对独立评估、指标和异议渠道。表 4 MANAGE 1.1–1.4、3、4.1–4.3 核对继续、剩余风险、第三方和运行纠正。
- [AG-M] 图 1、§4.1 Model Details、§4.2 Intended Use、§4.3 Factors、§4.4 Metrics、§4.7 Quantitative Analyses 核对版本、适用用途、阈值和分组计算。主例的渠道、最小样本、上限、三个状态、人工签审条件及所有成绩都属本页合成假设。
- 本页的批准通过集合只刻画教学政策。岗位配置最小修补、逻辑缺失界、窗口触发与人工容量均由本页编写，不套用任何机构的等级或时限。

## 复核

运行 `python -X utf8 docs/content-research/checks/ai-governance.py`。Fraction 复核分组率、总体率、时效和容量；穷举证据缺失状态、二元硬条件和两组门槛。用单项合成规则校验版本匹配、角色独立性和连续超限，未接入任何在用排程。

| 项目 | 实跑结果 |
| --- | --- |
| 主例 | V1 电子 5%、纸质 12.5%、总体 7.5%，暂停。V2 电子 5%、纸质 7.5%、总体 7/120，试点门槛通过。 |
| 推导 | 两组数据共核验 18,225 个固定证据组合，阈值从 10% 收为 8%、最小分母从 40 增为 41，未出现反向通过。 |
| AG-E01 | 文案留痕、覆盖范围重评、自动安排暂停并重评。满足题设的合成触发表逐项断言。 |
| AG-E02 | 分组 2/45、3/10，总体 7/100。纸质分母不足时状态为待复核。 |
| AG-E03 | 上限 10% 为通过、暂停、待复核，8% 为暂停、暂停、待复核。 |
| AG-E04 | 只有 A 匹配。B、C、D 分别与数据、模型和用途不符。 |
| AG-E05 | 已填 4 项，独立性冲突、暂停岗位缺失各一项；合成候选中至少更动 2 项。 |
| AG-E06 | 1024 种填充，已核率 1/20，全窗口范围 1/25 至 6/25。 |
| AG-E07 | 14 件中 12 到期，2 逾期，逾期率 1/6。 |
| AG-E08 | 两加权均值 44/5、34/5 分钟，总体减少 2 分钟，纸质组增加 2 分钟。 |
| AG-E09 | 连续超限计数 0、1、2、0，首次触发第 3 窗；恰等于阈值会重置连续计数。 |
| AG-E10 | 当前候选与已有模型卡、评测证据的版本均不匹配。 |
| AG-E11 | 原队列 3 小时清空；两小时目标下至少每小时 9 件。 |
| AG-E12 | 8 组合中 7 暂停、1 通过。 |

## 待解决

- 正式引文均已定位，没有待核验项。UNESCO 正式引用其公开工具说明，未引用其另载表单中没有实读的题目。
- 未发现图谱疑点。AI 安全提供失效与控制证据，数据治理与合规提供来源和用途管理。本节点结论集中于职责、影响和制度性反馈，图谱没有直接后续。
