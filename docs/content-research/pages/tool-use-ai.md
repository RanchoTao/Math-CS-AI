# 工具使用与程序执行

核验日期为 2026-12-01（JST）。

## 成熟实现

- Toolformer 估计何时插入工具和是否保留实际回执。核对 §2 的 Sampling API Calls、Executing API Calls、Filtering API Calls 中 L⁺、L⁻ 及阈值，另核对 Inference。[Toolformer 原文](https://arxiv.org/pdf/2302.04761)
- PAL 让模型生成解决问题的中间表示，并把算值交给运行时。核对 §3 Program-aided Language Models 与 Figure 1。页面的项目只实现静态只读操作，不处理任意生成程序。[PAL 原文](https://arxiv.org/pdf/2211.10435)
- MCP 指定工具列举、调用、参数模式、结果模式与错误分层。核对 2025-06-18 版 Listing Tools、Calling Tools、Structured Content、Output Schema、Error Handling 与 Security Considerations。[MCP Tools](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)
- HTTP 语义明确请求的幂等效果和通信失败后的重试边界。核对 §9.2.2。[RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)

共同核心是为外部计算明确表示并把结果回给答案过程。Toolformer 重点在训练时的返回值增益，PAL 分解问题与运行时职责，MCP 给出协议合同，HTTP 提供恢复的效果约定。虚构展柜及账本仅在本地字典和内存里模拟。

待核验条目为空。未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/tool-use-ai.py` 使用标准库。主例增益 1/20、1/4 且仅保留乙；TU-E01 只接受一个实整数；TU-E02 只接受合约首项；TU-E03 在等阈值保留；TU-E04 增益约 0.752039；TU-E05 验证三类回执；TU-E06 差 2/5；TU-E07 两次、余 16 ms；TU-E08 台账值 15 与回执序列；TU-E09 成功率 24/25、期望次数 6/5；TU-E10 四率 4/5、2/3、17/20、19/30；TU-E11 新增 5、失去 2；TU-E12 唯一 A。
