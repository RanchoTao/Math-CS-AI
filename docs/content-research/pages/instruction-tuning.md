# 指令微调

核验日期为 2026-12-01（JST）。

## 成熟实现

- FLAN 把任务实例写成自然语言指令，按留出任务簇做零样本评测，并记录任务混合、模板规模以及数据污染。已打开原文核对 §2.1、Figure 4、§2.2、§2.4、Appendix B.1 和 Appendix C。[FLAN 原文](https://arxiv.org/pdf/2109.01652)
- T0 使用提示模板统一训练格式，以留出任务检验泛化并比较预定模板的结果分布。核对 §3、Training、Evaluation 和 Figure 6。[T0 原文](https://arxiv.org/pdf/2110.08207)
- Super-NaturalInstructions 以任务声明和指定的未见任务分组衡量对新任务的泛化。核对 Quality control、Diversity of tasks、An Evaluation Split of Unseen Tasks、§6.1 和 Table 3。[Super-NaturalInstructions 原文](https://arxiv.org/pdf/2204.07705)
- TRL 核对 Computing the loss、Label shifting and masking、Packing、Train on assistant messages only 和 Train on completion only。助理掩码依赖模板支持。[TRL v0.23.1 SFT Trainer](https://huggingface.co/docs/trl/v0.23.1/en/sft_trainer)
- Transformers 核对 How do I use chat templates? 和 Can I use chat templates in training?，包括训练与生成起始标记的使用场合。[Transformers v4.45.2 Chat Templates](https://huggingface.co/docs/transformers/v4.45.2/en/chat_templating)

共同做法是显式构造示范、记录数据组织并用预先留出的任务评测。FLAN 强调任务簇和模板规模，T0 描述预定提示之间的波动，Super-NaturalInstructions 重视可复用的声明数据和任务级划分。现代因果聊天模型的序列化与标签归约依据版本固定的官方文档，数值构造为本站自编。

待核验条目为空。未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/instruction-tuning.py` 仅用标准库，打印主例与 IT-E01–E12 并用断言核对。主例 1.3863、1.5596；IT-E01 标签 4–6 与预测位置 3–5；IT-E02 系数 2、5/2；IT-E03 梯度 7/10、−4/5、1/10；IT-E04 词元份额 3/4、1/4 及 1/4、3/4；IT-E05 期望 150、50；IT-E06 保留 2、5；IT-E07 b 同源；IT-E08 83/110、11/20；IT-E09 联合 1/3；IT-E10 中位数 11/20、四分位距 13/40；IT-E11 平均变化 1/100；IT-E12 四格 24、6、4、6。
