# Report test mobile S25 Ultra — test5

**Data:** 2026-12-28 · **Target:** `timeline-test\test5\index.html` (non pubblicato, site-prototype non toccato)
**Setup:** Edge headless (CDP, user-data-dir temporaneo), 412×915 CSS px, DPR 3.5, mobile + touch, UA Android/SM-S938B; temi scuro e chiaro.
**Controlli automatici per pannello:** overflow orizzontale (scrollWidth > innerWidth), font < 12 px, contrasto WCAG < 4,5:1, tap target < 44 px, testo tagliato, tabelle/figure larghe, immagini rotte.
**Screenshot** (full page, 412 px): `timeline-test\test5\screenshots\s25\<pagina>_<tema>.png` + `_audit.json` (esito finale).

## Esito per pagina (dopo i fix)

| Pagina | Esito | Problemi trovati (prima del fix) | Fix applicato (solo test5) |
|---|---|---|---|
| Home | OK | Etichette 11,5 px (beta, eyebrow); "See my career path" alto 26 px; chiaro: bottone primario 2,8–3,7:1, hero-note/eyebrow 4,4:1 | font min 12 px; tap 44 px; colore bottone chiaro bianco; `--mint`/`--subtle` chiari più scuri |
| Timeline | OK | `.kind` 11,2 px; testo SVG COVID 11 px; "← Home" 52×22 px; chiaro: `.kind` arancio 4,1:1 | 12 px; tap 44 px; arancio chiaro `#a34a00` |
| Projects | OK | Tag 11,5 px; "← Home" 22 px | 12 px; tap 44 px |
| Education | OK | `.timeline-type` 10,9 px, codici esame 10,9 px; chiaro: contrasto 4,36 | 12 px; `--subtle` chiaro più scuro |
| Skills | OK | Eyebrow/caption lingue < 12 px; chiaro: titoli gruppo 4,4:1 | 12 px; `--mint` chiaro |
| Connect | OK | Chiaro: bottone download 2,8:1 | testo bianco su verde scuro |
| Tesi triennale (detail-1) | OK | pedice "ofs" 11,3 px; chiaro: etichette sezione/TH 4,4:1 | 12 px; `--mint` |
| Tesi magistrale (detail-2) | OK | Indice (TOC) 29 px di altezza (6 link); chiaro: contrasto 4,4:1 | link TOC min 44 px; `--mint` |
| Progetto Daikin (detail-3) | OK | Tag 11,5 px | 12 px |
| Header/nav, footer, toggle tema | OK | nessun overflow | — |

Risultato finale: **0 overflow orizzontali** (scrollWidth = 412 in tutti i 18 casi), 0 immagini rotte, 0 testi tagliati, 0 violazioni residue su font/contrasto/tap nel re-test.

## Modifiche a `test5\styles.css`
- Tema chiaro: `--mint` `#087f68→#066b57`, `--subtle` `#65718a→#55607a`; `.button-primary` testo bianco (hover scuro); `.kind` lane arancio `#a34a00`.
- Blocco `@media (max-width: 560px)`: tap target ≥ 44 px per `.panel-back`, `.text-link`, link TOC; font minimo 12 px per eyebrow, kind, timeline-type, tag, codici, didascalie, beta-label, testo SVG.

## Limiti / da riportare (non corretti)
- Il controllo del layout visivo è principalmente numerico (bounding box, overflow); gli screenshot sono pagine intere molto lunghe (detail-2 ≈ 8900 px): una revisione visiva umana su telefono reale resta consigliata, soprattutto per timeline (diagonali dei rami arancioni a ventaglio, già annotati in modifica13) e figure della tesi magistrale.
- Tap target dei link inline nel testo e delle voci di nav alte < 44 px non sono stati segnalati dal controllo oltre quelli corretti; il tema chiaro usa colori verdi più scuri (cambio estetico lieve rispetto a desktop, da approvare).
- Gli screenshot occupano ~100 MB: eliminarli dopo la revisione.
