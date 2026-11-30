# 虚拟现实与增强现实（vr-ar）

- 阶段与范围。L5，图形学与人机交互。追踪、配准、显示与可检验的三维交互。
- 共同核心。WebXR、OpenXR 和 ARCore 都要求应用为可动设备说明坐标与当前估计，并用时间或状态约束后续渲染和交互。LaValle 从感知、时延和运动把这些机制与任务体验联系起来。
- 主要差异。W3C 说明浏览器的参考空间、显示时刻和命中，Khronos 细分帧同步及追踪有效性，Google 强调相机配准、深度和环境锚。LaValle 用动作到显示与自运动线索建立诊断。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [XR-W · W3C WebXR Device API 固定草案](https://www.w3.org/TR/2026/CRD-webxr-20261109/) | 2026-11-30 | §5.1 的位姿及显示时刻，§6.2 参考空间，XRViewGeometry，targetRaySpace，§13.1–13.2 |
| [XR-K · Khronos OpenXR 官方 AsciiDoc](https://raw.githubusercontent.com/KhronosGroup/OpenXR-Docs/main/specification/sources/chapters/rendering.adoc) | 2026-11-30 | XrViewStateFlagBits 中有效与主动追踪，Frame Synchronization 的 xrWaitFrame、XrFrameState 及显示预测 |
| [XR-A · Google ARCore 基础概念](https://developers.google.com/ar/develop/fundamentals) | 2026-11-30 | Motion tracking、Depth understanding、User interaction、Anchors and trackables |
| [XR-H · W3C WebXR Hit Test 固定草案](https://www.w3.org/TR/2025/WD-webxr-hit-test-1-20251211/) | 2026-11-30 | §5.1 返回的坐标和法向，§10.1 命中模型与 §11 权限背景 |
| [XR-L · LaValle, Virtual Reality §7.4](https://lavalle.pl/vr/node212.html) | 2026-11-30 | 开头的 motion-to-photons latency 定义与静止目标例 |
| [XR-C · LaValle, Virtual Reality §8.4](https://lavalle.pl/vr/node264.html) | 2026-11-30 | 自运动错觉、物理与视觉线索不一致 |
| [LaValle 教材索引](https://lavalle.pl/vr/book.html) | 2026-11-30 | 教材及章节入口 |
| [LaValle 教材的定位与交互补充](https://lavalle.pl/vr/node287.html) | 2026-11-30 | §9.3 位姿追踪入口 |
| [LaValle 教材的移动交互主题](https://lavalle.pl/vr/node315.html) | 2026-11-30 | §10.2 导航与移动例 |
| [LaValle 教材的重映射主题](https://lavalle.pl/vr/node308.html) | 2026-11-30 | §10.1 运动与重映射入口 |
| [OpenXR Tutorial](https://openxr-tutorial.com/) | 2026-11-30 | 教程索引及平台分类 |

## 待核验

- OpenXR 1.1 HTML 超出抓取大小。页面定位到已读正文的 Khronos 官方规范源码，对应渲染和帧同步章节。 [OpenXR HTML](https://registry.khronos.org/OpenXR/specs/1.1/html/xrspec.html)
- Apple 的原始文档访问返回 JavaScript 占位，正文未核验。AR 配准采用已读的 ARCore 文档。 [ARKit World Tracking](https://developer.apple.com/documentation/arkit/understanding-world-tracking)
- LaValle 的合并 PDF 未取得可读版本，采用作者站逐节 HTML。 [合并 PDF](https://lavalle.pl/vr/vrbook.pdf)

## 复核

运行 `python docs/content-research/checks/vr-ar.py`。脚本用分数计算变换、射线、眼间视差、时序和配对指标，另检查逆变换与无效输入。逐题和主例均有输出。

| 项目 | 结果 |
| --- | --- |
| 主例 | 世界点 (0,1/2,0)，眼点 (0,1/2,−1)，深度 1 m |
| XR-E01–E04 | 六自由度可记录 0.2 m 侧移；控制器世界点 (3,1,2)；眼间视差 16、8 px；周期 100/9 ms，串行端到端 15 ms |
| XR-E05–E08 | 常速角预测 1.8°，偏差 0.6°；最近交点 (0,1/2,−2)；锚更新保持局部偏移；遮挡、可见、未知分别验证 |
| XR-E09–E12 | 仅主动追踪可提交；指向均误差 3.5、2.5 cm；p95 28 ms，半数超名义帧期；配对时差 4.5 秒 |

## 图谱关系

必要前置为计算机图形学、人机交互和计算机视觉，暂无直接后续。本轮未发现须报告的疑似错误。
