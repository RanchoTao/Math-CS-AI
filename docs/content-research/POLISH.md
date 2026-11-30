# 文字润色进度

目标：把初稿改成好读的中文。只改说明性文字：摘要、为什么学、直觉、推导结论、例子自检、误区的措辞。定义、公式、推导步骤、例子数据、习题和出处一律不动。工具 `scripts/polish_apply.py` 会校验其余字段逐字不变，改完对每页重跑检查清单。批次文件是 `{slug: {字段: 新文本}}` 的 JSON，误区按原顺序给出 wrong/right，出处保留原样。

改法：
- 去掉中文正文里的英文括注（术语英文名放在定义的 english 字段里）。
- 直觉写成连贯的一段话：先给一个具体场景，再说清它和概念的对应，最后点出容易出错的地方。
- “为什么学”按顺序回答：后面哪里要用、本页讲到哪里为止、开始前要会什么、建议怎样学。不写操作指令式的短句。
- 习题与完成门槛的草稿声明保留，不写英文。

## 已润色

| 批次 | 日期 | 页面 |
| --- | --- | --- |
| 01 | 2026-12-01 | elementary-algebra, elementary-geometry, programming-fundamentals, sequences-recursion, trigonometry |
| 02 | 2026-12-01 | algorithmic-thinking, analytic-geometry, command-line-git, data-abstraction, discrete-structures |
| 03 | 2026-12-01 | data-engineering-ai, debugging-testing, digital-logic, elementary-combinatorics, functional-programming |
| 04 | 2026-12-01 | logic-basics, mathematical-writing, object-oriented-programming, procedural-programming, proof-methods |
| 05 | 2026-12-01 | recursion, set-maps（L0–L1 全部完成） |
| 06 | 2026-12-01 | calculus, classical-ai, clustering, complexity-analysis, computer-organization |
| 07 | 2026-12-01 | data-governance-ai, data-structures, elementary-number-theory, linear-models, linguistics-for-nlp |
| 08 | 2026-12-01 | ml-experiment-design, multivariable-calculus, ode, relational-databases, search-ai |
| 09 | 2026-12-01 | software-engineering, systems-programming（L2 全部完成） |
| 10 | 2026-12-01 | abstract-algebra-1, abstract-algebra-2, ai-evaluation, algorithm-design, api-design |
| 11 | 2026-12-01 | automata-formal-languages, combinatorics, compilers, complex-analysis, computer-graphics |
| 12 | 2026-12-01 | computer-networks, constraint-satisfaction, convolutional-networks, cybersecurity-foundations, data-mining |
| 13 | 2026-12-01 | data-visualization, database-systems, dimensionality-reduction, game-playing, graph-theory |
| 14 | 2026-12-01 | hci, image-processing, information-theory, instruction-set-architecture, interaction-design |
| 15 | 2026-12-01 | kernel-methods, knowledge-representation, mdp, numerical-analysis, operating-systems |
| 16 | 2026-12-01 | optimization-for-ml, pipeline-cache, planning-ai, point-set-topology, probabilistic-modeling |
| 17 | 2026-12-01 | programming-languages, real-analysis-i, real-analysis-2, software-testing, tree-ensembles（L3 全部完成） |
| 18 | 2026-12-01 | advanced-algorithms, algebraic-topology, bayesian-inference, cloud-computing, coding-theory |
| 19 | 2026-12-01 | complexity-theory, computability-cs, computational-geometry, computational-social-science, computer-animation |
| 20 | 2026-12-01 | computer-architecture, computer-vision, control-theory, cryptography, data-pipelines-ai |
| 21 | 2026-12-01 | data-warehouses, distributed-systems, dynamic-analysis, dynamical-systems, embedded-systems |
| 22 | 2026-12-01 | evolutionary-computation, field-theory, galois-theory, gans, generative-models |
| 23 | 2026-12-01 | gpu-architecture, gpu-computing-ai, graph-neural-networks, graphical-models, imitation-learning |
| 24 | 2026-12-01 | information-extraction, information-retrieval, machine-translation, mathematical-logic, measure-theory |
| 25 | 2026-12-01 | metric-learning, ml-systems, mlops, model-free-rl, model-monitoring |
| 26 | 2026-12-01 | module-theory, network-security, nlp, numerical-linear-algebra, optimal-control |
| 27 | 2026-12-01 | parallel-computing, query-processing, randomized-algorithms, reinforcement-learning, reliability-observability |
| 28 | 2026-12-01 | representation-learning, rigorous-probability, scientific-computing, self-supervised-learning, smooth-manifolds |
| 29 | 2026-12-01 | software-architecture, software-security, speech-audio, state-estimation, statistical-learning-theory |
| 30 | 2026-12-01 | stochastic-processes, storage-systems, stream-processing, system-security, transaction-systems |
| 31 | 2026-12-01 | type-systems, virtualization-containers, visual-analytics（L4 全部完成） |
| 32 | 2026-12-01 | adversarial-ml, ai-governance, ai-safety, algebraic-number-theory, analytic-number-theory |
| 33 | 2026-12-01 | approximation-algorithms, bioinformatics, brownian-motion, calculus-of-variations, category-theory |
| 34 | 2026-12-01 | causal-inference, combinatorial-optimization, commutative-algebra, computability-theory, computational-economics |
| 35 | 2026-12-01 | computational-physics, computational-science, differential-geometry, diffusion-models, distributed-databases |
| 36 | 2026-12-01 | distributed-training, distribution-theory, edge-ai, energy-based-models, ergodic-theory |
| 37 | 2026-12-01 | extremal-combinatorics, foundation-models, functional-analysis, geometric-deep-learning, geometric-processing |
| 38 | 2026-12-01 | harmonic-analysis, heterogeneous-computing, high-performance-computing, homological-algebra, inference-systems |
| 39 | 2026-12-01 | information-theoretic-learning, interpretability, lattice-theory, martingales, matroid-theory |
| 40 | 2026-12-01 | model-based-rl, model-compression, model-predictive-control, model-serving, monte-carlo-methods |
| 41 | 2026-12-01 | multicore-architecture, multimodal-learning, neural-ode, normalizing-flows, offline-rl |
| 42 | 2026-12-01 | online-algorithms, online-learning, pac-learning, pde, physical-simulation |
| 43 | 2026-12-01 | privacy-computing, privacy-ml, probabilistic-method, program-semantics, quantum-computing |
| 44 | 2026-12-01 | rendering, representation-theory, robotics, robustness, scientific-ml |
| 45 | 2026-12-01 | static-analysis, streaming-algorithms, three-d-vision, trusted-computing, uncertainty-quantification |
| 46 | 2026-12-01 | variational-autoencoders, variational-inference, video-understanding, vr-ar（L5 全部完成） |
| 47 | 2026-12-01 | advanced-algebraic-topology, agent-systems, ai-accelerators, ai-compilers, ai-for-mathematics |
| 48 | 2026-12-01 | ai-for-science, algebraic-geometry, alignment, artificial-life, axiomatic-set-theory |
| 49 | 2026-12-01 | communication-complexity, complex-geometry, continual-learning, embodied-ai, formal-verification |
| 50 | 2026-12-01 | generalization-theory, geometric-group-theory, geometric-measure-theory, geometric-topology, hardware-software-codesign |
| 51 | 2026-12-01 | homomorphic-encryption, instruction-tuning, large-language-models, memory-systems-ai, meta-learning |
| 52 | 2026-12-01 | model-parallelism, model-theory, multi-agent-rl, multi-agent-systems, multimodal-foundation-models |
| 53 | 2026-12-01 | neuro-symbolic-ai, nonlinear-analysis, operator-theory, post-quantum-cryptography, preference-optimization |
| 54 | 2026-12-01 | proof-theory, ramsey-theory, retrieval-augmented-generation, riemannian-geometry, score-based-models |
| 55 | 2026-12-01 | sde, stochastic-calculus, symplectic-geometry, theorem-proving, tool-use-ai |
| 56 | 2026-12-01 | trustworthy-ai, type-theory-math, world-models, zero-knowledge（L6 全部完成） |
| 57 | 2026-12-01 | autonomous-science, derived-categories, geometric-analysis, hodge-theory, microlocal-analysis |
| 58 | 2026-12-01 | modular-forms, open-ended-learning, planning-agents, reasoning-models（L7 已有页面全部完成） |
| 59 | 2026-12-01 | linear-algebra, probability, mathematical-statistics, optimization, machine-learning, neural-networks（路径页，只改摘要与学习理由） |
| 60 | 2026-12-01 | automatic-differentiation, deep-learning, sequence-models, attention-mechanisms, transformer（路径页，只改摘要与学习理由） |
| 61 | 2026-12-01 | arithmetic-geometry, stochastic-analysis, digital-life（GPT 新交付，审核后润色） |
| 62 | 2026-12-01 | higher-category-theory, homotopy-type-theory（GPT 新交付，审核后润色） |
| 63 | 2026-12-01 | langlands（最后一个节点，审核后润色；296/296 全部完成） |
