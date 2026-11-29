# 卷积神经网络审核记录

## 来源

2026-11-30（东京时间）直接打开 Stanford CS231n、NYU Deep Learning 和《Dive into Deep Learning》三套独立教学材料。三者都从局部窗口、空间共享和连续层组织卷积。Stanford 重点讲激活体与共享参数，NYU 用音频和矩阵说明从一维局部模式出发，D2L 按尺寸、通道、池化和残差排列可执行例子。再打开 Distill 作者原文与 ResNet 原论文，分别核对感受野坐标及捷径支路。主推导用由输入到输出的跨度递推，数值与练习均自编。

- [CN-S] Stanford CS231n，核对 Convolutional Layer 中的局部连接、Parameter Sharing 及 Pooling Layer。2026-11-30。[课程笔记](https://cs231n.github.io/convolutional-networks/)
- [CN-N] NYU Deep Learning 4.1，核对 Extend Linear Algebra to convolutions 的局部音频例子。2026-11-30。[讲义](https://atcold.github.io/NYU-DLSP20/en/week04/04-1/)
- [CN-C] D2L §6.2，核对 §6.2.1.1 互相关步骤、§6.2.2 和 §6.2.4.2 Effective Receptive Fields。2026-11-30。[教材](https://d2l.ai/chapter_convolutional-neural-networks/conv-layer.html)
- [CN-D] D2L §6.3，核对 Padding、Stride 及 §6.3.3 Dilation 的完整尺寸式和感受野跨度。2026-11-30。[教材](https://d2l.ai/chapter_convolutional-neural-networks/padding-and-strides.html)
- [CN-M] 与 [CN-P] 为 D2L §6.4、§6.5，核对输入输出通道及最大、平均池化。2026-11-30。[通道](https://d2l.ai/chapter_convolutional-neural-networks/channels.html) · [池化](https://d2l.ai/chapter_convolutional-neural-networks/pooling.html)
- [CN-R] Araujo 等原文，核对 Computing receptive field size 的展开式、Computing receptive field region in input image 与 Other network operations 的膨胀替换。2026-11-30。[原文](https://distill.pub/2019/computing-receptive-fields/)
- [CN-H] He 等 ResNet 原论文，核对 §3.2 Identity Mapping by Shortcuts 式 (1)–(2) 及 §3.3 架构图。2026-11-30。[原文](https://arxiv.org/pdf/1512.03385)
- 另实际打开 D2L 总目录与 §7.4.2 Residual Blocks、NYU 同课入口和 MIT 6.S191 公共课表用于对照。2026-11-30。[D2L 第 6 章](https://d2l.ai/chapter_convolutional-neural-networks/index.html) · [D2L 第 7.4 节](https://d2l.ai/chapter_convolutional-modern/resnet.html) · [NYU 课程导航](https://atcold.github.io/NYU-DLSP20/en/week02/02-1/) · [MIT 课表](https://introtodeeplearning.com/)

## 出处核对

- 「互相关」对应 [CN-C] §6.2.1.1 和对翻核的说明；式子改用本页一维坐标，并纳入 [CN-D] 的步长、填充和膨胀。
- 「步长、填充与膨胀」对应 [CN-D] §6.3 各分节；对称填充是本页约定。
- 「理论感受野」与主推导对应 [CN-R] 单路径跨度公式和 Other network operations 的膨胀换算。正文逐层展开并强调名义跨度可能有空位；[CN-D] §6.3.3.2 为独立交叉核对。
- 「残差块」和形状误区对应 [CN-H] §3.2 式 (1)–(2) 的相加与投影。
- 主例对应 [CN-R] 的区间定位，数字与窗口自编。边界真实依赖逐层剪掉遇到的填充值。
- 共享参数误区对应 [CN-S] Parameter Sharing，内部跨度与填充误区对应 [CN-R] 尺寸和位置的区分，权重贡献误区对应 [CN-C] §6.2.4.2。

## 复核

运行 `python docs/content-research/checks/convolutional-networks.py`。脚本用离散索引、Python 整数及 Fraction 完成窗口、路径、计数与精确有限差分。

- 主例两层长 6、4，间隔 2，跨度 7，索引 2 对应原位置 3–9。另枚举 576 组双层设置核对跨度和位置偏移。
- CN-E01 两种核顺序得 [0,1,−6]、[−3,−2,3]。CN-E02 输出高宽 (5,7)。
- CN-E03 参数 224；CN-E04 通道贡献 0、12，加偏置后 10。
- CN-E05 跨度 11，9 个实际依赖位置，格 3、7 没有依赖。CN-E06 有填充输出 [5,7,3]，无填充为 [7]。
- CN-E07 最大与平均为 4、1，反传分别只给右上 8 和每格 2。
- CN-E08 两版理论宽度同为 5，参数 400、288。CN-E09 投影输出 (1,8,4,4)，权重 32。
- CN-E10 前向 0、5；核梯度 −1、8，输入梯度 6、−7、2。精确中心差分完全一致。
- CN-E11 三种位移分别保留、错过、重新命中步长格点。CN-E12 两种输出均长 9，跨度为 3、5，参数各 3，中心对两个扰动位置的响应互换。
- 项目示例前沿输出仅依赖 0–5，内部输出依赖 3–9，名义跨度相同，脚本打印二者和梯度误差。

## 待核验

- 正文无待核验条目。Michigan EECS 498 两个候选学期路径均返回 404，未采用，采用已读取的 NYU 讲义。[Winter 候选](https://web.eecs.umich.edu/~justincj/teaching/eecs498/WI2022/) · [Fall 候选](https://web.eecs.umich.edu/~justincj/teaching/eecs498/FA2020/)

## 图谱与边界

- L3，必要前置为深度学习。图像坐标、输入通道与一维索引的约定在页面给出。
- 直接后续是计算机视觉，任务指标及更丰富模型由该节点展开。无疑似图谱关系错误。
