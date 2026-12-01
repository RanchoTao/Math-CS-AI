# API 与接口设计审核记录

## 来源

2026-11-30（东京时间）打开三套相互独立的教学或实践实现。MIT 6.102 从函数契约和测试入手，UW CSE 331 进一步比较契约强弱和调用者可观察行为，Google AIPs 面向实际维护的网络接口，把兼容性拆成代码、线上表示和语义，再强调共存与弃用。三者均固定调用者可依赖的条件与保证。RFC 9110 是 HTTP 语义的原始标准，仅用于幂等与状态语义。正文的库存模型、兼容证明、练习与测试数据自编。

- [API-M] MIT 6.102 Reading 4: Specifications，核对 Specification structure 中的前置和后置条件，及 Testing and specifications。2026-11-30。[讲义原文](https://web.mit.edu/6.102/www/sp24/classes/04-specifications/)
- [API-W] University of Washington CSE 331，核对 A specification for a method、Meeting a specification、契约强弱和版本改变的调用者影响。2026-11-30。[讲义原文](https://courses.cs.washington.edu/courses/cse331/26au/lectures/lecture02-specifications/notes.html)
- [API-C] Google AIP-180，核对 Guidance 的三类兼容性，Adding components 的可选参数、禁止加必填字段和分页举例，Removing or renaming components 的限制。2026-11-30。[官方原文](https://google.aip.dev/180)
- [API-V] Google AIP-185，核对 Guidance 关于主版本、共存期和下线通知。2026-11-30。[官方原文](https://google.aip.dev/185)
- [API-H] RFC 9110，核对 §9.2.2 Idempotent Methods 与 §15.5.5 404 Not Found。2026-11-30。[原标准](https://www.rfc-editor.org/rfc/rfc9110.html)

## 出处核对

- 「前置条件与后置条件」对应 [API-M] Specification structure，调用者与实现者义务各有说明。
- 「向后兼容」、主推导和例题对应 [API-C] Guidance、Adding components。投影相等的论证只在题设解码约定下成立，SKU 和所有响应字段自编。
- 「幂等」和状态码恒定即幂等的误区对应 [API-H] §9.2.2 的预期作用，以及其后对日志和响应的说明。
- 「接口版本」和版本编号即迁移的误区对应 [API-V] Guidance 的主版本、合理过渡期和通知。
- 类型签名与业务含义误区对应 [API-C] Guidance 的 semantic compatibility；加入必填字段误区对照 Adding components 的请求规则。

## 复核

运行 `python docs/content-research/checks/api-design.py`。以 Python 代码执行两种客户端、两组路由响应和状态更新，逐题打印预期。

- 主例忽略未知键的客户端两次均通过，严格键检查的客户端两次均拒绝。验证原版和新版分别覆盖成功和缺失。
- API-E01 获得空列表、新的两项列表、范围错误；API-E02 只有严格整数零通过。
- API-E03 兼容判定为通过、失败、失败；末项可以解码，读到 6 而非旧值 4。
- API-E04 无限制输出 7 项，缺省截断仅 3 项，少 4 项。
- API-E05 覆写一次和两次均为 7，累加一次和两次为 7 与 11。
- API-E06 状态序列 5、5、5、7，状态码 201、201、409、201。后续重试原键返回缓存值 5。
- API-E07 缺失条件匹配为真、真、假；API-E08 三页输出分别为 [2,4,7]、[9,11,15]、[20]。
- API-E09 旧库存 4，新版可售 4、预留 2、总量 6。
- API-E10 复用键时库存 2、一笔写入，换新键时库存 4、两笔写入。
- API-E11 两个关停条件同时成立的最早日号为 21。
- API-E12 矩阵 5/6，唯一失败为旧严格客户端遇到新增字段的成功响应。项目样例保留旧路由后旧客户端通过 6/6。

## 待核验

- 无待核验条目。

## 图谱与边界

- L3，依赖数据抽象与接口、软件工程。HTTP 部分给出必要约定，不要求框架、网络配置或分布式实现。
- 工具使用与程序执行是直接后续。保持图谱关系，未发现关系疑点。
