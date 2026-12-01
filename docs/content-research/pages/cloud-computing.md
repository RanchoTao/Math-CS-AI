# 云计算审核记录

## 来源

于 2026-11-30（东京时间）阅读 CMU、Illinois 和 Tufts 三套独立课程。三者都由按需租用资源和服务分层进入虚拟化与云应用部署。CMU 借自动扩缩、负载均衡和容错项目连接成本与性能。Illinois 对照服务模型，另讲函数与托管存储。Tufts 并列分布式系统、虚拟化和面向云编程的基础。正文从前置的分布式系统和容器推进到弹性、多租户和事件函数，采用 NIST 分层、Kubernetes 比例计算与隔离说明，并用 Berkeley 和 AWS 的原文核对函数边界。

- [CC-C] CMU 15-319/15-619 Fall 2026 课程主页，核对 Overview 的自动扩缩、负载均衡、容错部署和项目成本指标。2026-11-30。[课程页](https://www.cs.cmu.edu/~msakr/15619-f26/index.html)
- [CC-I] Illinois CS 498 Cloud Computing Applications，核对 Course Description 和 Learning Outcomes 的服务分层、Serverless、FaaS 及云端存储。2026-11-30。[课程大纲](https://ws.engr.illinois.edu/custom/getsyllabus.asp?id=2771)
- [CC-T] Tufts CS 118 Fall 2026，核对 Syllabus §1 Description 的分布式基础及 IaaS/PaaS 与应用编排。2026-11-30。[课程大纲](https://www.cs.tufts.edu/comp/118/index.html)
- [CC-N] NIST SP 800-145 正文第 2–3 页，核对 Essential Characteristics 的 Resource pooling、Rapid elasticity、Measured service 和 Service Models 的 IaaS/PaaS/SaaS。另打开标准的发布页。2026-11-30。[标准全文](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf) · [发布页](https://csrc.nist.gov/pubs/sp/800/145/final)
- [CC-H] Kubernetes 的 Horizontal Pod Autoscaling，核对开头的水平和垂直扩缩容、Algorithm details 的公式与就绪状态、Stabilization window。旧路径重定向到已阅读的当前文档。2026-11-30。[当前文档](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/) · [旧路径](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/)
- [CC-M] Kubernetes 的 Multi-tenancy，核对 Control Plane Isolation 下的 Namespaces、Access controls、Quotas 和 Data Plane Isolation 的分工。2026-11-30。[官方说明](https://kubernetes.io/docs/concepts/security/multi-tenancy/)
- [CC-B] Berkeley EECS-2019-3，核对 §2 Figure 1、§2.2 事件驱动和 §3.4 Predictable Performance 的三个冷启动环节。报告的早期产品与费用数值未用于正文。另打开报告目录及重定向入口。2026-11-30。[归档全文](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/Archive/EECS-2019-3.pdf) · [报告目录](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) · [原 PDF 入口](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.pdf)
- [CC-A] AWS Lambda 的 Function code 段落，核对 Write idempotent code 与重复事件。此处只采用幂等原则。2026-11-30。[官方指南](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html)

## 出处核对

- 云服务与计量对应 [CC-N] 正文第 2–3 页的两处小节，区分提供方与使用方掌控的资源。
- 弹性定义、最小副本推导、原创主例与就绪数误区对应 [CC-H] 的开头和 Algorithm details。推导明示均分、总负载固定和至少一个副本的假设。
- 多租户定义及命名空间误区对应 [CC-M] 的 Namespaces、Access controls、Quotas 和控制面以外的隔离。例题只使用合成权限。
- 函数即服务、冷启动及冷热延迟误区对应 [CC-B] §2 Figure 1、§2.2 和 §3.4。事件重复误区对应 [CC-A] Function code 的幂等段。

## 复核

运行 `python docs/content-research/checks/cloud-computing.py`。分数运算、逐窗请求模型、分位数和单进程事务替身独立验证全部题目。

- 主例需求 27/10 核，申请 5 时预计 54%，硬上限 4 时为 67.5%，再少 3/10 核需求才达标。枚举 880 组用户指标和目标，逐个搜索满足目标的最少整数，与取整推导一致。
- CC-E01 按来宾系统和代码的责任区分 IaaS、PaaS、SaaS。CC-E02 现有每副本到达 210，目标 6 副本。CC-E03 获配 8、4，甲剩 1 核需求，跨租户读取被拒绝。
- CC-E04 完结数为 [60,80,160,240]，积压 [0,60,120,40]。CC-E05 容差计算建议 [4,4,4,6]。CC-E06 均值 50 ms、p95 为 40 ms、p99 为 240 ms。
- CC-E07 单域/跨域方案未覆盖 160、60。CC-E08 计数 [3,7,7,5]，唯一 ID 有 3，冲突载荷触发拒绝。CC-E09 费用为 8/5 u，持平为 600000 次，单次 1/20 GB·s。
- CC-E10 均分至少需 3 个，均分后 17/30，原热门分片会继续超目标。CC-E11 上限及零负载分别返回 (5,4,否)、(1,1,是)。CC-E12 两方案的峰值及副本时长分别 (120,7)、(0,12)。
- 项目参考测算按每窗 64 条目标，申请 [1,3,4,3]。立即就绪时积压全为 0，晚一窗时 [0,60,40,0]，副本时长 11、9。另核对零负载和上限使目标无解。

## 待核验

- 正文无待核验项。资料之外的费用、到达量和故障均为合成案例。

## 图谱与边界

- L4，必要前置为分布式系统、虚拟化与容器，直接后续为模型服务与部署。前置的原理和后续的推理优化分别由相应节点讲解。未发现图谱关系疑点。
