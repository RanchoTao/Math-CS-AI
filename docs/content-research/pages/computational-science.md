# 计算科学审核记录

## 来源

- [CC-P] 2026-11-30（JST）实开 preCICE 的术语文档，核对 Black-box coupling、Explicit and implicit coupling，以及并行参与方。正文用独立热容更新说明一轮交换与隐式端点的不同。[preCICE 术语](https://precice.org/docs/fundamentals/terminology/)
- [CC-M] 同日实开映射配置，核对 conservative、consistent、scaled-consistent 的条件，尤其结点和与带权积分的区别。[preCICE 映射](https://precice.org/docs/configuration/basics/mapping/)
- [CC-H] 同日实开爱达荷国家实验室 MOOSE 的制造解教程，阅读 MMS Overview、Spatial Convergence 中的 Eq. (2) 和 Listing 2，以及 Temporal Convergence 的实现。[MOOSE 制造解](https://mooseframework.inl.gov/moose/getting_started/examples_and_tutorials/tutorial03_verification/step04_mms.html)
- [CC-G]、[CC-V] 同日实开 NASA Glenn 的 Order of Grid Convergence、Asymptotic Range of Convergence、Validation Assessment Process、Requirements for Experimental Data，另读 Verification Assessment Process 作为对照。[网格收敛](https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html) [有效性评估](https://www.grc.nasa.gov/www/wind/valid/tutorial/valassess.html) [计算验证](https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html)
- [CC-S] 同日实开 Snakemake 文档，核对 Snakefiles and Rules 的输入、输出、命令和 Wildcards 的依赖解析。[工作流规则](https://snakemake.readthedocs.io/en/stable/snakefiles/rules.html)

preCICE 从耦合接口入手，MOOSE 构造有已知解的模拟，NASA 教程把数值收敛与实验比对用于不同的证据环节，Snakemake 以产物依赖执行计算。四套实现都要求明确输入、输出及可独立验收的条件。页面把界面守恒、离散验证与工作流记录接在同一组可手算的例子里。

## 出处核对

- 共享通量的守恒式来自两个自拟热容方程相加，以 preCICE 文档定位两类耦合。端点隐式例可以解代数式，无需调用 preCICE 或选迭代加速法。
- 制造解的来源只支撑方法。练习里的热方程系数、四次试验函数与三点差分系统均独立构造，用连续函数和离散求解分两条途径核对。
- CC-E10 的平方和组合明确假设独立；只报告标准化残差，观察值和不确定度是合成数据。
- CC-E12 中的标识生成是自拟示例。文档支撑输入输出依赖，本页未把自拟哈希规则描述成 Snakemake 的缓存实现。

## 复核

运行 `python docs/content-research/checks/computational-science.py`。精确分数计算主例、接口量、热交换与三对角系统，并以标准库运行误差和标识例。

- 主例显式与隐式交换量分别为 3、12/7，总能量均为 21。两类温差分别降到 3/2、24/7。
- CC-E01–E04 核对单位折算、双边交换造成的 −1/20 缺口、显式增益 −2 与隐式增益 1/4，以及加权粗面速率 20。
- CC-E05–E07 核对守恒重映射的总量 14 与常值再现、独立时间取样带来的虚增 1、制造解指定点的源项 23/16。
- CC-E08 独立求解离散方程，三组最大误差分别为 1/64、1/256、1/1024。CC-E09 的观测阶 1.766、1.322、0.678。CC-E10 的标准化残差为 1.2。
- CC-E11 以任务参数枚举核对 16 个总任务和 7 个重跑任务。CC-E12 运行四种变化，键顺序交换获得同一标识，种子、输入内容和求解器版本变化分别获得不同标识。

## 待解决

- 本页采用的来源都已核验。未发现需要报告的图谱关系疑点。
