# 量子计算（quantum-computing）

- 阶段与范围。L5，理论计算机科学。用理想纯态门模型、计算基测量、两种算法结构与有界误差复杂性建立量子计算基础。
- 共同核心。Preskill 从态和测量进入电路与算法。Watrous 用统一的量子寄存器与电路族定义把概率、复合系统和复杂性连起来。Aaronson 以一致性和有界误差界定 BQP。三者都区分振幅、可读输出和运算资源。
- 主要差异。Preskill 展开查找与周期的数学结构，Watrous 还介绍更广的混态模型，Aaronson 侧重复杂性类。Grover 原文支持反射和查询的几何直觉，Shor 原文提供分解到阶的约化。页面仅用理想模拟和小整数练习。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [QC-Q · Preskill, Foundations of Quantum Theory I](https://www.preskill.caltech.edu/ph229/notes/chap2.pdf) | 2026-11-30 | §2.1 测量公设，§2.2 式 (2.11) 和计算基测量，§2.4 及 §2.4.1 可分与纠缠 |
| [QC-P · Preskill, Quantum Computation](https://www.preskill.caltech.edu/ph229/notes/chap6.pdf) | 2026-11-30 | §6.4 Grover 平面旋转、多标记态、§6.4.6 反射；§6.9.1 QFT、§6.10.1 分解为周期问题 |
| [QC-W · Watrous, An introduction to quantum information and quantum circuits](https://cs.uwaterloo.ca/~watrous/Papers/IntroductionQuantumCircuits.pdf) | 2026-11-30 | §2 的寄存器、幺正操作和测量，§3 Figure 2 门，电路规模与 BQP 成功阈值 |
| [QC-A · Aaronson, MIT Quantum Complexity Theory Lecture 3](https://ocw.mit.edu/courses/6-845-quantum-complexity-theory-fall-2010/4888858eafba14b6aea04af31706c528_MIT6_845F10_lec03.pdf) | 2026-11-30 | §6 Definition of BQP，一致电路族、接受概率及与 BPP 的比较 |
| [QC-G · Grover, A fast quantum mechanical algorithm for database search](https://arxiv.org/pdf/quant-ph/9605043) | 2026-11-30 | Figure 1、式 (4.0) 和均值反射推导 |
| [QC-S · Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer](https://arxiv.org/pdf/quant-ph/9508027) | 2026-11-30 | Factoring 部分开头的阶约化、半阶幂与最大公因数，后续式 (5.3) 的傅里叶变换 |
| [Caltech Physics 219 / Computer Science 219](https://preskill.caltech.edu/ph229/index.html) | 2026-11-30 | 讲义第 2、6 章题名与教学范围 |
| [MIT Quantum Complexity Theory Lecture 1](https://ocw.mit.edu/courses/6-845-quantum-complexity-theory-fall-2010/c333f002842c0443b3d88a19bcf2322a_MIT6_845F10_lec01.pdf) | 2026-11-30 | 复振幅、变换及测量的概述 |

## 待核验

- 无。六项页面资源均打开了正文，具体数值输入、推导细节和评估方式为自拟。

## 复核

运行 `python docs/content-research/checks/quantum-computing.py`。门、测量和 QFT 用复数矩阵乘法并检查正交和归一。Grover 尺寸小的算例用有理数复算整条振幅向量，并与角度公式对照。Shor 的后处理用模幂和最大公因数，BQP 阈值用独立试验枚举。

| 项目 | 结果 |
| --- | --- |
| 主例 | 八态零轮、一轮、两轮成功率为 1/8、25/32、121/128 |
| QC-E01–E04 | 测量 9/25、16/25；HZH 与全局负号作用可区分；张量积测量与 Bell 态行列式 −1/2 均复算 |
| QC-E05–E08 | 内积模 1/√2 与 1/2；换基后 Bell 结果可区分；四标记一轮成功率 1；单标记三轮在测试候选中最高 |
| QC-E09–E12 | 相位查询的辅助位不变；四点 QFT 的周期态只会测到 0、2；模 21 阶 6 并给因子 7、3；五次多数成功率 64/81 |

## 图谱关系

必要前置为线性代数、概率论和计算复杂性，直接后续为后量子密码。本轮未发现须报告的疑似错误。
