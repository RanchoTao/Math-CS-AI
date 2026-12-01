# 类型论

核验日期为 2026-12-01（JST）。

## 成熟实现

- Martin-Löf 的 Padua 讲义从类型族和规则进入依赖构造，核对第 10 节 Cartesian product of a family of sets 的 Π-formation 和上下文规则。历史讲义及本页的现代内涵型等式采用各自约定。[作者材料档案](https://archive-pml.github.io/martin-lof/pdfs/Bibliopolis-Book-retypeset-1984.pdf)
- HoTT Book 第 1 章从宇宙和判断相等进入 Π、Σ 与恒等消去。核对 §1.1 的 equality judgment、§1.2、§§1.4、1.6、§1.11 以及 §1.12 的 refl 与 path induction。第 1.13 节对内涵和外延版本的说明用于定位边界。[HoTT Book 原文](https://arxiv.org/pdf/1308.0729)
- Lean 教材用实际项展示简单函数、宇宙和依赖类型。核对 §2.1、§2.2 的 Type 层级、§2.8 What makes dependent type theory dependent?。[Lean 教材](https://lean-lang.org/theorem_proving_in_lean4/Dependent-Type-Theory/)

共同核心是从语境中的类型族形成依赖构造，再检查引入、消去与计算。Martin-Löf 按规则组织术语，HoTT Book 明确区分两层相等并给出路径归纳，Lean 用实际类型检查展示数值和宇宙。主例的有限类型族与全部练习为本站自编。

待核验条目为空。未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/type-theory-math.py` 直接复算。主例 Σ=5、Π=6；TY-E01 返回真；TY-E02 复核函数结果保持外部值；TY-E03 得 6；TY-E04 得 6、10、24；TY-E05 为 3、0；TY-E06、E07 核对类型与负载；TY-E08 闭项值 3；TY-E09 核对反身分支；TY-E10 索引和值为 3、2；TY-E12 逐点实例相等。

另以官方 Windows Lean 4.8.0 运行同一脚本并传入 `--lean-exe <Lean 可执行文件>`。正例全部编译成功，TY-E07 标签不匹配、TY-E08 对自由变量误用自反和 TY-E11 宇宙层级错误均被拒绝。TY-E06 使用 `(7 : Nat)` 指定字面量的类型，避免从依赖类型族推断 OfNat 实例。TY-E12 的 funext 证明传递依赖 Quot.sound，编译输出无 sorryAx。
