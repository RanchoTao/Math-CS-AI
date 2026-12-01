/* ==========================================================================
   Practice: answer boxes, in-browser Python tests, rubric self-checks and a
   per-device record of what has been solved.
   Depends on assets/judge.js (window.AtlasJudge). Classic script.
   ========================================================================== */
(function () {
  "use strict";
  const KEY = "atlas.practice.v1";
  const RUN_TIMEOUT_MS = 20000;
  const store = {
    all() { try { return JSON.parse(localStorage.getItem(KEY) || "{}"); } catch { return {}; } },
    get(k) { return this.all()[k] || {}; },
    put(k, patch) {
      try {
        const all = this.all();
        all[k] = { ...(all[k] || {}), ...patch, t: Date.now() };
        localStorage.setItem(KEY, JSON.stringify(all));
      } catch { /* storage unavailable: practice still works for this visit */ }
    },
  };
  const STATUS = { pass: "已通过", partial: "部分正确", fail: "未通过", self: "已自评", viewed: "看过解析" };
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

  /* ---------- Python worker, created on first use ---------- */
  let worker = null, harness = null, seq = 0;
  const pending = new Map();
  function getWorker() {
    if (worker) return worker;
    const local = /[?&]pyodide=local\b/.test(location.search) ? "?local" : "";
    worker = new Worker(`./assets/pyworker.js${local}`);
    worker.onmessage = (e) => { const p = pending.get(e.data.id); if (p) p(e.data); };
    worker.onerror = (e) => { for (const [, p] of pending) p({ phase: "error", error: e.message || "运行环境加载失败" }); pending.clear(); worker = null; };
    return worker;
  }
  async function runPython(code, spec, onPhase) {
    if (!harness) harness = await fetch("./assets/judge_harness.py").then((r) => r.text());
    const id = ++seq;
    return new Promise((resolve) => {
      const w = getWorker();
      const timer = setTimeout(() => {
        pending.delete(id); w.terminate(); worker = null;
        resolve({ phase: "error", error: `运行超过 ${RUN_TIMEOUT_MS / 1000} 秒，已停止。检查是否有死循环。` });
      }, RUN_TIMEOUT_MS);
      pending.set(id, (msg) => {
        if (msg.phase === "loading" || msg.phase === "running") { onPhase(msg.phase); return; }
        clearTimeout(timer); pending.delete(id); resolve(msg);
      });
      w.postMessage({ id, code, entry: spec.entry, tests: spec.tests, packages: spec.packages || [], harness });
    });
  }

  /* ---------- one exercise ---------- */
  function mountOne(el, slug, x, refreshBoard) {
    const k = `${slug}/${x.id}`;
    const saved = store.get(k);
    const statusEl = el.querySelector("[data-status]");
    const out = el.querySelector("[data-out]");
    const sol = el.querySelector("[data-solution]");
    const setStatus = (s) => {
      el.dataset.state = s || "";
      statusEl.textContent = s ? STATUS[s] : "";
      statusEl.className = `ex-status${s ? ` is-${s}` : ""}`;
    };
    const reveal = () => { sol.hidden = false; el.querySelector("[data-reveal]").textContent = "解析已展开"; };
    const better = (prev, next) => {
      const rank = { pass: 4, self: 3, partial: 2, fail: 1, viewed: 0 };
      return (rank[next] ?? -1) >= (rank[prev] ?? -1) ? next : prev;
    };
    const record = (s, extra = {}) => {
      const now = store.get(k);
      const st = better(now.s, s);
      store.put(k, { s: st, ...extra });
      setStatus(st); refreshBoard();
    };

    // restore
    setStatus(saved.s);
    if (saved.s && saved.s !== "fail") reveal();
    const inputs = [...el.querySelectorAll("[data-part]")];
    (saved.a || []).forEach((v, i) => { if (inputs[i] && typeof v === "string") inputs[i].value = v; });
    const editor = el.querySelector("[data-editor]");
    if (editor && typeof saved.code === "string") editor.value = saved.code;

    // choice buttons behave as radio (one key) or checkboxes (several keys)
    (x.answers || []).forEach((a, i) => {
      if (a.kind !== "choice") return;
      const row = el.querySelector(`[data-part-row="${i}"]`);
      const multi = (a.answer || []).length > 1;
      row.querySelectorAll("[data-choice]").forEach((b) => b.addEventListener("click", () => {
        if (!multi) row.querySelectorAll("[data-choice]").forEach((o) => o.setAttribute("aria-pressed", String(o === b)));
        else b.setAttribute("aria-pressed", String(b.getAttribute("aria-pressed") !== "true"));
      }));
      const pick = (saved.a || [])[i];
      if (Array.isArray(pick)) row.querySelectorAll("[data-choice]").forEach((o) => o.setAttribute("aria-pressed", String(pick.includes(Number(o.dataset.choice)))));
    });

    const readParts = () => (x.answers || []).map((a, i) => {
      if (a.kind === "choice") return [...el.querySelectorAll(`[data-part-row="${i}"] [data-choice][aria-pressed="true"]`)].map((b) => Number(b.dataset.choice));
      return el.querySelector(`[data-part="${i}"]`).value;
    });

    el.querySelector("[data-submit]")?.addEventListener("click", () => {
      const values = readParts();
      let right = 0;
      (x.answers || []).forEach((a, i) => {
        const r = window.AtlasJudge.judge(a, values[i]);
        const v = el.querySelector(`[data-verdict="${i}"]`);
        v.textContent = r.ok ? "✓" : `✗ ${r.msg}`;
        v.className = `ex-verdict ${r.ok ? "is-ok" : "is-bad"}`;
        if (r.ok) right++;
      });
      const n = (x.answers || []).length;
      const rubricDone = !(x.rubric || []).length || [...el.querySelectorAll("[data-rubric]")].every((c) => c.checked);
      const s = right === n ? (rubricDone ? "pass" : "partial") : right ? "partial" : "fail";
      out.innerHTML = right === n
        ? (rubricDone ? `<p class="is-ok">全部正确。</p>` : `<p>计算部分全部正确，还需要对照下面的要点完成自评。</p>`)
        : `<p class="is-bad">${n} 处里对了 ${right} 处。可以改了再交，也可以先看解析。</p>`;
      record(s, { a: values, auto: right === n });
      reveal();
    });

    el.querySelector("[data-run]")?.addEventListener("click", async (e) => {
      const btn = e.currentTarget;
      const code = editor.value;
      store.put(k, { code });
      btn.disabled = true;
      out.innerHTML = `<p class="muted">正在准备 Python 运行环境……第一次大约需要十几秒。</p>`;
      const res = await runPython(code, x.code, (phase) => {
        out.innerHTML = `<p class="muted">${phase === "loading" ? "正在下载 Python 运行环境（只在第一次需要）……" : "正在运行用例……"}</p>`;
      });
      btn.disabled = false;
      if (res.phase === "error") { out.innerHTML = `<p class="is-bad">运行出错</p><pre class="ex-log">${esc(res.error)}</pre>`; record("fail", { code }); return; }
      const tests = x.code.tests;
      const passed = res.results.filter((r) => r.ok).length;
      const rows = res.results.map((r, i) => {
        const t = tests[i] || {};
        const head = t.hidden ? `隐藏用例 ${i + 1}` : `用例 ${i + 1}`;
        const detail = r.ok ? "" : (r.msg ? ` · ${esc(r.msg)}` : t.hidden ? "" : ` · 你的输出 <code>${esc(r.got)}</code>`);
        return `<li class="${r.ok ? "is-ok" : "is-bad"}">${r.ok ? "✓" : "✗"} ${head}${detail}</li>`;
      }).join("");
      const rubricDone = !(x.rubric || []).length || [...el.querySelectorAll("[data-rubric]")].every((c) => c.checked);
      out.innerHTML = `<p class="${passed === tests.length ? "is-ok" : "is-bad"}">通过 ${passed} / ${tests.length} 个用例${passed === tests.length && !rubricDone ? "；还需要对照要点完成自评" : ""}</p><ul class="ex-results">${rows}</ul>${res.stdout ? `<p class="ex-sub mono">输出</p><pre class="ex-log">${esc(res.stdout)}</pre>` : ""}`;
      record(passed === tests.length ? (rubricDone ? "pass" : "partial") : passed ? "partial" : "fail", { code, auto: passed === tests.length });
      reveal();
    });

    if (editor) {
      editor.addEventListener("keydown", (e) => {
        if (e.key === "Tab" && !e.shiftKey) {
          e.preventDefault();
          const { selectionStart: a, selectionEnd: b, value } = editor;
          editor.value = value.slice(0, a) + "    " + value.slice(b);
          editor.selectionStart = editor.selectionEnd = a + 4;
        }
      });
      let t;
      editor.addEventListener("input", () => { clearTimeout(t); t = setTimeout(() => store.put(k, { code: editor.value }), 400); });
    }

    const boxes = [...el.querySelectorAll("[data-rubric]")];
    (saved.r || []).forEach((on, i) => { if (boxes[i]) boxes[i].checked = !!on; });
    boxes.forEach((c) => c.addEventListener("change", () => {
      const ticks = boxes.map((b) => b.checked);
      store.put(k, { r: ticks });
      const hasAuto = (x.answers || []).length || x.code;
      if (hasAuto && store.get(k).auto && ticks.every(Boolean)) { record("pass"); out.innerHTML = `<p class="is-ok">全部完成。</p>`; }
    }));

    el.querySelector("[data-self]")?.addEventListener("click", () => {
      const boxes = [...el.querySelectorAll("[data-rubric]")];
      const ok = boxes.filter((c) => c.checked).length;
      if (ok < boxes.length) {
        out.innerHTML = `<p>勾选了 ${ok} / ${boxes.length} 条。没做到的那几条，先看解析再补上。</p>`;
        record(ok ? "partial" : "fail");
      } else { out.innerHTML = `<p class="is-ok">自评完成。建议再读一遍解析，确认你的论证和要点一一对应。</p>`; record("self"); }
      reveal();
    });

    el.querySelector("[data-reveal]")?.addEventListener("click", () => {
      if (sol.hidden && !store.get(k).s && !confirm("还没有作答。确定直接看解析吗？这道题会记为“看过解析”。")) return;
      if (!store.get(k).s) record("viewed");
      reveal();
    });
  }

  function mount(root, slug, exercises) {
    const board = root.querySelector("[data-ex-done]");
    const refreshBoard = () => {
      if (!board) return;
      const all = store.all();
      board.textContent = exercises.filter((x) => ["pass", "self"].includes(all[`${slug}/${x.id}`]?.s)).length;
    };
    for (const x of exercises) {
      const el = root.querySelector(`[data-ex="${CSS.escape(x.id)}"]`);
      if (el) mountOne(el, slug, x, refreshBoard);
    }
    refreshBoard();
  }

  window.AtlasPractice = { mount, store };
})();
