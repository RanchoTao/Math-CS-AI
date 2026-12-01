# 视频理解（video-understanding）

- 阶段与范围。L5，感知、语言与多模态。视频采样、识别、时空建模和时间定位。用短例区分理解与条件视频生成。
- 共同核心。双流、C3D、SlowFast 和 TimeSformer 都利用视频的空间内容与时间变化，并以明确的片段抽样和标签进入训练与评价。
- 主要差异。双流分出 RGB 与预计算光流，C3D 将邻近帧纳入卷积，SlowFast 在同一窗口使用多种采样率和通道尺度，TimeSformer 用图块和联合或分解注意力。ActivityNet 提供定位评估，Ho 等展示观测帧给定的预测与长视频延伸。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [VU-S · Simonyan 与 Zisserman，双流论文](https://proceedings.neurips.cc/paper_files/paper/2014/file/ca007296a63f7d1721a2399d56363022-Paper.pdf) | 2026-11-30 | §2 两流与融合，§3 光流堆叠、图 2–3，§6 的分支实验 |
| [VU-C · Tran 等，C3D 作者原稿](https://arxiv.org/pdf/1412.0767) | 2026-11-30 | §3.1 与图 1，随后给出的 C×T×H×W 与时空核口径 |
| [VU-F · Feichtenhofer 等，SlowFast 作者原稿](https://arxiv.org/pdf/1812.03982) | 2026-11-30 | §3.1–3.3 的采样率、通道及横向融合 |
| [VU-T · Bertasius 等，TimeSformer PMLR 正文](https://proceedings.mlr.press/v139/bertasius21a/bertasius21a.pdf) | 2026-11-30 | 图块与位置，式 (5) 联合比较，图 2 及分解段的 N+F+2 |
| [VU-A · ActivityNet 官方评估代码](https://raw.githubusercontent.com/activitynet/ActivityNet/master/Evaluation/eval_detection.py) | 2026-11-30 | compute_average_precision_detection 的排序、交并比、lock_gt 和 AP |
| [VU-D · Ho 等，Video Diffusion Models](https://proceedings.neurips.cc/paper_files/paper/2022/file/39235c56aef13fb05a6adc95eb9d8d66-Paper-Conference.pdf) | 2026-11-30 | Video prediction 实验中条件输入定义和 §4.3.3 自回归延伸 |
| [ActivityNet 官方工具代码](https://raw.githubusercontent.com/activitynet/ActivityNet/master/Evaluation/utils.py) | 2026-11-30 | segment_iou 的交集、并集及除法 |
| [ActivityNet 的 GitHub 代码页](https://github.com/activitynet/ActivityNet/blob/master/Evaluation/eval_detection.py) | 2026-11-30 | 评估脚本和函数定义 |
| [Video Diffusion Models 作者摘要](https://arxiv.org/abs/2204.03458) | 2026-11-30 | 论文版本和摘要 |

## 待核验

- CVF 的 SlowFast PDF 返回 403，改用已定位正文的作者稿。 [CVF PDF](https://openaccess.thecvf.com/content_ICCV_2019/papers/Feichtenhofer_SlowFast_Networks_for_Video_Recognition_ICCV_2019_paper.pdf)
- Video Diffusion Models 的 arXiv PDF 解析超时，改用已核验的 NeurIPS 正文。 [arXiv PDF](https://arxiv.org/pdf/2204.03458)
- ActivityNet 旧挑战站点的定位链接未取得可读正文，使用维护者的评估实现。 [旧挑战页](https://activity-net.org/challenges/2018/tasks/anet_localization.html)

## 复核

运行 `python docs/content-research/checks/video-understanding.py`。脚本按分数算术复算时间、概率及定位积分，检查计算量、严格窗口和顺序指标。主例和 12 题均打印。

| 项目 | 结果 |
| --- | --- |
| 主例 | 普通查询 96 个，比较 9312 次与 2304 次，比为 97/24 |
| VU-E01–E04 | 首末跨度 0.7 秒；均值同为 1、首尾特征 1 与 −1；卷积输出 8×8×16×16、2408 参数；快慢采样率 16 与 4 |
| VU-E05–E08 | 10 个光流通道及残差 (0,0)、(2,0)、(0,0)；融合最优类别 1、2；比较 5256 与 1368；tIoU 为 2/7、0 |
| VU-E09–E12 | AP 为 5/6 与 1/4；聚合视频选第二类；时序对照准确率差 1/4；序列变化均方误差为 0 和 8 |

## 图谱关系

必要前置为计算机视觉、序列模型，暂无直接后续。本轮未发现须报告的疑似错误。
