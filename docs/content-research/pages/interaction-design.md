# 交互设计｜interaction-design

## 来源

下列地址均于 2026-11-30（JST）实际打开，内容来自四套独立的一手教学或实践材料。

| 实现 | 打开的来源与侧重 |
| --- | --- |
| [IXN] NZ Digital government 的内容设计指南 | [Information architecture (IA)](https://www.digital.govt.nz/standards-and-guidance/design-and-ux/content-design-guidance/research-plan-maintain/information-architecture-ia)。从用户寻找内容的方式组织页面，用卡片分类发现候选分组，用树检验观察目标查找与回退。 |
| [IXM] MIT OCW《User Interface Design and Implementation》 | [讲次目录](https://ocw.mit.edu/courses/6-831-user-interface-design-and-implementation-spring-2011/pages/lecture-notes/)、[第 17 讲资源页](https://ocw.mit.edu/courses/6-831-user-interface-design-and-implementation-spring-2011/resources/mit6_831s11_lec17/)和[讲义 PDF](https://ocw.mit.edu/courses/6-831-user-interface-design-and-implementation-spring-2011/0cb56de7b984807475bbfe76ccba8423_MIT6_831S11_lec17.pdf)。讲义比较保真度维度、纸面模拟和针对任务的原型。 |
| [IXG] GOV.UK Service Manual 的服务设计流程 | [Making prototypes](https://www.gov.uk/service-manual/design/making-prototypes)。比较草图和代码原型，先选需要真实表现的交互，再用原型检验设计。 |
| [IXW]、[IXA] W3C WAI 教程及 WCAG 规范 | [Forms Tutorial](https://www.w3.org/WAI/tutorials/forms/)、[Labeling Controls](https://www.w3.org/WAI/tutorials/forms/labels/)、[User Notification](https://www.w3.org/WAI/tutorials/forms/notifications/)、[WCAG 2.2](https://www.w3.org/TR/WCAG22/)和[ARIA22](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA22)。教程按表单任务演示标签和错误反馈，规范提供可检查的键盘、对比度和状态消息准则。教程与规范同属一套实现。 |

共同做法是根据任务组织体验，选择与问题匹配的原型粒度，再观察或复现已经指定的行为。NZ 的重点是找到内容，MIT 的重点是可测试的原型深度，GOV.UK 关心服务流程中的实际互动，W3C 细化到控件、文字与操作反馈。本文用一个预约表单把这些方法串起来。

## 出处核对

- 定义「信息架构」核对 [IXN] Organisation 下的 Group topics in ways that make sense to the user 及 Navigation 下的 Support navigation from any entry-point。内部部门误区也对应前者。卡片分类和树检验对照各自的 Tools to help 小节，题内点击数、回退和直接到达计算是为指定任务给出的约定。
- 定义「原型保真度」核对 [IXM] 第 17 讲 PDF 第 6–7 页正文中的 fidelity、breadth 和 depth。定义「交互状态」和推导借该 PDF 第 7 页的 feature depth、error handling 与 scenario 解释为何要写失败路径，状态变量、六项名称、转移、回执编号与不变量均由本页编写。第 10 页的纸面原型说明支持由主持人按互动更换纸卡。
- 例子和静态稿误区对应 [IXG] Types of prototype、Using code prototypes。讲解使用原创的 14:30 预约和两条假定回执，末章阅读指向同页 Testing your prototypes，固定回放的接受条件和合成结果为本页编写。
- 定义「键盘焦点」对应 [IXA] 成功准则 2.1.2 No Keyboard Trap、2.4.3 Focus Order、2.4.7 Focus Visible。第五章同时对照 2.1.1 Keyboard 与 3.3.1 Error Identification。回到待改字段是本原型的设计选择，[IXW] 的 In-line feedback → After submit 也列出提交后把焦点放回首个有误字段的做法。
- 字段关系定位在 [IXW] Labeling Controls → Associating labels explicitly；错误提示误区和描述关联定位在 User Notification → Listing errors 及 In-line feedback → After submit。对比度与文字提示核对 [IXA] 1.4.1 Use of Color、1.4.3 Contrast (Minimum) 及术语 contrast ratio，IX-E08 明确限定无例外的普通文本。
- 无焦点移动的同页反馈核对 [IXA] 4.1.3 Status Messages 和术语 status message，[ARIA22 的 Description 与 Examples](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA22)演示预先设置 role=status 并更新内容。IX-E09 用同类机制表达非紧急反馈，DOM 检查本身只验证消息结构。

## 复核

运行 python -X utf8 docs/content-research/checks/interaction-design.py。Python 标准库复核状态事件、可达路径、标签和属性关系，Fraction 复算比率。全部通过。

| 项目 | 复核结果 |
| --- | --- |
| 推导及例子 | 逐项核对合法阶段及事件，回放目录、编辑、校验失败、编辑、提交中、提交中、服务失败、提交中、已确认。第一次校验失败发出 0 次，重复点击不增加计数，最终发送 2 次，保留 14:30 和小林。 |
| IX-E01 | 枚举导航路径，旧深度 3、3、2，新深度 2、2、2，三个终点各有一条路径。 |
| IX-E02 | 按终点与回退筛选五条路径，到达率 3/5，直接到达率 2/5，成功路径点击数为 2、4、2。 |
| IX-E03 | 对明示场景集合取差，覆盖 3/6，缺校验、等待、失败重试。 |
| IX-E04 | 空白姓名在未发请求时触发校验失败，服务失败可带原草稿回编辑。两次请求后确认小周，在第一次失败处取消会清草稿并保留历史请求计数 1。 |
| IX-E05 | 重复提交前后记录相等，活动请求 2 等待时旧回执到来前后的记录也相等。最终已确认，请求计数 2。 |
| IX-E06 | 定义的键盘顺序下，联系人正向到提交，提交反向回联系人。列表两端可移出。 |
| IX-E07 | HTMLParser 检查 label 的 for、输入框的 id、aria-invalid 和 aria-describedby，得到两个不同的目标 id。 |
| IX-E08 | 精确结果 7/2 和 105/23，后者约等于 4.565。仅第二个至少为 9/2。 |
| IX-E09 | 解析一个具有状态角色的段落，三种预置结果的状态文字均有区分。 |
| IX-E10 | 队列搜索遍历六个阶段，三个指定起点到已确认距离为 3、3、2。只有提交中可直接进入已确认。 |
| IX-E11 | 固定用例的通过数从 2/4 到 3/4，查进度仍失败。 |
| IX-E12 | 核对四阶段的动作表。等待无可执行表单动作，重试、修改资料、取消只同时出现在服务失败。 |
| 项目 | 模型验证失败重试成功、确认后返回和三处显式取消。辅助技术输出和实际键盘轨迹留作学习者对其实现的验收项目。 |

## 待解决

- 页面中的待核验项为零。2026-11-30 另打开了 [Digital.gov 的卡片分类和树检验实践](https://digital.gov/2022/01/06/open-source-information-architecture-design-using-the-tools-you-have-to-conduct-card-sorting-and-tree-testing/)，因与 [IXN] 的教学范围重合而未列入页面。尝试打开的 [Stanford CS147 旧入口](https://hci.stanford.edu/courses/cs147/2023/)未返回可读内容，未采用或计入实施数量。
- 未发现图谱关系疑点。必要前置人机交互已覆盖用户研究和可用性背景。本文给出自己的状态转移和无障碍检查的操作规则，无需另一个必要前置，节点也没有直接后续。本页回放验证的是设计规则与给定输入，真实用户研究与完整无障碍验收各需自己的证据。
