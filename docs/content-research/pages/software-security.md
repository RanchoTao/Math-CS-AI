# 软件安全审核记录

## 来源

三套独立规范和教学实现分别来自 OWASP、NIST SSDF 和 Rust 项目。它们都要求把要保护的条件写到能检查的程度，并在使用对象前核对这些条件。OWASP 从软件入口规定数据范围及职责，NIST 把检查、记录和修复分配到开发流程，Rust 以类型与引用规则约束程序内部的读取、写入及对象有效期。SLSA 将证据绑定到具体构建和预期来源，Hypothesis 官方教程补充正常值组合生成。本页用离线合成记录贯通这些判断，完整的生产环境和外部服务不在样本之内。

| 来源 | 打开日期（JST） | 核对位置 |
| --- | --- | --- |
| [SS1] [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | 2026-11-30 | Enforce Least Privileges、Deny by Default、Validate the Permissions on Every Request、Create Unit and Integration Test Cases for Authorization Logic。 |
| [SS2] [OWASP Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) | 2026-11-30 | Input Validation Strategies 的语法与业务含义、Allowlist vs Denylist 的接受范围。 |
| [SS3] [NIST SP 800-218，SSDF v1.1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf) | 2026-11-30 | 表 1 PO.5.1、PW.2.1、PW.7.2、PW.8.2（含示例 3 和示例 5）、RV.2.2 和 RV.3.1，核对设计复核、测试证据、修订和根因。 |
| [SS4] [Rust Book §4.2 References and Borrowing](https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html) | 2026-11-30 | Mutable References、Dangling References、The Rules of References。 |
| [SS5] [SLSA v1.2，Build: Verifying Artifacts](https://slsa.dev/spec/v1.2/verifying-artifacts) | 2026-11-30 | How to verify 的 Step 1 和 Step 2，校对信任根、签名、实际产物摘要、构建者及来源预期。 |
| [SS6] [Hypothesis，Introduction to Hypothesis](https://hypothesis.readthedocs.io/en/latest/tutorial/introduction.html) | 2026-11-30 | Defining a simple test 和 Tests with multiple arguments 的普通整数和多参数生成。 |
| [SS7] [Rust 标准库切片 get 方法](https://doc.rust-lang.org/std/primitive.slice.html#method.get) | 2026-11-30 | get 的元素和半开区间返回约定，核对超出范围时返回 None。 |
| [SS8] [SLSA v1.2，Build: Provenance](https://slsa.dev/spec/v1.2/build-provenance) | 2026-11-30 | Model 中 builder.id、externalParameters、resolvedDependencies 和 subject 的角色。 |

同日另查了 [SSDF 项目版本表](https://csrc.nist.gov/projects/ssdf)、[v1.1 最终版入口](https://csrc.nist.gov/pubs/sp/800/218/final)、[v1.2 草案入口](https://csrc.nist.gov/pubs/sp/800/218/r1/ipd) 和 [LLVM 文档 Introduction](https://llvm.org/docs/LibFuzzer.html#introduction)。规范任务编号采用本轮核对的 SSDF v1.1 最终版。生成测试只参考普通合成输入的范围与重复运行，术语按 [SS3] PW.8.2 归类。

## 出处核对

- [SS2] 区分类型和业务含义。复核主体、操作、对象和组依据 [SS1] 最小权限及默认拒绝。用待审与已复核状态演绎两名不同主体的不变量是本项目写的；[SS3] PW.2.1 将独立设计复核作为可采用的做法，本页双主体制度有独立的模型假设。
- [SS7] 支持把可接受的空区间与越界情况分别表达。[SS4] 的 Rust 借用规则支持有效期与独占写入主题。SS-E04 的三条纸面事件按题设的起止标识判断，源语言借用的精确区间仍以编译规则为准。
- [SS5] Step 1、Step 2 支持检查签名、与当前内容的摘要匹配和预设来源。[SS8] 的 Model 区分哪些依赖已经解析且可记录。SS-E07 中的签名状态和摘要标签人为给定，检查函数只评估这些条件。SS-E08 的五个模块及依赖边均为虚构。
- [SS3] PW.7.2、PW.8.2、RV.2.2、RV.3.1 支持复核、记录、修订和根因追踪。[SS6] 支持对普通多个字段使用预定生成范围。页面的数量、指标类别、关键条件与版本集合为原创，纯函数只处理内存中的有限样本。

## 复核

运行 `python -X utf8 docs/content-research/checks/software-security.py`。Python 3.13.9 逐项通过主例和全部 12 题。使用标准库组合、集合与精确分数。全部样本为纸面或程序内构造的标签、记录和布尔值。

| 项目 | 方法与结果 |
| --- | --- |
| 主推导与主例 | 六个事件依序得到提交、需独立复核、无许可、复核、状态不符、无许可。允许 2 条，拒绝 4 条；最终 p 的组和两位主体为 A、甲、乙。额外断言成功复核对应记录中的较早提交，拒绝各步前后台账相同。 |
| SS-E01 | 逐项输出允、允、拒、拒、拒、允，3 条接受、3 条拒绝。 |
| SS-E02 | 对 3 角色 × 4 动作求成员关系，12 格有 5 允、7 拒。 |
| SS-E03 | 取整段、空段、[E]、无结果、无结果；允许长度 5、0、1。 |
| SS-E04 | 区间与写入时序反查，BWE 拒绝；WBE 读 9、最终 9，BEW 读 2、最终 9。 |
| SS-E05 | 枚举 6 对并排除两对相同主体，保留 4 对及其具体成员。 |
| SS-E06 | 18 条组合全部和预先构造的允许集合比较，8 允、10 拒。 |
| SS-E07 | 仅 X 通过；另四项依序缺构建者匹配、来源匹配、摘要匹配与签名核验。 |
| SS-E08 | 遍历得到 2 个直接和 4 个不计根的依赖，D 的两条路径各自核对。 |
| SS-E09 | 旧版通过 6/8，候选 7/8。该拒却允均 1 条，候选拒绝类通过 3/4，低于全过要求。 |
| SS-E10 | 枚举记录日，三项证据最早第 8 天到齐，距登记 8 天。 |
| SS-E11 | 手选覆盖 2/6，全枚举覆盖 6/6。六类依序记录 2、4、2、2、2、6 条。 |
| SS-E12 | 逐项核对证据及版本，仅 A 达标，B、C、D 分别缺来源、关键回归或当前候选的回归证据。 |

## 待核验与图谱

正式引文均按表中位置打开核对。候选 [NIST 分离职责术语地址](https://csrc.nist.gov/glossary/term/separation_of_duties) 返回 404，未列为正式引文。独立复核用可读的 [SS3] PW.2.1 和项目自编状态条件落实。

图谱必要前置为系统程序设计和软件测试，同群网络安全、系统安全分别展开连接与主机保护。本节点定义应用授权和依赖证据，显式讲到简报中的内存安全、软件供应链及模糊测试，其中实验范围是普通值、边界值与合成标签的离线组合。节点无直接后续，完成门槛表述为应用场景。未发现有证据支持的图谱关系疑点。
