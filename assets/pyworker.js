/* Runs programming exercises in a Web Worker with Pyodide.
   The page kills and recreates this worker when a run exceeds its time limit,
   so an infinite loop in learner code never freezes the tab. */
/* global loadPyodide */
const PYODIDE = self.location.search.includes("local") ? "../vendor/pyodide/" : "https://cdn.jsdelivr.net/pyodide/v0.29.5/full/";
importScripts(PYODIDE + "pyodide.js");

let py = null;
let harnessLoaded = false;

self.onmessage = async (e) => {
  const { id, code, entry, tests, packages, harness } = e.data;
  try {
    if (!py) {
      self.postMessage({ id, phase: "loading" });
      py = await loadPyodide({ indexURL: PYODIDE });
    }
    if (packages && packages.length) await py.loadPackage(packages);
    if (!harnessLoaded) { py.runPython(harness); harnessLoaded = true; }
    let stdout = "";
    py.setStdout({ batched: (s) => { if (stdout.length < 6000) stdout += s + "\n"; } });
    py.setStderr({ batched: (s) => { if (stdout.length < 6000) stdout += s + "\n"; } });
    self.postMessage({ id, phase: "running" });
    py.globals.set("_payload", JSON.stringify({ code, entry, tests }));
    const res = py.runPython("run_payload(_payload)");
    self.postMessage({ id, phase: "done", results: JSON.parse(res), stdout });
  } catch (err) {
    self.postMessage({ id, phase: "error", error: String(err && err.message || err).slice(-1500) });
  }
};
