# 通信复杂性（communication-complexity）

- 范围。L6，理论计算机科学。二方位通信、叶输出、单向模型、矩形和秩、指纹、流式状态归约。
- 共同核心。三门课都从双方分持输入出发，用协议给通信上界，用准确转录的局部一致性给下界。明确输出方和最坏位数。
- 主要差异。Pitassi 的讲义突出秩和覆盖关系；Alman 授课讲义从计数与奇偶上界进入欺骗集；Roughgarden 对比单向与交互并给公共随机等值指纹。主例与检查题的参数为自拟。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [CC-P · Pitassi 与 Zouzias，Toronto 原始课程讲义](https://www.cs.toronto.edu/~toni/Courses/CommComplexity/Lectures/lecture1.pdf) | 2026-12-01 | Lecture 1 §7.1–7.3，Definition 8、Lemma 5、Definition 9、Proposition 6 |
| [CC-T · Roughgarden，Stanford Lecture 4](https://theory.stanford.edu/~tim/w15/l/l4.pdf) | 2026-12-01 | §1、§2.1、Lemma 2.1、Theorem 2.3、Corollaries 2.4–2.8、§2.6、§3.1 |
| [CC-R · Roughgarden，Stanford Lecture 3](https://theory.stanford.edu/~tim/w15/l/l3.pdf) | 2026-12-01 | Theorem 1.1 的随机内积证明、误差放大和对公私随机位的说明 |
| [CC-C · Alman 授课、Pires 整理，Columbia 课程讲义](https://www.cs.columbia.edu/~josh/cs-theory/2024/notes/Communication_Complexity.pdf) | 2026-12-01 | 首页课程与署名、Examples 1–3、§3 Definition 9 与 Theorems 1–2 |

## 待核验

无。页内精确定位都在上表原文核对。

## 复核

运行 `python docs/content-research/checks/communication-complexity.py`。用穷举验证矩形覆盖、欺骗集、碰撞与状态签名，用分数消元和布尔枚举复算下界及误差。

| 项目 | 结果 |
| --- | --- |
| 主例 | 余数子矩阵最小覆盖 6，协议最坏 3 位 |
| CC-E01–E04 | 计数 3 位、叶输出 4 位；转录 10 四对；缺 (1,0)；三位等值至少 9 叶且复杂度 4 |
| CC-E05–E08 | 8 对欺骗集下界 3 位；实秩 2 加 0 叶下界 2；OR 有 3 个 1；公共掩码碰撞 8/16、64/256 |
| CC-E09–E12 | 相同掩码重用碰撞 8/16；INDEX 固定长度单向 5 位、交互上界 4 位；状态下界 5 位；常量协议平均错 1/4、最坏 1 |

## 图谱关系

必要前置为计算复杂性、信息论。暂无直接后续。本轮未发现须报告的疑似错误。
