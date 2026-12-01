/* ==========================================================================
   Knowledge page renderer
   Classic script on purpose: tests execute it in a VM with stubbed fetch.
   ========================================================================== */
(async () => {
  "use strict";
  const root = document.getElementById("knowledgePage");
  const params = new URLSearchParams(location.search);
  const requestedTitle = (params.get("title") || "").trim();
  const requestedId = (params.get("id") || "").trim();

  const DOMAIN = { math: "纯数学", cs: "计算机科学", ai: "人工智能" };
  const DOMAIN_EN = { math: "Pure Mathematics", cs: "Computer Science", ai: "Artificial Intelligence" };
  const STAGES = ["初等基础", "语言与思维", "本科核心", "基础支柱", "经典分支", "桥梁学科", "高级核心", "统一框架", "研究前沿"];
  const TYPE = { course: "课程级知识", practice: "实践与规范", tool: "工具与环境", frontier: "研究前沿" };
  const STATUS = { draft: "草稿", validated: "已校验", reviewed: "已审阅", published: "已发布", active: "仍在开设", historical: "历史版本", unknown: "状态未知" };
  const TEMPLATE_SUMMARY = /的课程级知识模块，关注核心概念、典型方法、前置依赖与后续研究方向/;

  const normalize = (v) => (Array.isArray(v) ? v : Object.entries(v || {}).map(([id, item]) => ({ id, ...item })));
  const clean = (s) => String(s || "").replace(/\s+/g, "").toLowerCase();
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  const safeUrl = (value) => {
    if (typeof value !== "string" || !value.trim()) return null;
    try { const url = new URL(value, location.href); return ["http:", "https:"].includes(url.protocol) ? url.href : null; } catch { return null; }
  };
  const ext = (url, label, cls = "ext") => {
    const safe = safeUrl(url);
    return safe ? `<a class="${cls}" href="${esc(safe)}" target="_blank" rel="noopener noreferrer">${esc(label)}</a>` : "";
  };

  const catalog = await window.loadAtlasCatalog();
  const nodes = normalize(catalog.nodes);
  const clusters = normalize(catalog.clusters);
  const nodeById = new Map(nodes.map((n) => [String(n.id), n]));
  const clusterById = new Map(clusters.map((c) => [String(c.id), c]));

  let node = requestedId ? nodeById.get(requestedId) : null;
  if (!node && requestedTitle) node = nodes.find((n) => clean(n.title) === clean(requestedTitle));
  if (!node && requestedTitle) node = nodes.find((n) => clean(n.title).includes(clean(requestedTitle)) || clean(requestedTitle).includes(clean(n.title)));
  if (!node) {
    root.innerHTML = `<section class="kn-missing"><p class="eyebrow mono">404</p><h1 class="display">没有找到这个知识节点</h1><p>它可能改了名字。回到地图，用搜索找一找。</p><a class="btn btn-ink" href="./index.html">回到地图</a></section>`;
    return;
  }

  const manifest = await fetch("./content/manifest.json", { cache: "no-store" }).then((r) => (r.ok ? r.json() : { pages: [] })).catch(() => ({ pages: [] }));
  const entry = (manifest.pages || []).find((p) => [p.title, ...(p.aliases || [])].some((x) => clean(x) === clean(node.title)));
  let page = null;
  if (entry) { try { page = await fetch(entry.path, { cache: "no-store" }).then((r) => (r.ok ? r.json() : null)); } catch { page = null; } }
  const loadCollection = async (manifestPath, key) => {
    try {
      const data = await fetch(manifestPath, { cache: "no-store" }).then((r) => (r.ok ? r.json() : { [key]: [] }));
      const items = (data[key] || []).filter((item) => clean(item.knowledgeNode) === clean(node.title));
      return (await Promise.all(items.map((item) => fetch(item.path, { cache: "no-store" }).then((r) => (r.ok ? r.json() : null)).catch(() => null)))).filter(Boolean);
    } catch { return []; }
  };
  const [courses, experiences] = await Promise.all([
    loadCollection("./content/courses/manifest.json", "courses"),
    loadCollection("./content/experiences/manifest.json", "experiences"),
  ]);

  const stage = Number(node.stage ?? 0);
  const cluster = clusterById.get(String(node.cluster));
  const nextNodes = nodes.filter((n) => (n.prerequisites || []).map(String).includes(String(node.id)));
  const relationNodes = (ids) => (ids || []).map((id) => nodeById.get(String(id))).filter(Boolean);
  const link = (n) => `./knowledge.html?id=${encodeURIComponent(n.id)}&title=${encodeURIComponent(n.title)}`;
  const nodeChip = (n) => `<a class="chip" href="${link(n)}"><i class="dot ${esc(n.domain)}"></i>${esc(n.title)}<span class="mono chip-l">L${esc(n.stage)}</span></a>`;
  const list = (items, cls = "") => `<ul class="${cls}">${(items || []).map((x) => `<li>${esc(x)}</li>`).join("")}</ul>`;
  const cite = (c) => (c && c.source ? `<a class="cite" href="#src-${esc(c.source)}" title="查看来源 ${esc(c.source)}"><span class="mono">${esc(c.source)}</span>${esc(c.at)}</a>` : "");
  const storage = {
    get(key, fallback) { try { const v = localStorage.getItem(key); return v == null ? fallback : JSON.parse(v); } catch { return fallback; } },
    set(key, value) { try { localStorage.setItem(key, JSON.stringify(value)); } catch { /* unavailable */ } },
  };
  const MASTERY = "atlas.mastery.v1";
  const mastered = new Set(storage.get(MASTERY, {}).mastered || []);
  const saveMastery = () => storage.set(MASTERY, { version: 1, mastered: [...mastered], updatedAt: new Date().toISOString() });

  // 学习路径：URL 指定 ?path= 时用它，否则用第一条包含本节点的路径。
  const paths = catalog.paths || {};
  const pathKey = [params.get("path"), ...Object.keys(paths)].find((k) => k && paths[k] && paths[k].nodes.includes(String(node.id)));
  const route = pathKey ? { key: pathKey, ...paths[pathKey], steps: paths[pathKey].nodes.map((id) => nodeById.get(String(id))).filter(Boolean) } : null;
  const at = route ? route.steps.findIndex((n) => String(n.id) === String(node.id)) : -1;
  const pathLink = (n) => `${link(n)}&path=${encodeURIComponent(route.key)}`;
  const pathBand = () => {
    if (!route) return "";
    const done = route.steps.filter((n) => mastered.has(String(n.id))).length;
    return `<nav class="kn-path" aria-label="学习路径：${esc(route.title)}">
      <div class="kp-head"><span class="kp-label mono">学习路径</span><a class="kp-title" href="./index.html?path=${encodeURIComponent(route.key)}">${esc(route.title)}</a>
        <span class="kp-count mono" data-path-count>第 ${at + 1} / ${route.steps.length} 步 · 已掌握 ${done}</span></div>
      <ol class="kp-steps">${route.steps.map((n, i) => `<li class="${i === at ? "is-here" : ""}${mastered.has(String(n.id)) ? " is-done" : ""}" data-step="${esc(n.id)}" data-d="${esc(n.domain)}">
        <a href="${pathLink(n)}"${i === at ? ` aria-current="step"` : ""}><span class="kp-n mono">${String(i + 1).padStart(2, "0")}</span><span class="kp-t">${esc(n.title)}</span></a></li>`).join("")}</ol>
    </nav>`;
  };
  const pager = () => {
    if (!route) return "";
    const prev = route.steps[at - 1];
    const next = route.steps[at + 1];
    const card = (n, dir) => `<a class="pg pg-${dir}" href="${pathLink(n)}"><span class="pg-k mono">${dir === "prev" ? "← 上一步" : "下一步 →"} · ${String(route.steps.indexOf(n) + 1).padStart(2, "0")}</span><span class="pg-t">${esc(n.title)}</span></a>`;
    return `<nav class="kn-pager" aria-label="路径内导航">${prev ? card(prev, "prev") : `<span class="pg pg-empty">这是路径的第一步</span>`}${next ? card(next, "next") : `<a class="pg pg-next" href="./index.html?path=${encodeURIComponent(route.key)}"><span class="pg-k mono">路径终点</span><span class="pg-t">回到地图查看整条路径</span></a>`}</nav>`;
  };

  const fallback = {
    tier: "基础页", status: "draft", kind: node.type || "course",
    summary: TEMPLATE_SUMMARY.test(node.summary || "") ? "" : node.summary,
    why: "", learningObjectives: [], coreTopics: node.topics || [], syllabus: [], resources: [], exercises: [], projects: [],
    completion: { basic: "", proficient: "", researchReady: "" }, sources: [],
  };
  const content = { ...fallback, ...(page || {}), completion: { ...fallback.completion, ...(page?.completion || {}) } };
  document.title = `${node.title} · 知识节点`;
  const back = document.getElementById("backToMap");
  if (back) back.href = `./index.html?node=${encodeURIComponent(node.id)}`;

  /* ---------- sections ---------- */
  const sections = [];
  const add = (id, title, html, opts = {}) => { if (html) sections.push({ id, title, html, ...opts }); };

  if (content.why) add("why", "为什么学习", `<p class="lead-p">${esc(content.why)}</p>`);
  if (content.learningObjectives.length) add("objectives", "学习目标", `<ol class="objectives">${content.learningObjectives.map((x) => `<li>${esc(x)}</li>`).join("")}</ol>`);
  const L = content.lesson;
  if (L) {
    if (L.intuition) add("intuition", "直觉", `<p class="lead-p intuition">${esc(L.intuition)}</p>`);
    if ((L.definitions || []).length) add("definitions", "正式定义", `<dl class="defs">${L.definitions.map((d) => `
      <div class="def"><dt><span class="def-term">${esc(d.term)}</span>${d.english ? `<span class="def-en">${esc(d.english)}</span>` : ""}</dt><dd><p>${esc(d.statement)}</p>${cite(d.cite)}</dd></div>`).join("")}</dl>`);
    if (L.derivation) {
      const D = L.derivation;
      add("derivation", "完整推导", `<div class="derivation"><h3>${esc(D.title)}</h3>
        <p class="claim"><span class="tag">要证明</span>${esc(D.claim)}</p>
        ${(D.assumptions || []).length ? `<p class="assume"><span class="tag">假设</span>${D.assumptions.map(esc).join("；")}</p>` : ""}
        <ol class="steps">${D.steps.map((x) => `<li>${esc(x)}</li>`).join("")}</ol>
        <p class="conclusion"><span class="tag">结论</span>${esc(D.conclusion)}</p>${cite(D.cite)}</div>`);
    }
    if (L.example) {
      const E = L.example;
      add("example", "例子", `<div class="example"><h3>${esc(E.title)}</h3><p class="claim"><span class="tag">题目</span>${esc(E.problem)}</p>
        <ol class="steps">${E.steps.map((x) => `<li>${esc(x)}</li>`).join("")}</ol>
        <p class="conclusion"><span class="tag">答案</span>${esc(E.answer)}</p><p class="check"><span class="tag">自检</span>${esc(E.check)}</p>${cite(E.cite)}</div>`);
    }
    if ((L.misconceptions || []).length) add("misconceptions", "常见误区", `<ul class="miscon">${L.misconceptions.map((m) => `
      <li><p class="wrong"><span class="tag">误区</span>${esc(m.wrong)}</p><p class="right"><span class="tag">纠正</span>${esc(m.right)}</p>${cite(m.cite)}</li>`).join("")}</ul>`);
  }
  if (content.coreTopics.length && !L) add("topics", "核心内容", `<div class="chip-row topics">${content.coreTopics.map((t, i) => `<span class="chip"><span class="mono chip-l">${String(i + 1).padStart(2, "0")}</span>${esc(t)}</span>`).join("")}</div>`);
  if ((content.syllabus || []).length) {
    add("syllabus", "章节大纲", `<p class="note">该知识领域稳定的教学核心，不复制任何一所学校的 syllabus。</p><ol class="syllabus">${content.syllabus.map((s, i) => `
      <li><span class="syl-n">${String(i + 1).padStart(2, "0")}</span><div><h3>${esc(s.title)}</h3>${(s.topics || []).map((t) => `<p>${esc(t)}</p>`).join("")}</div></li>`).join("")}</ol>`);
  }
  const paras = (text) => String(text || "").split("\n").filter((l) => l.trim()).map((l) => `<p>${esc(l)}</p>`).join("");
  const KIND_HINT = {
    expr: "写一个数或式子，如 7/6、√2/2、2^10、1−t",
    anyOf: "写一个数或式子",
    vector: "按顺序写分量，如 (1, −1, 1)",
    matrix: "按行写，如 [[1,2],[3,4]] 或 1 2; 3 4",
    set: "列出全部元素，顺序不限，如 {1, 2, 3}",
    span: "写出一组基向量，如 (1,0,1), (0,1,1)",
    text: "写出答案的关键词",
  };
  const structuredExercise = (x) => {
    const parts = (x.answers || []).map((a, i) => {
      const hint = a.hint || KIND_HINT[a.kind] || "";
      const vars = (a.vars || []).length ? `；可用变量 ${a.vars.join("、")}` : "";
      const field = a.kind === "choice"
        ? `<span class="ex-choices" role="group">${(a.options || []).map((o, j) => `<button type="button" class="ex-choice" data-choice="${j}" aria-pressed="false">${esc(o)}</button>`).join("")}</span>`
        : `<input class="ex-input" type="text" inputmode="text" autocomplete="off" spellcheck="false" data-part="${i}" placeholder="${esc(hint + vars)}" aria-label="${esc(a.label)}" />`;
      return `<div class="ex-part" data-part-row="${i}"><span class="ex-label">${esc(a.label)}</span>${field}<span class="ex-verdict" data-verdict="${i}" aria-live="polite"></span></div>`;
    }).join("");
    const code = x.code ? `<div class="ex-code">
        ${(x.code.tests || []).some((t) => !t.hidden) ? `<p class="ex-sub mono">公开用例</p><ul class="ex-tests">${x.code.tests.filter((t) => !t.hidden).map((t) => `<li><code>${esc(x.code.entry)}(${esc((t.args || []).map((a) => JSON.stringify(a)).join(", "))})</code>${"expect" in t ? ` → <code>${esc(JSON.stringify(t.expect))}</code>` : ""}${t.note ? `<span class="muted">${esc(t.note)}</span>` : ""}</li>`).join("")}</ul>` : ""}
        <p class="ex-sub mono">另有 ${(x.code.tests || []).filter((t) => t.hidden).length} 个隐藏用例${(x.code.packages || []).length ? ` · 可用 ${esc(x.code.packages.join("、"))}` : ""}</p>
        <textarea class="ex-editor" spellcheck="false" autocapitalize="off" aria-label="${esc(x.id)} 代码" data-editor>${esc(x.code.starter || "")}</textarea>
      </div>` : "";
    const rubric = (x.rubric || []).length ? `<fieldset class="ex-rubric"><legend>写完以后对照：你的解答是否做到了</legend>${x.rubric.map((r, i) => `<label><input type="checkbox" data-rubric="${i}" /><span>${esc(r)}</span></label>`).join("")}</fieldset>` : "";
    const buttons = [
      (x.answers || []).length ? `<button type="button" class="btn ex-btn is-primary" data-submit>提交答案</button>` : "",
      x.code ? `<button type="button" class="btn ex-btn is-primary" data-run>运行测试</button>` : "",
      (x.rubric || []).length && !(x.answers || []).length && !x.code ? `<button type="button" class="btn ex-btn is-primary" data-self>完成自评</button>` : "",
      `<button type="button" class="btn ex-btn" data-reveal>查看解析</button>`,
    ].join("");
    return `<article class="exercise is-judged" id="${esc(x.id)}" data-ex="${esc(x.id)}"><header><span class="ex-type">${esc(x.type)}</span><span class="ex-status" data-status></span><span class="mono ex-n">${esc(x.id)}</span></header>
      <div class="ex-stem">${paras(x.stem)}</div>
      ${parts ? `<div class="ex-parts">${parts}</div>` : ""}${code}${rubric}
      <div class="ex-actions">${buttons}</div>
      <div class="ex-out" data-out aria-live="polite"></div>
      <div class="solution" data-solution hidden><p class="ex-sub mono">解析</p>${paras(x.solution)}${x.check ? `<p class="ex-check"><span class="mono">掌握检查</span>${esc(x.check)}</p>` : ""}</div>
    </article>`;
  };
  if ((content.exercises || []).length) {
    const exercise = (x, i) => {
      if (x.stem) return structuredExercise(x);
      const raw = String(x.description || "");
      const m = /^([A-Z][A-Z0-9]*-E\d+)[｜|]\s*(?:题目[:：])?/.exec(raw);
      const label = m ? m[1] : String(i + 1).padStart(2, "0");
      const lines = (m ? raw.slice(m[0].length) : raw).split("\n");
      const solIndex = lines.findIndex((l) => /^解析[:：]/.test(l));
      const prompt = solIndex < 0 ? lines : lines.slice(0, solIndex);
      const rest = solIndex < 0 ? [] : lines.slice(solIndex);
      return `<article class="exercise" id="${esc(label)}"><header><span class="ex-type">${esc(x.type)}</span><span class="mono ex-n">${esc(label)}</span></header>
        ${prompt.map((line) => `<p>${esc(line)}</p>`).join("")}
        ${rest.length ? `<details><summary><span>先独立作答，再查看解析</span><span class="mono" aria-hidden="true">+</span></summary><div class="solution">${rest.map((line) => `<p>${esc(line)}</p>`).join("")}</div></details>` : ""}
      </article>`;
    };
    const judged = content.exercises.filter((x) => x.stem).length;
    add("exercises", "练习", `${judged ? `<div class="ex-board" data-ex-board><p><strong data-ex-done>0</strong> / ${content.exercises.length} 题已完成</p><p class="muted">计算题提交后自动判分，编程题在浏览器里运行隐藏用例，证明题对照要点自评。提交或运行一次之后才能看解析；记录只保存在这台设备的浏览器里。</p></div>` : ""}<div class="exercises">${content.exercises.map(exercise).join("")}</div>`);
  }
  if ((content.projects || []).length) add("projects", "项目", content.projects.map((p) => `<article class="project"><h3>${esc(p.title)}</h3><p>${esc(p.description)}</p>${p.deliverable ? `<p class="deliverable"><span class="mono">交付物</span>${esc(p.deliverable)}</p>` : ""}</article>`).join(""));
  if (content.completion.basic || content.completion.proficient || content.completion.researchReady) {
    add("completion", "完成标准", `<ol class="ladder">
      <li><span class="ld-k">基础完成</span><p>${esc(content.completion.basic)}</p></li>
      <li><span class="ld-k">熟练掌握</span><p>${esc(content.completion.proficient)}</p></li>
      <li><span class="ld-k">研究准备</span><p>${esc(content.completion.researchReady)}</p></li></ol>`);
  }
  if ((content.resources || []).length) {
    add("resources", "学习资源", `<ul class="refs">${content.resources.map((r) => `<li><div><strong>${esc(r.title)}</strong><small>${esc([r.type, r.author, r.institution].filter(Boolean).join(" · "))}</small></div><div class="ref-side">${r.verification ? `<span class="verify">${esc(r.verification)}</span>` : ""}${ext(r.url, "打开资源")}</div></li>`).join("")}</ul>`);
  }

  const dims = { theoryDepth: "理论深度", practiceIntensity: "实践强度", mathRequirement: "数学要求", programmingIntensity: "编程强度", resourceCompleteness: "资源完整度" };
  const courseCard = (c) => {
    const hours = c.workload?.estimatedHours;
    const official = safeUrl(c.officialUrl);
    return `<article class="course"><header><p class="eyebrow mono">课程实现 · ${esc(c.verification)}</p><h3>${esc(c.institution)} <span class="mono">${esc(c.courseCode)}</span></h3><p class="course-title">${esc(c.title)}</p></header>
      <dl class="course-meta"><div><dt>年份</dt><dd>${esc(c.academicYear)}</dd></div><div><dt>语言</dt><dd>${esc(c.language)}</dd></div><div><dt>状态</dt><dd><span class="sr-only">${esc(c.status)}</span>${esc(STATUS[c.status] || c.status)}</dd></div><div><dt>总投入</dt><dd>${hours ? `${esc(hours.min)}–${esc(hours.max)} 小时` : "待核验"}</dd></div></dl>
      <div class="dims">${Object.entries(dims).map(([k, label]) => { const v = Math.max(1, Math.min(5, Number(c.dimensions?.[k]) || 1)); return `<div class="dim"><span>${label}</span><span class="pips" role="img" aria-label="${v}/5">${[1, 2, 3, 4, 5].map((i) => `<i class="${i <= v ? "on" : ""}"></i>`).join("")}</span></div>`; }).join("")}</div>
      ${(c.features || []).length ? `<div class="chip-row">${c.features.map((x) => `<span class="chip">${esc(x)}</span>`).join("")}</div>` : ""}
      ${official ? `<a class="ext" href="${esc(official)}" target="_blank" rel="noopener noreferrer">官方课程页</a>` : `<span class="muted">官方链接待核验</span>`}
    </article>`;
  };
  add("courses", "课程实现", `<p class="note">课程实现与知识节点分开记录；各维度描述课程取向，不汇总为总分或排名。</p>${courses.length ? `<div class="courses">${courses.map(courseCard).join("")}</div>` : `<div class="empty"><strong>还没有整理好的课程实现</strong><p>知识标准仍可以独立学习；课程候选会在一手来源核验后加入。</p></div>`}`, { always: true });

  const expCard = (x) => `<article class="exp"><header><span class="subjective">社区经验 · 主观</span><span class="mono">${esc(x.sourceType)} · ${esc(x.verification)}</span></header>
    ${x.workloadHours == null ? "" : `<p class="exp-hours"><b class="display">${esc(x.workloadHours)}</b> 小时 <span>（作者自述的投入）</span></p>`}
    ${x.hardestParts?.length ? `<h4>常见难点</h4>${list(x.hardestParts)}` : ""}
    ${x.recommendedPreparation?.length ? `<h4>建议前置</h4>${list(x.recommendedPreparation)}` : ""}
    ${x.mostValuableParts?.length ? `<h4>最有价值的部分</h4>${list(x.mostValuableParts)}` : ""}
    ${x.advice?.length ? `<h4>学习建议</h4>${list(x.advice)}` : ""}
    <p class="exp-src">来源：${ext(x.source?.url, x.source?.title || "未注明", "ext-inline") || esc(x.source?.title || "未注明")}</p></article>`;
  add("experiences", "学习经验", `<p class="note">以下内容是主观经验，不属于官方课程事实，也不会进入 canonical syllabus。</p>${experiences.length ? experiences.map(expCard).join("") : `<div class="empty"><strong>还没有学习经验</strong><p>这里不会用未经标注的主观评价填充课程信息。</p></div>`}`, { always: true });

  if ((content.sources || []).length) {
    add("sources", "参考来源", `<ul class="refs">${content.sources.map((s) => `<li${s.id ? ` id="src-${esc(s.id)}"` : ""}><div><strong>${esc(s.title)}</strong><small>${esc([s.sourceType, s.institution].filter(Boolean).join(" · "))}</small></div><div class="ref-side"><span class="verify">${esc(s.verification || "待核验")}${s.checkedAt ? ` · ${esc(s.checkedAt)}` : ""}</span>${ext(s.url, "核对来源")}</div></li>`).join("")}</ul>`);
  }

  /* ---------- page ---------- */
  const prereqs = relationNodes(node.prerequisites);
  const recommended = relationNodes(node.recommended);
  const tierLabel = page ? content.tier : "基础页";
  const statusLabel = STATUS[content.status] || content.status;
  const missing = prereqs.filter((n) => !mastered.has(String(n.id)));
  const readiness = prereqs.length ? `<aside class="kn-ready${missing.length ? "" : " is-ready"}" data-ready>
      <p class="kr-k mono">${missing.length ? "开始之前" : "可以开始"}</p>
      <p>${missing.length ? `这一页默认你已经会 ${prereqs.length} 个必要前置。下面 ${missing.length} 个你还没有标记为已掌握，没把握的话先回去看：` : `${prereqs.length} 个必要前置你都已标记为已掌握，可以直接开始。`}</p>
      ${missing.length ? `<div class="pos-list">${missing.map(nodeChip).join("")}</div>` : ""}
    </aside>` : "";
  const masteryButton = `<button class="btn mastery-btn" type="button" data-mastery aria-pressed="${mastered.has(String(node.id))}">${mastered.has(String(node.id)) ? "✓ 已掌握" : "标记为已掌握"}</button>`;
  const basicNotice = page ? "" : `<aside class="unwritten"><div class="uw-mark" aria-hidden="true">…</div><div><h2>这一页还没有正文</h2><p>该节点已经拥有可访问页面，但目前只使用图谱元数据生成：核心内容、前置与后续都来自 <code>catalog.json</code>。正文会按<a href="https://github.com/RanchoTao/Math-CS-AI/blob/main/docs/CONTENT_STANDARD.md">内容标准</a>撰写、核验后升级为标准页。</p></div></aside>`;

  root.innerHTML = `
  <article class="kn" data-d="${esc(node.domain)}">
    <header class="kn-hero">
      <p class="kn-eyebrow"><span class="kn-dom"><i class="dot ${esc(node.domain)}"></i>${esc(DOMAIN[node.domain] || "跨学科")}</span><span class="mono">L${stage} · ${esc(STAGES[stage] || "")}</span><span>${esc(TYPE[content.kind] || TYPE[node.type] || "知识节点")}</span><span>${esc(cluster?.title || "")}</span></p>
      <h1>${esc(node.title)}</h1>
      ${content.summary ? `<p class="kn-summary">${esc(content.summary)}</p>` : ""}
      <dl class="kn-meta">
        <div><dt>页面</dt><dd><span class="tier ${page ? "is-written" : ""}">${esc(tierLabel)}</span></dd></div>
        <div><dt>状态</dt><dd><strong>${esc(statusLabel)}</strong><span class="meta-sub mono">${esc(content.status)}</span></dd></div>
        <div><dt>必要前置</dt><dd><strong class="display">${prereqs.length}</strong></dd></div>
        <div><dt>直接后续</dt><dd><strong class="display">${nextNodes.length}</strong></dd></div>
      </dl>
      <div class="kn-actions">${masteryButton}<span class="muted">进度只保存在这台设备的浏览器里，和地图的“我的进度”同步。</span></div>
    </header>

    ${pathBand()}

    <section class="kn-position" aria-label="在地图中的位置">
      <div class="pos-col"><h2>必要前置 <span class="mono">${prereqs.length}</span></h2>${prereqs.length ? `<div class="pos-list">${prereqs.map(nodeChip).join("")}</div>` : `<p class="muted">无，可以直接开始</p>`}${recommended.length ? `<h2 class="pos-sub">推荐关联</h2><div class="pos-list">${recommended.map(nodeChip).join("")}</div>` : ""}</div>
      <div class="pos-here" aria-hidden="true"><span class="pos-arrow">→</span><span class="pos-node">${esc(node.title)}</span><span class="pos-arrow">→</span></div>
      <div class="pos-col"><h2>可继续进入 <span class="mono">${nextNodes.length}</span></h2>${nextNodes.length ? `<div class="pos-list">${nextNodes.slice(0, 10).map(nodeChip).join("")}</div>${nextNodes.length > 10 ? `<details class="pos-more"><summary>展开其余 ${nextNodes.length - 10} 个</summary><div class="pos-list">${nextNodes.slice(10).map(nodeChip).join("")}</div></details>` : ""}` : `<p class="muted">当前地图上的终点</p>`}</div>
    </section>

    ${readiness}
    ${basicNotice}

    <div class="kn-body">
      <nav class="toc" aria-label="本页目录"><p class="eyebrow mono">本页</p><ol>${sections.map((s) => `<li><a href="#${s.id}" data-toc="${s.id}">${esc(s.title)}</a></li>`).join("")}</ol></nav>
      <div class="kn-main">${sections.map((s, i) => `<section class="kn-sec" id="${s.id}"><h2><span class="mono sec-n">${String(i + 1).padStart(2, "0")}</span>${esc(s.title)}</h2>${s.html}</section>`).join("")}${pager()}</div>
    </div>
  </article>`;

  /* ---------- progressive enhancements (browser only) ---------- */
  if (typeof document.querySelectorAll !== "function") return;
  if (window.AtlasPractice && page) window.AtlasPractice.mount(root, page.slug, (content.exercises || []).filter((x) => x.stem));
  const steps = document.querySelector(".kp-steps");
  const here = steps?.querySelector(".is-here");
  if (steps && here && steps.scrollWidth > steps.clientWidth) steps.scrollLeft = here.offsetLeft - (steps.clientWidth - here.offsetWidth) / 2;
  document.querySelector("[data-mastery]")?.addEventListener("click", (e) => {
    const id = String(node.id);
    if (mastered.has(id)) mastered.delete(id); else mastered.add(id);
    saveMastery();
    const on = mastered.has(id);
    e.currentTarget.setAttribute("aria-pressed", String(on));
    e.currentTarget.textContent = on ? "✓ 已掌握" : "标记为已掌握";
    document.querySelector(`[data-step="${CSS.escape(id)}"]`)?.classList.toggle("is-done", on);
    const count = document.querySelector("[data-path-count]");
    if (count && route) count.textContent = `第 ${at + 1} / ${route.steps.length} 步 · 已掌握 ${route.steps.filter((n) => mastered.has(String(n.id))).length}`;
  });
  const bar = document.getElementById("readProgress");
  const onScroll = () => {
    const h = document.documentElement.scrollHeight - innerHeight;
    if (bar) bar.style.transform = `scaleX(${h > 0 ? Math.min(1, scrollY / h) : 0})`;
  };
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  if (typeof IntersectionObserver === "function") {
    const links = new Map([...document.querySelectorAll("[data-toc]")].map((a) => [a.dataset.toc, a]));
    const io = new IntersectionObserver((entries) => {
      for (const e of entries) if (e.isIntersecting) { links.forEach((a) => a.classList.remove("is-active")); links.get(e.target.id)?.classList.add("is-active"); }
    }, { rootMargin: "-30% 0px -60% 0px" });
    document.querySelectorAll(".kn-sec").forEach((s) => io.observe(s));
    const reveal = new IntersectionObserver((entries) => { for (const e of entries) if (e.isIntersecting) { e.target.classList.add("is-in"); reveal.unobserve(e.target); } }, { rootMargin: "0px 0px -8% 0px" });
    document.querySelectorAll(".kn-sec, .kn-position, .unwritten").forEach((s) => { s.classList.add("will-reveal"); reveal.observe(s); });
  }
})().catch((err) => {
  console.error(err);
  const root = document.getElementById("knowledgePage");
  if (root) root.innerHTML = `<section class="kn-missing"><h1 class="display">知识页面加载失败</h1><p>${String(err.message || err).replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" })[c])}</p></section>`;
});
