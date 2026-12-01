# 可信执行与硬件安全（trusted-computing）

- 阶段与范围。L5，安全与密码学。讨论安全启动、度量、TEE 与远程证明的防御性验收。
- 共同核心。TCG 的 TPM 度量、IETF 的证明架构、Intel 的隔离设计都需要先声明可信组件和证据覆盖，并由本地或外部策略解释特定状态。
- 主要差异。TCG 给出 PCR 数据结构与扩展，RFC 9334 分离证据和授权，RFC 9684 具体化 TPM 挑战。Intel 以 SGX 说明隔离、可信接口和侧信道边界。NIST 强调固件的保护、检测与恢复，Microsoft 文档提供签名启动的实现例子。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [TC-T · TCG TPM Library Part 1 v185](https://trustedcomputinggroup.org/wp-content/uploads/Trusted-Platform-Module-2.0-Library-Part-1-Architecture_Version-185_pub.pdf) | 2026-11-30 | §8.6.2 的日志与银行，§14.2 式 (13) 扩展，§14.6.2 的签入 PCR 摘要 |
| [TC-R · IETF RFC 9334](https://www.rfc-editor.org/rfc/rfc9334.html) | 2026-11-30 | §3 与图 1 的角色划分，§8.5 评估约束，§10.2 的挑战与时间 |
| [TC-C · IETF RFC 9684](https://www.rfc-editor.org/rfc/rfc9684.html) | 2026-11-30 | §1 的 TPM 测量与报告，§2 的挑战新鲜性 |
| [TC-N · NIST SP 800-193](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-193.pdf) | 2026-11-30 | §3.3 信任根和链，§3.6.5 日志，§4.1 更新、检测及恢复的信任根 |
| [TC-I · Intel SGX SDK for Linux OS](https://www.intel.com/content/www/us/en/developer/tools/software-guard-extensions/linux-overview.html) | 2026-11-30 | Security Properties、Application Design Considerations、调度依赖与宿主边界 |
| [TC-M · Microsoft Secure boot](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/oem-secure-boot) | 2026-11-30 | 概述、固件签名数据库、Boot manager 与 Rollback protection |
| [Intel SGX Attestation Technical Details](https://www.intel.com/content/www/us/en/security-center/technical-details/sgx-attestation-technical-details.html) | 2026-11-30 | 开头的 TCB 成分、配置状态与证明 |
| [Linux IMA 模板文档](https://docs.kernel.org/security/IMA-templates.html) | 2026-11-30 | IMA 模板主题和文档标题 |
| [NIST SP 800-193 发布页](https://csrc.nist.gov/pubs/sp/800/193/final) | 2026-11-30 | 发布入口，具体引用定位到已核对的 PDF 正文 |

## 待核验

- UEFI 2.10 HTML 的章节标题可见，正文定位和官网 PDF 返回 403。页面采用已打开且正文可读的 Microsoft 实现文档和 TCG 规范。 [UEFI HTML](https://uefi.org/specs/UEFI/2.10/32_Secure_Boot_and_Driver_Signing.html) · [UEFI PDF](https://uefi.org/sites/default/files/resources/UEFI_Spec_2_10_Aug29.pdf)

## 复核

运行 `python docs/content-research/checks/trusted-computing.py`。脚本用 Python 标准库重算完整字节摘要、策略判断、时间差和准确分数。主例和每题分别打印。

| 项目 | 结果 |
| --- | --- |
| 主例 | FW 前缀 5508ba92，FW、OS 前缀 e436ec64，逆序前缀 114792fe |
| TC-E01–E04 | 求出五项保护依赖；允许 1 条、拒绝 2 条；验证三组序列的摘要；区分日志和配置不匹配 |
| TC-E05–E08 | 延迟为 9、11、3 秒；只有第一条满足当次挑战；业务授权仅首个案例通过；合成均值相差 4 |
| TC-E09–E12 | 仅版本 8 获准恢复；OS2 摘要匹配但参考策略拒绝；两种采集时刻都可在挑战后签名；各率为 0.9、0.1、0.1 和 0 |

## 图谱关系

必要前置为计算机体系结构、系统安全，暂无直接后续。本轮未发现须报告的疑似错误。
