# 经典人工智能｜classical-ai

## 来源

下列一手页面均于 2026-11-30（JST）实际打开。四套实现分别来自课程教材、作者开放教材以及两门大学课程。

| 来源 | 核对位置与侧重 |
| --- | --- |
| [CAB] UC Berkeley CS 188 [Introduction to Artificial Intelligence 教材首页](https://inst.eecs.berkeley.edu/~cs188/textbook/) | [§1.2 状态与搜索问题](https://inst.eecs.berkeley.edu/~cs188/textbook/search/state.html)、[§1.3 无信息搜索](https://inst.eecs.berkeley.edu/~cs188/textbook/search/uninformed.html)、[§1.4 有信息搜索](https://inst.eecs.berkeley.edu/~cs188/textbook/search/informed.html)和 [§10.6 前向链推理](https://inst.eecs.berkeley.edu/~cs188/textbook/logic/forward.html)。课程把问题表示与候选状态的展开规则分开，各算法随后比较目标、代价和条件。 |
| [CAP] Poole、Mackworth [《Artificial Intelligence: Foundations of Computational Agents》第三版](https://artint.info/3e/html/ArtInt3e.html) | [第 4 章](https://artint.info/3e/html/ArtInt3e.Ch4.html)、[第 5 章](https://artint.info/3e/html/ArtInt3e.Ch5.html)、[§5.3](https://artint.info/3e/html/ArtInt3e.Ch5.S3.html)、[第 6 章](https://artint.info/3e/html/ArtInt3e.Ch6.html)、[§6.1](https://artint.info/3e/html/ArtInt3e.Ch6.S1.html)、[§6.2](https://artint.info/3e/html/ArtInt3e.Ch6.S2.html)。确定状态下的求解、推理和规划各有明确的表示。命题规则、动作适用条件和动作效果可分别核对。 |
| [CAM] MIT 6.034 Artificial Intelligence，Fall 2010 [课程日历](https://ocw.mit.edu/courses/6-034-artificial-intelligence-fall-2010/pages/calendar/) | 第 2–3 次课列出目标树和规则系统，第 4–5 次列出深度优先与 A* 等搜索，第 6 次讨论博弈，第 8 次讨论约束搜索和域缩减。课程较早切入规则系统，并为约束安排多个专题。 |
| [CAH] Harvard CS50 AI [课程首页](https://cs50.harvard.edu/ai/) | [Week 0](https://cs50.harvard.edu/ai/weeks/0/)、[Lecture 0 讲义](https://cs50.harvard.edu/ai/notes/0/)、[Week 1](https://cs50.harvard.edu/ai/weeks/1/)、[Lecture 1 讲义](https://cs50.harvard.edu/ai/notes/1/)。早期讲次依次用程序实现搜索和知识推理，并把逻辑蕴涵定义为对所有相关模型成立。 |

共同核心是先定义问题及状态，再根据条件选择搜索顺序，分清从事实推出结论和找到动作序列这两类目标。Poole、Mackworth 的 §6.2 把确定性规划明确表述为状态图搜索。MIT 和 Harvard 把有对手的任务单独讲解。本页将博弈和约束作为识别题，保留有限状态、确定转移、正命题规则、单位代价证明和小规模加权对照作为主线。

## 出处核对

- “状态搜索问题”核对 [CAB] §1.2 的状态、初态、动作、转移、代价、目标等构件，与 §1.2.2 中状态图和搜索树的区别。第一条误区对照 §1.2 对世界状态与搜索状态的说明。
- “知识库、逻辑蕴涵与前向链推理”核对 [CAP] §5.3 的解释、确定子句和 Bottom-Up Proof Procedure。该节逐步在已建立的正原子中查找满足条件的前件。
- “确定性动作与计划”核对 [CAP] §6.1.2 的动作前置、效果与不变特征，以及 §6.2 以可用动作为边、以目标状态为终点的表述。主讲例子和“可交付等于已交付”的误区同样对照这两节。取盒任务和数字为本页独立编写。
- 主讲推导核对 [CAB] §1.3.2 所述的先进先出顺序与等代价条件，并用 §1.2.2 的状态图说明完整状态去重。分层归纳及此处的有限状态条件为本页的教学推导。
- 第二条误区核对 [CAB] §1.3.2–§1.3.3 的步数及累计代价。§1.4.3 另核对 A* 以 g+h 排候选，后面的启发式条件支持过高估计会破坏结果的例子。
- 第三条误区核对 [CAH] Lecture 1 的 Entailment 段和 Inference 下的 Model Checking。检查是否在所有知识库为真的赋值中结论为真，故要区分未蕴涵与蕴涵否定。

## 复核

运行 `python -X utf8 docs/content-research/checks/classical-ai.py`。脚本用有限状态穷尽、整数代价、规则闭包、布尔赋值和逐动作回放，分别校验示例、练习与项目。

| 项目 | 核对结果 |
| --- | --- |
| 主讲 | BFS 的第 0–3 层依次为甲原处、乙原处与甲手持、乙手持、乙已交。回放取盒、去乙、交盒合法，代价为 3。 |
| CA-E01 | 仅按位置去重时只展开甲原处与乙原处，随后找不到目标。完整状态可得三步计划。 |
| CA-E02 | BFS 在目标前展开 S、R、G、P，路径 S→G→T 长 2。DFS 首条路径 S→R→P→Q→T 长 4。 |
| CA-E03 | 直接一步代价 8。按累计代价的搜索经 a、b 到 g，代价 5。 |
| CA-E04 | 复核原估计对四个点均未高估，以及关键候选的 f 值。原估计先给代价 5，令 h(a)=10 后先给代价 8。 |
| CA-E05 | 初始 T、R 时逐轮加入 A、P。多给 Q 时依次加入 A、P、N。 |
| CA-E06 | 初始 D、E 得闭包 {D,E,F,G}，规则倒序同样，空初始得空集。 |
| CA-E07 | 穷举三个布尔量。P 为真、Q 为假时，R 的两种取值都满足知识库。 |
| CA-E08 | 初始执行 leave 返回 None。先 unlock 得 {card,open}，再 leave 得 {card,gone,open}，初始集合未改变。 |
| CA-E09 | 前向链加入“可开门”并保留“门关闭”。执行动作后加入“门打开”并移除“门关闭”。 |
| CA-E10 | 搜索给出三个动作。禁用交盒后依次取出四个不同状态，返回 None。 |
| CA-E11 | （代价，展开数）从甲开始为 (3,4) 对 (3,3)，从乙开始均为 (4,4)。双方都在取出目标后停止，目标不计为展开。 |
| CA-E12 | 两变量赋值恰有两种。有限博弈枚举确认 2 枚有取尽的必赢动作，3 枚的每种首步都给对手必赢局面。 |
| 项目 | 从乙原处出发回放四步均合法并到达目标。禁用交盒后展开四个状态，目标不可达。 |

## 待解决

- 正文资源均已核验。访问 Harvard 的旧入口 `https://cs50.harvard.edu/ai/2024/` 时跳转到上表的课程首页，本页引用能直接打开的讲义。
- 未发现图谱关系疑点。必要前置的数理逻辑基础支撑命题蕴涵与推理自检。本文将搜索过程逐步定义并给出实现框架，高阶段的算法设计与分析只保留图谱所示的推荐关联。知识表示与推理是直接后续，其他同群课程仅用于说明分工。
