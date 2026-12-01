# 初等组合计数 审核记录

页面 `content/pages/elementary-combinatorics.json`，标准 v2，状态为 `draft`。核验日期为 2026-11-29（东京）。

## 来源

- [CB1] MIT 6.042J《Mathematics for Computer Science》2015 教材，核对第 14 章 Cardinality Rules。正文读了广义乘法、统一重计次数相除、重复标记、§14.8 规则 14.8.1 与 14.8.2、§14.9 两组和三组容斥以及 §14.10 的同一结果两数法。https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook2.pdf
- [CB2] Oscar Levin《Discrete Mathematics: An Open Introduction》第 4 版 §3.2 Combining Outcomes。核对合并结果集合使用和式、组合各步骤结果使用乘积的区分。https://discrete.openmathbooks.org/dmoi4/sec_counting-combine-outcomes.html
- [CB3] Levin 第 4 版 §3.4 Combinations and Permutations。核对定理 3.4.7 与 3.4.10、先选后排序的计算及相同组合的 k! 次重计。https://discrete.openmathbooks.org/dmoi4/sec_counting-combperm.html
- [CB4] Levin 第 4 版 §3.3 Non-Disjoint Outcomes。核对两组与三组例子如何标出重叠区域与并集。https://discrete.openmathbooks.org/dmoi4/sec_counting-non-disjoint.html
- [CB5] Alan Doerr 与 Kenneth Levasseur《Applied Discrete Structures》§2.1。核对 §2.1.2 The Rule of Products，定理 2.1.5 与 2.1.7，以及何时要按前缀重新分组。https://discretemath.org/ads/s-the-rule-of-products.html
- [CB6] Doerr 与 Levasseur §2.4.1 Combinations。核对无序选取的定义与组合、排列公式的关系。https://discretemath.org/ads/s-combinations-and-the-binomial-theorem.html

三套实现的共同内容是先确定结果单位，再用分类和逐步选取构造计数，并区分有序与无序。MIT 从计算机科学出发，把统一重计、鸽巢与容斥接到同一章。Levin 从结果集和思考题引出加法、乘法及重叠。Doerr 与 Levasseur 分节说明乘法、排列、分组与组合。本页沿用它们共通的有限计数过程，加上 MIT 与 Levin 核对过的重叠，以及 MIT 的基础鸽巢表述。一般容斥、多重集公式与生成函数仅作为学习边界提及。

本轮还打开了 Levin 第 4 版第 3 章目录，核对各节编号。打开了 Doerr 与 Levasseur 的作者网站、在线目录和第 2 章，核对版本入口及其计数主题的组织顺序。https://discrete.openmathbooks.org/dmoi4/ch_counting.html · https://discretemath.org/index.html · https://discretemath.org/ads/index-ads.html · https://discretemath.org/ads/chapter_2.html

## 出处核对

- 定义「有限结果集及其大小」对应 [CB4] §3.3 的区域图与并集计数。页面先用实际结果说明只计不同对象，再解释并集与交集，无需预先学习形式化集合论。
- 定义「k 排列与 k 组合」对应 [CB3] 定理 3.4.7 与 3.4.10。正文保留对象互异、不重复选取及 `0≤k≤n` 的条件，并写明 `k=0` 的空选择约定。
- 定义「鸽巢原理」对应 [CB1] §14.8 规则 14.8.1 和 14.8.2。出版正文使用全函数表述，页面具体化为每个有限对象恰放进一个箱子。保证的对象是某个箱子。
- 推导「从有序名单推出不计顺序的组合数」对应 [CB3] §3.4 先选后排序关系。逐位乘积先算 `P(n,k)`，再用每份名单擦去顺序后的统一重计次数 `k!` 得到 `C(n,k)`。
- 例子「两位同班志愿者不能同时入选」使用 [CB6] §2.4.1 的无序选取公式。数据、不能同时入选的条件、直接计数和交叉验证均为本项目编写。
- 误区一由 [CB3] 定理 3.4.10 后对计数单位和 `k!` 差异的说明纠正。误区二对应 [CB1] §14.9 两集合重复计数的解释。误区三对应 [CB1] 规则 14.8.2 中至少有一组的结论。三个数值例均为本项目编写。

## 复核

在仓库根目录运行 `python docs/content-research/checks/elementary-combinatorics.py`。脚本使用 Python 标准库 `itertools`、`collections` 与 `math`，对每道练习直接枚举或按箱容量生成可行数，再核对讲解中的精确整数结果。复核命令已通过。

| 对象 | 复核方式与结果 |
| --- | --- |
| 推导 | 对 `0≤n≤7`、`0≤k≤n` 的 36 组参数枚举有序名单。擦去顺序后，每组结构出现恰好 `k!` 次，含空名单情形。 |
| 例子 | 穷举 35 份名单，其中 10 份同时含指定两人。5 份两人都不含与 20 份只含其一，共 25 份合规。 |
| 误区 | 六人选二枚举得到无序 15、有序 30。列出两个名单的交集并得并集 5。分箱 `(4,1,1)` 检验六个物品无法保证每箱两件。 |
| CB-E01 | 直接笛卡尔积得到单件礼物配色 14 种，分别挑书签和明信片再配色是 24 种。 |
| CB-E02 | 枚举标签并筛首位，允许重复 32 个，三位各异 12 个。 |
| CB-E03 | 枚举 336 份任命并按擦去顺序后的队伍聚合，得到 56 队，每队出现 6 次。 |
| CB-E04 | 五张牌编号时 120 个排列，擦除编号后 30 个可见序列，每个计到 4 次。另用选 A、B 的位次得到 30。 |
| CB-E05 | 按零次到四次 X 枚举，分别为 `256、256、96、16、1`，总数 625，至少一次 X 为 369。 |
| CB-E06 | 按与 `{1,2}` 的交集大小计数，零、恰一、恰二分别为 `4、12、4`，至少一件为 16。 |
| CB-E07 | 对 1 至 72 直接筛选，4 的倍数 18 个、6 的倍数 12 个、交集 6 个、并集 24 个、恰好一组 18 个。 |
| CB-E08 | 构造与题给八个区域数据相容的登记名单，筛得并集 37、无人报名区 12、恰报两组 9。 |
| CB-E09 | 枚举箱子上界为三或四时的可达总数，上界分别为 15、20。19 件已有四件箱，且有最大占用四的分法。保证某箱五件的最小总数为 21。 |
| CB-E10 | 按余数把 0 到 13 分类得到 `3、3、3、3、2`。若每箱至多两件，总数至多 10。 |
| CB-E11 | 枚举先选全队后标记联络人及先选联络人再补人成队的结果，得到同一个 105 元集合。 |
| CB-E12 | 全部标签 360，分别缺 A 或 B 的集合各 120，两者均缺 24。直接先选字符再排列得到同一个 144 元合规集合。 |

## 待解决

- 入页六条来源均已打开正文，页面无待核验来源。以下两个探路链接本轮未返回可读全文，使用已核验的作者网站和章节正文代替。https://discrete.openmathbooks.org/dmoi4/dmoi.html · https://faculty.uml.edu/klevasseur/ads-latex/ads.pdf
- 页内直接解释集合的四个基本用法，入门自检仅使用数列与递推的有序项。未发现需要报告的图谱疑点。
- 页面保持 `draft`，待维护者抽查后再决定状态。
