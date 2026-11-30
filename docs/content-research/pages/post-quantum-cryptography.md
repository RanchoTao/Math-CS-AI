# 后量子密码

核验日期为 2026-12-01（JST）。

## 成熟实现

- FIPS 203 给出 ML-KEM、公共封装与私有解封。核对 §3.1 Figure 1、§3.2 的带误差关系与模格、§3.3 的 K-PKE 组件限制、§8 Tables 2–3。[FIPS 203 PDF](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf)
- FIPS 204 给出模格签名与同一上下文的验签。核对 §4 Table 2、§5.2 Algorithm 2 和 §5.3 Algorithm 3 的角色、字节与上下文。[FIPS 204 PDF](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf) · [CSRC 原入口](https://csrc.nist.gov/pubs/fips/204/final)
- FIPS 205 给出无状态哈希签名，核对 §3 Figure 1 的验签重建和 §11 Table 2 的 128s、128f 参数开销。[FIPS 205 PDF](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.205.pdf) · [CSRC 原入口](https://csrc.nist.gov/pubs/fips/205/final)
- Regev 原文核对 Introduction 的模带误差关系、区分性与量子归约假设。本页没有把经典密码组件的正确性当作安全性证明。[Regev 作者原文](https://arxiv.org/pdf/2401.03703)
- SP 800-227 核对 §4.2 与 RM3 的公钥所有权、§4.4 的密钥确认、§4.6.2–§4.6.3 组合和条件。[SP 800-227 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-227.pdf)
- CISA、NSA、NIST 联合说明核对首页的长期保密风险、Prepare a Cryptographic Inventory 与 Discuss Post-Quantum Roadmaps with Technology Vendors。该文件背景早于标准定稿，页面采用资产方法及数据期限，不沿用它预测的发布日期。[迁移说明 PDF](https://www.nccoe.nist.gov/sites/default/files/2023-08/quantum-readiness-fact-sheet.pdf)

三套规范共享标准化公钥接口及参数检查。ML-KEM 建立共享秘密，ML-DSA 提供模格签名，SLH-DSA 用哈希树组件验证。理论、组合和迁移材料分别支撑带误差关系、协议前提与测试方法。教学模数、误差、合成帧和迁移时点由项目自编。

## 待核验

FIPS 203 的 CSRC 落地页请求超时，直接从 NIST 出版物服务器打开并核对同一标准的 PDF。采用 PDF 作为证据。[超时入口](https://csrc.nist.gov/pubs/fips/203/final) · [已核验 PDF](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf)

未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/post-quantum-cryptography.py` 使用标准库模距离、精确分数、表格算术与 SHA-256 仿真认证路径，打印主例及 PQC-E01–E12。主例余数 6、14，判 1、0；E01 模内积 9，噪声 −2；E02 平局及 1；E03 14 次正确，最小距离优势 2；E04 2272 字节；E05 1568、2272、3136；E06 6152、8570；E07 7888、17120；E08 路径 64 字节，真、假；E09 255、258；E10 76；E11 +1、−6 年；E12 92%、5%、3%。
