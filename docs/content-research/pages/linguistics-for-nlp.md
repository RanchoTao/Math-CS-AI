# NLP 语言学基础审核记录

图谱节点 `linguistics-for-nlp`，L2，类型 `course`。页面是 v2 草稿。

## 来源

七条页面来源均于 2026-11-29（JST）打开并阅读相应位置，直接 HTTPS GET 返回 200。课程索引用于核对讲次和课程范围，正文的定义和分析有可定位的一手教材或文档。

- [LN1] MIT OCW 24.900 `Introduction to Linguistics`，Spring 2022。阅读 `Lecture Videos` 列表，核对第 2–4 讲形态学、第 11–17 讲句法、第 17–21 讲语义学，以及页面课程学期。<https://ocw.mit.edu/courses/24-900-introduction-to-linguistics-spring-2022/pages/lecture-videos/>
- [LN2] Anderson 等《Essentials of Linguistics》，第二版，eCampusOntario 全书 PDF。核对 §5.1 的语素定义、§5.6–5.7 的派生与屈折、§6.4 的 Replacement Test 和 Answers to Questions、§6.10 的角色、§6.17 图 6.22 与 6.23、§7.2–7.3 的组合性与蕴涵、§8.4 例 (1)–(4) 的含意。<https://openlibrary-repo.ecampusontario.ca/jspui/bitstream/123456789/1489/3/Essentials-of-Linguistics-2nd-edition.pdf>
- [LN3] Jurafsky、Martin《Speech and Language Processing》第 3 版在线稿，第 19 章 `Context-Free Grammars and Constituency Parsing`。核对 §19.1 `Constituency`、图 19.8 的示例文法与 §19.5 `Ambiguity` 的介词短语附着。章号来自作者页所列的 2026-08-19 在线稿。<https://web.stanford.edu/~jurafsky/slp3/19.pdf>
- [LN4] Universal Dependencies `CoNLL-U Format`。核对 `Words, Tokens and Empty Nodes` 与 `Syntactic Annotation`，包括词编号、HEAD、DEPREL、基本树与增强表示的区分。<https://universaldependencies.org/format.html>
- [LN5] Jurafsky、Martin《Speech and Language Processing》第 3 版在线稿，第 20 章 `Dependency Parsing`。核对图 20.1 的句法表示对照、§20.1.1 的单根、单中心词及路径条件、§20.1.3 的依存树库。<https://web.stanford.edu/~jurafsky/slp3/20.pdf>
- [LN6] Universal Dependencies `Syntax`。核对 `The Primacy of Content Words` 的实词依存、`obl` 和介词 `case`，及类型关系对核心、斜格与名词修饰的区别。<https://universaldependencies.org/u/overview/syntax.html>
- [LN7] MIT OCW 24.900 `Introduction to Linguistics`，Fall 2012。日历的 `Semantics (Grammar of Meaning) / Semantics and Pragmatics` 项列出第 20–21 次课程中的 `Quantifier scope`。<https://ocw.mit.edu/courses/24-900-introduction-to-linguistics-fall-2012/pages/calendar/>

## 成熟实现比较

- MIT 24.900 按形态、声音、句法、语义等组织本科入门，2012 课程把量词辖域列为语义板块的主题。本页选择与文本标注直接相关的层次。
- 《Essentials of Linguistics》用语言数据和诊断检验结构，在后续章节把词与句法的组合、语义必然性和语境推断分开。本页沿用这种先给证据、再给分析的教学做法。
- 《Speech and Language Processing》把成分和依存表示放在可以用于语料标注的框架中，并说明同一文本允许多个分析。取其表示方法和结构约束，解析算法留给后续节点。
- 三套体系共同使用相对独立的词内结构、句内结构和解释层，并通过可对照的数据验证分析。有区别的是，MIT 和《Essentials of Linguistics》关注通用语言现象，SLP 更关注如何表示和处理文本，UD 在本页提供具体字段及关系约定。

## 出处核对

| 部件 | 原文位置与检查结果 |
| --- | --- |
| 定义「语素」 | [LN2] §5.1，印刷页 209–211 的书写讨论和语素定义。正文按系统复现的形式及功能来切分，词元的任务边界另由 [LN4] 的字段约定佐证。|
| 定义「成分与短语结构树」 | [LN3] §19.1 的成分概念与测试，配合 [LN2] §6.4 的替换和问答。本页 S 根及连续区间适用于所给文法。|
| 定义「基本依存树」 | [LN4] `Syntactic Annotation` 明确 HEAD 与 DEPREL 表示基本树，[LN5] §20.1.1 明确根与到达条件。|
| 定义「蕴涵与会话含意」 | [LN2] §7.3 的 Entailments 与 Implicatures，分别用成立条件和可取消性区分；§8.4 例 (1)–(4) 进一步说明语境变化。|
| 推导 | [LN3] 图 19.8 与 §19.5 讨论可在不同位置附着的介词短语。正文另造封闭规则，从唯一 P 和两种 VP 顶层规则穷举，不借用教材示例句。|
| 课内例子 | [LN2] §6.17 图 6.22、6.23 提供同类的 VP 与 NP 附着。Lina 句子、词编号和释义为原创；依存关系根据 [LN6] 的实词中心和功能词原则核对。[LN5] 式 (20.1) 中也显示 `nmod` 与 `case` 的用法。|
| 空格与语素边界误区 | [LN2] §5.1 明示书写上的间隔只有局部提示，最小形态单位可在同一词内继续切分。|
| 词序唯一决定结构误区 | [LN2] §6.17 图 6.22 与 6.23 展示同词序的两种结构。|
| 有唯一根就足以成立的误区 | [LN5] §20.1.1 的路径条件要求每个词能从根到达。正文以还未连到根的相互指向作反例。|
| 将含意当成事实的误区 | [LN2] §8.4 例 (1)–(4) 区分矛盾、可取消与语境变化。|

