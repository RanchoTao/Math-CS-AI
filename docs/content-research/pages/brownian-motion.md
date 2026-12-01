# Brownian 运动审核记录

## 来源

- [BM-M] 2026-11-30（JST）实开 Mörters 与 Peres 的《Brownian Motion》教学 PDF。核对第 1 章 Definition 1.1、Lemma 1.7、§§2–3 的连续与不可微、Theorem 1.35、Remark 1.36；第 2 章 §2 的停止时、Theorems 2.14、2.16、2.18。[Berkeley 教学 PDF](https://www.stat.berkeley.edu/~aldous/205B/bmbook.pdf)
- [BM-G] 2026-11-30（JST）实开 MIT 15.070J Lecture 6，核对 §3 的过程定义及 §4 的增量、联合高斯性、协方差和时间平移。由课程目录进入讲次页与 PDF。[课程目录](https://ocw.mit.edu/courses/15-070j-advanced-stochastic-processes-fall-2013/pages/lecture-notes/) [Lecture 6 资源页](https://ocw.mit.edu/courses/15-070j-advanced-stochastic-processes-fall-2013/resources/mit15_070jf13_lec6/) [Lecture 6 PDF](https://ocw.mit.edu/courses/15-070j-advanced-stochastic-processes-fall-2013/6774cb366bae388320c0c8a251ee8daf_MIT15_070JF13_Lec6.pdf)
- [BM-R] 2026-11-30（JST）实开 MIT 15.070J Lecture 7，核对 Theorem 1 及反射后的终点概率关系。[Lecture 7 资源页](https://ocw.mit.edu/courses/15-070j-advanced-stochastic-processes-fall-2013/resources/mit15_070jf13_lec7/) [Lecture 7 PDF](https://ocw.mit.edu/courses/15-070j-advanced-stochastic-processes-fall-2013/aca1518a09539a09ddd37428ab0d0268_MIT15_070JF13_Lec7.pdf)
- [BM-V] 2026-11-30（JST）实开 Varadhan 的《Stochastic Processes》，核对 §2.2 的高斯转移概率、转移半群、Taylor 展开得到生成元和热方程。[NYU 教师讲义](https://math.nyu.edu/faculty/varadhan/fall06/Stochastic1.pdf)
- 2026-11-30（JST）另实开 Tel Aviv 的课程大纲和 Berkeley 镜像的 Advanced Probability 讲义作课程范围对照，关键结论以页面所列来源定位。[课程大纲](https://www.math.tau.ac.il/~peledron/Teaching/Brownian_motion/index.htm) [Advanced Probability](https://math.berkeley.edu/~ltomczak/notes/Mich2022/AdvProb_Notes.pdf)

三套独立课程材料均从高斯增量发展 Markov 转移。MIT 突出联合分布及最大值计算，Mörters 与 Peres 详述路径性质和二次变差，Varadhan 将转移算子与热方程连起来。页面在三个视角各自安排可手算题。

## 出处核对

- 将二次变差题限定在确定性网格，给出有限划分的二阶和四阶计算，再在二进网格上证明概率一收敛。[BM-M] 的额外划分结论留在阅读指引。
- 强 Markov 性的引用选 [BM-M] Theorem 2.14。停止时的可测性用连续路径在可数稠密点上的上确界核对。反射的终点门槛单独核算。
- [BM-V] 的一般多维展开在正文落实为一维测试函数的统一余项，带绝对三阶矩界。主例与题目使用自拟评估点和时间。

## 复核

运行 `python docs/content-research/checks/brownian-motion.py`。标准库有理数、高斯分布函数、独立数值求积及固定种子模拟各检验对应题目。

- 主例高斯积分约 0.44124845。短时右差商约 −0.24999375，与生成元 −1/4 相符。
- BM-E01–E04 核对三个方差、协方差全矩阵、重叠长度 1、条件尾概率约 0.07864960 和缩放后方差 1/2。
- BM-E05–E06 的首达与末端概率分别约 0.31731051、0.15865525，另一联合事件约 0.03593032。
- BM-E07 验证均值 1、方差 3/4。BM-E08 的具体复核取 T=3/2、n=7，均方误差为 9/256，概率一结论由解析证明。
- BM-E09 的求积约 0.32465247，系数 −4.5。BM-E10 右差商约 3.99984。BM-E11 条件均值、方差、残差与终点协方差依次为 1/2、3/4、0。
- BM-E12 的固定种子 2718 和 4000 条路径给出均值约 0.98690、0.99204、1.00065，样本方差约 0.24569、0.06129、0.01543，均通过对应误差门槛。

## 待解决

- 简写的两个 MIT PDF 地址未返回可读正文，标为待核验。该讲次的实际 PDF 链接均由课程资源页获得并已读取。[Lecture 6 简写候选](https://ocw.mit.edu/courses/15-070j-advanced-stochastic-processes-fall-2013/MIT15_070JF13_Lec6.pdf) [Lecture 7 简写候选](https://ocw.mit.edu/courses/15-070j-advanced-stochastic-processes-fall-2013/MIT15_070JF13_Lec7.pdf)
- 未发现需要报告的图谱关系疑点。
