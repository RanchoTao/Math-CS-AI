# 指令集体系结构审核记录

## 来源

本轮日期为 2026-11-30（东京时间）。直接打开 Cornell CS 3410、Berkeley CS 61C 与 MIT 体系结构课程的独立实现。三者都将指令和寄存器状态作为硬件与软件的边界。Cornell 由可编程计算机及机器码切入，Berkeley 显式分类指令格式，MIT 用教学架构和 RISC-V 速查表分开示范设计与位布局。正文计算使用已核验的 RV32I，不混用教学架构或其他字长。核对 RISC-V 原始规范的用户级与特权级，有符号扩展推导及所有例题自编。

- [IS-R] RISC-V v20260120 的 RV32I Base Integer Instruction Set, Version 2.1，核对 §1.1.1 的 x0、§1.1.2–3 Formats、§1.1.4.1 ADDI、§1.1.5 Control Transfer、§1.1.6 加载与存储。2026-11-30。[官方规范](https://docs.riscv.org/reference/isa/v20260120/unpriv/rv32.html)
- [IS-P] RISC-V 官方 Privileged Architecture v20260120 PDF，核对 §1.2、CSR 权限段、§3.1.14–15 与 §3.3.1 的 ECALL。另实际打开上一版本用于比对版本。2026-11-30。[本版 PDF](https://docs.riscv.org/reference/isa/v20260120/_attachments/riscv-privileged.pdf) · [上版 PDF](https://docs.riscv.org/reference/isa/v20250508/_attachments/riscv-privileged.pdf)
- [IS-C] Cornell CS 3410 Fall 2025 RISC-V 讲义，核对 Machine Code、Instruction Set Architecture 与 RISC-V Assembly 题头。2026-11-30。[课程讲义](https://www.cs.cornell.edu/courses/cs3410/2025fa/notes/riscv.html)
- [IS-B] Berkeley CS 61C Machine Language，核对 RISC-V Instruction Formats 的课程导航与机器语言内容。2026-11-30。[课程讲义](https://notes.cs61c.org/content/rv-isa-formats-i/)
- [IS-M] MIT 6.191 (6.004) RISC-V ISA Reference Card，核对 Instruction format bit positions 和 RV32I Base Instruction Set 表中的 ADDI、ADD、SUB、LW、SW、BEQ、JAL 行。2026-11-30。[课程速查表](https://llp.mit.edu/6190/_static/S25B/resources/references/riscv_isa_reference.pdf)
- [IS-T] MIT 6.004 Designing an Instruction Set 的 9.1 Annotated Slides，核对 ISA 与具体实现、设计取舍；其中教学机器仅作为对照。2026-11-30。[课程原文](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c9/c9s1/)

## 出处核对

- 「ISA」依据 [IS-C] Instruction Set Architecture；同一体系结构与周期的区分依据 [IS-T] 9.1 的设计取舍。
- 「立即数与符号扩展」及误把 0xFF3 读成正数的纠正对应 [IS-R] §1.1.3、§1.1.4.1。推导按符号位的位权逐项复算。
- 「基址加偏移」及加载存储方向对应 [IS-R] §1.1.6。
- 「陷阱与特权级」对应 [IS-P] §1.2 的表 1 与陷阱讨论，ECALL 则核对 §3.3.1 的 epc 指向自身地址规则。
- 主例字段来自 [IS-M] 的位区间和 ADDI 行，示例寄存器及数值原创。

## 复核

运行 `python docs/content-research/checks/instruction-set-architecture.py`。脚本用位运算及本地合成状态计算每题。

- 主例指令字 0xFF330293，x5=7；枚举全部 4096 个 12 位模式核对扩展前后有符号解释。
- IS-E01 两个周期数相差 20。IS-E02 译得 rd=9，rs1=0，funct3=0，立即数与写回 17。
- IS-E03 扩展字 0xFFFFF800、0x000007FF，有符号值 −2048、2047。
- IS-E04 两编码 0x007302B3、0x407302B3，同时验证寄存器字段一致。
- IS-E05 地址 0x200C，读字 0xFFFFFF80，值 −128。IS-E06 地址 0x1008，字节 78 56 34 12。
- IS-E07 相等和不等的下一 PC 为 0xF4、0x104。IS-E08 目的 0x210，正常链接 0x204，写 x0 时仍为 0。
- IS-E09 ECALL 按规范的玩具取陷阱规则保存 0x440。IS-E10 U/M 两校验分别拒绝、通过。
- IS-E11 和为 11，x0=0 且 x3=4，PC=0x34。IS-E12 用掩码与模余运算各验三个边界服务用例，输出 1、1、0x7FFFFFFF。
- 项目示例执行装载、寄存器更新、存取和分支，内存 0x84 存 2A 00 00 00，载回 42，最终 PC=0x18。

## 待核验

- 正文无待核验项。规范的非版本化 HTML 只给迁移占位，机器模式两个尝试路由不通，选用实际打开的固定版本 PDF。[非版本化 RV32I](https://docs.riscv.org/reference/isa/unpriv/rv32.html) · [非版本化特权路径](https://docs.riscv.org/reference/isa/priv/machine.html) · [固定版本机器级候选](https://docs.riscv.org/reference/isa/v20260120/priv/machine.html) · [固定版本导论候选](https://docs.riscv.org/reference/isa/v20260120/priv/priv-intro.html)
- 源码目录的两个猜测路径分别报 404 与 503，未采用。[候选路径一](https://github.com/riscv/riscv-isa-manual/blob/main/src/machine.adoc) · [候选路径二](https://github.com/riscv/riscv-isa-manual/blob/main/src/priv/machine.adoc)
- Cornell 候选旧路径未读到，Berkeley 的早期授课页要求登录、另两条候选路由不可用。正文使用上文可读讲义。[Cornell 候选](https://www.cs.cornell.edu/courses/cs3410/2025fa/rsrc/riscv.html) · [Berkeley 页面一](https://inst.eecs.berkeley.edu/~cs61c/sp23/) · [Berkeley 页面二](https://cs61c.org/fa25/) · [Berkeley 页面三](https://notes.cs61c.org/content/rv-instructions/)

## 图谱与边界

- L3，必要前置为计算机组成原理和系统程序设计。正文的状态机只处理固定指令与合成数据。
- 后续计算机体系结构会展开实现、性能和存储层级。无疑似图谱关系错误。
