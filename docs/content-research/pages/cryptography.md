# 现代密码学审核记录

## 三套教学实现

- Mike Rosulek 的《The Joy of Cryptography》先建立概率实验、有效计算和可忽略性，再从对称加密走向认证等目标。它的随机取样章节支持本页的精确概率和上界。
- Dan Boneh 与 Victor Shoup 的《A Graduate Course in Applied Cryptography》0.6 版将共享密钥、公钥工具和协议分部展开。它分别给出正确性、原语接口与安全目标，支持本页对加密、MAC、签名和模幂协商的比较。
- Boaz Barak 的开放讲义《An Intensive Introduction to Cryptography》用证书及握手把原语职责与协议约束连起来。它先讨论身份绑定，再讨论认证密钥协商怎样组合和分析。
- 共同核心是先明确可核验的安全目标和计算范围，再用原语满足不同职责，最后加入协议的角色和信任关系。三份材料分别侧重概率证明、公钥和对称原语的精确定义、可信身份上的协议组合。RFC 作为接口及握手流程的一手规范补充。

## 来源

下表各网址均于 2026-11-30 JST 打开正文并逐项核验。直接 HTTPS GET 复查五个 HTML 页面均为 200。教材 PDF 正文由网页工具逐段读取，并另用范围 GET 核对，返回 206 和 PDF 类型。

