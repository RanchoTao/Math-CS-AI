# 计算机视觉审核记录

## 来源

三套独立教学实现都把整图或区域的分类与精确到坐标、像素的识别任务区分开。Stanford CS231n 从共享特征图讲密集预测和检测，并单列视频。Dive into Deep Learning 从框匹配、推断后处理和图像与掩码同步变换入手。MIT Press 的 Foundations of Computer Vision 把问题表述、损失、评估和数据偏差放在同一教学框架内。本页据此组织二维任务、空间表示、框评估、掩码评估和实验对照，只以逐帧基线引入时间顺序。

| 来源 | 本轮打开日期（JST） | 已阅位置 |
| --- | --- | --- |
| [CV1] [Dive into Deep Learning 在线 Anchor Boxes](https://d2l.ai/chapter_computer-vision/anchor.html) | 2026-11-30 | 在线 §§32.4.1–32.4.4，尤其 §32.4.2 的图 32.4.1、§32.4.4 的候选抑制，以及 §32.4.6 第 4 题的删除局限。 |
| [CV2] [Dive into Deep Learning 在线 Semantic Segmentation and the Dataset](https://d2l.ai/chapter_computer-vision/semantic-segmentation-and-dataset.html) | 2026-11-30 | 在线 §§32.9.1–32.9.2，语义与实例区分及 §32.9.2.1 中使用同一参数裁剪图像和标签。 |
| [CV3] [Stanford CS231n Spring 2017 Lecture 11](https://cs231n.stanford.edu/slides/2017/cs231n_2017_lecture11.pdf) | 2026-11-30 | Other Computer Vision Tasks、幻灯片 22–24 的 Fully Convolutional 特征图与得分图、Instance Segmentation 小节。 |
| [CV4] [Torralba、Isola、Freeman，Foundations of Computer Vision 第 50 章](https://visionbook.mit.edu/object_recognition_v3.html) | 2026-11-30 | §§50.3.1、50.4.1、50.4.2 图 50.18、50.4.3、50.5–50.6。 |
| [CV5] [Torralba、Isola、Freeman，Foundations of Computer Vision 第 35 章](https://visionbook.mit.edu/bias_and_shift.html) | 2026-11-30 | §§35.2–35.3 的分布变化与对照、§35.5.5 的测试与基准偏差。 |
| [CV6] [Stanford CS231n Spring 2026 Lecture 10](https://cs231n.stanford.edu/slides/2026/lecture_10.pdf) | 2026-11-30 | 幻灯片 15 的 Single-Frame CNN 与 18–19 的 Late Fusion (with pooling)。 |

同日还打开了 [Stanford CS231n 课表](https://cs231n.stanford.edu/schedule.html)、[MIT Press 作者版目录](https://visionbook.mit.edu/index.html)、[作者版主题导航](https://visionbook.mit.edu/part_closing_remarks.html)、[视觉表示学习一章](https://visionbook.mit.edu/representation_learning.html) 与 [Szeliski 第二版样张](https://bookworm.vnu.edu.vn/Trailer/47computervisionalgorithmsandapplications205af647-c.T.pdf)，用于定位材料和比较范围。D2L 章节号采用实际打开的在线目录。

## 出处核对

- 任务与表示对应 [CV3] 的任务示意和卷积特征形状、[CV4] §§50.3–50.6 的任务定义、[CV2] 在线 §32.9.1 的标注粒度。全局均值保留各通道但丢失空间排列由练习 CV-E08 的重排直接给出。
- 框和掩码交并比由 [CV1] 在线 §32.4.2 的集合定义统一得到。正文平移推导参考 [CV4] §50.4.2 的图 50.18，自行求出一般宽高下的偏移上界。主例另行构造，分别比较预测对预测和预测对真值。
- [CV1] 在线 §32.4.4 给出按置信度做贪心抑制的原理，[CV4] §50.4.3 给出真值不可重复计数、精确率、召回率和 AP 的基础定义。正文明确约定逐类、NMS 严格大于而匹配含等号，CV-E05 的无插值 AP 也有独立约定。
- [CV4] §50.5 末的像素准确率和平均 IoU 解释类别大小偏差。CV-E07 显式定义缺席类排除规则。按场景组隔离、同一场景只换颜色和配对标注翻转都是本项目的实验设计。
- [CV6] 第 15、18–19 张讨论逐帧及汇总基线。CV-E11 的反例采用合成坐标，以可交换的均值和有符号差说明顺序丢失的条件。

## 复核

执行 `python -X utf8 docs/content-research/checks/computer-vision.py`。所有断言通过。矩形和掩码比值用 `fractions.Fraction`。实现按分数贪心抑制与一对一真值匹配，运行时无第三方数据或包。

| 项目 | 方法与结果 |
| --- | --- |
| 主推导与主例 | 枚举宽 1–10、高 1–4、四个正阈值及横移到宽度加一，数值匹配与推导边界全同。算例的 A、B 对 G₁ 为 1/2、1/3，A 对 B 为 5/7。直接匹配 P/R 为 2/3、1，抑制后为 1、1。 |
| CV-E01 | 从像素集取最紧半开框，得到 (0,0,2,2)、(2,1,3,3)。并集 5 个像素，实例 2 个。网格遍历确认四邻域连通。 |
| CV-E02 | 同时用框边长和枚举整数像素集合求比值，得到 4/23、0、2/15。 |
| CV-E03 | 精确上界 9/5。枚举平移验证 0、1 通过，1、2 的 IoU 为 4/5、7/11。 |
| CV-E04 | 逐类遍历及等分案例复查。等于抑制阈值的 B 保留，超过的 C 删除，异类 D 保留，输出 A、B、D。 |
| CV-E05 | 将重合框按分数配到各真值且每真值只使用一次，命中序列是真、假、真、假。逐项 P/R 是 (1,1/3)、(1/2,1/3)、(2/3,2/3)、(1/2,2/3)，AP 为 5/9。 |
| CV-E06 | 用两条 12 像素标签序列计算准确率 5/6、背景 IoU 4/5、前景 IoU 1/2、mIoU 13/20。只猜背景时准确率 3/4、前景 IoU 0。 |
| CV-E07 | 枚举各类像素交并集合，得到 2/3、1/2、1/3，排除缺席类后均值 1/2。另运行全空及错误长度分支。 |
| CV-E08 | 重排两行数组，均值均为 7/6。峰值均为 4，坐标从 (0,2) 变到 (0,0)。 |
| CV-E09 | 得到 (6,1,9,3)、(2,1,7,3)，反射前后 IoU 均为 1/7。逐个索引验证像素反射与框反射一致。 |
| CV-E10 | 手工生成 4 个测试布局的符号像素阵列，每个两种颜色。颜色规则两组答对 4、0，整体 1/2。依掩码是否填满最紧框的形状规则两组答对 4、4，整体 1。训练、验证、测试的场景编号不交叉。 |
| CV-E11 | 均值均为 4/3，差分分别 (+1,+2)、(−2,−1)，末减首为 +3、−3，绝对差之和均是 3。 |
| CV-E12 | 逐项执行三种 NMS 阈值。保留 A、A/B、A/B/C，P/R 依次是 (1,1/2)、(1,1)、(2/3,1)。 |

## 待核验与图谱

引用条目均已打开。Tavily 的搜索接口返回额度错误，使用网页搜索直接打开上述原始课程及教材。未将搜索摘要或未查读的材料标为已核验。

简报的必要前置是卷积神经网络和图像处理。前者提供特征图、下采样与位置，后者提供坐标网格与图像变换。正文只讲任务头怎样使用已有表示。图像滤波和卷积结构留给前置节点。简报已将三维视觉、视频理解和多模态学习列为后续。只用逐帧基线引入时序，未发现需上报的图谱关系疑点。
