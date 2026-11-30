# 三维视觉（three-d-vision）

- 阶段与范围。L5，感知与视觉。由相机投影、两视图对应和已知或待估的相机姿态推断静态结构。
- 共同核心。OpenCV、Stanford 与 Hartley 和 Zisserman 的教程都从相机映射与观测坐标出发，用跨视角对应约束三维几何。
- 主要差异。OpenCV 明确接口的坐标约定与校正输出，Stanford 比较线性、非线性三角化和多视图流程，Hartley 与 Zisserman 以分阶段标定解释参数估计。Triggs 等详述全局平差与自由度，Fischler 与 Bolles补充离群点下的采样模型。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [DV-O · OpenCV 4.13.0 模块参考](https://docs.opencv.org/4.13.0/d9/d0c/group__calib3d.html) | 2026-11-30 | 开头针孔模型与径向畸变，calibrateCamera、findEssentialMat、findFundamentalMat、stereoRectify 的平行双目及 CALIB_ZERO_DISPARITY、triangulatePoints |
| [DV-S · Stanford CS231A Course Notes 4](https://web.stanford.edu/class/archive/cs/cs231a/cs231a.1214/course_notes/04-stereo-systems.pdf) | 2026-11-30 | §2、§2.1、§2.2 的三角化与重投影优化，Structure from Motion |
| [DV-H · Hartley 与 Zisserman 多视图教程第一部分](https://www.robots.ox.ac.uk/~az/tutorials/tutoriala.pdf) | 2026-11-30 | Camera calibration 主题中把矩阵估计与物理参数恢复分开的两步 |
| [DV-B · Triggs 等，Bundle Adjustment: A Modern Synthesis](https://sites.ualberta.ca/~vis/courses/CompVis/readings/3DReconstruction/bundleadjustment.pdf) | 2026-11-30 | §1 联合相机与结构，§3 损失，§9 Gauge Freedom，§10 Quality Control |
| [DV-R · Fischler 与 Bolles，Random Sample Consensus](https://www.sri.com/wp-content/uploads/2021/12/ransac-publication.pdf) | 2026-11-30 | RANSAC paradigm，候选与一致集，独立抽样的试验次数讨论 |
| [Oxford 作者教程索引](https://www.robots.ox.ac.uk/~az/tutorials/) | 2026-11-30 | Part 1 下载及作者 |
| [Triggs 的 INRIA 作者稿](https://thoth.inrialpes.fr/people/triggs/pubs/Triggs-va99.pdf) | 2026-11-30 | 标题、作者及引言 |
| [Stanford 较新归档讲义索引](https://web.stanford.edu/class/archive/cs/cs231a/cs231a.1246/course_notes.html) | 2026-11-30 | 相机模型、极线几何及双目讲义目录 |

## 待核验

- Stanford 当前课程路径与较新归档的相机、极线和双目讲义可打开封面，正文定位部分超时。页面使用已核对过正文的较早双目讲义。 [当前相机讲义](https://web.stanford.edu/class/cs231a/course_notes/01-camera-models.pdf) · [当前极线讲义](https://web.stanford.edu/class/cs231a/course_notes/03-epipolar-geometry.pdf) · [新版双目讲义](https://web.stanford.edu/class/archive/cs/cs231a/cs231a.1246/course_notes/04-stereo-systems.pdf)
- HAL 的平差原稿被验证码拦截。采用已读到正文的大学镜像。 [HAL 原稿](https://inria.hal.science/inria-00590128v1/file/Triggs-va99.pdf)

## 复核

运行 `python docs/content-research/checks/three-d-vision.py`。使用分数算术复算相机变换、重投影、视差范围和试验成功率。脚本检查退化输入和误差定义，并输出主例及 12 题。

| 项目 | 结果 |
| --- | --- |
| 主例 | 30 px 视差恢复 (1/5,1/15,4) m，重投影回 (350,250)、(320,250) |
| DV-E01–E04 | 相机中心 (1,1,−2)；(550,75) 的第三个候选为负深度；畸变位移 (6,8)；极线残差分别为 0、1/40 |
| DV-E05–E08 | 点 (3/5,2/5,2) 两图均零残差；深度区间 [160/9,160/7] m；最少 78 次；同时放大基线和三维点保留像点 |
| DV-E09–E12 | 平方误差和 34，两个 RMS 约 3.366502 与 2.380476；纯旋转保留尺度歧义；一致性误差 2/5 与 1；AbsRel 0.14375，RMSE 约 1.036822 |

## 图谱关系

必要前置为计算机视觉、解析几何和线性代数，暂无直接后续。本轮未发现须报告的疑似错误。
