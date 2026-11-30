# 学科分类表

`academic-taxonomy.yaml` 是全站扩张的依据：16 个一级领域、119 个学科族、383 个专业，覆盖数学与统计、自然科学、主要工程学科、计算机、人工智能和新兴交叉技术。

- 来源：原仓库 RanchoTao/Visual-Learn 的同名文件，逐字节复制，未作修改。
- 原提交：`c4b0e30d4ea38665bc09eab74cb9ba8cf4f43fc9 2026-08-05`（taxonomy_version 0.1.0，status draft）。
- SHA-256：`b729f01bb8849c3913b7f6ae95da9c5294c7a629627518d0611e1e67c7241c61`

现状与用法：

- 这张表只到“专业”一层，没有知识节点、前置关系和内容。知识节点在 `data/catalog.json`，内容在 `content/`。
- 以后扩张的结构：节点由所有专业共用，一个专业就是“从图谱里选哪些节点、按什么顺序学”的一条路线（参见 `catalog.curricula`）。
- 表本身仍是草稿，文件头注明正式发布前需要领域专家审校。