## 复核

在仓库根目录执行 `python docs/content-research/checks/linguistics-for-nlp.py`。脚本只用标准库，复算所有客观数值及可执行的结构约束。词义、语法判断、事件角色和意图由人为分析，脚本复查其中的字符串、编号或角色映射。

- 课内推导与例子：在每段类别序列中尝试所有切分位置，按小文法生成恰有两棵树，叶序均为 7 词。两种依存树均合法；沿 `with` 向上查，依次为 `5→7→2→0` 和 `5→7→4→2→0`，明确 `phone` 的不同中心词为 2、4。
- LN-E01：拼回 `re+paint+ed` 和 `paint+er+s`，分别核得 3 个语素。结合句中词形与词缀意义人工确认派生和屈折。
- LN-E02：计算两组区间分别为 4 个和 3 个，交集 `(3,5)、(5,6)`，分数精确为 `4/7`。
- LN-E03：以人工核对的 `VERB、NOUN` 作已知标签，数各候选词性的频次，固定输出最高为 `1/2`。
- LN-E04：独立按词位完成功能替换，复得 `It fell` 和 `The small it the door fell`，成分证据再按替换、问答诊断人工核对。
- LN-E05：核对两棵树完整括号，删除 `VP→VP PP` 后只剩名词短语附着树，计数由 2 降为 1。
- LN-E06：按已人工确定的中心词回填编号，得 `(2,0,4,2,7,7,2)` 和 `(nsubj,root,det,obj,case,det,obl)`，`into` 的路径为 `5→7→2→0`。
- LN-E07：直接运行树验证程序，指定用例依次为合法、有环、越界。另跑自环与双根检查。
- LN-E08：对有限域逐项检查见证 `(M,N,M)`，得点对点命题为真、统一传感器命题为假。另枚举两传感器和三样本之间全部 64 种关系，在有限域上复核统一覆盖蕴涵逐点覆盖。一般证明由共享见证直接给出。
- LN-E09：分别从主动和被动句人工确定主语，代码复核句中位置变化与 `agent=小沈、theme=蓝盒、recipient=小葛` 的映射保持一致。
- LN-E10：枚举已盖帽笔数 0–3，得到字面条件 `(0,1,1,1)` 和附加条件 `(0,1,1,0)`，最后一项是反例。
- LN-E11：人工检查两段话里可支持许可询问与间接请求的场景线索。语境提供解释证据，脚本只输出原分类供对照。
- LN-E12：逐条比对得 6/8，即 `3/4`，分歧为第 2 条 `(IM,NO)`、第 5 条 `(EN,IM)`。复标方案保持同一未见语料，仍需注意不同标注者带来的差异。

## 阶段、边界与待解决

- 已核对 `logic-basics` 是唯一必要前置，`nlp` 是直接后续。括号规则和计算所需序列均在页内定义。程序只检查结构或复算给定案例；统计建模、自动解析和模型训练留在后续范围。未发现图谱关系疑点。
- 页面来源无待核验项。首次访问《Essentials of Linguistics》目录、§5.2、§5.6 和 §5.7 的部分网页时收到 403。§6.4、§6.17、§7.3、§8.4 的正文可在来源浏览器读取，但直接 GET 返回 403。登记改用 [LN2] 全书 PDF，该地址稳定返回正文且已核对对应章节、标题与图号。以下为同日交叉读取的章节页。<https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/identifying-phrases-constituency-tests/>，<https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/structural-ambiguity/>，<https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/7-3-what-does-this-sentence-mean-entailments-vs-implicatures/>，<https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/8-4-conversational-implicatures/>
- 同日以作者目录核对 SLP 版本与章节，并读了 MIT 春季课程主页、《Essentials of Linguistics》的 §5.1、§6.10 与附录 A1.4 网页对照。SLP 第 2 章的正文定位曾超时，页面使用 [LN4] 核对词元和基本句法字段。<https://web.stanford.edu/~jurafsky/slp3/index.html>，<https://ocw.mit.edu/courses/24-900-introduction-to-linguistics-spring-2022/>，<https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/5-1-what-is-morphology/>，<https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/arguments-and-thematic-roles/>，<https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/a1-3-structural-ambiguity/>，<https://web.stanford.edu/~jurafsky/slp3/2.pdf>
- 页面保持 `draft`，由维护者完成合并前的人工核验。
