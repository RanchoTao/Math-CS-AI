# 多模态基础模型

核验日期为 2026-12-01（JST）。

## 成熟实现

- Radford 等用图、文双编码器做双向对比训练，并用类别文本构造分类接口。核对 §2.2 和 Figures 1、3。[CLIP PMLR 原文](https://proceedings.mlr.press/v139/radford21a/radford21a.pdf)
- Alayrac 等以视觉重采样及交叉注意力连接冻结骨干。核对 §2.1–§2.4、式 (1)–(2)、Appendix A.1.1、A.1.3 Figure 7 与 A.3.4。最近前序视觉条件只限制直接读取。[Flamingo HTML 原文](https://arxiv.org/html/2204.14198)
- Liu 等以投影连接视觉和语言，阶段一更新投影，阶段二更新投影与语言模型。核对 §4.1–§4.2、Figures 1、式 (1)–(3)、Table 2 与两个训练阶段。[LLaVA 原文](https://arxiv.org/pdf/2304.08485)
- Kim 等用逐坐标离散化把动作放入输出空间。核对 §3.2 和 Appendix E.1 的模拟评测条件，页面习题使用自编格子与四等分标量。[OpenVLA HTML 原文](https://arxiv.org/html/2406.09246)

共同核心是视觉与语言对齐、明确输出目标、分任务评估。CLIP 主要排序，Flamingo 压缩视觉并交叉条件生成，LLaVA 投影视觉位置并进行指令训练，OpenVLA 用输出词元表达动作。页面以合成执行仅演示闭环，数值预算依据各题给定的假设。

## 待核验

Flamingo 的 arXiv PDF 和会议 PDF 都超过浏览工具的文档大小上限，改用实际逐节打开的 arXiv HTML。页面引用 HTML 原文。[arXiv PDF 候选](https://arxiv.org/pdf/2204.14198) · [会议 PDF 候选](https://proceedings.neurips.cc/paper_files/paper/2022/file/960a172bc7fbf0177ccccbb411a7d800-Paper-Conference.pdf)

未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/multimodal-foundation-models.py` 用标准库计算矩阵乘、方向损失、掩码、分数与格子轨迹，逐题打印并断言。主例投影 (1,2,3)、(0,3,3)，损失 1.0397；E01 276 位置及 2,359,296 参数；E02 多一行 (2,−1,1)；E03 双向 0.2877；E04 掩码许可 3、6；E05 817216、61504 槽；E06 各源 1/4、3/4 目标；E07 24、64；E08 平均误差 0.17；E09 (1,1) 和 (2,1)；E10 三率 3/4、1/2、3/8；E11 5/6、4/5；E12 a、b 两组泄漏。
