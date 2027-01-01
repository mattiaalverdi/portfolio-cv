/* Turtle Pond: lightbox galleria e viewer zoom/pan per i disegni. Tema e lingua sono gestiti dal portfolio (index.html). */
(function () {
  "use strict";
  var panel = document.getElementById("detail-4");
  var lb = document.getElementById("t-lb");
  var dz = document.getElementById("t-dz");
  if (!panel || !lb || !dz) return;
  document.body.appendChild(lb);
  document.body.appendChild(dz);

  var lbImg = lb.querySelector("img"), lbCap = lb.querySelector(".t-cap");
  var figs = [], idx = 0, opener = null;

  function fullSrc(fig) { return "img/turtlepond/" + fig.dataset.f + ".jpg"; }
  function showLb(i) {
    idx = (i + figs.length) % figs.length;
    var fig = figs[idx], cap = fig.querySelector("figcaption");
    lbImg.src = fullSrc(fig);
    lbImg.alt = fig.querySelector("img").alt;
    lbCap.textContent = cap ? cap.textContent : "";
  }
  function openLb(fig) {
    figs = Array.prototype.slice.call(panel.querySelectorAll("figure.ph"));
    opener = document.activeElement;
    showLb(figs.indexOf(fig));
    lb.hidden = false;
    lb.querySelector(".x").focus();
  }

  /* viewer */
  var dzImg = dz.querySelector("img");
  var s = 1, fit = 1, tx = 0, ty = 0, pts = {}, lastDist = 0;
  function apply() { dzImg.style.transform = "translate(" + tx + "px," + ty + "px) scale(" + s + ")"; }
  function reset() {
    var w = dzImg.naturalWidth || 1, h = dzImg.naturalHeight || 1;
    fit = Math.min(dz.clientWidth / w, dz.clientHeight / h) * 0.95;
    s = fit; tx = (dz.clientWidth - w * s) / 2; ty = (dz.clientHeight - h * s) / 2; apply();
  }
  function zoomAt(f, cx, cy) {
    var n = Math.max(fit * 0.5, Math.min(fit * 12, s * f)); f = n / s;
    tx = cx - (cx - tx) * f; ty = cy - (cy - ty) * f; s = n; apply();
  }
  function openDz(src, label) {
    opener = document.activeElement;
    dzImg.onload = reset;
    dzImg.alt = label || "";
    dzImg.src = src;
    dz.hidden = false;
    dz.querySelector(".x").focus();
    if (dzImg.complete && dzImg.naturalWidth) reset();
  }
  function closeAll() {
    var was = !lb.hidden || !dz.hidden;
    lb.hidden = true; dz.hidden = true; lbImg.removeAttribute("src"); pts = {};
    if (was && opener && opener.focus) { try { opener.focus(); } catch (e) {} }
  }

  panel.addEventListener("click", function (e) {
    var fig = e.target.closest && e.target.closest("figure.ph");
    if (fig && e.target.tagName === "IMG") return openLb(fig);
    var d = e.target.closest && e.target.closest(".t-drawing");
    if (d) openDz(d.dataset.src, d.getAttribute("aria-label"));
  });
  lb.addEventListener("click", function (e) {
    if (e.target.closest(".x") || e.target === lb) closeAll();
    else if (e.target.closest(".p")) showLb(idx - 1);
    else if (e.target.closest(".n")) showLb(idx + 1);
  });
  var sx = null;
  lb.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener("touchend", function (e) {
    if (sx === null) return;
    var dx = e.changedTouches[0].clientX - sx; sx = null;
    if (Math.abs(dx) > 50) showLb(idx + (dx < 0 ? 1 : -1));
  });

  dz.addEventListener("click", function (e) {
    if (e.target.closest(".x")) return closeAll();
    var b = e.target.closest("[data-z]");
    if (!b) return;
    var cx = dz.clientWidth / 2, cy = dz.clientHeight / 2;
    if (b.dataset.z === "in") zoomAt(1.4, cx, cy);
    else if (b.dataset.z === "out") zoomAt(1 / 1.4, cx, cy);
    else reset();
  });
  dz.addEventListener("wheel", function (e) {
    e.preventDefault();
    zoomAt(e.deltaY < 0 ? 1.15 : 1 / 1.15, e.clientX, e.clientY);
  }, { passive: false });
  dz.addEventListener("dblclick", reset);
  dz.addEventListener("pointerdown", function (e) {
    if (e.target.closest("button")) return;
    dz.setPointerCapture(e.pointerId);
    pts[e.pointerId] = { x: e.clientX, y: e.clientY };
    dz.classList.add("drag");
    lastDist = 0;
  });
  dz.addEventListener("pointermove", function (e) {
    var p = pts[e.pointerId];
    if (!p) return;
    var ids = Object.keys(pts);
    if (ids.length === 2) {
      pts[e.pointerId] = { x: e.clientX, y: e.clientY };
      var a = pts[ids[0]], b = pts[ids[1]], dist = Math.hypot(a.x - b.x, a.y - b.y);
      if (lastDist) zoomAt(dist / lastDist, (a.x + b.x) / 2, (a.y + b.y) / 2);
      lastDist = dist;
    } else {
      tx += e.clientX - p.x; ty += e.clientY - p.y;
      pts[e.pointerId] = { x: e.clientX, y: e.clientY };
      apply();
    }
  });
  function up(e) { delete pts[e.pointerId]; lastDist = 0; if (!Object.keys(pts).length) dz.classList.remove("drag"); }
  dz.addEventListener("pointerup", up);
  dz.addEventListener("pointercancel", up);
  window.addEventListener("resize", function () { if (!dz.hidden) reset(); });

  document.addEventListener("keydown", function (e) {
    if (lb.hidden && dz.hidden) return;
    if (e.key === "Escape") { e.stopPropagation(); closeAll(); }
    else if (!lb.hidden && e.key === "ArrowLeft") showLb(idx - 1);
    else if (!lb.hidden && e.key === "ArrowRight") showLb(idx + 1);
    else if (!dz.hidden && (e.key === "+" || e.key === "=")) zoomAt(1.3, dz.clientWidth / 2, dz.clientHeight / 2);
    else if (!dz.hidden && e.key === "-") zoomAt(1 / 1.3, dz.clientWidth / 2, dz.clientHeight / 2);
    else if (!dz.hidden && e.key === "0") reset();
  }, true);

  /* cambio lingua: la didascalia del lightbox segue il dizionario */
  document.addEventListener("langchange", function () { if (!lb.hidden) showLb(idx); });
  /* uscita dal pannello (navigazione/History API): chiude gli overlay */
  window.addEventListener("popstate", closeAll);
  new MutationObserver(function () { if (panel.hidden) closeAll(); }).observe(panel, { attributes: true, attributeFilter: ["hidden"] });
})();
