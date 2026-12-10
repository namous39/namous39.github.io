(function () {
  const $ = (id) => document.getElementById(id);
  const editor = $("lab-editor"), term = $("lab-term"), line = $("lab-line"), prompt = $("lab-prompt");
  const runBtn = $("lab-run"), stopBtn = $("lab-stop"), status = $("lab-status"), stdin = $("lab-stdin");
  const exSel = $("lab-examples"), task = $("lab-task"), checkBtn = $("lab-check");
  const STORE = "csp-lab-code", DONE = "csp-lab-done";
  let worker, ready = false, busy = false, timer = null, pending = null, nextId = 1, current = null;
  let history = [], hpos = 0;
  const done = new Set(JSON.parse(localStorage.getItem(DONE) || "[]"));

  function write(text, cls) {
    const span = document.createElement("span");
    if (cls) span.className = cls;
    span.textContent = text;
    term.appendChild(span);
    term.scrollTop = term.scrollHeight;
  }
  function setBusy(b, label) {
    busy = b;
    runBtn.disabled = b || !ready; checkBtn.disabled = b || !ready; line.disabled = b || !ready;
    stopBtn.disabled = !b;
    status.textContent = label || (ready ? "Ready" : "Loading Python…");
    if (!b && ready) line.focus({ preventScroll: true });
  }
  function boot() {
    ready = false; setBusy(false, "Loading Python…");
    worker = new Worker("lab-worker.js");
    worker.onerror = (e) => { write("Python couldn't load. Check your internet connection and reload the page.\n", "t-err"); status.textContent = "Offline"; };
    worker.onmessage = (e) => {
      const m = e.data;
      if (m.type === "out") write(m.text);
      else if (m.type === "err") write(m.text, "t-err");
      else if (m.type === "ready") { ready = true; write("Python " + m.version + " is ready. Type code after >>> or press Run.\n", "t-sys"); setBusy(false); }
      else if (m.type === "fatal") { write("Python couldn't load: " + m.text + "\nCheck your internet connection and reload the page.\n", "t-err"); status.textContent = "Offline"; }
      else if (m.type === "done" && pending && m.id === pending.id) {
        clearTimeout(timer); const p = pending; pending = null; setBusy(false); p.resolve(m);
      }
    };
  }
  function send(msg, limit) {
    return new Promise((resolve) => {
      msg.id = nextId++; pending = { id: msg.id, resolve };
      setBusy(true, "Running…");
      timer = setTimeout(() => stop("Stopped after " + limit / 1000 + " seconds. Is there a loop that never ends?"), limit);
      worker.postMessage(msg);
    });
  }
  function stop(reason) {
    clearTimeout(timer);
    if (worker) worker.terminate();
    write("\n" + (reason || "Stopped.") + " Restarting Python…\n", "t-err");
    const p = pending; pending = null;
    prompt.textContent = ">>>";
    boot();
    if (p) p.resolve({ stopped: true });
  }
  async function run() {
    if (!ready || busy) return;
    localStorage.setItem(STORE, editor.value);
    write("\n=== RUN " + (current ? current.title : "program") + " ===\n", "t-sys");
    await send({ kind: "run", code: editor.value, stdin: stdin.value }, 15000);
  }
  async function check() {
    if (!current || !ready || busy) return;
    localStorage.setItem(STORE, editor.value);
    write("\n=== CHECK " + current.title + " ===\n", "t-sys");
    const m = await send({ kind: "check", code: editor.value, tests: current.tests, forbid: current.forbid }, 10000);
    if (!m.result) return;
    const r = m.result;
    if (r.error) { write(r.error + "\n", "t-err"); return; }
    r.results.forEach((t) => {
      if (t.ok) write("✓ " + t.call + " returned " + t.got + "\n", "t-ok");
      else write("✗ " + t.call + " should be " + t.expect + ", got " + t.got + "\n", "t-err");
    });
    const passed = r.results.filter((t) => t.ok).length;
    if (r.ok) {
      write("All " + passed + " tests pass. Nice work!\n", "t-ok");
      done.add(current.id); localStorage.setItem(DONE, JSON.stringify([...done])); drawList();
    } else write(passed + " of " + r.results.length + " tests pass. Keep going.\n", "t-sys");
  }
  async function push(src) {
    write(prompt.textContent + " " + src + "\n", "t-echo");
    if (src.trim()) { history.push(src); }
    hpos = history.length;
    const m = await send({ kind: "push", line: src }, 15000);
    prompt.textContent = m.more ? "..." : ">>>";
  }

  // Editor: Tab indents 4 spaces, Enter keeps indentation, Ctrl/Cmd+Enter runs.
  editor.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); run(); return; }
    const s = editor.selectionStart, end = editor.selectionEnd, v = editor.value;
    if (e.key === "Tab") {
      e.preventDefault();
      if (e.shiftKey) {
        const ls = v.lastIndexOf("\n", s - 1) + 1;
        const n = v.slice(ls, ls + 4).match(/^ */)[0].length;
        editor.value = v.slice(0, ls) + v.slice(ls + n); editor.selectionStart = editor.selectionEnd = Math.max(ls, s - n);
      } else {
        editor.value = v.slice(0, s) + "    " + v.slice(end); editor.selectionStart = editor.selectionEnd = s + 4;
      }
    } else if (e.key === "Enter") {
      e.preventDefault();
      const ls = v.lastIndexOf("\n", s - 1) + 1, cur = v.slice(ls, s);
      let ind = cur.match(/^ */)[0];
      if (/:\s*(#.*)?$/.test(cur)) ind += "    ";
      editor.value = v.slice(0, s) + "\n" + ind + v.slice(end); editor.selectionStart = editor.selectionEnd = s + 1 + ind.length;
    }
  });
  editor.addEventListener("input", () => localStorage.setItem(STORE, editor.value));
  line.addEventListener("keydown", (e) => {
    if (e.key === "Enter") { e.preventDefault(); if (!busy && ready) { const v = line.value; line.value = ""; push(v); } }
    else if (e.key === "ArrowUp" && hpos > 0) { e.preventDefault(); line.value = history[--hpos]; }
    else if (e.key === "ArrowDown") { e.preventDefault(); hpos = Math.min(history.length, hpos + 1); line.value = history[hpos] || ""; }
    else if (e.key === "c" && e.ctrlKey && busy) { e.preventDefault(); stop("Interrupted."); }
  });
  term.addEventListener("click", () => { if (!window.getSelection().toString()) line.focus(); });
  runBtn.onclick = run; checkBtn.onclick = check; stopBtn.onclick = () => stop("Stopped.");
  $("lab-clear").onclick = () => { term.textContent = ""; };

  // Examples from the book
  let group = null;
  LAB_EXAMPLES.forEach((x, i) => {
    if (!group || group.label !== x.chapter) { group = document.createElement("optgroup"); group.label = x.chapter; exSel.appendChild(group); }
    const o = document.createElement("option"); o.value = i; o.textContent = x.title; group.appendChild(o);
  });
  exSel.onchange = () => {
    if (exSel.value === "") return;
    const x = LAB_EXAMPLES[+exSel.value];
    editor.value = x.code; current = null; showTask(null);
    localStorage.setItem(STORE, editor.value);
    exSel.value = "";
    editor.focus();
  };

  // Practice exercises
  const list = $("lab-list");
  function drawList() {
    list.innerHTML = "";
    LAB_EXERCISES.forEach((x) => {
      const b = document.createElement("button");
      b.className = "lab-ex" + (done.has(x.id) ? " done" : "") + (current && current.id === x.id ? " on" : "");
      b.innerHTML = '<span class="lab-ch">' + x.ch + "</span>" + x.title + (done.has(x.id) ? ' <span class="lab-tick">✓</span>' : "");
      b.onclick = () => {
        current = x;
        const saved = localStorage.getItem("csp-lab-ex-" + x.id);
        editor.value = saved || x.starter;
        showTask(x); drawList();
        task.scrollIntoView({ behavior: "smooth", block: "nearest" });
        editor.focus();
      };
      list.appendChild(b);
    });
    $("lab-count").textContent = done.size + " of " + LAB_EXERCISES.length + " solved";
  }
  editor.addEventListener("input", () => { if (current) localStorage.setItem("csp-lab-ex-" + current.id, editor.value); });
  function showTask(x) {
    if (!x) { task.hidden = true; checkBtn.hidden = true; return; }
    task.hidden = false; checkBtn.hidden = false;
    $("lab-task-title").textContent = x.title;
    $("lab-task-prompt").innerHTML = x.prompt;
    $("lab-task-read").href = x.chfile; $("lab-task-read").textContent = "Read " + x.ch;
  }
  $("lab-task-reset").onclick = () => { if (current && confirm("Start this exercise over? Your code for it will be erased.")) { editor.value = current.starter; localStorage.removeItem("csp-lab-ex-" + current.id); } };
  $("lab-task-close").onclick = () => { current = null; showTask(null); drawList(); };

  editor.value = localStorage.getItem(STORE) || 'print("Hello, Owatonna!")\n\nname = "Huskies"\nfor i in range(3):\n    print("Go", name, i + 1)\n';
  drawList();
  boot();
})();
