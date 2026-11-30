# 随机分析 v2 审核记录

## 来源与定位

本轮 2026-12-01 打开以下一手资料。Hairer 的 Advanced Stochastic Analysis 以 Gaussian 导数和扩散密度为主线，独立的 SPDE 讲义以半群和卷积为主线，MIT Lecture 18 给出底层 Itô 等距与平方变差。三套教学实现用噪声和积分构造统一模型，分别侧重微分、函数空间和标量计算。

- [SA-H Advanced Stochastic Analysis](https://www.hairer.org/notes/StochasticAnalysisCourse.pdf)，核对 §4.6，§5.2–5.3，§6.1 式 (6.3)、Theorem 6.7，§6.2 式 (6.11)–(6.13)。
- [SA-P An Introduction to Stochastic PDEs](https://arxiv.org/pdf/0907.4178)，核对 §2.3、Definition 6.5 式 (6.3)、Remark 6.6、§7 Theorem 7.1。
- [SA-M Lecture 18：Itō Calculus](https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/ef2c66c8079ba656210ad1fd4a5e2fa8_MIT18_S096F13_lecnote18.pdf)，核对 Lecture 18，式 (1.2)、Theorem 2.5。

## 待核验

[Gubinelli 课程资料](https://mgubi.github.io/docs/teaching/lectures-stochastic-analysis-ss16.html) 重定向目标不可访问，未纳入正文。[Eberle 完整讲义](https://wt.iam.uni-bonn.de/fileadmin/WT/Inhalt/people/Andreas_Eberle/IntroStoAn1819/StochasticAnalysisComplete.pdf) 打开封面，但本轮定位所需正文超时。

## 复核

运行 `python docs/content-research/checks/stochastic-analysis.py`。主例输出 3/2、1/2、3/2。脚本复算流差、离散轨迹复合、Malliavin 标量代入、Gaussian 矩、Gram 矩阵、平稳方差、收敛与发散的有限样本及均方尾界。无限维结论由解析级数判据复核。

## 图谱

必要前置为随机微分方程、泛函分析，无直接后续。未发现图谱疑点。
