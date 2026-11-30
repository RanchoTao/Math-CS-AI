# 零知识证明 v2 审核记录

## 来源与定位

本轮 2026-12-01 打开以下四个一手页面。GMR 给出交互式证明与视图的定义，Berkeley 教材把 Schnorr 的抽取与模拟分开演示，RFC 给出有限域的消息和非交互变换，Groth 的原始论文将见证约束扩展到算术电路并报告简洁性。共同核心是把公开命题、私有见证、验证和概率假设逐项列明。

- [ZK-G The Knowledge Complexity of Interactive Proof Systems](https://crypto.cs.mcgill.ca/~crepeau/COMP647/2007/TOPIC02/GMR89.pdf)，§2.2、§3.2–3.3。
- [ZK-S RFC 8235 Schnorr Non-interactive Zero-Knowledge Proof](https://www.rfc-editor.org/rfc/rfc8235.html)，§2.2–2.3、§6。
- [ZK-B The Structure of Secure Systems：Zero Knowledge](https://securitybook.eecs.berkeley.edu/chapters/lec24.html)，§23.1、§23.4–23.6。
- [ZK-P On the Size of Pairing-based Non-interactive Arguments](https://link.springer.com/chapter/10.1007/978-3-662-49896-5_11)，Abstract。

示例用 RFC 的负号约定和 Berkeley 的全域挑战推导。RFC 的验证式、验证语境和安全模型分别核于 §2.2、§2.3、§6。Groth 只引用 Springer Abstract 可见的预处理算术电路知识论证、群元素及 pairing 计数。

## 待核验

- [Groth 作者稿 PDF](https://eprint.iacr.org/2016/260.pdf) 返回 403。此 PDF 未列入正文来源，正文限定在可直接查看的出版社 Abstract。
- [GMW 作者存档](https://www.wisdom.weizmann.ac.il/~oded/X/gmw1j.pdf) 本轮超时，未引用。

## 复核

运行 `python docs/content-research/checks/zero-knowledge.py`。主例输出 (16,13,3,6)，右端 13。复核见证 3 和 0 的域排除、重复上界 1/4096、阶和群成员、错误项右端 18、121 个正例与两组 121 项视图对照、分支公式的模等式、边界编码、两个算术见证、103 字节估算和三路验证结果。E08 是模型范围题，按证明中的独立均匀假设人工检查。

## 图谱

简报给出现代密码学、计算复杂性为必要前置，无直接后续。正文边界沿用此信息，未发现需反馈的依赖疑点。
