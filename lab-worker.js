// Python Lab worker: runs Pyodide off the page so a runaway loop can be stopped.
const PYODIDE = "https://cdn.jsdelivr.net/pyodide/v0.27.7/full/";
let py = null, loadErr = null;
try { importScripts(PYODIDE + "pyodide.js"); } catch (e) { loadErr = e; }
const dec = new TextDecoder();
function stream(kind) {
  return { write(buf) { postMessage({ type: kind, text: dec.decode(buf) }); return buf.length; } };
}
const ready = (async () => {
  if (loadErr) throw loadErr;
  py = await loadPyodide({ indexURL: PYODIDE });
  py.setStdout(stream("out"));
  py.setStderr(stream("err"));
  const harness = await (await fetch("lab-harness.py")).text();
  py.runPython(harness);
  postMessage({ type: "ready", version: py.runPython("import sys; sys.version.split()[0]") });
})().catch(e => postMessage({ type: "fatal", text: String(e) }));

let inputResolve = null;
self.labRequestInput = (prompt) => new Promise((resolve) => { inputResolve = resolve; postMessage({ type: "input", prompt }); });

onmessage = async (e) => {
  const m = e.data;
  if (m.kind === "stdin") { if (inputResolve) { const r = inputResolve; inputResolve = null; r(m.value); } return; }
  await ready;
  try {
    if (m.kind === "run") {
      try { await py.loadPackagesFromImports(m.code); } catch (_) {}
      py.globals.get("_lab_set_input")(m.stdin || "");
      py.globals.get("_lab_run")(m.code);
      postMessage({ type: "done", id: m.id });
    } else if (m.kind === "play") {
      try { await py.loadPackagesFromImports(m.code); } catch (_) {}
      await py.globals.get("_lab_play")(m.code);
      postMessage({ type: "done", id: m.id });
    } else if (m.kind === "push") {
      try { await py.loadPackagesFromImports(m.line); } catch (_) {}
      const more = py.globals.get("_lab_push")(m.line);
      postMessage({ type: "done", id: m.id, more });
    } else if (m.kind === "check") {
      const res = py.globals.get("_lab_check")(m.code, JSON.stringify(m.tests), JSON.stringify(m.forbid || []));
      postMessage({ type: "done", id: m.id, result: JSON.parse(res) });
    }
  } catch (err) {
    postMessage({ type: "err", text: String(err) + "\n" });
    postMessage({ type: "done", id: m.id });
  }
};
