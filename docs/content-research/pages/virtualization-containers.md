# 虚拟化与容器审核记录

队列第 148 页，按标准 v2 起草。来源实开日期为 2026-11-30（JST）。

## 来源

- **[VCN] NIST SP 800-190，Application Container Security Guide**。2026-11-30 实开。核对第 2.1 节实例与外部持久状态、第 2.2 节及图 2 的三种部署拓扑、承载内核、命名空间、资源及文件系统虚拟化。核对第 2.3 节图 3，以及第 2.3.1、2.3.2、2.3.3 节的镜像、注册表和实例替换。<https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-190.pdf>
- **[VCK] Linux Kernel Documentation，Control Group v2**。2026-11-30 实开。核对 What is cgroup? 的进程组织和分层资源控制、CPU Interface Files 的 cpu.max 及适用调度类、Memory Interface Files 的 memory.high、memory.max、memory.events。<https://docs.kernel.org/admin-guide/cgroup-v2.html>
- **[VCI] Open Container Initiative，OCI Image Manifest Specification**。2026-11-30 实开规范页与官方代码仓库的完整规范正文。核对 Image Manifest 的索引区分、Image Manifest Property Descriptions 中 config 和 layers 引用、基础层及顺序。<https://specs.opencontainers.org/image-spec/manifest/> · <https://github.com/opencontainers/image-spec/blob/main/manifest.md>
- **[VCR] Open Container Initiative，OCI Runtime Specification**。2026-11-30 实开规范页与官方仓库正文。核对 State 的 status 字段，Lifecycle 第 1–2、6–8、10–12 步和 Operations 的 Query State、Create、Start、Delete。两份 OCI 规范属于一套。<https://specs.opencontainers.org/runtime-spec/runtime/> · <https://github.com/opencontainers/runtime-spec/blob/main/runtime.md>
- **[VCS] Kubernetes，Resource Management for Pods and Containers**。2026-11-30 实开。核对 Requests and limits、CPU resource units、Memory resource units、How Pods with resource requests are scheduled、How Kubernetes applies resource requests and limits、Monitoring compute & memory resource usage 及 Consuming extended resources。也实开 Pods 正文开头，核对容器组合及共同调度。<https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/> · <https://kubernetes.io/docs/concepts/workloads/pods/>
- **[VCD] Kubernetes，Deployments**。2026-11-30 实开。核对正文开头对期望状态的控制、Creating a Deployment 的状态输出、Strategy 内 Rolling Update 的 Max Unavailable 和 Max Surge，及 Min Ready Seconds、Terminating Pods。与 [VCS] 计作一套文档。<https://kubernetes.io/docs/concepts/workloads/controllers/deployment/>
- **补充比较**。2026-11-30 实开 Microsoft Learn 的 Containers vs. virtual machines，核对 Windows 比较表的 Operating system、Isolation 及 Persistent storage。文章保留 NIST 更适合多种部署拓扑的说明。<https://learn.microsoft.com/en-us/virtualization/windowscontainers/about/containers-vs-vm>

四套采用材料均区分工作负载、执行环境与支撑资源，关注点各有侧重。NIST 提供部署拓扑以及打包、分发、部署的全链视图。Linux 内核文档讲如何在内核层按资源设置和执行控制。OCI 规定镜像和运行时互操作的对象与状态。Kubernetes 文档把单实例进一步组织成调度请求和声明式更新。共同主题在页内通过区分承载内核、资源视图、资源账本、镜像内容和运行状态串联。

## 出处核对

