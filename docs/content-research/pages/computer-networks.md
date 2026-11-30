# 计算机网络审核记录

## 来源

- [CN1] Stanford CS 144 Packet Switching。2026-11-30（JST）实开。在秋季 2026 课程网站的 Lecture Notes 第 4 周核对 Packet Switching I 的讲义链接，核对讲义标印第 3–8 页的发送、传播、存储转发及第 14 页排队图。[课程主页](https://cs144.github.io/) [讲义](https://cs144.github.io/handouts/week-3-packet-switching-a.pdf)
- [CN2] Stanford CS 144 秋季 2026 Checkpoint 5。2026-11-30（JST）实开，核对第 1 页 TCP-in-IP-in-Ethernet、第 2 页 Figure 1 与 §2 的 ARP、`send datagram` 及脚注 1 的下一跳定义。[Checkpoint 5](https://cs144.github.io/assignments/check5.pdf)
- [CN3] Stanford CS 144 秋季 2026 Checkpoint 6。2026-11-30（JST）实开，核对 §3 的 `add route`、`route` 及 Figure 1。逐条确认匹配位数、出射接口、下一跳和 TTL 处理。[Checkpoint 6](https://cs144.github.io/assignments/check6.pdf)
- [CN4] Peterson、Davie《Computer Networks: A Systems Approach》作者仓库 §3.4 Routing。2026-11-30（JST）实开，核对节首的转发与路由、§3.4.1 的边及路径代价、§3.4.2 距离向量和 §3.4.3 的 Route Calculation。也打开仓库关于书名和作者版本的说明。[第 3.4 节作者原稿](https://raw.githubusercontent.com/SystemsApproach/book/master/internetworking/routing.rst) [作者仓库](https://github.com/SystemsApproach/book)
- [CN5] IETF RFC 9293。2026-11-30（JST）实开，核对 §2.2 字节流与复用、§3.1 的序号与确认字段、§3.4 序号空间及连接端点、§3.5 Figure 6、§3.9.1.3 RECEIVE 和 §3.10.8 超时事件。[RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html)
- [CN6] IETF RFC 5681。2026-11-30（JST）实开，核对 §2 的窗口定义、§3.1 的窗口约束和拥塞避免。该节把拥塞避免的增长与超时恢复分开，题目的整轮 AIMD 只模拟所声明的反馈。[IETF Datatracker 正文](https://datatracker.ietf.org/doc/html/rfc5681)
- [CN7] Kurose、Ross《Computer Networking: A Top-Down Approach》作者网站所挂 §3.3 UDP 自测。2026-11-30（JST）实开，核对 Does UDP preserve application-layer message boundaries? 及 UDP segment length field 两处，结合 RFC 的 Introduction 与 Fields 核对边界、端口、长度和交付保证。同日实开该作者网站第 1、3、5、6 章入口，核对实际教学顺序。[UDP 自测正文](https://gaia.cs.umass.edu/kurose_ross/knowledgechecks/problem.php?c=3&s=3) [RFC 768](https://www.rfc-editor.org/rfc/rfc768.html) [第 1 章](https://gaia.cs.umass.edu/kurose_ross/videos/1/) [第 3 章](https://gaia.cs.umass.edu/kurose_ross/videos/3/) [第 5 章](https://gaia.cs.umass.edu/kurose_ross/videos/5/) [第 6 章](https://gaia.cs.umass.edu/kurose_ross/videos/6/)
- [CN8] Peterson、Davie 同书作者仓库 §3.2 Switched Ethernet。2026-11-30（JST）实开，核对 §3.2.1 Learning Bridges 的源地址学习、目的地址查询、未知目的转发及 §3.2.2 的处理步骤。[第 3.2 节作者原稿](https://raw.githubusercontent.com/SystemsApproach/book/master/internetworking/ethernet.rst)
- [CN9] RFC 791。2026-11-30（JST）实开，核对 §1.2 的服务边界及 §2.2 的逐跳封装和数据报路径。[RFC 791](https://www.rfc-editor.org/rfc/rfc791.html)

三套教学实现的共通范围是分组经过多层与多跳的过程、交换和转发、路径的形成、端到端传输及资源限制。Stanford CS 144 比较不同设备的边界，连做网络接口和路由器实验。Peterson 与 Davie 自下而上地解释交换和路由形成。Kurose 与 Ross 先讲上层服务，再依次讨论传输、数据平面、控制平面与局域网。RFC 用来核定 ACK、字节流与窗口的语义。

## 出处核对

- [CN1] 提供分段发送、传播和排队时序。正文给定两跳独立、等长和无背景流量，分别解第二段快慢两种启动时刻递推，再用原创速率与长度验算。页面没有采用讲义的数值示例。
- [CN2] 支持 IP 包作为以太网载荷和用 ARP 查询下一跳的规则。[CN3] 支持 IPv4 最长前缀、直连下一跳和 TTL 处理。[CN9] 说明 IP 的尽力交付和逐跳封装。题目设定不做地址转换和分片，因此正文逐跳保留 IP 源和目的。帧长度和路由表项均由本项目设定。
- [CN4] 分清生成路线与按照表选择出接口，CN-E05 用图和正权代价即可手算。[CN8] 的学习桥描述核对了 CN-E02 的三个转发决定。
- [CN5] 与 [CN7] 确认应用接收的 TCP 字节序列和 UDP 消息边界。CN-E07 的长度前缀由应用定义。CN-E08 的初值及 CN-E09 的区间、ACK 发送时机和乱序到达序列为项目原创，RFC 分别用于核对 SYN 占一个序号、ACK 表示下一连续序号和超时规则。
- [CN6] 用两种窗口中较小者控制发送。CN-E10 另扣已有未确认数据，CN-E11 中的整数整轮更新为教学模型，正文分别说明与真实机制的边界。CN-E12 用固定窗口和 RTT 计算理想速率上界，结论依赖已声明的无损和忽略开销条件。

## 复核

运行 `python -X utf8 docs/content-research/checks/computer-networks.py`。脚本只用标准库和样例数据，无网络请求。时长、小数及比例采用精确分数。

- 推导。用两段逐包排程对照闭式，核对 576 组发送和传播时延，每组 8 个连续分组。正文两组到中转、第二段开工、到终点的三元组为 `(3.8,3.8,10.4)` 和 `(4.6,5.4,12)` ms，第二组排队 0.8 ms。
- CN-E01。TCP、IP、帧长度分别 870、890、908 字节，应用比例 425/454。
- CN-E02。出端口依次 `[2,3,4]`、`[1]`、`[3]`，末态 A→1、B→2、C→3。
- CN-E03。ARP 对象 192.0.2.1、198.51.100.20，帧标签 MA→MR1、MR2→MB。IP 地址端到端相同，TTL 由 7 变 6。
- CN-E04。前缀查找为 A、B、C、D，反转表顺序结果一致。第三个地址匹配四项，移除默认项后第四个目的返回 `None`。
- CN-E05。用最小代价优先搜索得到代价 6、路径 S–A–B–T，以及修改后代价 9、路径 S–A–T。
- CN-E06。两配置终点时刻均 `[7,10,13]` ms，第二段等待分别 `[0,2,4]` 和 `[0,0,0]` ms。
- CN-E07。三片交付为空、cat、ox，第二片剩长度值 02。遍历七字节流的 64 种切分，最终消息相同。
- CN-E08。确认字段依次无有效值、701、5001，段序号为 700、5000、701。两边首次数据从 701、5001 开始。
- CN-E09。确认号为 1001、1001、1301、1301，逐个比对 300 个已交付字节的位置，没有重复。本题超时重发首段 `[1001,1101)`。
- CN-E10。三个发送额度为 1200、1600、0 字节。
- CN-E11。混合反馈得到 `[5,6,3,4,2]`，全拥塞得到 `[2,1,1,1]`。
- CN-E12。窗口为 90000、60000、180000 字节时上界依次 24、16、40 Mbit/s，填满链路需要至少 150000 字节。

## 待解决

- 页面无待核验条目。正文与复算完成，等待维护者审核。
- 访问记录。初始 Tavily 提取返回限额，Stanford 旧分发入口无可读正文，Systems Approach 出版网站入口未返回正文，另一个高校 PDF 分发地址超时。最终使用同一课程的授课站和教材作者公开原稿。Kurose 与 Ross 的第 1 章幻灯片文件因浏览工具的内容类型限制未列为已核验，本页引用开过的作者自测及可读取的 Stanford 讲义。[Stanford 旧入口](https://web.stanford.edu/class/cs144/) [教材出版站入口](https://book.systemsapproach.org/) [高校 PDF 入口](https://cs4440.eng.utah.edu/texts/petersondavie.pdf) [幻灯片文件入口一](https://gaia.cs.umass.edu/kurose_ross/videos/1/3/1.3_video_slides_posted.pptx) [幻灯片文件入口二](https://gaia.cs.umass.edu/kurose_ross/videos/1/4/1.4_video_slides_posted.pptx) [幻灯片文件入口三](https://gaia.cs.umass.edu/kurose_ross/videos/1/5/1.5_video_slides_posted.pptx)
- 图谱核对未见需改关系。入门自检只用操作系统里的进程视角和缓冲区。前缀、路径代价、序号和窗口都在本页建立；代码以玩具模型和标准库演示。分布式一致性、生产部署和网络安全机制留给相应节点。
