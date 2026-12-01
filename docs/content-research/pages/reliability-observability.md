# 可靠性与可观测性审核记录

## 来源

六条登记来源均于 2026-11-30（JST）打开并核对正文。五条网页直接 GET 返回 HTTP 200，Amazon 原文 PDF 范围 GET 返回 HTTP 206。

| 标签 | 一手材料 | 当日打开后核对的位置 |
| --- | --- | --- |
| RO1 | [The Site Reliability Workbook 第 2 章 Implementing SLOs](https://sre.google/workbook/implementing-slos/) | What to Measure: Using SLIs 中好事件与总数的比例、SLI specification 与 SLI implementation、预算示例。表 2-4 允许失败数，Choosing an Appropriate Time Window 滚动与日历窗，Decision Making Using SLOs and Error Budgets 的行动口径。 |
| RO2 | [The Site Reliability Workbook 第 5 章 Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/) | Alerting Considerations 的精确率、召回、检测和重置时间。4: Alert on Burn Rate 的图 5-4、表 5-4 和时长权重的预算公式。6: Multiwindow, Multi-Burn-Rate Alerts 的图 5-6 与长短窗同时满足的示例。Low-Traffic Services and Error Budget Alerting 讨论小分母。 |
| RO3 | [Site Reliability Engineering 第 6 章 Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) | The Four Golden Signals 的延迟、流量、错误与饱和度。延迟条目分成功请求与失败请求，Worrying About Your Tail 讨论均值难以揭示尾部。 |
| RO4 | [OpenTelemetry Observability primer](https://opentelemetry.io/docs/concepts/observability-primer/) | Reliability and metrics 的遥测及指标，Understanding distributed tracing 下 Logs、Spans、Distributed traces，核对时间戳、操作区间、父子结构及瀑布图。 |
| RO5 | [Azure Well-Architected Framework Architecture strategies for reliability testing](https://learn.microsoft.com/en-us/azure/well-architected/reliability/reliability-test) | Use fault injection and chaos engineering 的失效场景和可检验假设、范围控制与停止、基线比较及改进反馈。 |
| RO6 | [Amazon Builders’ Library，Instrumenting distributed systems for operational visibility](https://d1.awsstatic.com/builderslibrary/pdfs/instrumenting-distributed-systems-for-operational-visibility.pdf) | 印刷第 7 页 Request log best practices → How we log 的每请求结构记录，第 10 页的追踪标识传播与分状态延迟，第 11 页 Application log best practices 的请求标识。 |

### 教学实现比较

Google SRE、Azure Well-Architected 与 Amazon Builders’ Library 提供独立的工作手册或实践教学。三者都要求用可测信号检验服务行为，并能把测量连到调查或可靠性改进。Google SRE 以用户 SLI、预算和行动为主，Azure 以失效假设、基线和演练恢复为主，Amazon 以请求级遥测生成、状态分桶和跨服务关联为主。OpenTelemetry 提供独立的信号和跨度术语，帮助核对同一请求的证据链。正文取服务级口径、聚合和诊断、告警回放及受控演练，厂商部署步骤留在原资料。

## 出处核对

- 「服务级指标」「服务级目标与错误预算」分别核对 RO1 第 2 章 What to Measure: Using SLIs 和 Choosing an Appropriate Time Window。整数上限用好事件阈值直接移项。入口看不见的请求以原文的观测实现区别和 RO-E10 复算。
- 「错误预算消耗率」及其误区核对 RO2 第 5 章 4: Alert on Burn Rate。教材用时长占比描述消耗，本文明示请求型 SLO 的精确式 r×n/N，再用两个时段平均流量相等作为时长代换条件。
- 「指标、日志与分布式追踪」核对 RO4 的 Reliability and metrics、Logs、Spans 与 Distributed traces。追踪标识跨组件传播核对 RO6 第 10 页。跨度重叠和未覆盖时长的计算为原创合成例。
- 「故障演练」核对 RO5 的 Use fault injection and chaos engineering。正文选本地合成事件，假设、停止和恢复判据应在回放前记下。
- 主例中的长短窗联合条件核对 RO2 第 5 章 6: Multiwindow, Multi-Burn-Rate Alerts 的图 5-6 和同时满足规则。原教材示例的门槛不同，本文使用自编数据及 3 倍与 2 倍门槛。
- 「健康检查能证明用户 SLO」误区核对 RO1 的 SLI implementation 示例。「多条日志等于多次坏请求」误区核对 RO6 第 7、10、11 页。「子跨度可直接相加」误区核对 RO4 的 Distributed traces 和时间区间表示。
- 阅读指导核对 RO3 四个黄金信号。为明确区分两类口径，服务故障演练测请求完成、延迟和恢复。模型监控还要特征、预测与标签的证据，本页仅在边界点名。

## 复核

从仓库根目录运行 `python docs/content-research/checks/reliability-observability.py`。标准库分数、整数、窗口计数和集合逐项断言并输出。主例及 12 道练习均使用自编事件，脚本无网络连接。

| 项目 | 复核方法与结果 |
| --- | --- |
| 主例 | 允许坏比例 1/200，预算 60。长窗坏比例 3/200、消耗率 3，消耗 27/60=9/20。用实际请求权重也得 9/20，时长代换只得 3/8。短窗坏比例 1/125、消耗率 8/5，联合规则不触发。 |
| RO-E01 | 过滤后合格条目 1、2、3、4、7，好条目 1、2、7，SLI=3/5。 |
| RO-E02 | 三种口径为 47/50、85/94、17/20。联合坏 30，由 12 个失败和 18 个慢成功构成。 |
| RO-E03 | 各区域比例 9/10、99/100。按请求汇总 90/91，显示为 98.90%。两区域等权 189/200，即 94.50%。 |
| RO-E04 | 原预算 333/100，整数最多 3。坏 4 时 SLI=329/333，消耗 400/333，未达标。 |
| RO-E05 | 预算 50，坏比例 3/200，消耗率 15/2，体量占比 1/25。直接按坏数或乘体量占比均得 3/10，空窗无可用消耗率。 |
| RO-E06 | 甲 (4,5/2) 触发，乙 (4,5) 短窗样本不足，丙 (3,5) 长窗未达到门槛。附加测试中空短窗返回未知消耗率，合成终态到齐后重放为触发。 |
| RO-E07 | 每段增量 (25,4,14)，总增量 43，直接末减首为 −82。 |
| RO-E08 | 7 条日志、3 条 WARN 或 ERROR、3 个唯一终态、1 个坏终态。坏比例 1/3，SLI 2/3。 |
| RO-E09 | 根跨度 120 毫秒，两个子跨度 40、80 毫秒，重叠 30 毫秒，并集 [10,100) 长 90 毫秒，根中未覆盖 30 毫秒。 |
| RO-E10 | 找到 111 个结果，观测好比例 36/37，缺失 9 个。真实 SLI 在 9/10 至 39/40。 |
| RO-E11 | 告警间隔 5 分钟，达到目标。恢复确认 13 分钟，迟于目标 3 分钟。 |
| RO-E12 | 甲的真阳性、误报、漏报、真阴性依次是 2、2、1、1，精确率 1/2、召回率 2/3，漏 5。乙依次 2、0、1、3，精确率 1、召回率 2/3，漏 4。 |

## 待解决

- 登记链接均已核验。还打开了 [Amazon Builders’ Library 的原出入口](https://aws.amazon.com/builders-library/instrumenting-distributed-systems-for-operational-visibility/)，该地址现转到 AWS Builder Center。正文登记官方原文 PDF 的页码定位。
- 未发现图谱疑点。页面用软件工程的测试和分布式系统的调用链概念，无图谱直接后续。模型监控是独立节点，正文仅提到主题分工。
