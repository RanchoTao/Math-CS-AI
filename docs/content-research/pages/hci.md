# 人机交互审核记录

## 来源

本轮实际打开日期为 2026-11-30（东京时间）。MIT 6.813/831、Georgia Tech OMS CS6750 和 Dix 等作者的《Human–Computer Interaction》教材是独立教学实现。它们都从使用者及其任务出发，以模型、原型、观察或实验检验行为。MIT 明确区分形成性测试和定量比较，Georgia 以需求发现和迭代贯穿课程，Dix 等用认知及交互模型整理目标与行动。Nielsen 原文补充反馈启发式，W3C 标准给键盘检查的准确定位。正文次序推导与数据为合成原创。

- [HC-M] MIT Reading 11: Experiment Design，核对 Within Subjects vs. Between Subjects、Counterbalancing、练习顺序和不对称转移。2026-11-30。[原讲义](https://web.mit.edu/6.813/www/sp16/classes/11-experiment-design/)
- [HC-U] MIT Lecture 13 Notes: User testing，核对讲次开头的研究类型、形成性评估、realistic tasks 和伦理段落。2026-11-30。[原文 PDF](https://ocw.mit.edu/courses/6-831-user-interface-design-and-implementation-spring-2011/e439a4a538175371008c3e492ed59443_MIT6_831S11_lec13.pdf) · [材料页](https://ocw.mit.edu/courses/6-831-user-interface-design-and-implementation-spring-2011/resources/mit6_831s11_lec13/) · [目录](https://ocw.mit.edu/courses/6-831-user-interface-design-and-implementation-spring-2011/pages/lecture-notes/)
- [HC-G] Georgia Tech OMS CS6750 课程首页，核对 needfinding、prototype、evaluate 与 course learning outcomes。2026-11-30。[官方课程](https://omscs6750.gatech.edu/)
- [HC-C] 《Human–Computer Interaction》第 3 版作者网站，核对第 12 章末尾的认知模型分类。另核对第 3 章 The interaction 的目标和操作对应。2026-11-30。[第 12 章](https://www.hcibook.com/e3/chapters/ch12) · [第 3 章](https://www.hcibook.com/e3/chapters/ch3) · [目录](https://www.hcibook.com/e3/chapters/) · [教材首页](https://www.hcibook.com/e3/)
- [HC-N] Jakob Nielsen 原文，核对 Visibility of System Status 和 Recognition Rather than Recall。2026-11-30。[原文](https://www.nngroup.com/articles/ten-usability-heuristics/)
- [HC-W] W3C WCAG 2.2，核对 Success Criterion 2.1.1 Keyboard、2.1.2 No Keyboard Trap、2.4.7 Focus Visible。2026-11-30。[标准](https://www.w3.org/TR/WCAG22/)

## 出处核对

- 「以用户为中心的设计」对应 [HC-G] 的需求发现、原型和评估工作流。
- 「认知模型」与定时能覆盖新手的误区依据 [HC-C] 章末的模型范围和区别。练习时间是明示的题设。
- 「形成性测试」和外观替代观察误区对应 [HC-U] 的形成性评估与任务段。验收任务由本页构造。
- 「次序平衡」、主推导、配对例题和顺序无条件抵消误区对应 [HC-M] Counterbalancing 与不对称转移。加性模型和四人的出现次序各自明确，本页自行代数验证。
- 可聚焦即键盘可用的误区对应 [HC-W] 三条不同准则。简化脚本检查的是合成任务流程。

## 复核

运行 `python docs/content-research/checks/hci.py`。脚本用 Fraction、median、纯状态机与合成日志执行。无真实参与者数据。

- 主例配对差为 6、6、2、2，Δ=4，δ=−2。将两值代回得到顺序均值 6 和 2。
- HC-E01 验收时间 14:00；HC-E02 从当前列表移除、在归档中保留；HC-E03 等待时拒绝再次提交，两种反馈有独立终态。
- HC-E04 成功率 80%，成功中位耗时 36 秒，另报一次 120 秒逾时。
- HC-E05 一人成功，耗时 30 秒，错误与逾时各一次。
- HC-E06 版本差 5 秒，第二轮变化 −2 秒；HC-E07 合并均值 5，给次序等权为 4。
- HC-E08 两路径 2.95、2.10，预测差 0.85 秒；HC-E09 旧流程目标不可达，新流程需三次 Tab。
- HC-E10 成功为“正在保存、已保存”，失败为“正在保存、保存失败”。只成功态写入成功标志。
- HC-E11 案例两人 AB、两人 BA，时间记录配对；HC-E12 阻断 2/5、措辞 4/5，按任务影响复查。
- 项目样例用同一加性模型重建四份合成记录，并执行反馈状态和键盘路线夹具。

## 待核验

- 正文无待核验。Stanford 的旧课程路径一处返回 404，另一处只有入口目录；Dix 的猜测章节路径不可读，已用作者目录进入实际第 12 章。[Stanford 候选](https://hci.stanford.edu/courses/cs147/) · [Stanford 目录候选](https://web.stanford.edu/class/cs147/) · [Dix 候选](https://www.hcibook.com/e3/chaps/ch12/)

## 图谱与边界

- L3，必要前置为软件工程和数理统计。正文使用任务验收、配对差、比例与中位数。
- 直接后续为数据可视化、交互设计、可视分析及虚拟现实与增强现实。无疑似图谱关系错误。
