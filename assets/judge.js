/* ==========================================================================
   Answer judge for knowledge-page exercises.
   Classic script: in the browser it sets window.AtlasJudge; under Node it is
   loaded through vm by the validator, so the same code checks the answer keys
   that later checks the learners' answers.
   ========================================================================== */
(function (global) {
  "use strict";

  /* ---------- complex numbers (real answers are complex with im = 0) ---------- */
  const C = (re, im = 0) => ({ re, im });
  const add = (a, b) => C(a.re + b.re, a.im + b.im);
  const sub = (a, b) => C(a.re - b.re, a.im - b.im);
  const mul = (a, b) => C(a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re);
  const div = (a, b) => {
    const d = b.re * b.re + b.im * b.im;
    if (d === 0) throw new Error("除以零");
    return C((a.re * b.re + a.im * b.im) / d, (a.im * b.re - a.re * b.im) / d);
  };
  const abs = (a) => Math.hypot(a.re, a.im);
  const isReal = (a) => Math.abs(a.im) <= 1e-12 * Math.max(1, Math.abs(a.re));
  const cexp = (a) => C(Math.exp(a.re) * Math.cos(a.im), Math.exp(a.re) * Math.sin(a.im));
  const clog = (a) => { if (abs(a) === 0) throw new Error("对零取对数"); return C(Math.log(abs(a)), Math.atan2(a.im, a.re)); };
  const pow = (a, b) => {
    if (isReal(b) && Number.isInteger(b.re) && Math.abs(b.re) <= 64) {
      let r = C(1), base = a, n = Math.abs(b.re);
      while (n) { if (n & 1) r = mul(r, base); base = mul(base, base); n >>= 1; }
      return b.re < 0 ? div(C(1), r) : r;
    }
    if (isReal(a) && isReal(b) && a.re >= 0) return C(Math.pow(a.re, b.re));
    if (abs(a) === 0) return C(0);
    return cexp(mul(b, clog(a)));
  };
  const csqrt = (a) => (isReal(a) && a.re >= 0 ? C(Math.sqrt(a.re)) : pow(a, C(0.5)));
  const realFn = (f, name) => (a) => { if (!isReal(a)) throw new Error(`${name} 只接受实数`); return C(f(a.re)); };
  const FUNCS = {
    sqrt: csqrt, exp: cexp, ln: clog, log: clog,
    sin: realFn(Math.sin, "sin"), cos: realFn(Math.cos, "cos"), tan: realFn(Math.tan, "tan"),
    arcsin: realFn(Math.asin, "arcsin"), arccos: realFn(Math.acos, "arccos"), arctan: realFn(Math.atan, "arctan"),
    abs: (a) => C(abs(a)), floor: realFn(Math.floor, "floor"), ceil: realFn(Math.ceil, "ceil"),
  };
  const CONSTS = { pi: C(Math.PI), e: C(Math.E), i: C(0, 1), inf: C(Infinity) };

  /* ---------- normalising what people actually type ---------- */
  const SUP = { "⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9", "⁻": "-" };
  const SUB = { "₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4", "₅": "5", "₆": "6", "₇": "7", "₈": "8", "₉": "9" };
  function normalize(s) {
    return String(s ?? "")
      .replace(/[（]/g, "(").replace(/[）]/g, ")").replace(/[，、]/g, ",").replace(/[；]/g, ";")
      .replace(/[【［]/g, "[").replace(/[】］]/g, "]").replace(/[｛]/g, "{").replace(/[｝]/g, "}")
      .replace(/[−–—]/g, "-").replace(/[×·⋅∗]/g, "*").replace(/[÷／]/g, "/").replace(/＋/g, "+").replace(/＝/g, "=").replace(/π/g, "pi").replace(/∞/g, "inf")
      .replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+/g, (m) => "^(" + [...m].map((c) => SUP[c]).join("") + ")")
      .replace(/[₀-₉]/g, (c) => SUB[c])
      .replace(/√/g, "sqrt")
      .replace(/\*\*/g, "^")
      .replace(/\s+/g, " ")
      .trim();
  }

  /* ---------- expression parser (recursive descent, implicit multiplication) ---------- */
  function tokenize(src) {
    const out = [];
    let i = 0;
    while (i < src.length) {
      const c = src[i];
      if (c === " ") { i++; continue; }
      if (/[0-9.]/.test(c)) {
        const m = /^(\d+\.?\d*|\.\d+)(e[+-]?\d+)?/i.exec(src.slice(i));
        if (!m) throw new Error(`无法识别“${c}”`);
        out.push({ t: "num", v: parseFloat(m[0]) }); i += m[0].length; continue;
      }
      if (/[A-Za-z_]/.test(c)) {
        const m = /^[A-Za-z_]+/.exec(src.slice(i));
        out.push({ t: "id", v: m[0] }); i += m[0].length; continue;
      }
      if ("+-*/^(),".includes(c)) { out.push({ t: c }); i++; continue; }
      throw new Error(`无法识别符号“${c}”`);
    }
    return out;
  }

  function parseExpr(text, vars = []) {
    const toks = tokenize(normalize(text));
    let p = 0;
    const peek = () => toks[p];
    const eat = (t) => { if (peek()?.t !== t) throw new Error(`缺少“${t}”`); p++; };
    const startsAtom = (tk) => tk && (tk.t === "num" || tk.t === "id" || tk.t === "(");
    // grammar: sum := term (('+'|'-') term)* ; term := unary (('*'|'/'| implicit) unary)* ;
    // unary := '-' unary | power ; power := atom ('^' unary)?
    function sum() {
      let a = term();
      while (peek()?.t === "+" || peek()?.t === "-") { const op = toks[p++].t; const b = term(); const l = a; a = op === "+" ? (env) => add(l(env), b(env)) : (env) => sub(l(env), b(env)); }
      return a;
    }
    function term() {
      let a = unary();
      for (;;) {
        const tk = peek();
        if (tk?.t === "*" || tk?.t === "/") { p++; const b = unary(); const l = a; a = tk.t === "*" ? (env) => mul(l(env), b(env)) : (env) => div(l(env), b(env)); }
        else if (startsAtom(tk)) { const b = power(); const l = a; a = (env) => mul(l(env), b(env)); }
        else return a;
      }
    }
    function unary() {
      if (peek()?.t === "-") { p++; const a = unary(); return (env) => sub(C(0), a(env)); }
      if (peek()?.t === "+") { p++; return unary(); }
      return power();
    }
    function power() {
      const a = atom();
      if (peek()?.t === "^") { p++; const b = unary(); return (env) => pow(a(env), b(env)); }
      return a;
    }
    function atom() {
      const tk = toks[p++];
      if (!tk) throw new Error("表达式不完整");
      if (tk.t === "num") { const v = C(tk.v); return () => v; }
      if (tk.t === "(") { const a = sum(); eat(")"); return a; }
      if (tk.t === "id") {
        const name = tk.v;
        if (vars.includes(name)) return (env) => env[name];
        const fn = FUNCS[name.toLowerCase()];
        if (fn) {
          if (peek()?.t === "(") { p++; const a = sum(); eat(")"); return (env) => fn(a(env)); }
          const a = power(); return (env) => fn(a(env)); // sqrt2, sqrt 3
        }
        const k = CONSTS[name.toLowerCase()];
        if (k) return () => k;
        // a run of single-letter variables written together, e.g. "ab" for a·b
        if ([...name].every((ch) => vars.includes(ch))) return (env) => [...name].reduce((acc, ch) => mul(acc, env[ch]), C(1));
        throw new Error(`不认识“${name}”${vars.length ? `（可用的变量：${vars.join("、")}）` : ""}`);
      }
      throw new Error(`这里不应出现“${tk.t}”`);
    }
    const f = sum();
    if (p !== toks.length) throw new Error(`多余的“${toks[p].t === "num" ? toks[p].v : toks[p].v || toks[p].t}”`);
    return f;
  }

  /* ---------- structured values: vectors, matrices, sets ---------- */
  // Split on top-level commas (or semicolons), ignoring nested brackets.
  function splitTop(s, seps) {
    const parts = []; let depth = 0, cur = "";
    for (const ch of s) {
      if ("([{".includes(ch)) depth++;
      if (")]}".includes(ch)) depth--;
      if (depth === 0 && seps.includes(ch)) { parts.push(cur); cur = ""; } else cur += ch;
    }
    parts.push(cur);
    return parts.map((x) => x.trim()).filter((x) => x !== "");
  }
  const stripOuter = (s, open, close) => {
    s = s.trim();
    if (open.includes(s[0]) && close.includes(s[s.length - 1])) {
      let depth = 0;
      for (let i = 0; i < s.length; i++) {
        if ("([{".includes(s[i])) depth++;
        if (")]}".includes(s[i])) depth--;
        if (depth === 0 && i < s.length - 1) return s; // outer pair closes early: "(a)(b)"
      }
      return s.slice(1, -1).trim();
    }
    return s;
  };
  const stripTranspose = (s) => s.replace(/\s*\^\s*\(?\s*[Tt]\s*\)?\s*$/, "").replace(/ᵀ$/, "");
  function parseVector(text) {
    const s = stripOuter(stripTranspose(normalize(text)), "([", ")]");
    const parts = splitTop(s, s.includes(",") ? "," : " ");
    if (!parts.length) throw new Error("没有读到任何分量");
    return parts;
  }
  function parseMatrix(text) {
    const s0 = normalize(text);
    let rows;
    if (/^\[\s*\[/.test(s0)) rows = splitTop(stripOuter(s0, "[", "]"), ",").map((r) => parseVector(r));
    else rows = splitTop(stripOuter(s0, "[", "]"), ";").map((r) => parseVector(r));
    if (!rows.length) throw new Error("没有读到任何行");
    if (rows.some((r) => r.length !== rows[0].length)) throw new Error("各行长度不一致");
    return rows;
  }
  const parseSet = (text) => {
    const s = stripOuter(normalize(text), "{([", "})]");
    return s === "" || s === "∅" ? [] : splitTop(s, ",");
  };
  function parseVectorList(text) {
    // "(1,0,1),(0,1,1)" or "span{(1,0,1),(0,1,1)}" or one vector per line
    let s = normalize(text).replace(/^span\s*/i, "");
    s = stripOuter(s, "{", "}");
    const parts = /\n/.test(String(text)) ? String(text).split(/\n+/).map(normalize).filter(Boolean) : splitTop(s, ",;");
    if (parts.every((x) => /^[([]/.test(x))) return parts.map(parseVector);
    return [parseVector(s)];
  }

  /* ---------- numeric comparison ---------- */
  function close(a, b, spec) {
    if (!Number.isFinite(a.re) || !Number.isFinite(b.re)) return a.re === b.re && a.im === b.im;
    const tol = spec.tol != null ? spec.tol : 0;
    const rtol = spec.rtol != null ? spec.rtol : spec.tol != null ? 0 : 1e-6;
    return abs(sub(a, b)) <= tol + rtol * Math.max(1, abs(b));
  }
  // Evaluate an expression string at a set of variable assignments.
  function samples(vars) {
    if (!vars.length) return [{}];
    const pts = [];
    let seed = 7;
    const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647) * 3 - 1.4; // deterministic, avoids 0 and ±1
    for (let k = 0; k < 6; k++) { const env = {}; for (const v of vars) env[v] = C(rnd()); pts.push(env); }
    return pts;
  }
  function sameExpr(userText, keyText, spec) {
    const vars = spec.vars || [];
    const u = parseExpr(userText, vars), k = parseExpr(keyText, vars);
    for (const env of samples(vars)) {
      let kv, uv;
      try { kv = k(env); } catch { continue; } // key undefined here: skip the sample
      uv = u(env);
      if (!close(uv, kv, spec)) return false;
    }
    return true;
  }
  const evalConst = (text) => parseExpr(text)({});

  /* ---------- linear algebra helpers for span answers ---------- */
  function rank(rows, eps = 1e-9) {
    const m = rows.map((r) => r.slice());
    let rk = 0;
    const nCols = m[0]?.length || 0;
    for (let c = 0; c < nCols && rk < m.length; c++) {
      let piv = rk;
      for (let r = rk + 1; r < m.length; r++) if (Math.abs(m[r][c]) > Math.abs(m[piv][c])) piv = r;
      if (Math.abs(m[piv][c]) <= eps) continue;
      [m[rk], m[piv]] = [m[piv], m[rk]];
      for (let r = 0; r < m.length; r++) if (r !== rk) {
        const f = m[r][c] / m[rk][c];
        for (let j = c; j < nCols; j++) m[r][j] -= f * m[rk][j];
      }
      rk++;
    }
    return rk;
  }
  const realVec = (parts) => parts.map((x) => { const v = evalConst(x); if (!isReal(v)) throw new Error("这里只接受实数分量"); return v.re; });

  /* ---------- the judge ---------- */
  const RESULT = (ok, msg) => ({ ok, msg });
  function judge(spec, input) {
    const text = String(input ?? "").trim();
    if (!text && spec.kind !== "choice") return RESULT(false, "还没有填写答案");
    try {
      switch (spec.kind) {
        case "expr":
          return sameExpr(text, String(spec.answer), spec) ? RESULT(true, "正确") : RESULT(false, "数值不对");
        case "anyOf": {
          const ok = spec.answer.some((a) => { try { return sameExpr(text, String(a), spec); } catch { return false; } });
          return ok ? RESULT(true, "正确") : RESULT(false, "数值不对");
        }
        case "vector": {
          const u = parseVector(text), k = spec.answer.map(String);
          if (u.length !== k.length) return RESULT(false, `应有 ${k.length} 个分量，你写了 ${u.length} 个`);
          if (spec.upToScale) {
            const uv = realVec(u), kv = realVec(k);
            return rank([uv, kv]) === 1 && uv.some((x) => Math.abs(x) > 1e-12) ? RESULT(true, "正确") : RESULT(false, "方向不对");
          }
          const bad = u.findIndex((x, i) => !sameExpr(x, k[i], spec));
          return bad < 0 ? RESULT(true, "正确") : RESULT(false, `第 ${bad + 1} 个分量不对`);
        }
        case "matrix": {
          const u = parseMatrix(text), k = spec.answer.map((r) => r.map(String));
          if (u.length !== k.length || u[0].length !== k[0].length) return RESULT(false, `应是 ${k.length}×${k[0].length} 矩阵，你写的是 ${u.length}×${u[0].length}`);
          for (let r = 0; r < k.length; r++) for (let c = 0; c < k[0].length; c++)
            if (!sameExpr(u[r][c], k[r][c], spec)) return RESULT(false, `第 ${r + 1} 行第 ${c + 1} 列不对`);
          return RESULT(true, "正确");
        }
        case "set": {
          const u = parseSet(text), k = spec.answer.map(String);
          if (u.length !== k.length) return RESULT(false, `应有 ${k.length} 个元素，你写了 ${u.length} 个`);
          const used = new Set();
          for (const x of u) {
            const j = k.findIndex((y, idx) => !used.has(idx) && (() => { try { return sameExpr(x, y, spec); } catch { return false; } })());
            if (j < 0) return RESULT(false, `“${x}”不在答案里`);
            used.add(j);
          }
          return RESULT(true, "正确");
        }
        case "span": {
          const key = spec.answer.map((v) => realVec(v.map(String)));
          const dim = rank(key), n = key[0].length;
          let u = parseVectorList(text).map(realVec);
          if (u.some((v) => v.length !== n)) return RESULT(false, `每个向量应有 ${n} 个分量`);
          if (spec.basis !== false && u.length !== dim) return RESULT(false, `一组基应有 ${dim} 个向量，你写了 ${u.length} 个`);
          if (rank(u) !== u.length && spec.basis !== false) return RESULT(false, "这些向量线性相关，不是一组基");
          return rank([...key, ...u]) === dim && rank(u) === dim ? RESULT(true, "正确") : RESULT(false, "张成的子空间不对");
        }
        case "choice": {
          const picked = [...(Array.isArray(input) ? input : [input])].filter((x) => x !== null && x !== undefined && x !== "").map(Number).sort();
          if (!picked.length) return RESULT(false, "还没有选择");
          const key = [...spec.answer].map(Number).sort();
          return picked.length === key.length && picked.every((x, i) => x === key[i]) ? RESULT(true, "正确") : RESULT(false, key.length > 1 ? "选项不完全对" : "不对");
        }
        case "text": {
          const n = (s) => normalize(s).replace(/\s+/g, "").toLowerCase();
          return spec.accept.some((a) => n(a) === n(text)) ? RESULT(true, "正确") : RESULT(false, "不对");
        }
        default:
          return RESULT(false, `未知的判定类型 ${spec.kind}`);
      }
    } catch (err) {
      return RESULT(false, `无法识别你的写法：${err.message}`);
    }
  }

  /* ---------- self-check of an answer key (used by the validator) ---------- */
  function selfCheck(spec) {
    const problems = [];
    const KINDS = ["expr", "anyOf", "vector", "matrix", "set", "span", "choice", "text"];
    if (!KINDS.includes(spec.kind)) return [`未知的判定类型 ${spec.kind}`];
    if (!spec.label) problems.push("缺少 label");
    try {
      if (spec.kind === "choice") {
        if (!Array.isArray(spec.options) || spec.options.length < 2) problems.push("choice 至少要两个选项");
        if (!Array.isArray(spec.answer) || !spec.answer.length || spec.answer.some((i) => !Number.isInteger(i) || i < 0 || i >= (spec.options || []).length)) problems.push("choice 的 answer 必须是选项下标数组");
      } else if (spec.kind === "text") {
        if (!Array.isArray(spec.accept) || !spec.accept.length) problems.push("text 必须给出 accept 数组");
      } else {
        let keyText;
        if (spec.kind === "expr") keyText = String(spec.answer);
        else if (spec.kind === "anyOf") keyText = String(spec.answer?.[0]);
        else if (spec.kind === "vector") keyText = `(${spec.answer.join(",")})`;
        else if (spec.kind === "matrix") keyText = `[${spec.answer.map((r) => `[${r.join(",")}]`).join(",")}]`;
        else if (spec.kind === "set") keyText = `{${spec.answer.join(",")}}`;
        else if (spec.kind === "span") {
          keyText = spec.answer.map((v) => `(${v.join(",")})`).join(",");
          const key = spec.answer.map((v) => realVec(v.map(String)));
          if (rank(key) !== key.length && spec.basis !== false) problems.push("span 的答案向量必须线性无关");
        }
        const r = judge(spec, keyText);
        if (!r.ok) problems.push(`答案键不能通过自身判定：${r.msg}`);
      }
    } catch (err) { problems.push(`答案键无法解析：${err.message}`); }
    return problems;
  }

  global.AtlasJudge = { judge, selfCheck, normalize, parseExpr };
})(typeof window !== "undefined" ? window : globalThis);
