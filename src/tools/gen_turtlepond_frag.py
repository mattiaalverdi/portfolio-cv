"""Genera i frammenti per l'integrazione di Turtle Pond nel portfolio (card + pagina di dettaglio + chiavi EN/IT).

Uso (dalla cartella portfolio-cv):  python src/tools/gen_turtlepond_frag.py
Scrive in src/turtlepond/: _frag-card.html, _frag-detail.html, _frag-i18n.json.
Unica sorgente dei testi: EN e IT stanno qui, affiancati, così HTML e JSON restano allineati.
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "turtlepond"
IM = "img/turtlepond/"
TR = {"en": {}, "it": {}}


def reg(key, en, it):
    TR["en"][key] = en
    TR["it"][key] = it
    return en


def el(tag, key, en, it, attrs=""):
    reg(key, en, it)
    a = (" " + attrs) if attrs else ""
    return f'<{tag}{a} data-content-key="{key}">{en}</{tag}>'


def cattr(attr, key, en, it):
    reg(key, en, it)
    return f'data-content-attr="{attr}:{key}" {attr}="{en}"'


# ---------- foto: (file, EN, IT) ----------
PH = {
    "ex-minipond": ("The old 300 L mini pond · April 2025", "Il vecchio mini laghetto da 300 L · aprile 2025"),
    "location": ("The spot in the garden before digging · April 2025", "Il punto in giardino prima dello scavo · aprile 2025"),
    "watermatrix": ("Home-made water-matrix block · April 2025", "Blocco water-matrix fatto in casa · aprile 2025"),
    "material1": ("Stones and pipes ready · April 2025", "Pietre e tubi pronti · aprile 2025"),
    "scavo": ("The hole takes shape · May 2025", "La buca prende forma · maggio 2025"),
    "material2": ("More materials waiting to be used · May 2025", "Altri materiali in attesa di essere usati · maggio 2025"),
    "first-test": ("First test with water · May 2025", "Primo test con l’acqua · maggio 2025"),
    "arrivo-inquilini": ("The tenants arrive · June 2025", "Arrivano gli inquilini · giugno 2025"),
    "filtro-quadro": ("External filter and electrical panel · August 2025", "Filtro esterno e quadro elettrico · agosto 2025"),
    "agosto25": ("The pond in late summer · August 2025", "Il laghetto a fine estate · agosto 2025"),
    "cascata-torrente": ("Waterfall and stream · August 2025", "Cascata e torrente · agosto 2025"),
    "check-flora": ("Checking the plants · January 2026", "Controllo delle piante · gennaio 2026"),
    "agosto26": ("The pond one year later · June 2026", "Il laghetto un anno dopo · giugno 2026"),
    "rusciello": ("The little stream, planted · Summer 2026", "Il rusciello, piantumato · estate 2026"),
    "primo-inverno": ("First winter under cover · January 2026", "Il primo inverno sotto copertura · gennaio 2026"),
    "inquilini-pt2": ("Settling in · June 2025", "Presa di confidenza · giugno 2025"),
    "inquilini-pt3": ("Basking on the stones · June 2025", "Al sole sulle pietre · giugno 2025"),
    "estate2026": ("Summer 2026", "Estate 2026"),
    "update-quadro": ("The electrical panel, updated", "Il quadro elettrico, aggiornato"),
}
for f, (en, it) in PH.items():
    reg(f"d4.ph.{f}", en, it)


def fig(f):
    en = PH[f][0]
    return (f'<figure class="ph" data-f="{f}"><img loading="lazy" src="{IM}thumb-{f}.jpg" '
            f'{cattr("alt", "d4.ph." + f, en, PH[f][1])}>'
            f'<figcaption data-content-key="d4.ph.{f}">{en}</figcaption></figure>')


def phrow(*fs):
    return '<div class="t-phrow">' + "".join(fig(f) for f in fs) + "</div>"


def h2(n, key, label_en, label_it, title_en, title_it):
    reg(key, f"<span>{n:02d} · {label_en}</span>{title_en}", f"<span>{n:02d} · {label_it}</span>{title_it}")
    return f'<h2 id="t-s{n}" data-content-key="{key}">{TR["en"][key]}</h2>'


def p(key, en, it, cls=""):
    return el("p", key, en, it, f'class="{cls}"' if cls else "")


def table(head, rows, key):
    """head: [(en,it)], rows: lista di righe; ogni cella (en,it) oppure str letterale (non tradotta) oppure dict con colspan/rowspan."""
    hs = "".join(el("th", f"{key}.h{i + 1}", *h) for i, h in enumerate(head))
    body = ""
    for r, row in enumerate(rows, 1):
        tds = ""
        for c, cell in enumerate(row, 1):
            attrs = ""
            if isinstance(cell, dict):
                attrs = cell.get("attrs", "")
                cell = cell["t"]
            if isinstance(cell, str):
                tds += f"<td{(' ' + attrs) if attrs else ''}>{cell}</td>"
            else:
                tds += el("td", f"{key}.r{r}c{c}", cell[0], cell[1], attrs)
        body += f"<tr>{tds}</tr>"
    return f'<div class="t-table-wrap"><table><thead><tr>{hs}</tr></thead><tbody>{body}</tbody></table></div>'


# ---------- CARD (sezione Projects) ----------
reg("projects.type.personal", "Personal", "Personale")
reg("projects.aria.05", "Open Turtle Pond project details", "Apri i dettagli del progetto Turtle Pond")
card = f'''<a {cattr("aria-label", "projects.aria.05", "Open Turtle Pond project details", "Apri i dettagli del progetto Turtle Pond")} class="project-card thesis-card project-trigger" href="#detail-4" data-panel="detail-4">
            <img {cattr("alt", "projects.alt.04", "Turtle pond in late summer, with the stream and waterfall on the right", "Il laghetto per tartarughe a fine estate, con torrente e cascata sulla destra")} class="project-thumb" src="{IM}card.jpg" loading="lazy">
            <div class="project-topline">
              <span class="project-number">04</span>
              <span class="type-badge" data-content-key="projects.type.personal">Personal</span>
              <span class="project-date">{'<time datetime="2025-04" data-content-key="projects.turtle.start">' + reg("projects.turtle.start", "Apr 2025", "Apr 2025") + '</time>'} — {el("span", "projects.turtle.end", "ongoing", "in corso")}</span>
            </div>
            {el("h3", "projects.turtle.title", "Turtle Pond", "Turtle Pond")}
            {el("p", "projects.turtle.subtitle", "Personal project · Home garden", "Progetto personale · Giardino di casa", 'class="project-subtitle"')}
            {el("p", "projects.turtle.description", "From a 300&nbsp;L mini pond to a hand-dug, filtered and automated 1,200&nbsp;L pond for two freshwater turtles: design drawings, water system, seasonal operation and a photo timeline.", "Da un mini laghetto da 300&nbsp;L a un laghetto da 1.200&nbsp;L scavato a mano, filtrato e automatizzato per due tartarughe d’acqua dolce: disegni di progetto, impianto idraulico, funzionamento stagionale e cronologia fotografica.")}
            <div data-content-attr="aria-label:projects.aria.02" class="tag-row" aria-label="Project themes">
              {el("span", "projects.turtle.tag1", "Water system", "Impianto idraulico")}{el("span", "projects.turtle.tag2", "Filtration", "Filtrazione")}{el("span", "projects.turtle.tag3", "Automation", "Automazione")}
            </div>
            <span class="card-cta"><span data-content-key="projects.view">View details</span> <span aria-hidden="true">→</span></span>
          </a>'''

# ---------- DETTAGLIO ----------
reg("back.projects.turtle", "← Projects", "← Progetti")
S = []  # sezioni

# Testata
head = f'''<div class="r-head">
            <div class="r-head-text">
            {el("p", "d4.p.01", "Projects · Personal project · Apr 2025 — ongoing", "Progetti · Progetto personale · Apr 2025 — in corso", 'class="eyebrow"')}
          {el("h2", "d4.h2.01", "Turtle Pond", "Turtle Pond", 'id="detail-4-title"')}
          {el("p", "d4.p.02", "A personal project: from a 300&nbsp;L mini pond to a hand-dug, filtered and automated 1,200&nbsp;L pond for two freshwater turtles. Started in spring 2025, still evolving.", "Un progetto personale: da un mini laghetto da 300&nbsp;L a un laghetto da 1.200&nbsp;L scavato a mano, filtrato e automatizzato per due tartarughe d’acqua dolce. Iniziato nella primavera 2025, ancora in evoluzione.", 'class="lede"')}
          {el("div", "d4.div.01", "<span>Hand-dug pond</span><span>Water system</span><span>Filtration</span><span>Automation</span><span>Design drawings</span><span>Maintenance plan</span>", "<span>Laghetto scavato a mano</span><span>Impianto idraulico</span><span>Filtrazione</span><span>Automazione</span><span>Disegni di progetto</span><span>Piano di manutenzione</span>", 'class="tag-row"')}
            </div>
            <figure class="hero-photo"><img loading="lazy" src="{IM}thumb-agosto25.jpg" {cattr("alt", "d4.alt.01", "The turtle pond in late summer", "Il laghetto per tartarughe a fine estate")}>{el("figcaption", "d4.cap.01", "The pond in late summer · August 2025", "Il laghetto a fine estate · agosto 2025")}</figure>
          </div>'''

toc_items = [
    ("Timeline", "Cronologia"), ("Why", "Perché"), ("Design", "Progetto"), ("Drawing", "Disegno"), ("Plant", "Impianto"),
    ("Electrical", "Elettrico"), ("Winter", "Inverno"), ("Maintenance", "Manutenzione"), ("Gallery", "Galleria"),
]
toc = '<nav data-content-attr="aria-label:d1.aria.01" class="toc" aria-label="Sections">' + "".join(
    el("a", f"d4.a.{i:02d}", f"{i} {en}", f"{i} {it}", f'href="#t-s{i}"') for i, (en, it) in enumerate(toc_items, 1)) + "</nav>"

facts = '<div class="r-facts">' + "".join(
    el("div", f"d4.div.{i:02d}", en, it, 'class="r-fact"') for i, (en, it) in enumerate([
        ("<b>Volume</b>~1,200 L", "<b>Volume</b>~1.200 L"),
        ("<b>Surface</b>~2 × 3 m", "<b>Superficie</b>~2 × 3 m"),
        ("<b>Maximum depth</b>1,200 mm", "<b>Profondità massima</b>1.200 mm"),
        ("<b>Pumps</b>2 submerged", "<b>Pompe</b>2 sommerse"),
    ], 2)) + "</div>"

# 1 Cronologia
tl = [
    ("Apr 2025 · Planning", "The old 300&nbsp;L mini pond is too small: time to design a bigger one. Materials and the home-made water-matrix block get ready.",
     "Apr 2025 · Progettazione", "Il vecchio mini laghetto da 300&nbsp;L è troppo piccolo: è ora di progettarne uno più grande. Si preparano i materiali e il blocco water-matrix fatto in casa."),
    ("May 2025 · Digging and first test", "The hole takes shape, then the first test with water.",
     "Mag 2025 · Scavo e primo test", "La buca prende forma, poi il primo test con l’acqua."),
    ("Jun 2025 · The tenants arrive", "The two turtles move in and settle down.",
     "Giu 2025 · Arrivano gli inquilini", "Le due tartarughe si trasferiscono e prendono confidenza."),
    ("Aug 2025 · Filter, panel and stream", "External filter, electrical panel, waterfall and stream complete the plant.",
     "Ago 2025 · Filtro, quadro e torrente", "Filtro esterno, quadro elettrico, cascata e torrente completano l’impianto."),
    ("Jan 2026 · First winter", "The pond goes through its first winter under cover.",
     "Gen 2026 · Primo inverno", "Il laghetto affronta il primo inverno sotto copertura."),
    ("Summer 2026 · One year later", "The planted stream and the pond, a year after the first test.",
     "Estate 2026 · Un anno dopo", "Il rusciello piantumato e il laghetto, un anno dopo il primo test."),
]
S.append(h2(1, "d4.h2.02", "TIMELINE", "CRONOLOGIA", "From a mini pond to 1,200 L", "Dal mini laghetto ai 1.200 L"))
S.append('<ol class="phases">' + "".join(
    el("li", f"d4.li.{i:02d}", f"<strong>{a}</strong><span>{b}</span>", f"<strong>{c}</strong><span>{d}</span>")
    for i, (a, b, c, d) in enumerate(tl, 1)) + "</ol>")

# 2 Perché
S.append(h2(2, "d4.h2.03", "WHY", "PERCHÉ", "Why a bigger pond", "Perché un laghetto più grande"))
S.append(p("d4.p.03", "The pond started as a small 300&nbsp;L mini pond: fine for the first months, too small as soon as the turtles and the plants grew. In spring 2025 I decided to dig a proper one. The shape is free-form, not a rectangle: it follows the space available in the garden and is built around a few simple ideas.",
           "Il laghetto è nato come un piccolo mini laghetto da 300&nbsp;L: andava bene per i primi mesi, ma è diventato troppo piccolo appena tartarughe e piante sono cresciute. Nella primavera 2025 ho deciso di scavarne uno vero. La forma è libera, non rettangolare: segue lo spazio disponibile in giardino ed è costruita attorno ad alcune idee semplici."))
S.append("<ul>" + "".join([
    el("li", "d4.li.07", "Different depths, so the animals can choose their temperature and the water can stay stable.", "Profondità diverse, così gli animali possono scegliere la propria temperatura e l’acqua resta stabile."),
    el("li", "d4.li.08", "A very shallow “beach” to bask and walk in easily.", "Una “spiaggia” molto bassa per crogiolarsi e camminare con facilità."),
    el("li", "d4.li.09", "Filtered water returning through a planted stream and a small waterfall, for cleaning and oxygenation.", "Acqua filtrata che ritorna attraverso un torrente piantumato e una piccola cascata, per pulizia e ossigenazione."),
]) + "</ul>")
S.append(phrow("ex-minipond", "location"))

# 3 Progetto
S.append(h2(3, "d4.h2.04", "DESIGN", "PROGETTO", "Depths and zones", "Profondità e zone"))
S.append(p("d4.p.04", "The maximum depth is <b>1,200&nbsp;mm</b>, where the deep intake of the main pump sits. The bottom is stepped so that the deepest water stays calm and at a stable temperature in winter.",
           "La profondità massima è <b>1.200&nbsp;mm</b>, dove si trova il pescaggio profondo della pompa principale. Il fondo è a gradoni, così l’acqua più profonda resta calma e a temperatura stabile in inverno."))
zones = [
    (("Deep pit", "Fossa profonda"), ("1,200 mm", "1.200 mm"), ("Deepest water, main pump intake", "Acqua più profonda, pescaggio della pompa principale")),
    (("Big step", "Gradino grande"), ("1,000 mm", "1.000 mm"), ("About 1 m², hosts a home-made water-matrix block and stones", "Circa 1 m², ospita un blocco water-matrix fatto in casa e pietre")),
    (("Middle step", "Gradino intermedio"), ("600 mm", "600 mm"), ("Transition between deep and shallow water", "Transizione tra acqua profonda e bassa")),
    (("Upper step", "Gradino alto"), ("300 mm", "300 mm"), ("Shallow zone", "Zona bassa")),
    (("Pump zone", "Zona pompe"), ("200 mm", "200 mm"), ("Where the main pump and the auxiliary pump sit and the filter inlet pipes start", "Dove stanno la pompa principale e quella ausiliaria e partono i tubi di ingresso al filtro")),
    (("Beach", "Spiaggia"), ("~50 mm", "~50 mm"), ("Basking and easy access", "Crogiolarsi al sole e accesso facile")),
    (("Slope", "Pendio"), ("rises", "sale"), ("A slope joining the low zone to the high one: rocks, soil and calla lilies", "Un pendio che unisce la zona bassa a quella alta: rocce, terra e calle")),
    (("Stream", "Torrente"), ("+400 mm", "+400 mm"), ("Winding path with a couple of bends, gravel and stones, raised 400 mm above the water surface; water returns to the pond through a waterfall on the side wall",
                                                        "Percorso sinuoso con un paio di curve, ghiaia e pietre, rialzato di 400 mm sopra il pelo dell’acqua; l’acqua rientra nel laghetto da una cascata sulla parete laterale")),
]
S.append(table([("Zone", "Zona"), ("Depth", "Profondità"), ("Role", "Funzione")], zones, "d4.zones"))
S.append(p("d4.p.05", "Depths are indicative, in mm below the water surface (the stream is +400 mm above it). The steps follow one another as a continuous profile, with rounded outlines.",
           "Le profondità sono indicative, in mm sotto il pelo dell’acqua (il torrente è a +400 mm sopra). I gradoni si susseguono come un profilo continuo, con contorni arrotondati.", "source-note"))
S.append(phrow("watermatrix", "material1", "scavo"))

# 4 Disegno
S.append(h2(4, "d4.h2.05", "DRAWING", "DISEGNO", "Cutaway and hydraulic flow", "Spaccato e flusso idraulico"))
S.append(p("d4.p.06", "A cutaway of the pond with numbered callouts, plus the hydraulic flow from pump to filter, stream and waterfall. Positions are approximate; depths are in mm. Click a drawing to enlarge it: wheel to zoom, drag to move.",
           "Uno spaccato del laghetto con richiami numerati, più il flusso idraulico dalla pompa al filtro, al torrente e alla cascata. Le posizioni sono approssimative; le profondità sono in mm. Clicca un disegno per ingrandirlo: rotella per lo zoom, trascina per spostare."))
draw = [("infografica-disegno", "Cutaway of the pond (click to enlarge)", "Spaccato del laghetto (clicca per ingrandire)"),
        ("infografica-legenda", "Legend of the numbered callouts (click to enlarge)", "Legenda dei richiami numerati (clicca per ingrandire)"),
        ("infografica-blocchi", "Hydraulic flow diagram (click to enlarge)", "Schema del flusso idraulico (clicca per ingrandire)")]
S.append('<div class="t-drawings">' + "".join(
    f'<button type="button" class="t-drawing" data-src="{IM}{f}.svg" {cattr("aria-label", f"d4.draw.{i}", en, it)}>'
    f'<img loading="lazy" src="{IM}{f}.svg" alt=""></button>' for i, (f, en, it) in enumerate(draw, 1)) + "</div>")

# 5 Impianto
S.append(h2(5, "d4.h2.06", "THE PLANT", "L’IMPIANTO", "Pumps, filter, stream and waterfall", "Pompe, filtro, torrente e cascata"))
pumps = [
    (("Main pump", "Pompa principale"), "90 W · 10,000 L/h", ("Deep, from the bottom", "Profondo, dal fondo"),
     ("07:00 to 24:00 (spring, summer, autumn); off in winter", "Dalle 07:00 alle 24:00 (primavera, estate, autunno); spenta in inverno")),
    (("Auxiliary pump", "Pompa ausiliaria"), "40 W · 3,000 L/h", ("Surface", "Superficie"),
     ("00:00 to 07:00 (spring, summer, autumn); on 24 h in winter", "Dalle 00:00 alle 07:00 (primavera, estate, autunno); accesa 24 h in inverno")),
]
S.append('<div class="t-card">' + el("h3", "d4.h3.01", "Main pump and auxiliary pump", "Pompa principale e pompa ausiliaria") +
         p("d4.p.07", "Both pumps work fully immersed, which keeps them cooled.", "Entrambe le pompe lavorano completamente immerse, il che le mantiene raffreddate.") +
         table([("Pump", "Pompa"), ("Rating", "Dati"), ("Intake", "Pescaggio"), ("Operation", "Funzionamento")], pumps, "d4.pumps") +
         p("d4.p.08", "The main pump draws through pipes that hug the pit walls down to the bottom. The auxiliary pump draws from the surface on purpose: it leaves the deep water undisturbed, so its temperature stays stable through winter.",
           "La pompa principale aspira tramite tubi che seguono le pareti della fossa fino al fondo. La pompa ausiliaria aspira di proposito dalla superficie: lascia indisturbata l’acqua profonda, così la sua temperatura resta stabile durante l’inverno.") + "</div>")
S.append('<div class="t-card">' + el("h3", "d4.h3.02", "External filter, two tanks", "Filtro esterno, due vasche") +
         p("d4.p.09", "<b>Tank 1 — mechanical + UV.</b> Retains the larger particles; water then collects in a zone with a UV stage that disinfects it and fights bacteria and algae.",
           "<b>Vasca 1 — meccanica + UV.</b> Trattiene le particelle più grandi; l’acqua si raccoglie poi in una zona con stadio UV che la disinfetta e contrasta batteri e alghe.") +
         p("d4.p.10", "<b>Tank 2 — biological.</b> Filter media where beneficial bacteria grow and break down organic waste, keeping the pond balanced.",
           "<b>Vasca 2 — biologica.</b> Materiale filtrante dove crescono batteri utili che demoliscono i rifiuti organici, mantenendo il laghetto in equilibrio.") +
         p("d4.p.11", "<b>Tank 3 — small buffer and outlet (removed).</b> A third tank acted as a small buffer and as the outlet towards the stream. It was removed after one season, and the outlet of tank 2 now feeds the stream directly.",
           "<b>Vasca 3 — piccolo polmone e uscita (rimossa).</b> Una terza vasca faceva da piccolo polmone e da uscita verso il torrente. È stata rimossa dopo una stagione e ora l’uscita della vasca 2 alimenta direttamente il torrente.") +
         phrow("first-test", "filtro-quadro") + "</div>")
S.append('<div class="t-card">' + el("h3", "d4.h3.03", "Stream and waterfall", "Torrente e cascata") +
         p("d4.p.12", "Raised 400&nbsp;mm above the water surface, filled with gravel and small-to-medium stones that keep the soil in place and the water clean. Plants grow in a stable, oxygen-rich environment, and an artificial waterfall on the side wall brings the water back to the pond, adding movement and aeration.",
           "Rialzato di 400&nbsp;mm sopra il pelo dell’acqua, riempito di ghiaia e pietre medio-piccole che trattengono il terreno e mantengono l’acqua pulita. Le piante crescono in un ambiente stabile e ricco di ossigeno, e una cascata artificiale sulla parete laterale riporta l’acqua nel laghetto, aggiungendo movimento e aerazione.") +
         phrow("cascata-torrente", "check-flora", "rusciello") + "</div>")

# 6 Elettrico
S.append(h2(6, "d4.h2.07", "ELECTRICAL", "ELETTRICO", "Electrical side", "Parte elettrica"))
S.append(p("d4.p.13", "A small electrical panel next to the filter provides isolation and protection against short circuits and overloads. A timed switch with a power relay starts the pumps automatically at set times; external push buttons allow manual on/off for direct control or maintenance.",
           "Un piccolo quadro elettrico accanto al filtro fornisce sezionamento e protezione da cortocircuiti e sovraccarichi. Un interruttore orario con relè di potenza avvia le pompe automaticamente a orari prestabiliti; pulsanti esterni permettono l’accensione e lo spegnimento manuale per il controllo diretto o la manutenzione."))
S.append(phrow("filtro-quadro", "update-quadro"))

# 7 Inverno
S.append(h2(7, "d4.h2.08", "OPERATION", "FUNZIONAMENTO", "Operation and winter", "Funzionamento e inverno"))
op = [
    [{"t": ("Spring, summer, autumn", "Primavera, estate, autunno"), "attrs": 'rowspan="2"'}, ("Main pump 90 W", "Pompa principale 90 W"), ("On until midnight (07:00 to 24:00)", "Accesa fino a mezzanotte (dalle 07:00 alle 24:00)")],
    [("Auxiliary pump 40 W", "Pompa ausiliaria 40 W"), ("Takes over from 00:00 to 07:00, then the main pump restarts", "Subentra dalle 00:00 alle 07:00, poi la pompa principale riparte")],
    [{"t": ("Winter", "Inverno"), "attrs": 'rowspan="3"'}, ("Main pump 90 W", "Pompa principale 90 W"), ("Off", "Spenta")],
    [("Auxiliary pump 40 W", "Pompa ausiliaria 40 W"), ("Always on", "Sempre accesa")],
    [("Heater 1 kW", "Riscaldatore 1 kW"), ("Timed 4 h, at night", "Temporizzato 4 h, di notte")],
]
S.append(table([("Season", "Stagione"), ("Device", "Dispositivo"), ("Schedule", "Programma")], op, "d4.op"))
S.append(p("d4.p.14", "The heater has no temperature target: the only goal is that the water never freezes. Keeping the water from getting too cold at night is enough, and avoiding strong heating avoids stressing the turtles.",
           "Il riscaldatore non ha una temperatura obiettivo: l’unico scopo è che l’acqua non geli mai. Basta evitare che l’acqua diventi troppo fredda di notte, e non scaldare con forza evita di stressare le tartarughe."))
S.append(phrow("primo-inverno"))
S.append(el("h3", "d4.h3.04", "Energy estimate", "Stima dei consumi"))
S.append(p("d4.p.15", "Computed from nameplate powers and the schedule above.", "Calcolata dalle potenze di targa e dal programma sopra.", "source-note"))
energy = [
    [("Main pump, 17 h/day (warm seasons)", "Pompa principale, 17 h/giorno (stagioni calde)"), "90 W", ("1.53 kWh/day", "1,53 kWh/giorno")],
    [("Auxiliary pump, 7 h/day (warm seasons)", "Pompa ausiliaria, 7 h/giorno (stagioni calde)"), "40 W", ("0.28 kWh/day", "0,28 kWh/giorno")],
    [("Auxiliary pump, 24 h/day (winter)", "Pompa ausiliaria, 24 h/giorno (inverno)"), "40 W", ("0.96 kWh/day", "0,96 kWh/giorno")],
    [("Winter heater, 4 h/night", "Riscaldatore invernale, 4 h/notte"), "1 kW", ("4 kWh/night", "4 kWh/notte")],
]
S.append(table([("Load", "Carico"), ("Power", "Potenza"), ("Energy", "Energia")], energy, "d4.energy"))

# 8 Manutenzione
S.append(h2(8, "d4.h2.09", "MAINTENANCE", "MANUTENZIONE", "Maintenance", "Manutenzione"))
W6 = ("About every 6 weeks", "Circa ogni 6 settimane")
mt = [
    [("Clean mechanical filter", "Pulizia del filtro meccanico"), W6, "—"],
    [("UV lamp check", "Controllo della lampada UV"), W6, ("Monthly (the only winter task)", "Mensile (l’unica attività invernale)")],
    [("Biological media rinse", "Risciacquo del materiale biologico"), W6, "—"],
    [("Partial water change", "Cambio parziale dell’acqua"), W6, "—"],
    [("Pump intake check", "Controllo dei pescaggi delle pompe"), {"t": ("Yearly, together with the full water change", "Annuale, insieme al cambio totale dell’acqua"), "attrs": 'colspan="2"'}],
    [("Full water change, complete bottom cleaning and structure check", "Cambio totale dell’acqua, pulizia completa del fondo e controllo della struttura"),
     {"t": ("Yearly, at the first good moment of spring or summer", "Annuale, al primo momento buono di primavera o estate"), "attrs": 'colspan="2"'}],
]
S.append(table([("Task", "Attività"), ("Spring, summer, autumn", "Primavera, estate, autunno"), ("Winter", "Inverno")], mt, "d4.maint"))
S.append(p("d4.p.16", "Water quality monitoring is planned as a future section.", "Il monitoraggio della qualità dell’acqua è previsto come sezione futura.", "source-note"))

# 9 Galleria
S.append(h2(9, "d4.h2.10", "GALLERY", "GALLERIA", "Photo gallery", "Galleria fotografica"))
gal = [
    ("d4.h3.05", "Digging and materials", "Scavo e materiali", ["location", "watermatrix", "material1", "scavo", "material2"]),
    ("d4.h3.06", "Installation", "Installazione", ["first-test", "arrivo-inquilini", "filtro-quadro"]),
    ("d4.h3.07", "Stream and plants", "Torrente e piante", ["agosto25", "cascata-torrente", "check-flora", "agosto26", "rusciello"]),
    ("d4.h3.08", "Winter", "Inverno", ["primo-inverno"]),
    ("d4.h3.09", "The tenants", "Gli inquilini", ["inquilini-pt2", "inquilini-pt3", "estate2026"]),
    ("d4.h3.10", "Electrical", "Parte elettrica", ["update-quadro"]),
]
for k, en, it, fs in gal:
    S.append(el("h3", k, en, it) + '<div class="t-grid">' + "".join(fig(f) for f in fs) + "</div>")
S.append('<div class="t-card t-thanks">' + el("h3", "d4.h3.11", "Thanks", "Ringraziamenti") +
         p("d4.p.17", "Thanks to the friends who helped build this pond and supported the work through every phase, from the digging to the last adjustments.",
           "Grazie agli amici che hanno aiutato a costruire questo laghetto e sostenuto il lavoro in ogni fase, dallo scavo agli ultimi ritocchi.") + "</div>")

# Overlay (lightbox + viewer): il JS li sposta in <body>
ui = {
    "close": ("Close", "Chiudi"), "prev": ("Previous", "Precedente"), "next": ("Next", "Successiva"), "reset": ("Reset view", "Reimposta vista"),
    "zin": ("Zoom in", "Ingrandisci"), "zout": ("Zoom out", "Riduci"),
}
hint = reg("d4.ui.hint", "Wheel / pinch = zoom · drag = move · double-click = reset · Esc = close",
           "Rotella / pinch = zoom · trascina = sposta · doppio clic = reimposta · Esc = chiudi")
overlays = f'''<div id="t-lb" class="t-overlay" role="dialog" aria-modal="true" hidden>
  <button class="t-ov-btn x" type="button" {cattr("aria-label", "d4.ui.close", *ui["close"])}>×</button>
  <button class="t-ov-btn p" type="button" {cattr("aria-label", "d4.ui.prev", *ui["prev"])}>‹</button>
  <img alt="">
  <p class="t-cap"></p>
  <button class="t-ov-btn n" type="button" {cattr("aria-label", "d4.ui.next", *ui["next"])}>›</button>
</div>
<div id="t-dz" class="t-overlay t-viewer" role="dialog" aria-modal="true" hidden>
  <span class="t-hint" data-content-key="d4.ui.hint">{hint}</span>
  <div class="t-vbtns">
    <button type="button" data-z="in" {cattr("aria-label", "d4.ui.zin", *ui["zin"])}>+</button>
    <button type="button" data-z="out" {cattr("aria-label", "d4.ui.zout", *ui["zout"])}>−</button>
    <button type="button" data-z="reset" {cattr("aria-label", "d4.ui.reset", *ui["reset"])}>⟲</button>
  </div>
  <button class="t-ov-btn x" type="button" {cattr("aria-label", "d4.ui.close", *ui["close"])}>×</button>
  <img alt="" draggable="false">
</div>'''

nl = "\n          "
detail = f'''<!-- Incolla dopo la sezione #detail-3 (stesso livello dei pannelli). Stile: turtlepond/turtlepond.css; JS: turtlepond/turtlepond.js -->
<section class="section-shell section-block panel detail-panel" id="detail-4" data-panel-view="detail-4" aria-labelledby="detail-4-title" hidden>
        <button class="panel-back" type="button" data-back="projects" data-content-key="back.projects.turtle">← Projects</button>
        <div class="detail-content r290 turtle">
          {head}

          {toc}

          {facts}

          {(nl * 2).join(S)}
        </div>
      </section>
<!-- Overlay galleria/viewer: incolla prima di </body> (il JS li sposta comunque in body) -->
{overlays}
'''

# Chiavi di supporto e modifiche a chiavi esistenti
reg("beyond.pond.link", "See the project", "Vedi il progetto")
reg("projects.intro",
    "Four projects, different levels of complexity: a drive for heat pumps validated in industry, a PLC control system for a cryogenic station, a drone thruster test bench and a personal water-system project.",
    "Quattro progetti, diversi livelli di complessità: un azionamento per pompe di calore validato in ambito industriale, un sistema di controllo a PLC per una stazione criogenica, un banco prova per il propulsore di un drone e un progetto personale di impianto idraulico.")

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "_frag-card.html").write_text(
    "<!-- Incolla in #projects > .project-list, dopo la card 03 (bachelor) -->\n          " + card + "\n\n"
    "<!-- Beyond work (#beyond), dentro l'article del laghetto, dopo <p class=\"beyond-link\" data-content-key=\"beyond.pond.work\">: -->\n"
    '<button class="text-link" type="button" data-panel="detail-4"><span data-content-key="beyond.pond.link">See the project</span> <span aria-hidden="true">→</span></button>\n',
    encoding="utf-8")
(OUT / "_frag-detail.html").write_text(detail, encoding="utf-8")
(OUT / "_frag-i18n.json").write_text(json.dumps(TR, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("chiavi EN:", len(TR["en"]), "IT:", len(TR["it"]))
