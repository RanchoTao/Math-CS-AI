# 命令行与 Git 审核记录

节点 `command-line-git` 为 L1 工具节点。重写前从当前基线读取 v1 `draft`，内容是简短的命令目录、两条未核验资源及两道开放实验。重写保留 `content/pages/command-line-git.json`、slug、标题、别名和 `draft`，补齐 v2 课内结构、可执行练习、可定位的一手来源和完成标准。原有清单条目沿用。

## 来源

下列链接均在 2026-11-30（JST）打开并核对了所列正文，直接 HTTPS 获取最终均返回 200。

- [CG1] MIT Missing Semester 2020 `Course Overview + The Shell`。核对 `Using the shell` 的带空格参数和环境变量、`Navigating in the shell` 的路径与工作目录、`Connecting programs` 的管道及重定向。<https://missing.csail.mit.edu/2020/course-shell/>
- [CG2] 《Pro Git》第 2 版 `Recording Changes to the Repository`。核对 `Staging Modified Files` 中再次编辑已暂存文件、`Short Status` 的两列、`Viewing Your Staged and Unstaged Changes` 及 `Committing Your Changes`。<https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository>
- [CG3] Software Carpentry `The Unix Shell: Pipes and Filters`。核对 `Piping Commands Together` 对输入与输出、重定向和组合处理的说明。<https://swcarpentry.github.io/shell-novice/04-pipefilter.html>
- [CG4] 《Pro Git》第 2 版 `Basic Branching and Merging`。核对 `Basic Branching` 的分支建立与快进、`Basic Merge Conflicts` 的状态、编辑与暂存。直连首轮发生 TLS 连接中断，随后重新获取全文成功并核对段落。<https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging>
- [CG5] 《Pro Git》第 2 版 `Working with Remotes`。核对 `Fetching and Pulling from Your Remotes`、`Pushing to Your Remotes` 的引用更新和显式合并。<https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes>
- [CG6] Debian 软件包手册 `bash(1)`。核对 `QUOTING`、`EXPANSION` 下的 `Word Splitting`、`Pathname Expansion`，`SHELL GRAMMAR` 的 `Pipelines`，`REDIRECTION` 的 `Redirecting Output`，以及 `SIMPLE COMMAND EXPANSION` 的命令前赋值。<https://manpages.debian.org/trixie/bash/bash.1.en.html>
- [CG7] MIT Missing Semester 2020 `Version Control (Git)`。核对 `Git’s data model` 的 `Snapshots` 和提交历史，及 `Git command-line interface` 的 Basics、Branching and merging、Remotes。<https://missing.csail.mit.edu/2020/version-control/>
- [CG8] Git 官方 `git-restore` 手册。核对 `DESCRIPTION` 和 `OPTIONS` 中 `--staged` 的目标是暂存区，默认源为 HEAD。<https://git-scm.com/docs/git-restore>
- [CG9] Git 官方 `git-revert` 手册。核对 `DESCRIPTION` 的逆向变更提交、干净工作区条件及 `--no-edit` 选项。<https://git-scm.com/docs/git-revert>
- [CG10] Software Carpentry `Version Control with Git: Tracking Changes`。核对实际的 add、commit、status 和 `git diff --staged` 例子。<https://swcarpentry.github.io/git-novice/04-changes.html>
- [CG11] Git 官方 `git-merge` 手册。核对 `DESCRIPTION`、`OPTIONS` 的 `--ff-only`、`FAST-FORWARD MERGE` 及 `HOW CONFLICTS ARE PRESENTED`。<https://git-scm.com/docs/git-merge>

## 成熟实现比较

- MIT Missing Semester 先用命令解释器、环境、路径与流解释运行过程，再从版本快照和引用讲 Git。选取命令参数和面向快照的版本模型。
- Software Carpentry 从可检查的输入数据和逐条执行的输出讲命令组合，并在 Git 课堂把编辑、暂存、提交和重复比较串成实践。本页使用同类结果核对法，输入和输出另行设计。
- 《Pro Git》按工作区、暂存区与历史厘清状态，再展开分支快进、分叉合并、冲突和远程跟踪。本页取可在小仓库实际重现的部分。
- 三套体系共同要求读懂命令从哪里取数据、改变哪里、如何确认改变。MIT 和 Software Carpentry 的 Shell 内容相互覆盖，三套材料在提交状态、历史及协作上重合。具体命令边界以 Bash 和 Git 手册复核。

## 出处核对

