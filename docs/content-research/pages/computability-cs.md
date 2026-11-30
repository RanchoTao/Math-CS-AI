# 可计算性理论审核记录

## 三套独立教学实现

- John Watrous 的 University of Waterloo CS 360 讲义从确定图灵机的编码和通用模拟出发，严格区分停机、接受与半可判定。§17.1 先讲如何在无限搜索里保证每条候选轨迹取得进展，再用定理 17.1 处理互补的两个识别器。§17.2 形式化多对一归约，证明闭包和传递性。[课程讲义目录](https://cs.uwaterloo.ca/~watrous/ToC-notes/) · [合订 PDF](https://cs.uwaterloo.ca/~watrous/ToC-notes/ToC-notes.pdf)
- Michael Sipser 的 MIT 18.404J Fall 2020 先用 Lecture 6 的图灵枚举器连接可识别性，随后在 Lecture 8 用对角线构造证明接受语言不可判定，在 Lecture 9 以多个编码改造案例讲解多对一归约的方向与适用性。[Lecture 6](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/7405f6112c8ca7242e1edd9a021c1e63_MIT18_404f20_lec6.pdf) · [Lecture 8](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/3ab8452b4b29eb28a1416e4a1575323c_MIT18_404f20_lec8.pdf) · [Lecture 9](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/dae35894f6f5d5d09bb9fc225c664fff_MIT18_404f20_lec9.pdf)
- Jeff Erickson 的 University of Illinois 《Models of Computation》把通常的程序与图灵机组织在同一可计算框架下。第 7 讲先讨论程序自引用和停机，再用 Rice 定理说明接受语言的性质何时不可判定，并给出固定步数观察可以判定的例子。[作者讲义合订 PDF](https://jeffe.cs.illinois.edu/teaching/algorithms/models/all-models.pdf)

三套材料的共同核心是用有效编码处理机器与输入，区分接受、停机及有限模拟，通过对角线或归约建立算法存在性的边界。Waterloo 更细致地展开编码和交错步骤，MIT 系统区分映射归约与更一般的调用式归约，Illinois 从程序行为切入 Rice 定理。本页用一个两路包装问题贯通这些方法，并用公平调度解释正例证据怎样被实际发现。

## 本轮逐项打开与定位

以下成功打开的地点均于 2026-11-30 JST 检查。

| 记录 | 已查读的实际位置 | 页面用途 |
| --- | --- | --- |
| [CT1 合订 PDF](https://cs.uwaterloo.ca/~watrous/ToC-notes/ToC-notes.pdf) | §12.2 的接受、拒绝及可判定定义，§§16.1–16.2 的有效编码和通用机，§16.3 的定理 16.3、16.5、16.6，§17.1 的图 17.1 与定理 17.1，§17.2 的归约性质 | 编码、通用机、停机和接受的区分、双识别器、归约传递 |
| [CT2 Lecture 8 PDF](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/3ab8452b4b29eb28a1416e4a1575323c_MIT18_404f20_lec8.pdf) | 接受问题回顾页及 PDF 第 7 页的 A_TM 自应用证明 | 对角线自应用构造的对照。页面题目针对 HALT，使用停机这一更宽的分支条件 |
| [CT3 Lecture 9 PDF](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/dae35894f6f5d5d09bb9fc225c664fff_MIT18_404f20_lec9.pdf) | Mapping Reducibility、Mapping Reductions – properties、Mapping vs General Reducibility 和 Reducibility – Templates | 归约定义、两向成员关系、性质沿哪个方向传递、正文构造模板 |
| [CT4 合订 PDF](https://jeffe.cs.illinois.edu/teaching/algorithms/models/all-models.pdf) | §7.9 的停机归约、§7.11 的 Rice 定理及随后固定 300 步例 | Rice 适用条件、固定步数性质与一般停机问题的区别 |
| [CT5 Lecture 6 PDF](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/7405f6112c8ca7242e1edd9a021c1e63_MIT18_404f20_lec6.pdf) | Turing Enumerators 与可识别性等价的讲义页面 | 交错枚举的读法与公平安排 |

同日还打开了 [Waterloo 讲义目录](https://cs.uwaterloo.ca/~watrous/ToC-notes/)、[MIT Lecture 8 资源页](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/resources/mit18_404f20_lec8-1/) 与 [Illinois 教学材料导航](https://jeffe.cs.illinois.edu/teaching/algorithms/index.html)。目录用于确认材料身份，公式和证明以表内正文为准。

## 复核

正文的 PAIR 目标语言、包装机、步数模型和题目数据为本页编写。归约先证明生成描述会终止，再证明机器对成员、非成员和非法输入三类都映射正确。PAIR 的可识别性另由两路公平模拟给出。有限模拟检查该构造的实例，普遍结论由正文证明给出。

执行 `python -X utf8 docs/content-research/checks/computability-cs.py`，结果为全部断言通过。脚本只使用 Python 标准库。循环实例通过确定状态转移回到同一配置验证。

| 项目 | 复核方法与结果 |
| --- | --- |
| 正文算例 | 模拟三步拒绝的原机和同一包装机。01、10 都在第 5 步接受且第 4 步仍在等待报告，11 在第 1 步拒绝。另核对原机停机时间 1–20、接受和拒绝两种终态及一个重复配置循环。 |
| CT-E01 | 编解码往返覆盖 961 对小输入。题给编码为 111010100、0110，长度 9、4，非法串 111001 解析失败。 |
| CT-E02 | 101 接受耗时 2 步，01 拒绝耗时 1 步，空串配置重复。分别断言 HALT 与 A_TM 的成员语义。 |
| CT-E03 | 检查四种有界呈现，有限接受判定依次为假、假、真、假。所有超时保持单独的运行状态。 |
| CT-E04 | 交错推进两个互补识别器。S 接受的实例在第 4 轮报告，R 接受的实例在第 3 轮报告。两例都执行了 5 个实际转换。 |
| CT-E05 | 枚举假设判定器对自输入给出的两个布尔答案，外层行为在每种情况下都与预测相反。 |
| CT-E06 | 三条轨迹分别验证停机接受、遇拒绝转入重复配置、原模拟自身循环。输入原机 101、01、空串所得外壳状态对应为接受、运行、运行。 |
| CT-E07 | 运行给定终止机和循环机的编码分类实例，核对四个输入的偶数长度成员关系为真、假、真、假。 |
| CT-E08 | 第 2 轮记录第一个指定串接受，第 4 轮才记录第二个并确认。另核对第二路循环时不能报告正例。 |
| CT-E09 | 两台忽略输入的机器分别在第 1 步和第 6 步接受，在 5 步预算下分别为真、假。用 127 个短串复查最终都接受的构造。 |
| CT-E10 | 直接计算三项输入的 f 与复合值分别为 [1,10,1]、[1,0,1]，枚举 511 个短串验证两条归约及其复合的成员等价。 |
| CT-E11 | 预算 0、1、5 附近的有限链分别在第 1、2、6 步才接受，有界前缀同时包含可继续和重复配置两类。 |
| CT-E12 | 调度器执行前六轮并去重，日志为 (3,1)、(4,0)、(6,01)。 |

## 待核验与图谱

页面引用均已成功查读。尝试 Illinois 个别讲次文件候选路径失败，使用已打开并包含同一讲全文的作者合订 PDF。该失败路径没有进入页面来源。

简报给出的必要前置是自动机与形式语言、数理逻辑，直接后续是计算复杂性。图灵机、语言与形式反证来自这些前置。页面只用步数作固定预算反例，复杂性类与资源受限完备性留给后续。未发现需要报告的图谱关系疑点。
