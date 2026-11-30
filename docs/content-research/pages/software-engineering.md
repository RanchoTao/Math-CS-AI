# 软件工程（software-engineering）v2 审核

2026-11-30（日本时间）查阅。L2 页围绕一项小变更，从可验收需求走到规格、测试、评审、CI 与发布边界。正文例子用原先合法的调用判定契约兼容性，习题中的接口与数据自编。

## 三套独立教学实现

| 来源 | 核验范围与取舍 |
| --- | --- |
| MIT 6.031 Software Construction，2022 年春 | 阅读目录把测试、代码评审、接口规格和规格设计分别列在 Reading 3、4、6、7。它侧重可维护代码、可检验契约及局部变化。本页采用这些概念检查输入、返回值和副作用。[阅读目录](https://web.mit.edu/6.031/www/sp22/) |
| CMU 17-313 Foundations of Software Engineering | 课程首页公开 Collaborative Development、Interviews & Requirements、Specify and Fix 等项目，及 Testing Oracles、Property-based Testing、CI-CD and Deployment Challenges 的讲次。本页取从需求证据到自动检查的关系，项目任务和评分各自独立。[课程主页](https://cmu-313.github.io/) [教学大纲](https://cmu-313.github.io/syllabus/) |
| UBC CPSC 310，当前读取 26W1 版本 | Learning Outcomes 要求抽取与细化需求、写可检查规格和测试、设计模块并协作开发。课程以项目结合概念教学，本页把这些目标缩为一次函数更改和版本验证。[课程主页](https://ubccpsc.github.io/310/26w1/) [教学大纲](https://ubccpsc.github.io/310/26w1/syllabus) |

三套实现的共同核心是描述可观察行为、构建可检查的实现并在协作变更中保持证据。MIT 的用例更靠近函数契约与评审，CMU 结合同伴与使用者调查，UBC 把规格和测试贯穿团队项目。Fowler 的原文补充持续集成的术语、触发条件和验证责任。

## 打开的原文与逐条定位

以下在 2026-11-30 打开阅读。课程主页与大纲已在上节列出。

| 标签 | 核对位置 |
| --- | --- |
| SE-E | CMU Interviews & Requirements 的 Requirements & Reflection → Requirements Table 区明确列 Acceptance Criteria。用实际观察和检查条件组织本页验收标准定义。[项目原文](https://cmu-313.github.io/assignments/P3/1_elicit/) |
| SE-P | MIT Reading 6 的 Specification structure 把前置条件交给调用方，把合法输入后的返回、状态和效果交给实现方。两条正式定义都核对此节。[Reading 6](https://web.mit.edu/6.031/www/sp22/classes/06-specifications/) |
| SE-R | MIT Reading 7 的 Stronger vs. weaker specs 明确要求新前置条件更弱或等价，并且在旧合法状态上，新后置更强或等价。推导、展签例题和接口误区引用这一区，数字、例题和副作用用例为原创。[Reading 7](https://web.mit.edu/6.031/www/sp22/classes/07-designing-specs/) |
| SE-T | MIT Reading 3 的 Include boundaries in the partition 要求把边界独立列为测试。后面的覆盖与 Unit and integration testing 段分别解释执行覆盖和不同测试边界。[Reading 3](https://web.mit.edu/6.031/www/sp22/classes/03-testing/) |
| SE-V | MIT Reading 4 为 Code Review，核对正文所列评审阅读入口。[Reading 4](https://web.mit.edu/6.031/www/sp22/classes/04-code-review/) |
| SE-I | Fowler 的开头定义频繁集成和自动构建，Make the Build Self-Testing 讨论在构建中跑测试，Every Push to Mainline Should Trigger a Build 把验证绑定每次集成，Fix Broken Builds Immediately 对应失败处理。CI 的定义和第三个误区依此位置。[作者原文](https://martinfowler.com/articles/continuousIntegration.html) |

## 复核

在仓库根目录运行 python docs/content-research/checks/software-engineering.py。脚本只依赖标准库，复核例题、所有断言结果、调度时间和兼容矩阵。有限枚举补充契约推导，证明步骤另由正文给出。

| 对象 | 复核与结果 |
| --- | --- |
| 例题 | 真实 Python 切片返回青、红，原三项保持顺序。旧域共 45 个长度与选择数的组合，两版结果和副作用均通过，另验证空列表和全选。 |
| SE-E01 | 给同一初始订单数 7，验证 0、3 都创建草稿并到状态 8，4 返回上限错误并保持 7。 |
| SE-E02 | 集合差验证旧域独有 0、1、2，新域独有 21–25，旧合法输入 0 返回 1。 |
| SE-E03 | 扩展域能完整复制长度 12 的列表且不改变输入，三项选四项触发 ValueError。 |
| SE-E04 | 依次返回 ERR、S、S、S、M、M、M、LIMIT、ERR。 |
| SE-E05 | 整数单元结果 9，命令层输出 9，异常参数被拦在解析层，记录中核心只被调用一次。 |
| SE-E06 | n=2、5 两种实现都得 SMALL、BIG，新增 n=4 得 BIG 对 SMALL。 |
| SE-E07 | 全串行 14 分钟，依赖图并行 12 分钟。单元检查失败时整合检查不具备开始条件。 |
| SE-E08 | 二分探针依次为 4 通过、6 失败、5 通过，首次失败 6。 |
| SE-E09 | 五次输出中失败两次，比例精确等于 2/5。 |
| SE-E10 | 返回两项一致，正确实现保留原长 3，修改输入的实现把原长变为 2。 |
| SE-E11 | 按修订匹配证据，A 可合并，B 缺 integration 与 approval。 |
| SE-E12 | 对 3 与 high，旧读方为通过、拒绝，新读方都通过。 |
| 项目见证 | 检查候选的严格小于版本，内部输入成功，n=k 和 n=k=0 两个合法边界都被错误拒绝。 |

## 待核验与图谱

- CMU 2021 路径及 Berkeley CS169 的初筛路径均不可读。MIT Reading 7 的初试路径也不可读，随后由正式目录得到可读的实际链接。这三个候选待核验，均未用于正文。[CMU 候选](https://www.cs.cmu.edu/~ckaestne/17313/2021/) [Berkeley 候选](https://inst.eecs.berkeley.edu/~cs169/fa24/) [MIT 初试路径](https://web.mit.edu/6.031/www/sp22/classes/07-designing-specifications/)
- 必要前置是程序设计基础、命令行与 Git。正文仅要求能写小函数和查看本地改动，未发现需要报告的图谱关系疑点。
