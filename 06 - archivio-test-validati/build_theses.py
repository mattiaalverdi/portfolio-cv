import re, shutil, os, sys
sys.stdout.reconfigure(encoding="utf-8")
root = os.path.dirname(os.path.abspath(__file__))
site = os.path.join(os.path.dirname(root), "src")
idx_path = os.path.join(site, "index.html")
html = open(idx_path, encoding="utf-8").read()

def body(src, prefix, folder, h2id, srcnote):
    t = open(os.path.join(root, src, "index.html"), encoding="utf-8").read()
    m = re.search(r"<main>(.*?)</main>", t, re.S)
    b = m.group(1)
    b = re.sub(r'<p class="note">.*?</p>', '<p class="source-note">%s</p>' % srcnote, b, flags=re.S)
    b = re.sub(r"<h1>(.*?)</h1>", r'<h2 id="%s">\1</h2>' % h2id, b, count=1, flags=re.S)
    b = b.replace('src="img/', 'src="img/%s/' % folder)
    b = b.replace('<img ', '<img loading="lazy" ')
    b = re.sub(r'id="s(\d)"', r'id="%s-s\1"' % prefix, b)
    b = re.sub(r'href="#s(\d)"', r'href="#%s-s\1"' % prefix, b)
    b = b.replace('<p class="eyebrow">', '<p class="eyebrow">', 1)
    return b

def copy_imgs(src, folder):
    dst = os.path.join(site, "img", folder)
    os.makedirs(dst, exist_ok=True)
    for f in os.listdir(os.path.join(root, src, "img")):
        shutil.copy2(os.path.join(root, src, "img", f), dst)

bach = body("bachelor-test/test1", "b", "bachelor", "detail-1-title",
            "Source: thesis presentation “Caratterizzazione di un thruster per drone”, 21 September 2021 (translated and condensed). Figures are cropped from the presentation.")
mast = body("thesis-test/test1", "m", "thesis", "detail-2-title",
            "Source: master’s thesis “Progettazione, sviluppo e test del sistema di controllo di una stazione di caratterizzazione per amplificatori TWPA” (translated and condensed). Figures are taken from the thesis PDF.")
copy_imgs("bachelor-test/test1", "bachelor")
copy_imgs("thesis-test/test1", "thesis")

def replace_panel(h, pid, back_key, back_text, inner):
    pat = re.compile(r'(<section class="section-shell section-block panel detail-panel" id="%s".*?hidden>\s*<button[^>]*>[^<]*</button>\s*).*?(\s*</section>)' % pid, re.S)
    new = r'\1<div class="detail-content thesis-page">%s</div>\2' % inner.replace("\\", "\\\\")
    out, n = pat.subn(lambda m: m.group(1) + '<div class="detail-content thesis-page">' + inner + '</div>' + m.group(2), h, count=1)
    assert n == 1, pid
    return out

html = replace_panel(html, "detail-1", None, None, bach)
html = replace_panel(html, "detail-2", None, None, mast)
open(idx_path, "w", encoding="utf-8", newline="").write(html)
print("ok", len(html))
