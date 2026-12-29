# UI library — portfolio-cv

Guida di design portabile: si può copiare in un altro progetto web insieme alle cartelle sotto.

## Contenuto

| Cartella | Cosa contiene |
|---|---|
| `tests\ui-test.html` | Test di riquadri cliccabili/non cliccabili, badge milestone, palette, foto criostato (tema chiaro/scuro) |
| `tests\frames-quadro\` | Fotogrammi estratti dal video R290 (quadro aperto) |
| `tests\cryostat\` | fig2_7 (in uso) e fig3_23 a confronto |
| `timeline\` | Stile della timeline validato (test6): metro-map, legenda, COVID, key milestone |
| `brand\logo-validato.html` | Logo "M.A." approvato (SVG inline) |

## Principi

1. **Un riquadro cliccabile deve sembrare cliccabile.** Bordo in colore accento, indicatore esplicito ("View details →" o freccia), hover. I riquadri informativi sono piatti (solo filetto laterale), senza freccia né hover.
2. **Area di tocco minima 44 px** per ogni elemento interattivo; focus visibile da tastiera.
3. **Un colore, un significato.** Verde = linea principale/accento, lilla = ramo parallelo, arancio = ramo breve (stage/sport scolastico), rosso = COVID-19, oro = key milestone (solo pietre miliari).
4. **Tema chiaro e scuro con le stesse variabili**; ogni accento ha una variante a contrasto sufficiente su sfondo chiaro.
5. **Contenuti separati dal layout**: testi in `src\source\content\content.json`, agganciati via `data-content-key`.
6. **Nessun dato non verificato**: se manca, scrivere UNKNOWN nei documenti, mai inventare. Per R290 solo informazioni generali e pubbliche.
7. **Mobile first**: verificare a 360–412 px (Galaxy S25 Ultra) e a 1300 px.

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
| `--milestone` | #ffd166 | #8a5a00 |

## Preferenze timeline (validate dal PM)

Più recente in alto; linea principale verde con ramo parallelo (lilla) e rami brevi (arancio); fascia rossa COVID-19 dal 31/01/2020 al 31/03/2022 con etichetta verticale; legenda sotto l'introduzione; card key milestone con badge oro; card Daikin con riquadro progetto cliccabile.

## Da validare dal PM

Stile riquadro cliccabile (B raccomandato), colore badge milestone (oro raccomandato), foto criostato (fig2_7 raccomandata), fotogramma del quadro (nessuno senza effetto aria: scelto t=64.75 s).
