(() => {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  // -- strings for the terminal and the previews; the page text itself lives in the html of each language
  // Commands stay in english everywhere (they are commands), only the answers are translated.
  const STRINGS = {
    en: {
      help: [
        "commands:",
        "  whoami            who is this",
        "  ls                projects",
        "  open <project>    open a project's source (try: open pcaplens)",
        "  services          what i can build for you",
        "  stack, log, contact, about   jump to a section",
        "  mail              copy my email address",
        "  cv                download my cv (pdf)",
        "  langs             spoken languages",
        "  clear, history, date",
      ],
      whoami: "davyd velychko — python developer. telegram bots, automation, fastapi & react, network security. freelance since 2020, open to work.",
      usage: "usage: open <project>",
      noProject: "no such project",
      opening: "opening",
      cv: "downloading Davyd_Velychko_CV.pdf  (one page)",
      langs: "ukrainian native · russian native · belarusian b2 · italian b1 · english b1 · polish a2",
      copied: "(copied if your browser allowed it)",
      empty: "(empty)",
      sudo: "visitor is not in the sudoers file. this incident will be reported.",
      rm: "rm: permission denied. nice try.",
      exit: "there is no exit. but there is a mail address: type mail",
      noFile: "no such file",
      notFound: "command not found. type help",
      hello: "velychko.sh 1.0 — type help, or tab to complete.",
      peek: {
        pcaplens: "html report with a timeline of findings", sentinel: "alerts dashboard, demo mode",
        linklens: "hover card on a phishing link", "firewall-defense": "level 3: rule order",
        "subnet-sprint": "every address, bit by bit", minidis: "redis-cli talking to minidis", rootwalk: "every hop of one lookup",
      },
    },
    ru: {
      help: [
        "команды:",
        "  whoami            кто это",
        "  ls                проекты",
        "  open <проект>     открыть исходники проекта (попробуй: open pcaplens)",
        "  services          что я могу для тебя сделать",
        "  stack, log, contact, about   перейти к разделу",
        "  mail              скопировать мой email",
        "  cv                скачать резюме (pdf)",
        "  langs             языки, на которых я говорю",
        "  clear, history, date",
      ],
      whoami: "давыд величко — python-разработчик. telegram-боты, автоматизация, fastapi и react, сетевая безопасность. фриланс с 2020 года, открыт к предложениям.",
      usage: "использование: open <проект>",
      noProject: "нет такого проекта",
      opening: "открываю",
      cv: "скачиваю Davyd_Velychko_CV.pdf  (одна страница, на английском)",
      langs: "украинский родной · русский родной · белорусский b2 · итальянский b1 · английский b1 · польский a2",
      copied: "(скопировано, если браузер разрешил)",
      empty: "(пусто)",
      sudo: "visitor не в файле sudoers. об этом инциденте будет доложено.",
      rm: "rm: доступ запрещён. хорошая попытка.",
      exit: "выхода нет. зато есть почта: набери mail",
      noFile: "нет такого файла",
      notFound: "команда не найдена. набери help",
      hello: "velychko.sh 1.0 — набери help или нажми tab для автодополнения.",
      peek: {
        pcaplens: "html-отчёт с хронологией находок", sentinel: "панель алертов, демо-режим",
        linklens: "карточка при наведении на фишинговую ссылку", "firewall-defense": "уровень 3: порядок правил",
        "subnet-sprint": "каждый адрес, бит за битом", minidis: "redis-cli общается с minidis", rootwalk: "каждый шаг одного запроса",
      },
    },
    it: {
      help: [
        "comandi:",
        "  whoami            chi sono",
        "  ls                progetti",
        "  open <progetto>   apri il codice di un progetto (prova: open pcaplens)",
        "  services          cosa posso realizzare per te",
        "  stack, log, contact, about   vai a una sezione",
        "  mail              copia il mio indirizzo email",
        "  cv                scarica il mio cv (pdf)",
        "  langs             lingue parlate",
        "  clear, history, date",
      ],
      whoami: "davyd velychko — sviluppatore python. bot telegram, automazione, fastapi e react, sicurezza di rete. freelance dal 2020, aperto a nuove opportunità.",
      usage: "uso: open <progetto>",
      noProject: "progetto inesistente",
      opening: "apro",
      cv: "scarico Davyd_Velychko_CV.pdf  (una pagina, in inglese)",
      langs: "ucraino madrelingua · russo madrelingua · bielorusso b2 · italiano b1 · inglese b1 · polacco a2",
      copied: "(copiato, se il browser lo consente)",
      empty: "(vuoto)",
      sudo: "visitor non è nel file sudoers. l'incidente verrà segnalato.",
      rm: "rm: permesso negato. bel tentativo.",
      exit: "non c'è uscita. ma c'è un indirizzo email: scrivi mail",
      noFile: "file inesistente",
      notFound: "comando non trovato. scrivi help",
      hello: "velychko.sh 1.0 — scrivi help, oppure premi tab per completare.",
      peek: {
        pcaplens: "report html con la cronologia dei risultati", sentinel: "dashboard degli alert, modalità demo",
        linklens: "scheda al passaggio su un link di phishing", "firewall-defense": "livello 3: ordine delle regole",
        "subnet-sprint": "ogni indirizzo, bit per bit", minidis: "redis-cli che parla con minidis", rootwalk: "ogni passaggio di una ricerca",
      },
    },
  };
  const T = STRINGS[document.documentElement.lang] || STRINGS.en;

  // -- headings "decrypt" once when they scroll into view ----------------------------
  const GLYPHS = "!<>-_\\/[]{}=+*^?#01";
  function scramble(el) {
    const text = el.textContent;
    let frame = 0;
    const total = 18;
    const tick = () => {
      el.textContent = [...text].map((c, i) =>
        c === " " || frame / total > i / text.length ? c : GLYPHS[(Math.random() * GLYPHS.length) | 0]).join("");
      if (++frame <= total) requestAnimationFrame(tick); else el.textContent = text;
    };
    tick();
  }
  if (!reduce && "IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => entries.forEach((e) => {
      if (e.isIntersecting) { scramble(e.target); io.unobserve(e.target); }
    }), { threshold: 1 });
    document.querySelectorAll("[data-scramble]").forEach((el) => io.observe(el));
  }

  // -- background: a slowly flowing field of ascii characters --------------------------------
  // Characters come from a density ramp; their brightness from a few moving sine waves
  // (cheap "noise"). The column behind the text stays dim, the cursor lights up a circle,
  // and now and then a short run of cells flashes like a packet passing by.
  const field = document.getElementById("field");
  if (!reduce && field.getContext) {
    const ctx = field.getContext("2d");
    const RAMP = " .,:;-=+*x%#@";
    let W = 0, H = 0, cols = 0, rows = 0, cell = 15, dpr = 1, sprites = [];
    let mx = -1e4, my = -1e4, last = 0, running = true;
    const packets = [];

    function build() {
      dpr = Math.min(devicePixelRatio || 1, 2);
      W = innerWidth; H = innerHeight;
      cell = W < 700 ? 17 : 15;
      cols = Math.ceil(W / cell) + 1; rows = Math.ceil(H / cell) + 1;
      field.width = W * dpr; field.height = H * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      // Pre-render each glyph once; drawImage is much cheaper than fillText thousands of times a frame.
      sprites = [...RAMP].map((ch) => {
        const c = document.createElement("canvas");
        c.width = c.height = Math.ceil(cell * dpr);
        const g = c.getContext("2d");
        g.scale(dpr, dpr);
        g.fillStyle = "#8aff80";
        g.font = `${Math.round(cell * 0.82)}px ui-monospace, Menlo, Consolas, monospace`;
        g.textAlign = "center"; g.textBaseline = "middle";
        g.fillText(ch, cell / 2, cell / 2 + 1);
        return c;
      });
    }

    function frame(now) {
      if (!running) return;
      requestAnimationFrame(frame);
      if (now - last < 50) return;          // about 20 frames a second is plenty for a drift
      last = now;
      const t = now / 1000;
      ctx.clearRect(0, 0, W, H);
      const cx = W / 2, half = Math.min(460, W / 2), narrow = W < 700;
      if (Math.random() < 0.08) packets.push({ r: (Math.random() * rows) | 0, c: 0, len: 4 + (Math.random() * 10 | 0), v: 1 + Math.random() * 2 });
      for (let y = 0; y < rows; y++) {
        for (let x = 0; x < cols; x++) {
          const px = x * cell, py = y * cell;
          let n = Math.sin(x * 0.09 + t * 0.35) + Math.sin(y * 0.13 - t * 0.27)
                + Math.sin((x + y) * 0.045 + t * 0.18) + Math.sin(Math.hypot(x - cols * 0.7, y - rows * 0.3) * 0.12 - t * 0.5);
          n = (n + 4) / 8;                                            // 0..1
          // dim the column behind the text, brighter towards the edges
          const side = Math.min(1, Math.max(0, (Math.abs(px - cx) - half * 0.55) / (half * 0.9)));
          // on a phone the text covers the whole width, so the field stays uniformly faint
          let a = n * n * (narrow ? 0.07 : 0.05 + 0.2 * side);
          const d = Math.hypot(px - mx, py - my);
          if (d < 170) a += (1 - d / 170) * 0.28 * n;                  // the visitor's flashlight
          if (a < 0.012) continue;
          const g = Math.min(RAMP.length - 1, 1 + ((n * (RAMP.length - 1)) | 0));
          ctx.globalAlpha = Math.min(a, 0.55);
          ctx.drawImage(sprites[g], px, py, cell, cell);
        }
      }
      // packets: short bright runs crossing a row
      for (let i = packets.length - 1; i >= 0; i--) {
        const p = packets[i];
        p.c += p.v;
        for (let k = 0; k < p.len; k++) {
          const x = Math.floor(p.c) - k;
          if (x < 0 || x >= cols) continue;
          const edge = narrow ? 0.3 : 0.25 + 0.75 * Math.min(1, Math.max(0, (Math.abs(x * cell - cx) - half * 0.55) / (half * 0.9)));
          ctx.globalAlpha = 0.32 * edge * (1 - k / p.len);
          ctx.drawImage(sprites[k === 0 ? RAMP.length - 1 : 6], x * cell, p.r * cell, cell, cell);
        }
        if (p.c - p.len > cols) packets.splice(i, 1);
      }
      ctx.globalAlpha = 1;
    }

    build();
    addEventListener("resize", build);
    addEventListener("pointermove", (e) => { mx = e.clientX; my = e.clientY; }, { passive: true });
    document.addEventListener("pointerleave", () => { mx = my = -1e4; });
    document.addEventListener("visibilitychange", () => {       // no work while the tab is hidden
      running = !document.hidden;
      if (running) requestAnimationFrame(frame);
    });
    requestAnimationFrame(frame);
    requestAnimationFrame(() => field.classList.add("on"));
  }

  // -- proof block: replay the output line by line the first time it is visible -----------
  const proof = document.getElementById("proof");
  if (!reduce && "IntersectionObserver" in window) {
    const lines = proof.innerHTML.split("\n");
    proof.innerHTML = lines.map(() => "").join("\n");     // keep the height, so nothing jumps
    const reveal = new IntersectionObserver((entries) => {
      if (!entries[0].isIntersecting) return;
      reveal.disconnect();
      let i = 0;
      const step = () => {
        i++;
        proof.innerHTML = lines.slice(0, i).join("\n") + "\n".repeat(lines.length - i);
        if (i < lines.length) setTimeout(step, i < 3 ? 380 : 210);
      };
      setTimeout(step, 300);
    }, { threshold: 0.4 });
    reveal.observe(proof);
  }

  // -- project previews: a small picture follows the pointer over a project row ----------------
  const PEEK = {
    pcaplens: { img: "/assets/pcaplens.webp", cap: T.peek.pcaplens },
    sentinel: { img: "/assets/sentinel.webp", cap: T.peek.sentinel },
    linklens: { img: "/assets/linklens.webp", cap: T.peek.linklens },
    "firewall-defense": { img: "/assets/firewall-defense.webp", cap: T.peek["firewall-defense"] },
    "subnet-sprint": { img: "/assets/subnet-sprint.webp", cap: T.peek["subnet-sprint"] },
    minidis: { cap: T.peek.minidis, pre:
`$ redis-cli -p 6380
127.0.0.1:6380> SET session:42 "user=davyd" EX 60
OK
127.0.0.1:6380> TTL session:42
(integer) 60
127.0.0.1:6380> RPUSH jobs resize-image send-email
(integer) 2
127.0.0.1:6380> LPOP jobs
"resize-image"
127.0.0.1:6380> GET jobs
(error) WRONGTYPE Operation against a key
        holding the wrong kind of value` },
    rootwalk: { cap: T.peek.rootwalk, pre:
`$ rootwalk ext.example.test
 1 ext.example.test.   root-1        referral → test.
 2 ext.example.test.   ns.nic.test.  referral → example.test.
 3 ext.example.test.   ns1.example.  CNAME → api.other.test.
 4   api.other.test.   root-1        referral → test.
 5   api.other.test.   ns.nic.test.  referral → other.test.
 6     ns.provider.net root-1        referral → net.
 7     ns.provider.net ns.nic.net.   answer (1)
 8   api.other.test.   ns.provider.  answer (1)

api.other.test.  120  A  198.51.100.7` },
  };
  const peek = document.getElementById("peek");
  const canHover = matchMedia("(hover: hover)").matches;
  if (canHover) {
    for (const src of Object.values(PEEK)) if (src.img) new Image().src = src.img;   // warm the cache
    let current = null;
    const place = (x, y) => {
      const w = 340, h = peek.offsetHeight || 220;
      const left = x + w + 28 < innerWidth ? x + 24 : x - w - 24;
      peek.style.left = Math.max(8, left) + "px";
      peek.style.top = Math.min(innerHeight - h - 8, Math.max(8, y - h / 2)) + "px";
    };
    const show = (li, x, y) => {
      const name = li.querySelector(".name").textContent;
      const data = PEEK[name];
      if (!data) return hide();
      if (current !== name) {
        current = name;
        peek.replaceChildren();
        if (data.img) {
          const img = document.createElement("img");
          img.src = data.img; img.alt = ""; img.width = 640; img.height = 400;
          peek.append(img);
        } else {
          const pre = document.createElement("pre");
          pre.textContent = data.pre;
          peek.append(pre);
        }
        const cap = document.createElement("figcaption");
        cap.textContent = name + " — " + data.cap;
        peek.append(cap);
      }
      place(x, y);
      peek.classList.add("on");
    };
    const hide = () => { peek.classList.remove("on"); current = null; };
    const list = document.querySelector("#projects .ls");
    list.addEventListener("pointermove", (e) => {
      const li = e.target.closest("li");
      if (li) show(li, e.clientX, e.clientY); else hide();
    });
    list.addEventListener("pointerleave", hide);
    list.addEventListener("focusin", (e) => {                 // keyboard users get the preview too
      const li = e.target.closest("li");
      if (!li) return;
      const r = li.getBoundingClientRect();
      show(li, r.right - 80, r.top + r.height / 2);
    });
    list.addEventListener("focusout", hide);
    addEventListener("scroll", hide, { passive: true });
  }

  // -- the terminal --------------------------------------------------------------------
  const out = document.getElementById("out");
  const form = document.getElementById("line");
  const input = document.getElementById("cmd");
  out.hidden = form.hidden = document.getElementById("hint").hidden = false;

  const projects = [...document.querySelectorAll("#projects .ls li")].map((li) => ({
    name: li.querySelector(".name").textContent,
    desc: li.querySelector(".desc").firstChild.textContent.trim(),
    links: [...li.querySelectorAll(".lk a")].map((a) => ({ label: a.textContent, href: a.href })),
  }));

  function say(text, cls) {
    const div = document.createElement("div");
    if (cls) div.className = cls;
    div.textContent = text;             // textContent only: visitor input is never parsed as html
    out.append(div);
    out.scrollTop = out.scrollHeight;
  }

  const section = (id) => () => { document.getElementById(id).scrollIntoView({ block: "start" }); return `-> #${id}`; };
  const pad = (s, n) => s + " ".repeat(Math.max(1, n - s.length));

  const commands = {
    help: () => T.help.join("\n"),
    whoami: () => T.whoami,
    ls: () => projects.map((p) => pad(p.name + "/", 20) + p.desc).join("\n"),
    open: (arg) => {
      if (!arg) return T.usage + "   (" + projects.map((p) => p.name).join(", ") + ")";
      const p = projects.find((x) => x.name === arg.replace(/\/$/, ""));
      if (!p) return { err: `open: ${arg}: ${T.noProject}` };
      window.open(p.links[0].href, "_blank", "noopener");
      return `${T.opening} ${p.links[0].href.replace("https://", "")}`;
    },
    about: section("about"), services: section("services"), stack: section("stack"), log: section("log"), contact: section("contact"),
    cv: () => {
      const a = document.createElement("a");
      a.href = "/Davyd_Velychko_CV.pdf"; a.download = "";
      document.body.appendChild(a); a.click(); a.remove();
      return T.cv;
    },
    langs: () => T.langs,
    mail: () => {
      const addr = "davyd.velychko.tech@gmail.com";
      navigator.clipboard?.writeText(addr).catch(() => {});
      return `${addr}  ${T.copied}`;
    },
    date: () => new Date().toString(),
    history: () => past.map((c, i) => `${String(i + 1).padStart(4)}  ${c}`).join("\n") || T.empty,
    clear: () => { out.textContent = ""; return ""; },
    sudo: () => ({ err: T.sudo }),
    rm: () => ({ err: T.rm }),
    exit: () => T.exit,
    cat: (arg) => (arg && commands[arg.replace(/\.txt$/, "")]) ? commands[arg.replace(/\.txt$/, "")]() : { err: `cat: ${arg || ""}: ${T.noFile}` },
  };

  const past = [];
  let cursor = 0;

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const raw = input.value.trim();
    input.value = "";
    say("visitor@velychko:~$ " + raw, "dim");
    if (!raw) return;
    past.push(raw);
    cursor = past.length;
    const [name, ...rest] = raw.split(/\s+/);
    const fn = commands[name.toLowerCase()];
    if (!fn) { say(`${name}: ${T.notFound}`, "err"); return; }
    const result = fn(rest.join(" "));
    if (result && typeof result === "object") say(result.err, "err");
    else if (result) say(result);
  });

  input.addEventListener("keydown", (e) => {
    if (e.key === "ArrowUp" && cursor > 0) { input.value = past[--cursor]; e.preventDefault(); }
    else if (e.key === "ArrowDown") { cursor = Math.min(past.length, cursor + 1); input.value = past[cursor] || ""; e.preventDefault(); }
    else if (e.key === "Tab") {
      e.preventDefault();
      const [name, arg] = input.value.split(/\s+/);
      const pool = arg !== undefined ? projects.map((p) => p.name) : Object.keys(commands);
      const word = arg !== undefined ? arg : name;
      const hits = pool.filter((w) => w.startsWith(word.toLowerCase()));
      if (hits.length === 1) input.value = arg !== undefined ? `${name} ${hits[0]}` : hits[0] + " ";
      else if (hits.length > 1) say(hits.join("  "), "dim");
    } else if (e.key === "Escape") input.blur();
  });

  say(T.hello, "ok");

  // -- keyboard: 1-7 jump to sections, / focuses the terminal ---------------------------------
  const order = ["about", "services", "projects", "stack", "log", "langs", "contact"];
  document.addEventListener("keydown", (e) => {
    if (e.target === input || e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.key === "/") { e.preventDefault(); input.focus(); input.scrollIntoView({ block: "center" }); }
    const n = Number(e.key);
    if (n >= 1 && n <= order.length) document.getElementById(order[n - 1]).scrollIntoView({ block: "start" });
  });
})();
