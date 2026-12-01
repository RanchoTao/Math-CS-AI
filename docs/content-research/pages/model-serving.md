# 模型服务与部署（model-serving）

- 阶段与范围。L5，AI 系统与大规模工程。使用推理系统、云计算先修，聚焦模型接口、版本、弹性伸缩和灰度过程。
- 成熟实现与共同核心。TensorFlow Serving 通过显式版本策略和可移动标签支持多版本；Kubernetes 以部署控制器、探针和 HPA 管理副本、端点及弹性；Istio 可把线上请求镜像给另一个版本；Google SRE 以稳定组和候选组的同时观测指导放量。共同核心是把实际版本、就绪状态、流量和指标对应，并保留可回退的已加载路径。
- 主要差异。TensorFlow 的标签决定模型版本，Kubernetes 滚动更新决定副本替换，Istio 镜像不替换真实响应，SRE 的灰度用部分真实回包做对照。本页把这些方法放在同一发布次序中说明，实验为本地模拟口径。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [SV-T · TensorFlow Serving Configuration](https://www.tensorflow.org/tfx/serving/serving_config) | 2026-11-30 | Serving a Specific Version of a Model、Serving Multiple Versions of a Model、Assigning String Labels to Model Versions，含先加载和回滚 |
| [SV-D · Kubernetes Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) | 2026-11-30 | Rolling Update Deployment、Max Unavailable、Max Surge、Min Ready Seconds 与 Terminating Pods |
| [SV-P · Kubernetes Liveness, Readiness, and Startup Probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/) | 2026-11-30 | Types of probe、Probe outcome、successThreshold；原旧链接会跳到此落地地址 |
| [SV-A · Kubernetes Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/) | 2026-11-30 | Algorithm details 的比率和取整，与缺失指标及就绪状态处理 |
| [SV-S · Google SRE Workbook Canarying Releases](https://sre.google/workbook/canarying-releases/) | 2026-11-30 | Canary Implementation、Minimizing Risk to SLOs and the Error Budget、Choosing a Canary Population and Duration、Requirements on Monitoring Data |
| [SV-M · Istio Mirroring](https://istio.io/latest/docs/tasks/traffic-management/mirroring/) | 2026-11-30 | Mirroring traffic to httpbin-v2 中的 mirrorPercentage 和影子响应丢弃 |
| [Kubernetes 探针旧链接](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/) | 2026-11-30 | 验证跳转到已读正文 |

## 待核验

- KServe 的 latest/v1beta1 灰度候选返回空正文，未引用其字段或版本。真实灰度与影子语义分别由本轮打开的 Google SRE 与 Istio 一手来源支持。 [KServe 候选](https://kserve.github.io/website/latest/modelserving/v1beta1/rollout/canary/)

## 复核

在仓库根目录运行 `python docs/content-research/checks/model-serving.py`。用有理数核对流量、错误率、路由规则、探针状态和副本容量；用整数排序核对 P95，用有理数幂精确检查零失败时的 299 条边界。数据均为教学模拟，未操作生产部署。

| 项目 | 结果 |
| --- | --- |
| 主例 | 20 000 请求、38 与 20 条分组错误，总率 0.29%，固定条件下候选份额上限 1/6 |
| SV-E01–E04 | 请求数据 48、72 B；稳定标签变化 7→8→7；副本可用底线 6、活动上限 9；就绪于 15 s |
| SV-E05–E08 | 目标 6 个副本，需另 2 个就绪；整体 P95 100 ms 对分组加权 19 ms；样本分桶 1/2；真实分流与镜像执行量 100、120/s |
| SV-E09–E12 | 200 条零错误的上界约 1.4867%，1% 目标至少 299 条；放流测试拒绝、通过、拒绝；预处理输出 1、−1；放量判定观察、晋级、回滚 |

## 图谱关系

本轮未发现须报告的疑似错误。图谱无直接后续，模型监控和 MLOps 只作同群边界。