| 标签 | 实际打开的原文 | 打开日期 JST | 核对位置 |
| --- | --- | --- | --- |
| CR1 | [Mike Rosulek《The Joy of Cryptography》第 4 章：Modern Computational Cryptography](https://joyofcryptography.com/comp/) | 2026-11-30 | 定义 4.2.2 可忽略函数，定义 4.3.1 计算不可区分性，定义 4.5.1、引理 4.5.2 与 4.5.5 的重复概率及上界 |
| CR2 | [Boneh 与 Shoup《A Graduate Course in Applied Cryptography》0.6](https://crypto.stanford.edu/~dabo/cryptobook/BonehShoup_0_6.pdf) | 2026-11-30 | 0.6 版首页，定理 2.1–2.2，定义 6.1，第 8 章引言及 §8.1 定义 8.2，§10.4.1，定义 11.1–11.2、13.1–13.2，§21.9 开头的理想密钥比较 |
| CR3 | [Boaz Barak《An Intensive Introduction to Cryptography》：Secure communication over insecure channels](https://intensecrypto.org/public/lec_13_handshake.html) | 2026-11-30 | Defining secure authenticated key exchange，The compiler approach for authenticated key exchange 两小节的身份绑定、密钥目标及组合 |
| CR4 | [RFC 5116：An Interface and Algorithms for Authenticated Encryption](https://www.rfc-editor.org/rfc/rfc5116.html) | 2026-11-30 | §2.1–2.2 加密、解密、关联数据和失败，§3.1–3.2.1 的编号范围，§3.3 的唯一可解码字段 |
| CR5 | [RFC 5869：HMAC-based Extract-and-Expand Key Derivation Function](https://www.rfc-editor.org/rfc/rfc5869.html) | 2026-11-30 | §2 的提取与扩展接口，§3.2 的 info 绑定用途和上下文 |
| CR6 | [RFC 8446：The Transport Layer Security (TLS) Protocol Version 1.3](https://www.rfc-editor.org/rfc/rfc8446.html) | 2026-11-30 | §4.4.1 握手记录哈希，§4.4.3 签名与身份绑定，§4.4.4 Finished，§7.1 密钥计划 |

同日也打开 [Rosulek 教材目录](https://joyofcryptography.com/)、[Boneh 与 Shoup 作者主页](https://crypto.stanford.edu/~dabo/cryptobook/)、[Barak 讲义索引](https://intensecrypto.org/public/) 和 [MIT 6.875 课程大纲](https://ocw.mit.edu/courses/6-875-cryptography-and-cryptanalysis-spring-2005/pages/syllabus/)。目录用于了解课程序列，页面引文全部使用上表的精确正文位置。

## 出处核对

| 页面条目 | 原文定位 | 核对结果 |
| --- | --- | --- |
| 计算不可区分性 | CR1 定义 4.2.2、4.3.1 | 核对多项式时间条件、绝对输出概率差及可忽略性的量词。猜对率口径由等先验展开，等于 1/2 加有向接受率差的一半。 |
| 带关联数据的认证加密 | CR4 §2.1–2.2 | 核对 K、N、A、P 的输入，合规情况下恢复同一明文，失败只返回失败结果，A 参与核验。 |
| 公钥加密 | CR2 §11.2 定义 11.1–11.2 | 核对生成、公钥加密、私钥解密及计算安全性分别定义。 |
| 数字签名 | CR2 §13.1、§13.1.1 定义 13.1–13.2 | 核对三算法、正确性及新消息的验证成功条件。 |
| 认证密钥交换 | CR3 Defining secure authenticated key exchange 与 The compiler approach for authenticated key exchange，CR2 §21.9 开头，CR6 §4.4 | 核对匹配会话所用的身份凭据与安全模型。CR2 对照理想的均匀会话密钥。记录哈希、签名和密钥确认依 RFC 分项检查。 |
| 主推导 | CR1 §4.5 定义 4.5.1、引理 4.5.2 与 4.5.5 | 精确式及位置对上界与来源一致。教材的双侧界给出较窄的取样条件，上界由页面单独按位置对联合界重证并截到 1。 |
| 原创主例 | CR1 §4.5 定义 4.5.1 与引理 4.5.2 | 按来源公式核对自编的十种编号、抽取四次的结果。用有序元组枚举独立复算。 |
| 关联数据误区 | CR4 §2.1 | 规范把明文与仅参与核验的关联字段作为不同参数。 |
| 用共享值判断身份的误区 | CR6 §4.4.3–4.4.4 | 核对证书公钥证明和 Finished 检查分别与握手记录及所算密钥关联。 |
| 摘要等于签名的误区 | CR2 第 8 章引言 Fig. 8.2、§8.1 定义 8.2、§13.1 定义 13.1 | 核对无密钥摘要在受信任参考值上的内容检查，与签名所依赖的可信验证公钥。 |
| 单对事件等于整体安全的误区 | CR1 §4.5 定义 4.5.1、引理 4.5.5 | 整体事件包含所有位置对，另须按 CR4 §3.1 检查实际接口的唯一性约束。 |

余下的章节定位在上表核对过。模幂小例以两端的指数乘法一致性为目标。编号概率只描述独立有放回模型。规范要求唯一时，使用规范规定的状态控制与编号作用域。短编号、字节样本与模拟状态用于教学检查，数值与系统的真实安全参数分开。

## 复核

从仓库根目录运行 `python docs/content-research/checks/cryptography.py`。标准库脚本使用精确分数、全量枚举和整数模幂，逐项断言以下结果。

| 条目 | 复核方式与结果 |
| --- | --- |
| 主例 | 枚举 10000 个等概率四元组，4960 个重复、5040 个互异。乘积式及计数均得到 62/125，位置对上界为 3/5。 |
| CR-E01 | 两个等先验分支核得常选 0 的正确率 1/2。固定记录 46/80 化为 23/40，偏差 3/40。另用分数核对两种优势口径相差因子 2。 |
| CR-E02 | 枚举 R=0…3，两个消息输出序列为 [1,2,3,0]、[3,0,1,2]，每个可能值概率 1/4。逐项检查模减法恢复。 |
| CR-E03 | 6 组输入生成 6 个互异的两字节编码，所有字段都能逐字节恢复。 |
| CR-E04 | 216 个有序样本中 120 个互异、96 个有重复。精确值 4/9，上界 1/2。 |
| CR-E05 | 129 个位置给 8256 对。必要的候选范围为至少 33816576。2²⁵=33554432、2²⁶=67108864，因此条件的最小位数为 26。 |
| CR-E06 | 三段生成范围 0–5、8–15、16–22，互异总数 21。第 9 个 B 请求失败。扩展例登记先前保留的 ID=3 后只取编号 24，计 22 个互异号。 |
| CR-E07 | 直接用模幂算出公开值 3、19，两端共享算术结果与合并指数均得 21。 |
| CR-E08 | 枚举 6 份上下文且编码互异。客户端的发送与服务端的接收共用 (1,1)，反方向的上下文另用编码。 |
| CR-E09 | 8 个布尔状态中接受 1 个、终止 7 个，检查三种只缺一项的状态均终止。 |
| CR-E10 | 精确求和为 13/2²⁴，小于等于 16/2²⁴。采用联合界。 |
| CR-E11 | 用身份与标签的对应关系计数，六个接收方分别管理 MAC 时有 6 个标签对象，签名场景共享 1 个签名对象。 |
| CR-E12 | q=2、3、4 的精确比例依次为 1/8、11/32、151/256，对应上界 1/8、3/8、3/4。分别枚举不放回组合，三种重复率全为零。 |

## 待解决

- 无待核验条目。MIT 6.875 的候选讲义目录未能打开，未登记为来源，采用实际打开的三套教材和讲义支持大纲。
- 节点简报列出 L4 与概率论、初等数论、计算复杂性三个必要前置。模幂和概率界直接沿用相应前置，本页自行定义安全实验与原语接口。未发现图谱关系疑点。
- 暂存工区完成 schema 与拟登记摘要的 11 项预检。正式登记和浏览器复查由批次集成处理。
