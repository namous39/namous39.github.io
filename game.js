// Plays a Python program in the browser with live input(): used on the Python course page.
(function () {
  document.querySelectorAll(".game").forEach((box) => {
    const term = box.querySelector(".game-term"), line = box.querySelector(".game-line"), lp = box.querySelector(".game-prompt");
    const playBtn = box.querySelector(".game-play"), stopBtn = box.querySelector(".game-stop"), status = box.querySelector(".game-status");
    const src = box.dataset.src;
    let worker = null, ready = false, playing = false, waiting = false, code = null;
    function write(t, cls) { const s = document.createElement("span"); if (cls) s.className = cls; s.textContent = t; term.appendChild(s); term.scrollTop = term.scrollHeight; }
    // Colors each line of the game's output by what it says
    function paint(text) {
      text.split(/(?<=\n)/).forEach((seg) => {
        const t = seg.trim(); let cls = "g-story";
        if (/^Story:/.test(t)) cls = "g-title";
        else if (/DOES exist/.test(t)) cls = "g-yes";
        else if (/DOESN'T exist|no more available trials|FAILED|fade|announces/.test(t)) cls = "g-no";
        else if (/^Trials left/.test(t)) cls = "g-trials";
        else if (/^[a-z-]+(\s+\(\d+ letters\))?$/.test(t) && t.includes("-") || /^[a-z]+$/.test(t)) cls = "g-word";
        else if (/Congrats|astonished|treasure appears|kneel down/.test(t)) cls = "g-win";
        else if (/Please enter|lower-case|already tried|ONLY ONE/.test(t)) cls = "g-ask";
        write(seg, cls);
      });
    }
    function ui() {
      playBtn.disabled = !ready || playing; stopBtn.disabled = !playing; line.disabled = !waiting;
      lp.style.visibility = waiting ? "visible" : "hidden";
      status.textContent = !ready ? "Loading Python…" : waiting ? "Your turn: type and press Enter" : playing ? "Running…" : "Ready";
      if (waiting) line.focus({ preventScroll: true });
    }
    function boot() {
      ready = false; playing = false; waiting = false; ui();
      worker = new Worker("lab-worker.js");
      worker.onerror = () => { write("Python couldn't load. Check your internet connection and reload the page.\n", "t-err"); status.textContent = "Offline"; };
      worker.onmessage = (e) => {
        const m = e.data;
        if (m.type === "out") paint(m.text);
        else if (m.type === "err") write(m.text, "t-err");
        else if (m.type === "ready") { ready = true; ui(); }
        else if (m.type === "fatal") { write("Python couldn't load: " + m.text + "\n", "t-err"); status.textContent = "Offline"; }
        else if (m.type === "input") { waiting = true; ui(); }
        else if (m.type === "done") { playing = false; waiting = false; write("\n=== Game over. Press Play to go again. ===\n", "t-sys"); ui(); }
      };
    }
    async function play() {
      if (!ready || playing) return;
      if (!code) code = await (await fetch(src)).text();
      term.textContent = ""; playing = true; ui();
      worker.postMessage({ kind: "play", code, id: 1 });
    }
    function send() {
      if (!waiting) return;
      const v = line.value; line.value = ""; waiting = false; ui();
      worker.postMessage({ kind: "stdin", value: v });
    }
    line.addEventListener("keydown", (e) => { if (e.key === "Enter") { e.preventDefault(); send(); } });
    term.addEventListener("click", () => { if (waiting && !window.getSelection().toString()) line.focus(); });
    playBtn.onclick = play;
    stopBtn.onclick = () => { worker.terminate(); write("\nStopped.\n", "t-err"); boot(); };
    boot();
  });
})();
