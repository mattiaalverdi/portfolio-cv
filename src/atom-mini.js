/* Atomi delle card dei gruppi di skill (#skills .skill-group): orbite con elettroni e linee di flusso magnetico.
   Una sola rAF per tutti i canvas; ferma se il pannello Skills è nascosto; frame fisso con prefers-reduced-motion. */
(() => {
  const panel = document.getElementById("skills");
  const cards = [...document.querySelectorAll("#skills .skill-group")];
  if (!panel || !cards.length) return;

  const body = document.body;
  const mqRM = matchMedia("(prefers-reduced-motion: reduce)");
  const S = 48, C0 = S / 2, RX = 22, RY = 9.8, ROT = [55, -55].map((d) => d * Math.PI / 180);
  const PAL = { dark: { orbit: "rgba(166,154,255,.55)", flux: "#89f0d0", nuc: "#ffd166" }, light: { orbit: "rgba(95,104,116,.6)", flux: "#066b57", nuc: "#8a5a00" } };
  const rgba = (h, a) => { const n = parseInt(h.slice(1), 16); return `rgba(${n >> 16},${n >> 8 & 255},${n & 255},${a})`; };

  const atoms = cards.map((card, i) => {
    const cv = document.createElement("canvas");
    cv.className = "mini-atom";
    cv.setAttribute("aria-hidden", "true");
    card.appendChild(cv);
    return { cv, c: cv.getContext("2d"), off: i * 1.7 };
  });

  const orbitPt = (o, ph) => {
    const x = RX * Math.cos(ph), y = RY * Math.sin(ph), ca = Math.cos(ROT[o]), sa = Math.sin(ROT[o]);
    return [C0 + x * ca - y * sa, C0 + x * sa + y * ca];
  };

  function draw(a, now) {
    const { c, cv } = a, k = cv.width / S, pal = PAL[body.dataset.theme === "light" ? "light" : "dark"];
    const t = (mqRM.matches ? 1.3 : now / 1000) + a.off;
    c.setTransform(k, 0, 0, k, 0, 0);
    c.clearRect(0, 0, S, S);
    c.lineWidth = 0.9; c.strokeStyle = pal.orbit;
    ROT.forEach((_, o) => {
      c.beginPath();
      for (let q = 0; q <= 48; q++) { const [x, y] = orbitPt(o, q / 48 * 6.283); q ? c.lineTo(x, y) : c.moveTo(x, y); }
      c.stroke();
    });
    c.fillStyle = pal.nuc; c.beginPath(); c.arc(C0, C0, 2.6, 0, 7); c.fill();
    ROT.forEach((_, o) => {
      const [ex, ey] = orbitPt(o, t * (1.1 + o * 0.3) + o * 2);
      const a0 = Math.atan2(C0 - ey, C0 - ex), ca = Math.cos(a0), sa = Math.sin(a0);
      for (let n = 0; n < 3; n++) {
        const L = 4 + n * 3.2;
        [1, -1].forEach((sg) => {
          const P = (u) => {
            const th = u * Math.PI, r = L * Math.sin(th) ** 2, lx = r * Math.cos(th), ly = sg * r * Math.sin(th) * 0.9;
            return [ex + lx * ca - ly * sa, ey + lx * sa + ly * ca];
          };
          c.strokeStyle = rgba(pal.flux, 0.75 - n * 0.15); c.lineWidth = 0.7; c.beginPath();
          for (let q = 0; q <= 20; q++) { const [x, y] = P(q / 20); q ? c.lineTo(x, y) : c.moveTo(x, y); }
          c.stroke();
          const [x, y] = P((t * 0.35 + n * 0.21 + (sg > 0 ? 0 : 0.5)) % 1);
          c.fillStyle = rgba(pal.flux, 0.95); c.beginPath(); c.arc(x, y, 0.8, 0, 7); c.fill();
        });
      }
      const g = c.createRadialGradient(ex, ey, 0, ex, ey, 6);
      g.addColorStop(0, rgba(pal.flux, 0.5)); g.addColorStop(1, rgba(pal.flux, 0));
      c.fillStyle = g; c.beginPath(); c.arc(ex, ey, 6, 0, 7); c.fill();
      c.fillStyle = pal.flux; c.beginPath(); c.arc(ex, ey, 2, 0, 7); c.fill();
      c.fillStyle = "#fff"; c.beginPath(); c.arc(ex - 0.6, ey - 0.6, 0.7, 0, 7); c.fill();
    });
  }

  let raf = 0;
  const visible = () => !panel.hidden && !document.hidden;
  const drawAll = (now) => atoms.forEach((a) => { if (a.cv.width) draw(a, now); });
  function frame(now) {
    raf = 0;
    if (!visible() || mqRM.matches) return;
    drawAll(now);
    raf = requestAnimationFrame(frame);
  }
  function resize() {
    atoms.forEach((a) => {
      const w = a.cv.clientWidth;
      if (!w) return;
      const px = Math.round(w * Math.min(window.devicePixelRatio || 1, 2));
      if (a.cv.width !== px) { a.cv.width = px; a.cv.height = px; }
    });
    drawAll(performance.now());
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
  new MutationObserver(() => drawAll(performance.now())).observe(body, { attributes: true, attributeFilter: ["data-theme"] });
  addEventListener("resize", sync);
  document.addEventListener("visibilitychange", sync);
  mqRM.addEventListener("change", sync);
  sync();
})();
