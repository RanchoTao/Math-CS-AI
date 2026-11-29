# 数据治理与合规审核记录

## 来源

本轮日期为 2026-11-30（东京时间）。分别打开特伦托大学的治理课程、斯坦福大学 IT 教学课纲和伯克利数据伦理课程这三套独立实现。共同关注把数据处理和使用条件放回具体情景，并说明谁负责审查。特伦托由数据责任讲到 AI 治理，斯坦福用谱系和个人信息排查练习验收，伯克利从应用情景讨论隐私、同意及人类参与者。用 NIST 框架核对控制类别编号，用数据说明书原论文核对数据记录方法。主推导是本页构造的项目规则，情景与数值原创。

- [DG-T] University of Trento 官方课纲，核对 Module 1 的责任、谱系、生命周期，Module 2 的来源与版本，Module 3 的后续治理范围。2026-11-30。[官方课纲](https://www.soi.unitn.it/ai-and-data-governance)
- [DG-S] Stanford University IT 官方课纲，核对 Session 3 的可追踪性、谱系审计与个人信息排查项目。2026-11-30。[官方课纲](https://uit.stanford.edu/service/techtraining/class/clean-data-smarter-ai-build-validate-and-govern-ai-ready-data-pipelines)
- [DG-B] Berkeley Data C104 的课程主页，核对 Scope and Objectives 和 Week 5 的 Privacy 1、Privacy 2。另用项目简介确认课程归属。2026-11-30。[课程主页](https://data104.org/) · [伯克利学院简介](https://cdss.berkeley.edu/dsus/hce/data-104-human-contexts-and-ethics-data)
- [DG-D] Gebru 等《Datasheets for Datasets》，核对 arXiv 原文 §3 Questions and Workflow，§3.3 Collection Process，§3.5 Uses，§3.6 Distribution，§3.7 Maintenance。2026-11-30。[原文 PDF](https://arxiv.org/pdf/1803.09010) · [作者摘要入口](https://arxiv.org/abs/1803.09010)
- [DG-N] NIST Privacy Framework 1.0，核对 Appendix A Table 2 的 ID.IM-P2 与 P4–8、CT.PO-P2、CT.DM-P5、P7–9、CT.DP-P1–2、PR.AC-P4。2026-11-30。[原文 PDF](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.01162020.pdf) · [官方入口](https://www.nist.gov/privacy-framework/privacy-framework)

## 出处核对

- 「数据治理」对应 [DG-T] Module 1 列出的生命周期、角色和问责。四个决定字段是本页记录约定。
- 「数据谱系」对应 [DG-S] Session 3 的全程可追踪及审计练习。以直接输入指向派生物是本页例题关系的定义。
- 「用途授权」及读取权限误区对应 [DG-N] Table 2 的 ID.IM-P5、CT.DM-P7、PR.AC-P4。角色权限与内部用途审查是例题里分开的条件。
- 「数据最小化」和日志误区对应 [DG-N] CT.DM-P 类别及 CT.DM-P8。日志字段为例题所定。
- 「数据说明书」对应 [DG-D] §3 的生命周期分组与未知信息记录示例。追问人是本页审核策略。
- 推导和公开可用误区以 [DG-D] §3.5、§3.6 对用途、许可和分发问题的区分为阅读依据。交集结论由题设的逐来源许可规则推出。
- 主例沿 [DG-N] ID.IM-P4–8 的行动、目的、元素及关系盘点构造合成场景，许可内容自编。
- 删除姓名误区对应 [DG-N] CT.DP-P1–2 分开的可关联性和识别风险。

## 复核

运行 `python docs/content-research/checks/data-governance-ai.py`。脚本逐项打印主例、推导枚举、12 题和项目样例，全部使用 Python 标准库。

- 主例回溯 2 个源 A-v1、B-v2，只允许组内评估，另两项拒绝。对同一图枚举 64 组白名单，比对集合交集与逐源判断。
- DG-E01 用虚构映射验证代号 S17 仍可连接身份；DG-E02 用三行虚构记录复现仅三列的汇总结果。
- DG-E03 角色查询返回真、假、真、假；DG-E04 到期日为 9，四次状态为假、真、真、假。
- DG-E05 在三个用途里通过评估一项；DG-E06 有禁止时拒绝，证据未知且无禁止时挂起。
- DG-E07 正向遍历返回 M、N、X、Y；DG-E08 拒绝率为 2/5，即 40%。
- DG-E09 只给 8 件组时保留抑制；若另给总数 10，可做差得到 2。
- DG-E10 依次得到允许、过期、待核验、允许；DG-E11 一份通过、一份缺 v2 原始指纹并挂起。
- DG-E12 错误拒绝 1/6，错误放行 1/4，脚本由 10 个预期结果及对应记录重新统计。
- 项目示例第 2 日通过评估，A-v1 第 4 日到期。正向查出 X-v1、C-v1 两个复查对象。

## 待核验

- 正文无待核验。初查尝试 EUR-Lex 原规章的 ELI 页面、CELEX 文本页、CELEX PDF 接口，但本轮只得到短空壳或重试提示。英国国家档案馆的旧版条文入口也未能读取。正文不引用具体法律条款，使用 NIST 已核对原文解释项目级控制。[ELI 候选](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) · [CELEX 候选](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32016R0679) · [PDF 候选](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32016R0679) · [英国旧版入口](https://www.legislation.gov.uk/eur/2016/679/article/5/2020-12-31)
- Trento 的带登录检查链接后续打开失败，使用无查询参数的可核验官方课纲。[备选入口](https://www.soi.unitn.it/ai-and-data-governance?check_logged_in=1)

## 图谱与边界

- L2，必要前置只有 AI 数据工程。练习使用数据工程已有的字段、版本和基本 Python 操作，谱系边与授权判断在本页给出。
- 直接后续为 AI 治理。组织级治理、监管判断与建模控制留给后续。无疑似图谱关系错误。
