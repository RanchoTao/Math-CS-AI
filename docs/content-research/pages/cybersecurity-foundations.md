# 网络空间安全基础审核记录

## 来源

本轮于 2026-11-30（东京时间）打开三套独立教学实现。Berkeley CS 161 由威胁模型进入安全原则，MIT 6.858 把威胁模型与用户认证放在系统语境中，Stanford CS155 将最小权限、访问控制和操作系统安全放在同一讲。三者都把系统假设、身份和可用权限分开。再用 Saltzer 与 Schroeder 论文和 NIST 的公开标准精确核对术语。正文用合成档案与纯函数检验防御政策，例子和数字原创。

- [CY-B] Berkeley Computer Security §1 Security Principles，核对 §1.1 Know your threat model、§1.6 Least privilege 和 §1.8 Ensure complete mediation。2026-11-30。[正文](https://textbook.cs161.org/principles/principles.html) · [教材入口](https://textbook.cs161.org/)
- [CY-M] MIT 6.858 Fall 2014 官方 Lecture Notes，核对 Lecture 1 Introduction, Threat Models 和 Lecture 17 User Authentication 的题名，另实开第 1 讲材料页。2026-11-30。[讲义目录](https://ocw.mit.edu/courses/6-858-computer-systems-security-fall-2014/pages/lecture-notes/) · [第 1 讲](https://ocw.mit.edu/courses/6-858-computer-systems-security-fall-2014/resources/mit6_858f14_lec1/)
- [CY-T] Stanford CS155 Spring 2023 官方课程课表，核对 Lecture 4 的 least privilege、access control 与 operating systems security。2026-11-30。[课程课表](https://cs155.github.io/Spring2023/syllabus.html)
- [CY-S] Saltzer 与 Schroeder 原文的大学课程存档，核对 Design principles 的 b) Fail-safe defaults、c) Complete mediation、e) Separation of privilege、f) Least privilege。2026-11-30。[原文](https://www.cs.virginia.edu/~evans/cs551/saltzer/)
- [CY-A] NIST SP 800-63B-4，核对 §2.2.1 的认证因素区分及 §3.1 中认证器类别。2026-11-30。[原标准](https://pages.nist.gov/800-63-4/sp800-63b.html)
- [CY-F] NIST CSF 2.0 Appendix A，核对 PR.AA-03、PR.AA-05 与 RC.RP-03、RC.RP-05。2026-11-30。[原框架](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) · [官方入口](https://www.nist.gov/cyberframework)
- 另打开 OWASP 威胁建模的社区原页和正式项目页用于核对假设、保护目标与验证的分工。2026-11-30。[原入口](https://owasp.org/www-community/Threat_Modeling) · [项目页](https://owasp.org/projects/threat-modeling-project)

## 出处核对

- 「威胁模型」对应 [CY-B] §1.1，例题选资产、假设和检查是应用于自编系统。
- 「认证与授权」与登录即放行误区对应 [CY-F] Appendix A 的 PR.AA-03 与 PR.AA-05；原文分别管理认证和权限。
- 「最小权限」对应 [CY-B] §1.6；「完整介入」与界面按钮误区对应 [CY-S] c) 和 [CY-B] §1.8。
- 「默认拒绝」及权限服务缺失时的规则对应 [CY-S] b)；集合包含的主推导由本页布尔策略得出，对照原文 b) 和 f) 的目的。
- 主例的角色与资源两项限制对应 [CY-F] PR.AA-05 的权限定义、执行和最小权限。
- 多因素误区对应 [CY-A] §2.2.1 对不同类别的要求，例题的口令、PIN 和硬件密钥组合均自编。

## 复核

运行 `python docs/content-research/checks/cybersecurity-foundations.py`。脚本仅使用本地合成请求、内存政策和示例字节，逐题打印。

- 主例旧放行 1、3、4，新版仅 1、3。逐项核对两版集合包含。
- CY-E01 三类事件对应三类目标。CY-E02 两种合成写请求都记录了经过检查，结果为拒绝、通过。
- CY-E03 因素类型数 1、2。CY-E04 枚举 9 格，放行 4、拒绝 5。
- CY-E05 只有全真放行，拒绝原因含范围未知、角色未知及身份状态。
- CY-E06 移除原四个动作中的三个，即 75%。CY-E07 第 2 日允许，第 3 日拒绝。
- CY-E08 四组只有两个条件都真时允许。CY-E09 拒绝 3/5=60%，超过或等于三次的触发阈值。
- CY-E10 放行 4→3，唯一变更是 reader 改操作。CY-E11 用 SHA-256 比对三条合成恢复内容，12 分钟满足时限，两个指纹吻合，整体失败。
- CY-E12 完整枚举 16 个请求，带范围条件放行 3 个，去掉条件放行 6 个。
- 项目额外将真假和未知混合枚举 27 组，仅三个条件全真时放行。包含性质每组核对。

## 待核验

- 正文无待核验条目。

## 图谱与边界

- L3，必要前置是操作系统和计算机网络。身份、资源、规则、检测和恢复由本页的本地模型说明。
- 网络安全、系统安全和对抗机器学习在后续各自扩展防护机制。无疑似图谱关系错误。