| 页面内容 | 原文位置及核对结果 |
| --- | --- |
| 虚拟机及承载内核 | [VCN] 第 2.2 节图 2 与图后正文分别展示虚拟机、裸机容器、虚拟机内的容器，并说明虚拟硬件与客户操作系统。 |
| 容器资源视图和控制组 | [VCN] 第 2.2 节 Namespace isolation 和 Resource allocation 分别谈视图、资源。[VCK] What is cgroup? 对照层次化进程组织、控制器及父子约束，CPU Interface Files 与 Memory Interface Files 对照执行语义。 |
| OCI 镜像清单 | [VCI] Image Manifest、Image Manifest Property Descriptions 的 config 和 layers 明确配置引用、层序和基础层位置。正文中的 Python 字典是教学用的有序规则模型。 |
| OCI 运行时生命周期 | [VCR] State 的 status 和 Lifecycle 第 1–2、6–8、10–12 步支持创建、执行、退出和回收。Operations 的 Start 对无效状态报错，Query State 对不存在的记录报错，Delete 清理实例创建的资源并保留已有外部资源。 |
| 请求、限制和观测 | [VCS] Requests and limits、调度及应用限制两小节区分三个口径。Pods 文档开头核对共置和共调度。[VCK] 验证 CPU 周期带宽和内存硬限制属于内核层语义，内存值可在特定条件下短时超过。 |
| 主推导、主例和第二条误区 | [VCS] How Pods with resource requests are scheduled 明确逐类资源约束，且即时观测低仍无法替代请求。两维串行准入和按编号释放的证明是本页模型。模型容许登记等于容量，未将任意实际平台的容量语义等同于该模型。 |
| 第一和第三条误区 | [VCN] 第 2.2 节图 2、Filesystem virtualization、第 2.3.1 节支持共享内核、只读层复用与写时复制。 |
| 第四条误区与滚动替换 | [VCR] State 以用户程序开始执行且未退出刻画 running。[VCD] Creating a Deployment 与 Min Ready Seconds 区分副本计数，Rolling Update 的 Max Unavailable、Max Surge 确认向下及向上取整，Terminating Pods 说明在结束前仍可能占用资源。 |

## 复核

运行 `python -X utf8 docs/content-research/checks/virtualization-containers.py`，退出码 0。脚本使用 Python 标准库、整数、分数和合成字典数据。

| 项目 | 复核方法与结果 |
| --- | --- |
| 主例 | 重放六个事件并在每一步验证逐轴不超过容量，顺序为 `(3,6),(5,11),(5,11),(7,15),(5,10),(8,16)`。C 候选 `(9,14)`，拒绝。最终账本 A、D、E 的总和恰等于容量。 |
| VC-E01 | 从容器到内核的映射分别给出两组 `3+2` 容器和一组五容器，所依赖的承载内核数为 `2` 或 `1`。 |
| VC-E02 | 两个视图各有 `2` 条，四个宿主编号互异，本地编号 `1` 映射不同。请求 `800` MiB，剩余 `224` MiB。 |
| VC-E03 | 用同一个函数应用两种顺序，输出 `{app:2,cfg:q}` 和 `{app:2,cfg:p}`，输入层和两个结果均按字典核对。 |
| VC-E04 | 单独需求 `54,48` MiB，总计 `102`。去重 `65`，节省 `37`，已有 J、P 时新增 `26`。 |
| VC-E05 | 重放事件得到三次错误，状态序列为 `无记录,created,running,stopped,stopped,无记录,无记录`。 |
| VC-E06 | 原实例观察模板 `20`、临时值 `3`、外部累计 `4`。替换后模板 `10`、临时键缺失、外部累计 `4`。 |
| VC-E07 | 六个账本修改标记为 `(真,真,假,真,假,假)`，最终只保留 A，合计 `(2,5)`。 |
| VC-E08 | 大任务优先接纳 `1` 项、合计 `(6,10)`。小任务优先接纳 `3` 项、合计 `(6,9)`。两条轨迹均守逐轴界。 |
| VC-E09 | 当前请求为 `(1000,896)`，候选和为 `(1100,1024)`，因 CPU 拒绝。内存上限之和 `1408` MiB，比较用的观测值独立。 |
| VC-E10 | 整数计算得不可用量 `1`、可用下界 `4`、可额外创建 `2`、计划总数 `7`。资源只容纳 `6`，先创建一个达 `(6,12)`，随后释放旧副本回到 `(5,10)`。 |
| VC-E11 | 三轮新建数为 `0,1,0`，最后一轮只有 `1` 个就绪、`2` 个启动中。 |
| VC-E12 | 计算原始五对差值 `(11,1,12,8,10)`，其差值中位数 `10` ms，分别计算组中位数 `122,114` ms 后相减为 `8` ms。 |

证明独立复推了账本初值、逐轴检查、拒绝保持原状与通过原编号释放四个步骤，退出只改变对应登记。资源等号、重复编号、释放未知编号、同一批请求不同顺序均有脚本检查。

知识页 schema 零错误，C01–C11 共 11 项预检通过，C10 以内存中的拟登记摘要对照当前图谱节点。

## 待解决

- 已采用的六份正文均可核对。Tavily 检索返回 432 配额超限，随后直接打开一手网页。OCI 规范站入口的提取结果只有页面元数据，精确原文位置使用已打开的官方仓库正文。
- 图谱必要前置为操作系统和计算机体系结构，直接后续为云计算。本页只要求进程、执行权级、物理资源与虚拟内存等已有能力。用单机记账和少量副本说明编排，实例数据均为合成，未发现图谱疑点。
