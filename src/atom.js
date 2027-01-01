/* Atomo "Core strengths": 6 elettroni = 6 core skills, effetto campo magnetico (linee di flusso).
   Nomi e legenda sono testo DOM (data-content-key), riletti a ogni cambio lingua. */
(() => {
  const panel = document.getElementById("skills");
  const cv = document.getElementById("atom-canvas");
  const list = document.getElementById("atom-list");
  const cap = document.getElementById("atom-cap");
  if (!panel || !cv || !list || !cap) return;

  const c = cv.getContext("2d");
  const body = document.body;
  const capName = cap.querySelector(".atom-cap-name");
  const openBtn = cap.querySelector(".atom-open");
  const items = [...list.querySelectorAll("li")];
  const btns = items.map((li) => li.querySelector("button"));
  const N = items.length;
  const W = 420, R0 = 150, TILT = [0.5, 1.2, -0.9];
  const COL = [
    ["#22d3ee", "#0e7490"], ["#a3e635", "#4d7c0f"], ["#ff4d4d", "#b91c1c"],
    ["#b56cff", "#6d28d9"], ["#4f7cff", "#1d4ed8"], ["#ff4fd8", "#be185d"]
  ];
  // colore legato alla chiave skills.core.N, non alla posizione nel DOM
  const cidx = items.map((li, i) => {
    const k = li.querySelector("[data-content-key]");
    const m = k && /(\d+)$/.exec(k.dataset.contentKey);
    return m ? (+m[1] - 1) % COL.length : i;
  });
  const mqRM = matchMedia("(prefers-reduced-motion: reduce)");

  const isLight = () => body.dataset.theme === "light";
  const col = (i) => COL[cidx[i]][isLight() ? 1 : 0];
  const css = (n) => getComputedStyle(body).getPropertyValue(n).trim();
  const rgba = (h, a) => { const n = parseInt(h.slice(1), 16); return `rgba(${n >> 16},${n >> 8 & 255},${n & 255},${a})`; };
  const name = (i) => (btns[i].querySelector("[data-content-key]") || btns[i]).textContent.trim();

  let sel = -1, locked = false, hit = [], ang = 0, t = 0, raf = 0, scale = 1;

  const setSel = (i, lock) => {
    sel = i;
    if (lock !== undefined) locked = lock;
    refreshLegend();
  };
  function refreshLegend() {
    btns.forEach((b, k) => {
      b.classList.toggle("on", k === sel);
      b.setAttribute("aria-pressed", String(k === sel));
      b.style.setProperty("--c", col(k));
      const num = b.querySelector(".num");
      if (num.textContent !== String(k + 1)) num.textContent = k + 1;
    });
    if (sel < 0) {
      if (capName.textContent) capName.textContent = "";
      cap.style.removeProperty("--c");
      openBtn.hidden = true;
    } else {
      const txt = `${sel + 1}/${N} · ${name(sel)}`;
      if (capName.textContent !== txt) capName.textContent = txt;
      cap.style.setProperty("--c", col(sel));
      openBtn.dataset.project = items[sel].dataset.atomProject;
      openBtn.hidden = false;
    }
    if (!raf) draw(performance.now());
  }

  btns.forEach((b, k) => {
    b.addEventListener("mouseenter", () => { if (!locked) setSel(k); });
    b.addEventListener("focus", () => { if (!locked) setSel(k); });
    b.addEventListener("click", () => { const un = sel === k && locked; setSel(un ? -1 : k, !un); });
  });

  // Uscita del puntatore dal blocco (atomo + legenda + pulsante progetto) o tap fuori: torna alla dimensione ridotta, anche se bloccato
  const layout = cv.closest(".atom-layout") || list.parentElement;
  const release = () => { if (sel >= 0) setSel(-1, false); };
  layout.addEventListener("pointerleave", (e) => { if (e.pointerType === "mouse" || e.pointerType === "pen") release(); });
  layout.addEventListener("mouseleave", release);
  layout.addEventListener("focusout", (e) => { if (!layout.contains(e.relatedTarget)) release(); });
  document.addEventListener("pointerdown", (e) => { if (e.pointerType !== "mouse" && !layout.contains(e.target)) release(); });
  document.addEventListener("touchend", (e) => { if (!layout.contains(e.target)) release(); }, { passive: true });
  btns.forEach((b) => b.addEventListener("mouseleave", () => { if (!locked) release(); }));
  cv.addEventListener("pointerleave", () => { if (!locked) release(); });

  const pt = (e) => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) * W / r.width, (e.clientY - r.top) * W / r.height]; };
  const find = (e) => {
    const [x, y] = pt(e); let b, bd = 1e9;
    hit.forEach((h) => { const d = Math.hypot(h.x - x, h.y - y); if (d < h.r + 8 && d < bd) { bd = d; b = h; } });
    return b;
  };
  cv.addEventListener("pointermove", (e) => {
    if (e.pointerType !== "mouse" || locked) return;
    const h = find(e); if (h) setSel(h.i);
  });
  cv.addEventListener("click", (e) => {
    const h = find(e);
    if (h && !(h.i === sel && locked)) setSel(h.i, true); else setSel(-1, false);
  });

  function pos(i, k = 1) {
    const o = i % 3, ph = Math.floor(i / 3) * Math.PI + o + t * (1 + o * 0.25), R = R0 * k;
    const x = R * Math.cos(ph), y = R * Math.sin(ph) * Math.cos(TILT[o]), z = R * Math.sin(ph) * Math.sin(TILT[o]);
    const ca = Math.cos(ang), sa = Math.sin(ang), x2 = x * ca + z * sa, z2 = -x * sa + z * ca, p = 500 / (500 + z2);
    return { x: 210 + x2 * p, y: 210 + y * p, z: z2, s: p };
  }
  function sphere(x, y, r, base, alpha = 1) {
    c.globalAlpha = alpha;
    const g = c.createRadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r);
    g.addColorStop(0, "#fff"); g.addColorStop(0.45, base); g.addColorStop(1, rgba(base, 0.55));
    c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.globalAlpha = 1;
  }
  function nucleus() {
    if (!isLight()) {
      c.fillStyle = css("--atom-nucleus"); c.beginPath(); c.arc(210, 210, 16, 0, 7); c.fill(); return;
    }
    [[0, 0, "#c0392b"], [10, -4, "#9aa3ad"], [-9, -6, "#c0392b"], [-5, 9, "#9aa3ad"], [8, 8, "#c0392b"], [-12, 5, "#9aa3ad"], [2, -12, "#9aa3ad"]]
      .forEach(([dx, dy, b]) => sphere(210 + dx * 1.5, 210 + dy * 1.5, 13, b));
  }
  const dot = (x, y, r, cl, a) => { c.fillStyle = rgba(cl, a); c.beginPath(); c.arc(x, y, Math.max(0.5, r), 0, 7); c.fill(); };
  const halo = (e, cl, R, a) => {
    const g = c.createRadialGradient(e.x, e.y, 0, e.x, e.y, R);
    g.addColorStop(0, rgba(cl, a)); g.addColorStop(1, rgba(cl, 0));
    c.fillStyle = g; c.beginPath(); c.arc(e.x, e.y, R, 0, 7); c.fill();
  };
  // linee chiuse di campo tipo dipolo, puntini che scorrono verso il nucleo
  function flux(e, cl, rt) {
    const a0 = Math.atan2(210 - e.y, 210 - e.x), ca = Math.cos(a0), sa = Math.sin(a0);
    halo(e, cl, 24 * e.s, 0.3); c.lineWidth = 1.4;
    for (let k = 0; k < 5; k++) {
      const L = (22 + k * 12) * e.s;
      [1, -1].forEach((sg) => {
        const P = (u) => {
          const th = u * Math.PI, r = L * Math.sin(th) ** 2, lx = r * Math.cos(th), ly = sg * r * Math.sin(th) * 0.9;
          return [e.x + lx * ca - ly * sa, e.y + lx * sa + ly * ca];
        };
        c.strokeStyle = rgba(cl, 0.7 - k * 0.1); c.beginPath();
        for (let q = 0; q <= 32; q++) { const [x, y] = P(q / 32); q ? c.lineTo(x, y) : c.moveTo(x, y); }
        c.stroke();
        const [x, y] = P((rt * 0.35 + k * 0.21 + (sg > 0 ? 0 : 0.5)) % 1);
        dot(x, y, 2.6 * e.s, "#ffffff", 0.95); dot(x, y, 5 * e.s, cl, 0.5);
      });
    }
    return 11 * e.s;
  }

  function draw(now) {
    const rt = mqRM.matches ? 1.3 : now / 1000;
    c.setTransform(scale, 0, 0, scale, 0, 0);
    c.clearRect(0, 0, W, W);
    c.lineWidth = 1.3; c.strokeStyle = isLight() ? "rgba(95,104,116,.6)" : css("--line");
    [0, 1, 2].forEach((o) => {
      c.beginPath();
      for (let q = 0; q <= 64; q++) {
        const ph = q / 64 * 6.283, x = R0 * Math.cos(ph), y = R0 * Math.sin(ph) * Math.cos(TILT[o]), z = R0 * Math.sin(ph) * Math.sin(TILT[o]);
        const ca = Math.cos(ang), sa = Math.sin(ang), x2 = x * ca + z * sa, z2 = -x * sa + z * ca, p = 500 / (500 + z2);
        q ? c.lineTo(210 + x2 * p, 210 + y * p) : c.moveTo(210 + x2 * p, 210 + y * p);
      }
      c.stroke();
    });
    const L = items.map((_, i) => ({ i, ...pos(i) })).sort((a, b) => b.z - a.z);
    hit = [];
    const base = isLight() ? "#6b7280" : css("--mint");
    let drew = false;
    const drawNuc = () => { if (!drew) { drew = true; nucleus(); } };
    L.forEach((e) => {
      if (e.z < 0) drawNuc();
      if (e.i === sel) {
        const cl = col(e.i);
        c.save(); const r = flux(e, cl, rt); c.restore(); c.globalAlpha = 1;
        sphere(e.x, e.y, r, cl);
        c.fillStyle = "#fff"; c.beginPath(); c.arc(e.x - r * 0.3, e.y - r * 0.3, r * 0.22, 0, 7); c.fill();
        hit.push({ i: e.i, x: e.x, y: e.y, r: Math.max(r, 22) });
      } else {
        const r = 11 * e.s;
        sphere(e.x, e.y, r, base, 0.55 + 0.45 * e.s / 1.4);
        hit.push({ i: e.i, x: e.x, y: e.y, r: Math.max(r, 22) });
      }
    });
    drawNuc();
  }

  const visible = () => !panel.hidden && cv.offsetWidth > 0 && !document.hidden;
  function frame(now) {
    raf = 0;
    if (!visible() || mqRM.matches) return;
    const calm = sel < 0 ? 1 : 0.35;
    t += 0.01 * calm; ang += 0.004 * calm;
    draw(now);
    raf = requestAnimationFrame(frame);
  }
  function resize() {
    const w = cv.clientWidth;
    if (!w) return;
    const px = Math.round(w * Math.min(window.devicePixelRatio || 1, 2));
    if (cv.width !== px) { cv.width = px; cv.height = px; }
    scale = cv.width / W;
    draw(performance.now());
  }
  function sync() {
    if (visible()) {
      resize();
      if (!raf && !mqRM.matches) raf = requestAnimationFrame(frame);
    } else if (raf) {
      cancelAnimationFrame(raf); raf = 0;
    }
  }

  new MutationObserver(sync).observe(panel, { attributes: true, attributeFilter: ["hidden", "class"] });
  new ResizeObserver(sync).observe(cv.parentElement);
  new MutationObserver(refreshLegend).observe(body, { attributes: true, attributeFilter: ["data-theme"] });
  new MutationObserver(refreshLegend).observe(list, { childList: true, characterData: true, subtree: true });
  document.addEventListener("langchange", refreshLegend);
  document.addEventListener("visibilitychange", sync);
  mqRM.addEventListener("change", sync);

  refreshLegend();
  sync();
})();
