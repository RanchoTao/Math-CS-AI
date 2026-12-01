# 控制理论审核记录

## 来源

2026-11-30（东京时间）实读 Åström–Murray 的 Feedback Systems、MIT 6.310 和 ETH Control Systems I 三套实施。共同内容为状态空间、线性稳定性及反馈设计。Feedback Systems 通过秩判据和典范形讲执行器及传感器，MIT 用不同设备的状态模型和极点配置引入实作，ETH 同时安排经典频域方法与 PID。本页以二阶模型贯穿状态反馈与估计。另从 MIT Underactuated Robotics 核对二次调节的目标形式，只用一步标量代价入门。

- [CO-F] Feedback Systems 二版 v3.1.5 的 Chapter 7，核对 §7.1 式 (7.3)、Theorem 7.1、Reachable Canonical Form、§7.2 Theorem 7.3 和匹配系数段、§7.3 主导特征值、§7.4 Integral Action。2026-11-30。[Chapter 7 PDF](https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-statefbk_24Jul2020.pdf)
- [CO-O] 同书二版的 Chapter 8，核对 §8.1 可观性定义和 Theorem 8.1、§8.2 观测器及误差关系。本页按 C、CA 逐行堆叠，与原书按列布置的转置秩相同。2026-11-30。[Chapter 8 PDF](https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-outputfbk_24Jul2020.pdf)
- [CO-P] 二版 Chapter 11，核对 §11.1 的比例、积分、微分作用及 §11.4 的饱和。2026-11-30。[Chapter 11 PDF](https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-pid_17Aug2019.pdf)
- [CO-D] 二版 Chapter 2，核对 §2.4 Using Feedback to Track Reference Signals 及其跟踪误差。2026-11-30。[Chapter 2 PDF](https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-principles_24Jul2020.pdf)
- [CO-M] MIT 6.310 Fall 2026 Prelab 4，核对 Summary of the State-Feedback Basics 第 1–4 点，确认线性模型、A−BK 的极点及参考前馈。2026-11-30。[预习讲义](https://introcontrol.mit.edu/fall26/prelabs/prelab4)
- [CO-E] ETH Control Systems I，核对 Description 中的状态空间、稳定性和不同反馈设计路径。2026-11-30。[课程说明](https://idsc.ethz.ch/education/lectures/control-systems-i.html)
- [CO-L] Tedrake 的 Underactuated Robotics，核对 Linear Quadratic Regulators 开头和 Basic Derivation 的线性对象与误差/控制二次代价。正文没有将单步问题当作无限时域解。2026-11-30。[教材章节](https://underactuated.mit.edu/lqr.html)
- [CO-S] 作者公开的 Chapter 6 教学 PDF，核对 §6.2 矩阵指数、§6.3 的式 (6.13) 与卷积式。2026-11-30。[Chapter 6 PDF](https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-linsys_08Oct16.pdf)
- 另实开教材入口、二版目录及全文的前半部分、一版索引、2016 年 Chapter 7、MIT 6.302 OCW 与两条章节导航作交叉比较。MIT 预习页的两条章节链接文字与落地 PDF 顺序不同，正文按实际 PDF 标题定号。FBSwiki Output Feedback 页面显示与正文不一致的内容目录，按已读 PDF 定位。2026-11-30。[教材入口](https://fbsbook.org/) · [二版目录](https://www.cds.caltech.edu/~murray/amwiki/Second_Edition.html) · [全文](https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-public_25Jun20.pdf) · [一版索引](https://authors.library.caltech.edu/records/yzs24-xsx88?trk=article-ssr-frontend-pulse_little-text-block) · [旧 Chapter 7](https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-statefbk_12Oct16.pdf) · [MIT 6.302](https://ocw.mit.edu/courses/6-302-feedback-systems-spring-2007/) · [Output Feedback 导航](https://fbswiki.org/wiki/index.php/Output_Feedback) · [PID 导航](https://fbswiki.org/wiki/index.php/PID_Control)

## 出处核对

- 状态模型用 [CO-S] 式 (6.13)，全状态反馈用 [CO-M] 第 2–3 点。可控性和输入幅值误区对应 [CO-F] §7.1。
- 可观性定义、单传感器误区及观测器分别用 [CO-O] §8.1、§8.2。
- 完整推导用 T=[B,AB] 的二阶坐标与 Cayley–Hamilton 等式，定位 [CO-F] §7.1 典范形与 §7.2 Theorem 7.3。原创主例取闭环根 −2、−3 和初始位置 1，匹配系数方法见同一节。
- 参考静差与“更快必更好”两个误区分别定位 [CO-F] §7.2 与 §7.4、§7.3，并在 [CO-D] 对照带宽与未建模动力学。

## 复核

运行 `python docs/content-research/checks/control-theory.py`。矩阵、多项式及采样递推以 Fraction 核对，指数式和项目积分另用浮点，打印全部结果。

- 主例可控基行列式 −1，K=(6,5)，闭环多项式 s²+5s+6，位置系数 3、−2。对五个时刻核对状态方程。推导另穷举 1,392 组可控整矩阵与目标多项式。
- CO-E01 平衡 2，指定时刻状态 3/2、斜率 1。CO-E02 欧拉乘子 −2、−1/2，精确采样乘子均正且小于 1。CO-E03、E04 分别得到可控和可观秩 (2,1)。
- CO-E05 反馈 (6,5)，闭环系数 3、2。CO-E06 极点 −4、输出 5/4、差 3/4。CO-E07 L=(9,20)，多项式系数 9、20。CO-E08 PI 平衡 (2,3/2,3)，代回残差零。
- CO-E09 零输入的隐藏模态在 ln 2 时等于 2，输出 0；有界输入样本另用常数输入核对。CO-E10 三种控制的代价 6、9、18。CO-E11 两轨迹逐项复算，衰减组终值 1/4、发散组终值 81/4。CO-E12 含等号阈值均在第 4 步首次达到，误差 3/16、1/4，峰值 3/2、1。
- 项目中滑块 t=1 的全状态解析位置约 0.30643171。显式欧拉 h=0.05 与 h=0.025 的终点位置误差为 0.01922081、0.00934554。另打印开环、观测反馈的对照终点，并验证夹限控制确实生效。

## 待核验

- 正文来源均可读。Michigan 的 CTMS PID 候选返回 403，FBSwiki 二版猜测路径以及非官方目录所用的旧 Chapter 8 候选未取得原文，采用作者二版目录所列章节。 [CTMS 候选](https://ctms.engin.umich.edu/CTMS/index.php?example=Introduction&section=ControlPID) · [FBSwiki 候选](https://fbswiki.org/wiki/index.php/Second_Edition) · [旧 PDF 候选](https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-outputfbk_19Sep16.pdf)

## 图谱与边界

- L4，必要前置为常微分方程、线性代数、最优化。最优控制和机器人学可使用页内的状态、可控与可观工具，其他远端应用沿图谱继续。正文未将其他节点改列为必要前置。未发现图谱关系疑点。
