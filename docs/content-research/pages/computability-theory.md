# 递归论与可计算性审核记录

## 来源

- [RC-M] 2026-11-30（JST）实开 Andrew Marks 的 Berkeley 教师讲义。核对 Theorems 2.11、2.13，Definition 4.1 与 Theorem 4.8、§5 多一归约、§15.2 Definitions 15.4、15.7、15.9 与 Theorem 15.10、Theorem 16.7、§17.2 Propositions 17.4、17.5。[作者讲义](https://math.berkeley.edu/~marks/notes/computability_notes_v1.pdf)
- [RC-W] 2026-11-30（JST）实开 A. Miller 的 Wisconsin 讲义，核对 §§6–7 的通用部分函数和可枚举集合，以及 §18 的图灵度与跳跃安排。另实开 Math 773 2018 课程主题对照。[Miller 讲义](https://people.math.wisc.edu/~awmille1/old/m773-07/cmpthy.pdf) [Wisconsin 课程](https://people.math.wisc.edu/~soskova/teaching/2018Math773.html)
- [RC-U] 2026-11-30（JST）实开 Yiannis N. Moschovakis《Recursion and Computation》。核对 §1B 的原始递归定义和递推构造、§2D 自然数上的部分函数、§3A 正规形与有效编号。[作者讲义](https://www.math.ucla.edu/~ynm/lectures/randc.pdf)
- [RC-K] 2026-11-30（JST）实开 David W. Kueker 的《Notes on Mathematical Logic》。核对 §12.1 的量词类别、Definition 12.1.3、Proposition 12.1.4，以及 §12.2 Post 定理的层级与图灵度对应。另实开 Colorado MATH 6010 课程安排和 Ludovic Patey 教师课程目录作范围对照。[Maryland 教师讲义](https://math.umd.edu/~laskow/Pubs/Kueker713.pdf) [Colorado 课程](https://math.colorado.edu/~mayr/teaching/math6010spring19/) [Patey 课程目录](https://ludovicpatey.com/courses/comp-thy-2023/)

四套教学资料都使用可计算程序编码、停机和归约来组织理论。Moschovakis 细化递归构造和部分计算，Miller 从具体程序模型走向相对计算，Marks 把有限模拟、跳跃与完备性衔接，Kueker 用前束量词和参数定理给全定义的分类。本页选择保留原始递归、停机、跳跃和两层量词的完整证据链，练习的机器均为抽象计时过程。

## 出处核对

- 主推导的两部分分别验证 TOT 属于 Π⁰₂ 和任意同层集合可多一归约到 TOT。可计算的编号生成与被生成程序是否停机分别处理。
- [RC-M] 给图灵跳跃的严格性和同层完备集合的上界。[RC-K] §12.2 给完备集的图灵度对应，支持 TOT 的图灵度为 0″。
- 把所有有限模拟结果明确标为有限观测。脚本的搜索范围只对自拟的有界关系给穷举证据，一般量词和归约题由解析证明。

## 复核

运行 `python docs/content-research/checks/computability-theory.py`，直接打印主例和 RC-E01–E12。

- 主例 k=3 的五个输入给 0、1、2、3、未定义；无上限版同一输入给 0、1、2、3、4，并与整数开方公式一致。
- RC-E01–E03 核对 25、36、差 11；搜索见证 0、4、空；四轮发现依次为空、(0,5)、空、(1,0)。
- RC-E04 检查反转的两个可能结果。RC-E05 的并在第 1、2、3 轮新增，交仅第 4 轮新增。RC-E06 的固定参数模板与计时独立，三步还未停、四步已有返回。
- RC-E07、E08 打印补运算和查询的有限检查。RC-E09 的空枚举上界可取 0。RC-E10 的两个例子给 4 和无见证，三个参数下定义域符合解析。
- RC-E11 的两层查询角色以解析核查。RC-E12 共确认 5 个停机，余下 5 个超时均会在更晚停止。

## 待解决

待核验条目无。未发现需要报告的图谱关系疑点。
