# 软件架构审核记录

## 来源

六条登记 URL 均于 2026-11-30（JST）打开并逐条核对正文。终端复查收到一条 HTTP 200 与五条 HTTP 206。

| 标签 | 一手材料 | 当日打开后核对的位置 |
| --- | --- | --- |
| SA1 | [CMU SEI，Architecture Tradeoff Analysis Method Collection](https://www.sei.cmu.edu/library/architecture-tradeoff-analysis-method-collection/) | Description 第 5、6、8 步。按质量属性场景确定高优先级目标，分析方法、风险、敏感点和权衡。 |
| SA2 | [iSAQB CPSA Foundation Level 课程标准 2025.1-rev2-EN](https://public.isaqb.org/curriculum-foundation/curriculum-foundation-en.html) | 第 2 章 LG 02-04 的质量场景。第 3 章 LG 03-06、LG 03-07、LG 03-08 的依赖、接口和风格。第 4 章 LG 04-05、LG 04-06、LG 04-08 的视图、接口与决策。第 5 章 LG 05-02、LG 05-03 的质量分析和实现符合性。 |
| SA3 | [The arc42 method](https://arc42.org/method/) | 1 · Clarify requirements、2 · Design structures、4 · Communicate and document、5 · Accompany the implementation、6 · Analyze and evaluate。核对静态构件、运行视图、接口及迭代反馈。 |
| SA4 | [Azure Architecture Center，Architecture styles](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/) | A quick tour of the styles 下 N-tier、Web-Queue-Worker、Microservices 和 Event-driven architecture，Architecture styles as constraints 中的数据所有权、自主发布和风格约束。 |
| SA5 | [Azure Architecture Center，Strangler Fig pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig) | Solution 的分阶段图及第 1–4 步，核对同一入口逐步路由和旧实现退役的先后。 |
| SA6 | [AWS Prescriptive Guidance，Transactional outbox pattern](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) | Issues and considerations 的 Duplicate messages、Transaction rollback。Implementation → Using an outbox table with a relational database 的同事务更新、提交后读取和重复投递。 |

### 教学实现比较

CMU SEI、iSAQB Foundation 和 Azure Architecture Center 是三套独立教学和实践实施。它们共同把质量要求、架构约束和待验证的设计效果联系起来。SEI 从业务驱动、质量场景与风险审查入手。iSAQB 从定义、需求、依赖与接口走到视图和验收分析。Azure 用不同风格对照结构与代价，再用逐步替换表现演进。arc42 补充构件与运行视图如何互相约束，以及如何用实现反馈修正决策。AWS 提供事务边界作为具体用例。正文提取可测目标、构件和接口、备选方案、兼容切换与复验，用同一合成会议室预约案例贯穿。

## 出处核对

- 「质量属性场景」核对 SA2 LG 02-04 的上下文、刺激、响应和测量。正文把上下文具体拆成触发者、被影响的系统和环境。取舍过程由 SA1 的 Description 第 5、6、8 步支持。
- 「视图、构件和接口」核对 SA2 LG 04-05、LG 03-07、LG 04-06。模块到部署映射、接口与实现分离的判断与 SA3 2 · Design structures 对照。
- 「分层、事件驱动和微服务」及拆层部署误区核对 SA4 的 N-tier、Microservices、Event-driven architecture 和 Architecture styles as constraints。本文的本地应用异步改造是自编设计，逻辑模块与独立部署分别检查。
- 「事务型发件箱」及邮件发送一次的误区核对 SA6 的同事务示意、Duplicate messages 和 Transaction rollback。业务记录和事件在同一数据库一起提交，外部邮件发送结果另外核验。
- 「架构决策记录」核对 SA2 LG 04-08。本文采用上下文、备选、后果、证据及复查条件的记录格式，与 SA3 的实现审查活动对照。
- 推导和主例的架构依据是 SA4 Web-Queue-Worker。本文自主推导离散容量界，并说明同时到达、无数据库争用、发送耗时固定、后台空闲、无重试等假设。主例的发件箱依据 SA6，渐进路由依据 SA5 Solution 第 1–4 步。回切之后仍由原责任方处理已经提交的事件是实例追加的条件。
- 同步转异步的兼容误区核对 SA2 LG 03-07 的同步、异步接口区分。把一项性能通过误当作全部验收的纠正核对 SA1 第 6、8 步。题目把确认、回执期限和续发责任分别测试。

## 复核

在仓库根目录运行 `python docs/content-research/checks/software-architecture.py`。使用标准库的分数、堆调度、集合、计数和内存 SQLite 逐项断言。数值、会议室、字段、路径和事件全部自编。

| 项目 | 复核方法与结果 |
| --- | --- |
| 主例 | 旧方案确认与末封 136、136 毫秒。新方案确认 30 毫秒。三工作者的批次完成为 142、254、366 毫秒各三次，两个期限都通过。两工作者末封 590 毫秒，回执失败。按最早空闲工作者模拟，再与整轮公式独立核对。 |
| SA-E01 | 达标 ID 为 1、2、3、5、6，比例 5/6，恰好达到题设。 |
| SA-E02 | 只有 B、D 过硬门槛，B 每项小于 D。相对 A，B 确认减少 68 毫秒，末封增加 170 毫秒，每周维护增加 2 人时。 |
| SA-E03 | 确认 35 毫秒，四工作者末封 315 毫秒。余下 260 毫秒容纳三轮，最少五工作者，末封 245 毫秒。逐一验证一至四工作者均不能通过 295 毫秒门槛。 |
| SA-E04 | 集合差得到三条违规依赖，遍历发现 Booking→Store→Booking 的环，初始允许图无环。 |
| SA-E05 | 两个版本均接收第一、二条，拒绝第三条，比例都是 2/3。新版取默认 zh 和显式 en。 |
| SA-E06 | 用 SQLite 比较独立提交与显式事务。独立为 (0,0)、(1,0)、(1,1)，同事务为 (0,0)、(0,0)、(1,1)，不同状态数 3 与 2。 |
| SA-E07 | 首次处理 3、跳过 3。会议室计数 A=2、B=1。再次重放保持同样计数。 |
| SA-E08 | 两个部署图计算得跨进程边数 1 和 3，延迟增量 12、36 毫秒，差 24 毫秒。 |
| SA-E09 | 旧划分覆盖 150，重叠是 136–140 共 5 项，发送 155 次。新划分旧路 135、新路 15，覆盖 150、无交集、新路比例 1/10，发送 150。 |
| SA-E10 | 完成 (5,5,5,0)，秒末积压 (2,4,0,0)，最大 4，第 3 秒首次清空。 |
| SA-E11 | 两种估算 9、5 小时，差 4 小时。给定宽松旧读者时可选字段通过时长及兼容检查。 |
| SA-E12 | 百分位用第 19 项。旧确认与回执为 90、200 毫秒，达标 0/20、20/20。异步为 56、420 毫秒，达标 19/20、18/20，回执还少一项，未通过。 |

## 待解决

- 本页登记来源均已核验。另于同日打开 [CMU 软件架构课程提纲](https://mse.s3d.cmu.edu/0_documents/syllabi/sp2024/17635-d3-sp2024-software-architecture.pdf) 作课程边界对照。iSAQB 使用亲阅的正式 2025.1 修订版，搜索阶段出现的后续候选没有登记。
- 未发现图谱疑点。先修软件工程、数据库系统、计算机网络支撑测试、事务与网络调用。直接后续为空。页面涉及的异步只需理解本地事务和接口契约，分布式协议、厂商部署及 API 设计细节留给其他节点。