| 部件 | 原文位置与检查结果 |
| --- | --- |
| 定义「命令参数与引用」 | [CG6] `QUOTING` 与 `EXPANSION` 中的 `Word Splitting`、`Pathname Expansion`。确认普通变量双引号展开保留参数中的空格，Shell 不再按其中的星号匹配多条路径。|
| 定义「标准流、管道与重定向」 | [CG6] `SHELL GRAMMAR` 的 `Pipelines` 和 `REDIRECTION` 的 `Redirecting Output`，确认默认输出文件描述符与带号重定向规则；[CG1] `Connecting programs` 用具体管道交叉核对。|
| 定义「工作区、暂存区与提交」 | [CG2] `Staging Modified Files`、`Committing Your Changes` 解释普通提交读取暂存快照，[CG7] `Git’s data model` 核对旧提交和父节点关系。|
| 定义「分支与快进」 | [CG11] `DESCRIPTION`、`OPTIONS` 的 `--ff-only` 与 `FAST-FORWARD MERGE` 核对前进指针和无法快进时的处理。|
| 推导 | [CG2] `Staging Modified Files` 有暂存后再编辑的例子，`Committing Your Changes` 说明未暂存内容不进入普通提交。正文原创用三份版本的状态变换逐步推导。|
| 课内例子 | [CG2] `Staging Modified Files`、`Short Status`、`Viewing Your Staged and Unstaged Changes` 核对两种差异从哪里取数据。例子中的文件名、三种内容及提交主题为原创。|
| 引用和选项终止的误区 | [CG6] `QUOTING` 与 `Word Splitting` 说明 Shell 负责拆分参数。`cat --` 的实际行为另由 CG-E01 执行复核，正文限于支持该约定的命令。|
| 管道退出状态的误区 | [CG6] `Pipelines` 明示默认取末项，启用 `pipefail` 后取最右侧非零状态。|
| 一条路径不会同时有两类变化的误区 | [CG2] `Short Status` 的 `MM` 和 `Staging Modified Files` 的双重差异明确支持。|
| 抓取等于改本地分支的误区 | [CG5] `Fetching and Pulling from Your Remotes` 区分更新远程跟踪引用与显式合并。|

## 复核

在仓库根目录运行 `python docs/content-research/checks/command-line-git.py`。此轮 Git 版本为 `2.52.0.windows.1`，Bash 为 `5.2.37(1)-release`。Windows 上直接命中的 `bash` 是无法启动的 WSL 入口，执行复核时改用随当前 Git 安装的 Git Bash。脚本验证临时根路径和每次子进程的工作目录，使用临时配置、空模板和本地文件协议。Git 记录、合并、逆向提交都在各自的练习仓库里运行。

- 推导与例子：暂存差异由 `base` 到 `reviewed`，工作区差异由 `reviewed` 到 `experiment`。短状态由 `MM` 变为只在第二列显示 `M`；提交后暂存差异为空，`git show` 和 `cat` 分别读到 `reviewed`、`experiment`。
- CG-E01：读取成功为 `ready`，带引号显示一项 `<-draft note.txt>`，省略引号的受控对照得到 `<-draft>`、`<note.txt>` 两项。
- CG-E02：`pwd` 的末级是 `runs/day one`，从原目录读目标文件正好为 `samples=3` 后接 `errors=1`。
- CG-E03：整行固定字符串命中 2 次。无匹配时两次都打印计数 0，退出状态默认 0、开 `pipefail` 后为 1。
- CG-E04：normal.txt 与 warnings.txt 分别只有 `data` 和 `warn`，未重定向第二个流时捕获了一行 `warn`。
- CG-E05：真实子 Bash 输出 `fast`，父 Bash 输出 `slow 7`，核对作用域与退出状态。
- CG-E06：`MM config.txt`，暂存差异 2→3，工作区差异 3→5；普通提交内是 `jobs=3`。
- CG-E07：全史三条，指定路径只有 `correct temperature` 与 `add readings`，父提交到 HEAD 的温度值差异为 14→16。
- CG-E08：合并前 main 可到达 1 条提交，快进后 2 条，两分支顶端完全相同。
- CG-E09：分叉的同一行修改产生退出状态 1 和 `UU prefs.txt`，编辑后形成两个父提交，`theme=auto`，工作区干净。
- CG-E10：撤销暂存前 `M  report.txt`，之后 ` M report.txt`，暂存差异为空，工作区保存 `count=2`。
- CG-E11：两个克隆使用同一临时裸仓库。抓取后只有 `origin/main` 读到 `reading=19`，当前文件仍是 `reading=17`；快进后读到 `reading=19`。
- CG-E12：历史由 2 条增至 3 条，最后主题是 `Revert "set wrong limit"`。旧提交仍保存 `limit=9`，当前版本为 `limit=4`，工作区干净。
- 项目抽查：说明分支先快进、功能分支再合并，核对有两个父提交。对带空格路径运行示例脚本得 `lines=2`，逆向提交功能后输出 `sample` 且说明文件仍在。

## 阶段、边界与待解决

- 已核对唯一必要前置 `programming-fundamentals`，以及直接后续 `software-engineering`。页内限定为命令参数、流处理和练习仓库的安全日常操作。高级历史改写与复杂协作约定留给后续。未发现图谱关系疑点。
- 页面已登记的来源无待核验项。GNU 服务器的 HTML 手册在本轮多次超时，PDF 入口返回 429，正文改用可访问的 Debian 软件包内 Bash 手册 [CG6]，并执行命令做验证。<https://www.gnu.org/software/bash/manual/html_node/Pipelines.html>，<https://www.gnu.org/software/bash/manual/bash.pdf>
- 同日另外打开 MIT `Shell Tools and Scripting`、Software Carpentry Shell 与 Git 课程目录，以及 Git 冲突章节，用于课程结构和例子对照。<https://missing.csail.mit.edu/2020/shell-tools/>，<https://swcarpentry.github.io/shell-novice/>，<https://swcarpentry.github.io/git-novice/>，<https://swcarpentry.github.io/git-novice/09-conflict.html>
- 页面仍为 `draft`，由维护者完成合并前的人工核验。
