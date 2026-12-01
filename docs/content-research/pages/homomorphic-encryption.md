# 同态加密（homomorphic-encryption）

- 范围。L6，安全与密码学。部分同态、全同态定义、精确模运算、近似尺度及角色权限。
- 共同核心。先在明确的明文语义上定义求值正确性，之后管理密文成本、表示和边界。部分同态、分层和全同态需要不同算术能力。
- 主要差异。Paillier 描述公开线性求值，Gentry 区分紧致性、分层和自举，SEAL 的 BFV 例专注于深度与分量，CKKS 示例专注尺度和层级，OpenFHE 索引提供旋转与自举的实现阅读入口。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [HE-P · Paillier 原文存档](https://www.lamsade.dauphine.fr/~litwin/cours98/Doc-cours-clouds/Pai99pai.pdf) | 2026-12-01 | Scheme 1 的加解密公式与 §8 加法、公开幂 |
| [HE-G · Gentry 作者论文](https://crypto.stanford.edu/craig/craig-thesis.pdf) | 2026-12-01 | Definitions 2.1.1–2.1.5 与 §4.1 Recrypt、Definitions 4.1.2–4.1.3 |
| [HE-B · SEAL 4.1.2 BFV 示例](https://raw.githubusercontent.com/microsoft/SEAL/4.1.2/native/examples/1_bfv_basics.cpp) | 2026-12-01 | multiplicative depth、乘法分量数 M+N−1、Relinearization |
| [HE-C · SEAL 4.1.2 CKKS 示例](https://raw.githubusercontent.com/microsoft/SEAL/4.1.2/native/examples/5_ckks_basics.cpp) | 2026-12-01 | S²/P、rescale_to_next_inplace、对齐尺度与参数层级 |
| [HE-O · OpenFHE 官方文档](https://openfhe-development.readthedocs.io/en/latest/sphinx_rsts/intro/quickstart.html) | 2026-12-01 | PKE - SIMD FHE 下的 Advanced CKKS Usage、rotation 与 polynomial evaluation |

## 待核验

- [CKKS 候选论文的 ePrint PDF](https://eprint.iacr.org/2016/421.pdf) 访问返回 403。正文的实现结论定位到已打开的 SEAL 代码。
- SEAL 的候选 CKKS 文件序号 4 返回 404，已打开并采用该固定标签下实际的文件序号 5。

## 复核

运行 `python docs/content-research/checks/homomorphic-encryption.py`。以原生整数模幂、商环系数积及有理数复算全部题。极小参数只做功能算术，近似例仅模拟明文尺度，未报告实际 FHE 设备或库的测量数据。

| 项目 | 结果 |
| --- | --- |
| 主例 | 密文 173、163，乘积 74，解码 10 |
| HE-E01–E04 | 两个不同密文都读作 4；20 读作模余数 5；公开权重返回 12；两种乘法深度 7、3 |
| HE-E05–E08 | 商环积 5+2X+3X³；分量 3、4；尺度乘后 2⁴⁰；示意误差 31/6400、9/400 |
| HE-E09–E12 | 左旋聚合每槽 14；300 模 257 为 43；误差 0.02 未通过 0.015；客户端授权和 10 |

## 图谱关系

必要前置为现代密码学和抽象代数 II：环与域。暂无直接后续。本轮未发现须报告的疑似错误。
