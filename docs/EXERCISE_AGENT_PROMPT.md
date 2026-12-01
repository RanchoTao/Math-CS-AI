# 给编写代理的任务说明：把练习改成判题格式

（把下面整段发给 GPT；`<批次>` 换成要改的页面列表。）

---

你在仓库 RanchoTao/Math-CS-AI 里工作。任务是把指定知识页的练习从“题目／解析／掌握检查”三段文字，改成可以在线判题的结构。

开始前必读：
1. `docs/EXERCISE_FORMAT.md`：格式和规则，必须逐条遵守。
2. `content/pages/linear-algebra.json`：样板，12 道题覆盖了各种判定方式。

本批页面：<批次>

要求：
- 每页的全部练习都要改，不能新旧格式混用。题号、题型、完成标准里引用的题号保持不变。
- 题面必须自足、答案唯一；能自动判的结论一律放进 answers；证明和解释写成可以打勾的 rubric；能写成函数的编程任务写成 code，并附通过全部用例的 reference。
- 改的时候顺便核对原题：发现原解析算错、条件缺失或答案不唯一，就修正，并在 `docs/content-research/pages/<slug>.md` 末尾的“## 判题改造”下面记一行，说明改了什么。
- 只改 exercises 字段（以及上面这条审核记录），页面其他字段不动。
- 每页改完运行这三条，全部通过才能提交：
  - `node scripts/checklist.mjs <slug>`
  - `python3 scripts/check-exercises.py <slug>`
  - `npm run check`
- 在分支 `exercise/<批次名>` 上工作，每页一个提交，提交说明写“练习改为判题格式：<页名>”。整批完成后推送并开一个 PR。
- 不要修改 assets/、scripts/、schemas/ 下的文件。如果你发现判题器认不出某种合理的写法，在 PR 描述里列出来，由审核方修改判题器。
