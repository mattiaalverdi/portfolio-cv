import fitz, re, os, sys
sys.stdout.reconfigure(encoding="utf-8")
base = os.path.dirname(os.path.abspath(__file__))
pdf = os.path.join(base, "..", "..", "00 - input", "Alverdi_Mattia (1).pdf")
out = os.path.join(base, "test1", "img")
os.makedirs(out, exist_ok=True)
d = fitz.open(pdf)
# figura -> pagina PDF (1-based)
figs = {"2.2": 22, "2.7": 27, "2.10": 29, "2.12": 32, "2.13": 33, "3.1": 49, 
        "3.23": 75, "4.4": 79, "4.19": 100, "4.20": 101, "5.1": 105, 
        "5.7": 112, "5.9": 114}
for num, pg in figs.items():
    page = d[pg - 1]
    cap = None
    for b in page.get_text("blocks"):
        if re.match(r"\s*Figura %s:" % re.escape(num), b[4]):
            cap = fitz.Rect(b[:4])
            break
    if cap is None:
        print("NO CAP", num); continue
    rects = [fitz.Rect(i["bbox"]) for i in page.get_image_info()]
    try:
        rects += [fitz.Rect(r) for r in page.cluster_drawings()]
    except Exception:
        pass
    rects = [r for r in rects if r.y1 <= cap.y0 + 6 and r.width > 40 and r.height > 25]
    if not rects:
        print("NO FIG", num); continue
    near = max(r.y1 for r in rects)
    sel = [r for r in rects if r.y1 > near - 4]
    # allarga a tutti i rettangoli che toccano la regione selezionata
    u = fitz.Rect(sel[0])
    for r in sel[1:]:
        u |= r
    for _ in range(5):
        for r in rects:
            if r.intersects(u) or abs(r.y1 - u.y0) < 8:
                u |= r
    u = fitz.Rect(u.x0 - 4, u.y0 - 4, u.x1 + 4, cap.y0 - 1) & page.rect
    pix = page.get_pixmap(clip=u, dpi=150)
    pix.save(os.path.join(out, "fig%s.png" % num.replace(".", "_")))
    print(num, [round(v) for v in u], pix.width, pix.height)
