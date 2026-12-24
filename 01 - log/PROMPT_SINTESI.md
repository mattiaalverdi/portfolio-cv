# Sintesi prompt archiviati — portfolio-cv

Riassunto delle quest dei prompt log obsoleti (19–22 dicembre 2026). Gli originali, con screenshot e immagini, sono in `04 - prompts\archivio\`.
Sigle: PM = Project Manager; Q&A = domande e risposte; LNL = Laboratori Nazionali di Legnaro; INFN = Istituto Nazionale di Fisica Nucleare; HTML/CSS = linguaggi di pagina e stile.

Gli esiti sono quelli dichiarati nei prompt; non sono stati ri-verificati qui.

## 19 dicembre 2026 — `prompt_261219`

| Quest | Richiesta del PM | Esito dichiarato |
|-------|------------------|------------------|
| 1 | Sito CV con link a LinkedIn, GitHub, diario SSI (Scuba Schools International) e download del PDF; Q&A e questionari (background, sicurezza, funzioni avanzate, piano di sviluppo) prima dell'action plan | Q&A iniziale e piano preliminare; questionari parzialmente incompleti. Pubblico: CEO, HR, recruiter; hosting da confrontare, budget contenuto |
| 2 | Primo sito su GitHub Pages con esperienze dai 4 CV storici | Prototipo statico inglese in `02 - output/site-prototype`, timeline dai 4 PDF; non pubblicato |
| 3 | Creare la repo, sorgenti dentro il lavoro 01 | Repo `mattiaalverdi/portfolio-cv` (allora privata); HEAD `2d60a62` |
| 4 | Link al sito nel README | Link ai sorgenti e preview locale; Pages ancora disabilitato |
| 5 | Foto, transizioni laterali, timeline cronologica, menu, home ad atomo, sezioni (timeline, progetti, riferimenti, progetti personali), linea COVID, beta con download CV 04; questionario da 30 minuti prima di generare | Esito parziale: questionario `06 - Questionario approfondimento Quest 5.md`; beta con avviso e download CV 04; commit `1641d18`, `94934c3`, `9d1a96a`; run Pages fallito (`Resource not accessible by integration`), sito non online |

## 20 dicembre 2026 — `prompt_261220`

| Quest | Richiesta del PM | Esito dichiarato |
|-------|------------------|------------------|
| 1 | Link divelog e primo render su Pages | Repo resa pubblica con autorizzazione del PM; Pages con workflow; sito e `cv_04.pdf` rispondono 200 |
| q2 | Wordmark `M.A.` | Fatto, commit `b88698b` |
| q3 | Solo «mechatronic engineer»; frasi d'ingresso alternative (scelte la 9 e la 4); menu attivo allo scroll; timeline con carriere parallele; kickboxing dal 2024; due tesi nei progetti; skills ad atomi; link diving corretto | Fatto, commit `10d3fc4`; abstract tesi dai dati del CV 04, nessun dato inventato |
| q4 | Una sola pagina con pannelli selezionabili; COVID; Bachelor/Master affiancati a rider; versione beta 1.1.3 (+1 a ogni revisione); lingue in riquadro | Beta 1.1.3, commit `64daf6e` |
| q5 | Foto senza sfondo; tema chiaro/scuro; sezione Personal in Home; no ingrandimento card; timeline decrescente con COVID rosso sulla linea; riassunto tecnico tesi (150 parole); panoramica corso di studi (100 parole); nome CV `CV_yyyymmdd_AlverdiMattia` | Beta 1.1.4; tesi triennale segnalata come incompleta (testo non disponibile, non inventato) |
| q6 | Foto con taschino intero; 2024 = kickboxing da settembre e Daikin da novembre; timeline a rami Git (master = education + Daikin; rider, istruttore e sport promotion come rami); education con tesina lego/ladder PLC e materie; lingue come atomo; README tecnico; `source/content/content.json` modificabile | Beta 1.1.5 (nel file compare due volte «q6»: la prima senza esito, la seconda chiusa) |
| q7 | Descrizione tesi più lunga, abstract completo dall'input, riferimenti INFN-LNL (indirizzo, link, immagine) | Fatto in 1.1.5 |
| q8 | Rimuovere la foto di Legnaro; layout a tutta larghezza desktop; timeline a diagramma di flusso come da `image.png` | Beta 1.1.6, commit `6b24fb9`; `lnl-legnaro.png` risponde 404 (rimozione voluta) |

## 22 dicembre 2026 — `prompt_261222`

| Quest | Richiesta del PM | Esito dichiarato |
|-------|------------------|------------------|
| 1 | Nuova grafica timeline come test HTML non pubblicati in `02 - output`: linea centrale stile Tron/metro, main a destra, branch a sinistra | `02 - output/timeline-test/` creato; verifica con screenshot solo in tema scuro |
| 2 | Salvare come test 1; test 2 senza glow, sports promotion come terza branch, parallel work che confluisce nella tesi, kickboxing che prosegue | `timeline-test/test1` e `test2`; interpretazione di «kickboxing fino in cima» non confermata dal PM |

## Decisioni e punti ancora aperti ricavati dai prompt

- Pubblicazione: solo dopo approvazione esplicita del PM; test visivi in `02 - output`, non pubblicati.
- Rischio diritti immagini: l'immagine ufficiale LNL è stata rimossa su richiesta del PM.
- Abstract della tesi triennale: non disponibile, da non inventare.
- Link SSI `my.divessi.com/mydivelog`: il PM ha indicato come link corretto il portfolio subacqueo `mattiaalverdi.github.io/diving-portfolio`.
- Timeline: `test2` non ancora approvato; data Daikin da correggere nel sito live (novembre 2024).

Stato dettagliato del progetto: `PROJECT_CONTEXT.md`.
