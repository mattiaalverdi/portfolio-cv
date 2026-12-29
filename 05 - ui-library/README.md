# UI library — portfolio-cv

Guida di design portabile. Per riusarla in un altro progetto web copia la cartella `libreria\` (CSS + demo) e, se servono, `brand\` e `timeline\`.

## Contenuto

| Percorso | Cosa contiene |
|---|---|
| `libreria\ui-library.css` | Variabili tema chiaro/scuro + **solo** gli stili approvati; ogni classe è commentata col codice originale (es. `/* R1-A */`) |
| `libreria\componenti.html` | Pagina demo/guida: tutti i componenti approvati, tema chiaro/scuro, classe e uso. Le foto P7-A puntano a `..\tests\cryostat\` (da adattare se si copia la sola libreria) |
| `tests\catalogo-componenti.html` | Catalogo completo delle varianti (codici R1-A … V1-E) da cui il PM ha scelto |
| `tests\decisione-1…7-*.html`, `decisioni-indice.html` | Pagine di confronto delle decisioni 1–7 |
| `tests\decisione-6b-atomi-effetti.html` | **Test aperto**: effetti speciali per elettrone (E6-1…E6-6) |
| `tests\ui-test.html`, `tests\frames-quadro\`, `tests\cryostat\` | Test storici e immagini di prova |
| `timeline\` | Stile timeline validato (metro-map, legenda, COVID, key milestone), `PROMPT_TIMELINE.md` |
| `brand\logo-validato.html` | Logo "M.A." approvato (SVG inline) |

## Come usare la libreria

```html
<link rel="stylesheet" href="libreria/ui-library.css">
<body class="ui-page" data-theme="dark">   <!-- oppure "light"; l'attributo va su <html> o <body> -->
```

Prefisso `ui-` su ogni classe. Regola di nomenclatura: **codice originale in minuscolo** (`R1-A` → `.ui-r-a`, `C2-B` → `.ui-c-b`, `K4-E` → `.ui-k4-e`). Le classi base (`.ui-r`, `.ui-click`, `.ui-btn`, `.ui-ic`, `.ui-lab`, `.ui-chip`, `.ui-bdg`, `.ui-tg`, `.ui-ar`, `.ui-tb`, `.ui-card`) si combinano con la variante.

## Principi

1. **Un riquadro cliccabile deve sembrare cliccabile.** Bordo in colore accento, indicatore esplicito ("View details →", freccia), hover. I riquadri informativi sono piatti, senza freccia né hover.
2. **Area di tocco minima 44 px** per ogni elemento interattivo; focus visibile da tastiera.
3. **Un colore, un significato.** Verde = linea principale/accento, lilla = ramo parallelo, arancio = ramo breve, rosso = COVID-19, oro = key milestone (solo pietre miliari).
4. **Una key milestone usa un solo colore (oro)**: niente sovrapposizione con verde/lilla (K4-E).
5. **Tema chiaro e scuro con le stesse variabili**; ogni accento ha una variante a contrasto sufficiente su sfondo chiaro.
6. **Contenuti separati dal layout** (`src\source\content\content.json`, `data-content-key`).
7. **Nessun dato non verificato**: se manca, UNKNOWN, mai inventare. Per R290 solo informazioni generali e pubbliche.
8. **Mobile first**: verificare a 360–412 px (Galaxy S25 Ultra) e a 1300 px.

## Palette (variabili CSS)

| Variabile | Scuro | Chiaro |
|---|---|---|
| `--ink` | #f3f5ff | #0b1020 |
| `--muted` | #a7aec4 | #46516b |
| `--base` | #0b1020 | #edf3f1 |
| `--panel` | #11182a | #f8fbfa |
| `--mint` | #89f0d0 | #066b57 |
| `--lilac` | #a69aff | #6358be |
| `--orange` | #ffae57 | #c25f00 |
| `--covid` | #ff554d | #d4332b |
| `--milestone` / `--gold` | #ffd166 | #8a5a00 |

Altre variabili: `--on-acc/-gold/-lilac/-orange` (testo su fondo pieno), `--tint-m/-l/-o/-g` (tinte pallide), `--ring-m/-l` (contorno S1-C/S1-G: attenuato in scuro, pieno in chiaro), `--line`, `--shadow`. Font: **attuale** (`"Segoe UI","Helvetica Neue",Arial,sans-serif`), decisione 1.

## Mappa codice → classe (scelte approvate, q3.1 del 29/12/2026)

| Codice | Classe | Note |
|---|---|---|
| R1-A | `.ui-r .ui-r-a` | Filetto laterale |
| R1-E | `.ui-r .ui-r-e` | Citazione con barra lilla |
| R1-F | `.ui-r .ui-r-f` | Filetti sopra/sotto |
| R1-J | `.ui-r .ui-r-j` | Tinta oro, solo milestone |
| C2-A | `.ui-click .ui-c-a` | Freccia a destra |
| C2-B | `.ui-click .ui-c-b` | **Adattato**: solo contorno oro, nessun interno verde (testo e hover in oro) |
| C2-E | `.ui-click .ui-c-e` | Barra sinistra + «Open ›» |
| B1-C | `.ui-btn .ui-b1-c` | Primario con ombra rialzata |
| B2-C | `.ui-btn .ui-b2-c` | Secondario solo testo sottolineato |
| B3-B | `.ui-btn .ui-b3-b` | Solo icona, quadrato pieno |
| B4-B | `.ui-btn .ui-b4-b` | Contorno + freccia ↗ |
| S1-C | `.ui-ic .ui-s1-c` | **Adattato**: contorno visibile (pieno in tema chiaro) |
| S1-G | `.ui-ic .ui-s1-g` | **Adattato**: contorno lilla visibile (pieno in tema chiaro) |
| L1-A | `.ui-lab .ui-l1-a` | Punto + spaziato |
| E1-A | `.ui-chip .ui-e1-a` | Pillola neutra |
| E1-G | `.ui-chip .ui-e1-g` | Espandibile (cliccabile) |
| G1-D | `.ui-bdg .ui-g1-d` | Key milestone ✦ |
| G2-D | `.ui-bdg .ui-g2-d` | Now, pallino pulsante |
| G3-A | `.ui-bdg .ui-g3-a` | **Adattato**: colore del ramo parallelo (lilla) |
| T1-C | `.ui-tg .ui-t1-c` | Barra laterale |
| F1-A | `.ui-ar .ui-f1-a` | Freccia carattere nudo |
| M1-E | `.ui-tb .ui-m1-e` | «◐ Theme» |
| N1-E | `.ui-n1-e` | EN / IT, `button.on` sottolineato |
| V1-A / V2-A | `.ui-v2-a` | Versione: pillola nell'header a destra della navigazione |
| T3-B | `.ui-t3-b` (`a.is-primary`) | Pillole lilla (da rivalutare nel contesto) |
| K4-E | `.ui-card .ui-k4-e` | Nastro oro «★ KEY MILESTONE» in cima; card normale = `.ui-card` |
| X5-B | `.ui-x5-b` (`details/summary`) | Pulsante con bordo e chevron; testo statico = `.ui-static` |
| P7-A | `.ui-p7-a` | `object-fit: contain`, 4:3, fondo neutro |
| A6-D | `.ui-atom` + canvas | Atomo 3D; codice in `libreria\componenti.html` |

## Decisioni 1–7

| # | Decisione | Esito |
|---|---|---|
| 1 | Font | Attuale (Segoe UI…) |
| 2 | Versione | V2-A (pillola in header) |
| 3 | Passaggi tra sezioni | T3-B; il PM vuole vederlo nel contesto, in caso contrario si torna a T3-A |
| 4 | Card timeline | K4-E |
| 5 | Testo interattivo | X5-B |
| 6 | Atomo skill | A6-D come riferimento; effetti per elettrone **in test** (vedi sotto) |
| 7 | Foto | P7-A (già validate con la 1.2.1) |

## Aperto

- **Decisione 6b — effetti dell'elettrone selezionato** (`tests\decisione-6b-atomi-effetti.html`). Un elettrone per skill, ognuno con effetto e colore propri (non giallo, non uguale al nucleo né agli altri elettroni):

  | Codice | Skill | Effetto | Colore scuro / chiaro |
  |---|---|---|---|
  | E6-1 | Power electronics | Scia cometa | #22d3ee / #0e7490 |
  | E6-2 | Custom PCB design | Onda d'urto | #ff8a1f / #c2410c |
  | E6-3 | Hardware validation | Pulsazione | #ff4d4d / #b91c1c |
  | E6-4 | PLC and real-time control | Scintilla / arco elettrico | #b56cff / #6d28d9 |
  | E6-5 | Python | Salto d'orbita | #4f7cff / #1d4ed8 |
  | E6-6 | Thermal management and validation | Anello radar | #ff4fd8 / #be185d |

  Tema chiaro in stile atomo da libro di scuola: nucleo di sfere rosse e grigie, orbite e elettroni grigi, effetti rossi o a contrasto. Hover/clic per attivare; clic blocca, «Demo automatica» li scorre tutti. Il PM deve approvare o modificare i sei effetti; poi si integra nella libreria (`componenti.html`, ora con selezione provvisoria oro).
- T3-B da verificare nel contesto del sito.
- Dati del sito ancora aperti (non di libreria): date bachelor (Jun/Jul 2021), descrizione Home Daikin ('Three-motor drive'), link tesi UNIPD.
