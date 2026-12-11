// Plays a Python program in the browser with live input(): used on the Python course page.
(function () {
  // Keep each game window sized to the screen below the sticky header
  const hdr = document.querySelector("header.site");
  const setHdr = () => document.documentElement.style.setProperty("--hdr", (hdr ? hdr.offsetHeight : 0) + "px");
  setHdr(); window.addEventListener("resize", setHdr);
  document.querySelectorAll(".game").forEach((box) => {
    const term = box.querySelector(".game-term"), line = box.querySelector(".game-line"), lp = box.querySelector(".game-prompt");
    const playBtn = box.querySelector(".game-play"), stopBtn = box.querySelector(".game-stop"), status = box.querySelector(".game-status");
    const src = box.dataset.src;
    let worker = null, ready = false, playing = false, waiting = false, code = null, want = false;
    function write(t, cls) { const s = document.createElement("span"); if (cls) s.className = cls; s.textContent = t; term.appendChild(s); term.scrollTop = term.scrollHeight; }
    // Colors each line of the game's output by what it says
    function paint(text) {
      const cut = text.lastIndexOf("\x1bc");
      if (cut >= 0) { term.textContent = ""; text = text.slice(cut + 2); }
      text.split(/(?<=\n)/).forEach((seg) => {
        const t = seg.trim(); let cls = "g-story";
        if (/^Story:/.test(t)) cls = "g-title";
        else if (/[\u2800-\u28ff]/.test(t)) cls = "g-banner";
        else if (/^(Welcome|꧁?[Ll]eeland|The word was)/.test(t)) cls = "g-title";
        else if (/DOES exist|^Good guess|in a row|shows up/.test(t)) cls = "g-yes";
        else if (/^No good|Better luck/.test(t)) cls = "g-no";
        else if (/^[\s+|O()_\/\\=-]+$/.test(t) && /[|=+O()\/\\]/.test(t)) cls = "g-art";
        else if (/𒄆/.test(t)) cls = "g-word";
        else if (/^❤/.test(t)) cls = "g-trials";
        else if (/^([a-z_]\s)+[a-z_]$/.test(t)) cls = "g-word";
        else if (/YOU\s+WIN|You got it|lives!|^[a-z]+!$|Thanks for playing|[🎆🎇]|^\s*\*/.test(t)) cls = "g-win";
        else if (/DOESN'T exist|no more available trials|FAILED|fade|announces/.test(t)) cls = "g-no";
        else if (/^Trials left/.test(t)) cls = "g-trials";
        else if (/^[a-z-]+(\s+\(\d+ letters\))?$/.test(t) && t.includes("-") || /^[a-z]+$/.test(t)) cls = "g-word";
        else if (/Congrats|astonished|treasure appears|kneel down/.test(t)) cls = "g-win";
        else if (/Please enter|enter a letter|lower-case|lowercase|already|ONLY ONE|Needs to be/.test(t)) cls = "g-ask";
        write(seg, cls);
      });
    }
    function ui() {
      playBtn.disabled = (!!worker && !ready) || playing; stopBtn.disabled = !playing; line.disabled = !waiting;
      lp.style.visibility = waiting ? "visible" : "hidden";
      status.textContent = !worker ? "Press Play" : !ready ? "Loading Python…" : waiting ? "Your turn: type and press Enter" : playing ? "Running…" : "Ready";
      if (waiting) line.focus({ preventScroll: true });
    }
    function boot() {
      ready = false; playing = false; waiting = false;
      worker = new Worker("lab-worker.js"); ui();
      worker.onerror = () => { write("Python couldn't load. Check your internet connection and reload the page.\n", "t-err"); status.textContent = "Offline"; };
      worker.onmessage = (e) => {
        const m = e.data;
        if (m.type === "out") paint(m.text);
        else if (m.type === "err") write(m.text, "t-err");
        else if (m.type === "ready") { ready = true; ui(); if (want) { want = false; play(); } }
        else if (m.type === "fatal") { write("Python couldn't load: " + m.text + "\n", "t-err"); status.textContent = "Offline"; }
        else if (m.type === "input") { waiting = true; ui(); }
        else if (m.type === "done") { playing = false; waiting = false; write("\n=== Game over. Press Play to go again. ===\n", "t-sys"); ui(); }
      };
    }
    async function play() {
      if (!worker) { want = true; boot(); box.scrollIntoView({ behavior: "smooth", block: "start" }); return; }
      if (!ready || playing) return;
      if (!code) code = await (await fetch(src)).text();
      term.textContent = ""; playing = true; ui();
      box.scrollIntoView({ behavior: "smooth", block: "start" });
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
    ui();
  });
})();
