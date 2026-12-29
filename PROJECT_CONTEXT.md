# PROJECT_CONTEXT — Portfolio web del Curriculum Vitae (CV) di Mattia Alverdi

> Documento di ripresa per una nuova sessione AI. Ricostruito il **2026-12-24** leggendo codice sorgente, log e prompt del progetto.
> Legenda: ✅ verificato nel codice/repo · 📝 dichiarato nei log ma non ri-verificato · ⏳ pianificato/non fatto · ⚠️ discrepanza o problema.
> Nessuna informazione è stata inventata: dove manca evidenza è scritto "non verificato".

Sigle: PM = Project Manager (Mattia, decide); CV = Curriculum Vitae; HTML/CSS/JS = linguaggi web; SVG = Scalable Vector Graphics; JSON = JavaScript Object Notation; CI = Continuous Integration; SSI = Scuba Schools International; INFN-LNL = Istituto Nazionale di Fisica Nucleare – Laboratori Nazionali di Legnaro; TWPA = Traveling Wave Parametric Amplifier; PLC = Programmable Logic Controller; HMI = Human Machine Interface; MPS = Machine Protection System; VFD = Variable Frequency Drive.

---

## 1. Obiettivo del progetto

Pagina web in inglese che funge da CV interattivo di Mattia Alverdi (Mechatronics Engineer / Hardware Test Engineer, Daikin Applied Europe), con accesso a LinkedIn, GitHub, diving portfolio e download del CV in PDF. Fonti: `04 - prompts/archivio/01 - NewCVStructure prompt_261219.md` (Quest 1–5); sintesi di tutti i prompt archiviati in `01 - log/PROMPT_SINTESI.md`.

- Pubblico dichiarato dal PM: CEO, HR, recruiter, amici; scopo: nuove opportunità professionali + mostrare competenze di *vibe coding*.
- Stile richiesto: futuristico ma minimalista, transizioni tecnologiche, rispetto del movimento ridotto.
- Budget contenuto; il PM aggiorna i contenuti personalmente.
- Il PM ha dichiarato pubblicabile tutto il contenuto del CV; il CV 04 (con dati personali) è stato pubblicato con autorizzazione esplicita.

Sito live: <https://mattiaalverdi.github.io/portfolio-cv/> (✅ HTTP 200 e `BETA 1.1.6` nel markup, verificato il 2026-12-24). PDF: `.../cv_04.pdf` (✅ HTTP 200).
Repository: <https://github.com/mattiaalverdi/portfolio-cv> (pubblica, branch `main`).

## 2. Architettura e struttura delle directory

Radice locale: `03 - LAVORI\99 - ExtraWork\portfolio-cv\` (radice del repo git; nome cartella di lavoro storico: `01 - NewCVStructure`).

```
portfolio-cv/
├── .github/workflows/pages.yml        # deploy GitHub Pages (artefatto = solo file pubblici)
├── .gitignore                         # nessuna esclusione (voluto dal PM)
├── README.md                          # sintesi + link; dice ancora "deploy non eseguito" (⚠️ obsoleto, vedi §8)
├── CHANGE_LOG.md                      # iterazioni 1–10 (ordine non cronologico: it.10 prima della 7)
├── PROJECT_CONTEXT.md                 # questo file
├── 04 - prompts/                      # prompt log del PM: `01 - NewCVStructure prompt_261224.md` (oggi); `archivio/` = prompt 261219/261220/261222 + `image/` + `image.png` (screenshot e riferimenti grafici)
├── 00 - input/                        # materiale del PM: tesi master PDF (236 pagine, 28 MB), abstract_master.md, foto, screenshots/, out_text_tesi.txt (estratto testo tesi, temporaneo, da non committare)
├── 01 - log/                          # SESSION_LOG.md (sessioni) + PROMPT_SINTESI.md (sintesi dei prompt archiviati)
├── 02 - output/
│   ├── 01…04 Questionari *.md, 05 Piano preliminare di sviluppo.md, 06 Questionario approfondimento Quest 5.md
│   ├── ../src/                          # SITO PUBBLICATO (unico codice di produzione)
│   │   ├── index.html                 # struttura + JS inline (tema, pannelli, download CV, loader JSON)
│   │   ├── styles.css                 # ~1360 righe: temi, layout, timeline Git, atomi
│   │   ├── source/content/content.json  # blocchi di testo modificabili (176 chiavi)
│   │   ├── profile.png, cv_04.pdf, README.md (README tecnico)
│   └── timeline-test/                 # BANCO DI PROVA NON PUBBLICATO (vedi §9)
│       ├── test1/index.html, test2/index.html
```

Stato git (✅ al 2026-12-24): HEAD locale = `origin/main` = `cab1bea` ("update"). Non committati: modifiche a `01 - NewCVStructure prompt_261222.md` e `01 - log/SESSION_LOG.md`; non tracciati: `02 - output/timeline-test/`, `04 - prompts/`, `01 - log/PROMPT_SINTESI.md`, questo file. I prompt 261219/261220/261222, `image/` e `image.png` risultano spostati in `04 - prompts/archivio/`.

Il workflow pubblica soltanto: `index.html`, `styles.css`, `cv_04.pdf`, `profile.png`, `source/content/content.json`. `timeline-test/`, prompt, log e questionari **non** vengono pubblicati (✅ da `pages.yml`; il trigger scatta solo su modifiche a quei 5 file + il workflow, oppure `workflow_dispatch`).

## 3. Tecnologie utilizzate

- HTML5 / CSS3 / JavaScript vanilla, **nessun framework e nessun build step** (✅ README tecnico).
- Dati testuali: JSON caricato con `fetch("source/content/content.json")`.
- Persistenza tema: `localStorage` chiave `portfolio-theme`.
- Hosting: GitHub Pages con GitHub Actions (`configure-pages@v5` con `enablement: true`, `upload-pages-artifact@v3`, `deploy-pages@v5`).
- Timeline di test: SVG generato via JS (`createElementNS`) + CSS Grid, file HTML singolo autonomo.
- Strumenti di verifica usati finora: screenshot Edge headless (solo per i test timeline 261222), `http.server` locale, controlli HTTP sul sito live. Python 3.13 + PyMuPDF e pypdf sono disponibili in locale (usati per leggere la tesi).
- Nessun backend, analytics, segreti o script di terze parti (✅ dichiarato nel README tecnico; nessuna Content-Security-Policy presente in `index.html`).

## 4. Funzionalità implementate (nel sito pubblicato, beta 1.1.8)

Verificate nel codice di `index.html`/`styles.css`:

- ✅ **Una sola pagina con 7 pannelli** (`data-panel-view`): home, timeline, projects, education, skills, connect + 3 pannelli di dettaglio progetto (`detail-1` bachelor, `detail-2` master, `detail-3` Daikin). Navigazione via menu sticky con `aria-current`, pulsanti "← Home / ← Projects", cronologia interna, transizioni laterali (`enter-from-left/right`), focus sul titolo, `prefers-reduced-motion` gestito in CSS.
- ✅ **Home**: hero con titolo "Driven by challenges and committed to continuous growth." (frase scelta n.9 dal PM), ruolo, foto `profile.png` trasparente, sezione "Personal profile" integrata, link LinkedIn, banner BETA, wordmark `M.A.` con punti mint.
- ✅ **Tema chiaro/scuro** con toggle e persistenza (`localStorage`), fallback su `prefers-color-scheme`.
- ✅ **Timeline "Git-style"** (HTML/CSS, vedi §9): main branch verde, branch laterali (kickboxing, rider, sports promotion), segmento COVID-19 rosso, ordine dal più recente al più datato.
- ✅ **Projects**: 3 card (tesi bachelor, tesi master, progetto VFD Daikin) con pannelli di dettaglio; la tesi master ha riassunto tecnico, abstract completo (`<details>`), indirizzo e link INFN-LNL, tag (PLC, TIA Portal, WinCC HMI, C/Python, RS-232, Safety, Logging). Immagine LNL **rimossa** (q8).
- ✅ **Education**: panoramica del percorso, card diploma (con tesina LEGO elevator in Ladder), bachelor e master (liste materie + titolo tesi).
- ✅ **Skills** a gruppi "atomo/elettroni" (4 gruppi, ✅ in HTML) e riquadro **Languages** con lo stesso concept atomico.
- ✅ **Connect**: LinkedIn, GitHub, Diving portfolio (<https://mattiaalverdi.github.io/diving-portfolio/>), download CV con nome dinamico `CV_yyyymmdd_AlverdiMattia.pdf` (calcolato in JS al caricamento).
- ✅ **Contenuti da JSON**: ogni elemento con `data-content-key` viene sovrascritto dal valore JSON (123 chiavi usate in HTML, nessuna mancante nel JSON). Il testo HTML resta come fallback per `file://`.
- ✅ Accessibilità di base: skip link, `aria-label`, focus gestito, `rel="noopener noreferrer"` sui link esterni.

## 5. Funzionalità ancora da sviluppare / non implementate

- ⏳ **Pagina/riassunto tecnico della tesi con immagini ("Test 1")** — richiesta corrente del PM, NON ancora eseguita (vedi §10).
- ⏳ **Nuova timeline grafica (metro/Tron)** nel sito pubblicato: esiste solo come prototipo non pubblicato (§9).
- ⏳ **Tesi bachelor**: abstract/testo completo non disponibile (il sito lo dichiara esplicitamente: "not yet been located"); non inventare contenuti.
- ⏳ **Progetti personali** (es. laghetto delle tartarughe): richiesti in Quest 5 come "work in progress"; ✅ non presenti nel sito.
- ⏳ **Certificazioni in breve in Home**: richieste in Quest 5; non presenti nell'HTML (non verificato altrove).
- ⏳ **Link al diario SSI** `https://my.divessi.com/mydivelog`: previsto in Quest 1; nel sito c'è solo il link al diving-portfolio (✅ nessun riferimento a `divessi` in `index.html`). Accessibilità anonima del diario mai verificata.
- ⏳ **Immagini nei progetti** ("andremo a cercare delle immagini", q3): nessuna immagine di progetto presente.
- ⏳ **Decisioni del piano 05 ancora aperte**: dominio, hosting alternativo/Drive (di fatto si usa GitHub Pages; Drive non è usato), misure di sicurezza oltre a quanto sopra (nessuna CSP).
- ⏳ **Timeline proporzionale al tempo**: nessuna delle due implementazioni scala le righe sulle date.

## 6. Decisioni architetturali

| Decisione | Motivazione (da log/README) |
|-----------|-----------------------------|
| HTML/CSS/JS statico senza framework né build | Portabilità, compatibilità GitHub Pages, revisione semplice |
| Una pagina con pannelli, non scroll continuo | Richiesta PM q4: sezioni selezionabili, non "scendere scrollando" |
| Testi in `source/content/content.json` con chiavi `data-content-key` | Richiesta PM q6: modificare il testo senza cercare nell'HTML; fallback inline per `file://` |
| Tema via variabili CSS + `localStorage` | Tema chiaro/scuro coerente, foto con sfondo trasparente |
| GitHub Pages con Actions e artefatto limitato a 5 file | Non pubblicare prompt, log, questionari |
| Repo resa pubblica | Il piano GitHub non permetteva Pages su repo privata (token → `Resource not accessible by integration`); autorizzata esplicitamente dal PM il 2026-12-20 |
| `.gitignore` senza esclusioni | Richiesta PM: documenti accessibili alla CLI. Conseguenza: tutto ciò che è committato (compresi input, prompt, CV con dati personali) è visibile nel repo pubblico |
| Versione beta incrementata a ogni revisione (1.1.3 → 1.1.6) | Richiesta PM q4; da aggiornare in `index.html` **e** `content.json` |
| Contenuti tesi solo da fonti verificate (CV 04, PDF tesi, sito INFN-LNL) | Nessun dato inventato; bachelor lasciata incompleta |
| Timeline di test in HTML autonomo separato, non pubblicato | Richiesta PM 261222 Quest 1: testare il grafico prima di toccare il sito |

## 7. Modifiche effettuate e relative motivazioni (cronologia)

Fonti: `CHANGE_LOG.md`, `01 - log/SESSION_LOG.md`, prompt log.

- **2026-12-19** — Kick-off: Q&A + 4 questionari + piano 05 (Quest 1); prototipo statico dai 4 CV storici (Q2); repo privata (Q3); README (Q4); questionario da 30 min + beta con banner e download CV 04 (Q5; deploy bloccato).
- **2026-12-20** — Repo pubblica + Pages attivo, deploy riuscito (`50660207718`); wordmark `M.A.` (q2); q3: frase d'ingresso, menu sticky con sezione attiva, tesi in Projects, atomi skills, link diving; q4 → beta 1.1.3: pannelli, transizioni laterali, COVID, lingue, foto; q5 → 1.1.4: foto trasparente, tema chiaro/scuro, timeline decrescente, abstract tecnico master, download datato; q6/q7 → 1.1.5: timeline a rami, Personal in Home, education dettagliata, README tecnico, `content.json`, abstract completo master + immagine LNL; q8 → 1.1.6 (commit `6b24fb9`): rimossa immagine LNL, layout desktop a tutta larghezza, timeline a diagramma di flusso ripristinata.
- **2026-12-24** — `cab1bea` "update": aggiunti al repo input, questionari, piano, prompt 261219/261222, `image.png`; Quest 1 e 2 del prompt 261222: creati `timeline-test/test1` e `test2` (non pubblicati, non committati).

## 8. Bug noti e problemi aperti

1. ⚠️ **Timeline pubblicata: data Daikin errata/imprecisa** — la card riporta "2024 — Present", mentre il PM (q6) ha indicato Daikin da **novembre 2024** e kickboxing da **settembre 2024**. `test2` usa già "Nov 2024 — Present". Non corretto nel sito.
2. ⚠️ **Timeline pubblicata: "2022 — 2022"** come data di Sports promotion (etichetta povera); un periodo preciso non risulta dai log.
3. ⚠️ **Deriva tra `content.json` e HTML**: 53 chiavi JSON non sono usate da alcun `data-content-key` (tutte le `timeline.*`, `profile.*`, `detail.master.description/tag*`, `education.*.description`, `nav.personal`, `back.home.profile`). Le card della timeline, le liste materie e il testo "Personal profile" sono hard-coded in `index.html`: modificare quelle chiavi nel JSON **non ha effetto**. Contraddice l'aspettativa del PM ("se cambio una virgola lo vedo nel web").
4. ⚠️ **`README.md` radice obsoleto**: afferma "beta 1.1.8 preparata localmente; il deploy non è stato eseguito", ma il sito live è 1.1.6 e il commit di release è pubblicato (CHANGE_LOG it.10 dice "deploy non eseguito" ma il prompt 261220 q8 e il live indicano il contrario; il run `50678018489` è citato solo nei log, non ri-verificato).
5. ⚠️ **`CHANGE_LOG.md`**: ordine non cronologico (iterazione 10 prima della 7) e due "Iterazione 7" duplicate.
6. ⚠️ **Visibilità dei dati**: il repo è pubblico con `.gitignore` vuoto; il CV con dati personali e la tesi (28 MB) sono committati. Scelta del PM, ma da tenere presente prima di ogni commit.
7. ⚠️ **`00 - input/out_text_tesi.txt`** (ex `out_text.txt`) è un file temporaneo non tracciato (rigenerabile): non committarlo.
8. ⚠️ Prompt 261222: la richiesta corrente ("Test 1" pagina progetto tesi) **non è registrata come Quest 3** nel file prompt né nel SESSION_LOG.
9. ⚠️ Il `SESSION_LOG.md` ha sessioni non in ordine cronologico e caratteri corrotti (`\t`) nelle righe del 2026-12-24.
10. Aperto: diario SSI non verificato senza login; dominio/hosting definitivo non scelto; sito segnato "Draft preview" nel footer.
11. Test timeline: verifica visiva solo in tema scuro (tema chiaro e mobile di `test2` non controllati; per `test1` mobile verificato secondo il log).

## 9. Stato attuale della timeline

**A) Timeline pubblicata (sito live, beta 1.1.8)** — ✅ `index.html` righe ~58–96, `styles.css` righe ~579–700 e media query ≤800px/≤560px.
- Struttura: contenitore `.git-timeline` con linea master verticale mint (`.git-master-line`, `left: 8.6rem`), segmento rosso `.git-covid` (Mar 2020 – Set 2022), righe `.git-row` ordinate dal più recente; card `.git-master` (main) e `.git-side` (branch: `.git-kick` lilla, `.git-rider` mint, `.git-sports` arancio `#ffae57`).
- Contenuto (7 righe): Daikin + kickboxing (2024), tesi master INFN-LNL (Mar–Set 2024), sports promotion (2022), master + rider (2021–2024), bachelor + rider (2018–2021 / mag 2019–2021), diploma (2013–2018).
- Limiti: rami disegnati con CSS rettangolari, non diagonali; nessun merge grafico esplicito; contenuti hard-coded (vedi bug 3); date da correggere (bug 1–2).

**B) Prototipi nuovi, NON pubblicati** — `02 - output/timeline-test/` (HTML singolo, `noindex`, tema scuro/chiaro con toggle):
- Concetto (prompt 261222 Quest 1): linea centrale stile metro/Tron, fermate = milestone, main a destra, seconda branch a sinistra, terza ancora a sinistra; palette del sito; segmento COVID rosso; diagonali a 45°; layout mobile a una colonna.
- **`test1/`** (✅ presente): con glow neon (`drop-shadow`), tratti 7px. Dati: lane 0 main (Daikin, tesi, master, bachelor, diploma), lane 1 (kickboxing, rider), lane 2 (sports).
- **`test2/`** (✅ presente): stessa palette, **senza glow** (`.glow { filter: none }`), tratti 5px, fermate più piccole; Daikin "Nov 2024 — Present"; sports come terza diramazione; parallel work (rider) con `mergeRow:'thesis'` → termina nel 2024 e confluisce sulla main all'altezza della tesi; kickboxing con `toTop:true` → linea dritta fino in cima (interpretazione di "continua a valle dell'evento di diramazione": 📝 non confermata dal PM).
- Verifica dichiarata nei log: screenshot Edge headless (desktop/mobile per test1; tema scuro per test2). Il PM ha scritto "ottimo lavoro" su test1 e ha richiesto test2; **non ha ancora approvato test2** né richiesto di portarlo nel sito.
- Dati dei test duplicati a mano nello script (array `rows`/`branches`): in caso di adozione vanno portati nel sito/JSON.

## 10. Prossimi task e priorità

1. **(Alta) "Test 1" — pagina/sezione sintesi tecnica della tesi master**, richiesta in corso dal PM (modalità `-orch`), **da non pubblicare prima dell'approvazione**: prima una visual di prova in `02 - output/` (come per la timeline), poi pubblicazione.
   - Requisiti: sintesi tecnica, max 4 pagine A4 equivalenti a scorrimento online; immagini di: sistema da automatizzare, **prima/dopo**, criostato e refrigeratore a diluizione He-3/He-4, sfide tecnologiche.
   - Fonte: `00 - input/Alverdi_Mattia (1).pdf` = tesi magistrale "Progettazione, sviluppo e test del sistema di controllo di una stazione di caratterizzazione per amplificatori TWPA" (INFN-LNL, progetto QUAX, 236 pagine, PDF generato 2024-08-28). Estratto testo già fatto in `00 - input/out_text_tesi.txt`.
   - Fatti utili già letti (📝 dal PDF): prima = controllo interamente manuale, dati su registri cartacei e LabVIEW non sempre affidabile, presenza umana continua; dopo = PLC Siemens S7-1500 (DI 32×24 V, DQ 32×24 V/0,5 A, AI 8 canali, CM RS-232), HMI SIMATIC MTP1000 Unified Comfort Panel (WinCC Unified), TIA Portal (LAD + SCL), progetto elettrico in Sabik, layout 3D in Creo Parametric, programma in 4 network (MPS, YV activation, RS232, Automatic dilution), MPS con recupero automatico He-3 (soglia P5 > 1200 mbar tra le condizioni), macchine a stati per le fasi, logging/export, notifiche Telegram/e-mail via Modbus TCP/IP, validazione MPS con PLCSIM; limiti dichiarati: logiche di diluizione non validabili sul campo (quadro non ancora installato), AVS-47 non leggibile via RS-232 (aggirato con multimetro digitale), programmazione relè dello strumenti solo predisposta, HMI esistente insufficiente per le notifiche.
   - Figure candidate (numerazione tesi, da estrarre/renderizzare con PyMuPDF): 2.2 apparato, 2.7–2.9 criostato, 2.6 schema diluizione, 2.10 schema funzionale vuoto/circolazione, 2.12–2.13 pannello Leiden e LabVIEW (prima), 3.19–3.23 quadro/3D, 5.1/5.3 HMI (dopo), A.1 apparato a diluizione. Verificare diritti/opportunità di pubblicazione delle immagini (cfr. il PM ha già fatto togliere l'immagine LNL ufficiale).
2. **(Alta) Registrare la richiesta come Quest 2 in `04 - prompts/01 - NewCVStructure prompt_261224.md`** (già presente, ESITO da compilare) + SESSION_LOG, e a fine lavoro compilare `ESITO`.
3. **(Media) Decisione sul test2**: attendere feedback PM; poi eventualmente integrare la timeline metro nel sito reale (alimentandola da dati condivisi/JSON) e correggere le date Daikin (nov 2024) e sports promotion.
4. **(Media) Allineare `content.json` e HTML** (bug 3) oppure documentare chiaramente quali chiavi sono attive.
5. **(Media) Pulizia documentale**: aggiornare `README.md` radice (stato deploy reale), riordinare `CHANGE_LOG.md`, rimuovere `00 - input/out_text_tesi.txt`, committare `timeline-test/`, `04 - prompts/`, prompt e log aggiornati (commit solo su richiesta del PM; trailer `Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>`).
6. **(Bassa/da decidere con il PM)** Tesi bachelor, progetti personali, certificazioni in Home, link SSI, dominio, eventuale CSP.

### Regole operative da non dimenticare (workspace)
- Lingua: italiano per comunicazione/documentazione; il sito è in inglese.
- Ogni revisione del sito incrementa la label beta in `index.html` e `content.json`; ogni modifica va in `CHANGE_LOG.md` (prima del commit) e `SESSION_LOG.md`.
- Pubblicare (commit/push su `main`) solo dopo conferma esplicita del PM; i test visivi vanno in `02 - output/` separati e non pubblicati.
- Anteprima locale: dalla cartella `src`, `py -m http.server 8000` (serve HTTP, non `file://`, per il JSON).
- Nessuna installazione di software di sistema senza permesso del PM.


## Aggiornamento 24/12/2026 (beta 1.1.8)
- Timeline metro (test 3), pagine tesi triennale/magistrale, logo e favicon, righe Bachelor's thesis e Rider, Food management (Sep 2021 - Sep 2024).
- Education con insegnamenti reali (codice + nome, senza CFU/voti); Prof.ssa Michieletto.
- Linea COVID = stato di emergenza in Italia 31/01/2020 - 31/03/2022 (2 anni e 2 mesi).
- 1.1.8: timeline mobile con pallini allineati, linea COVID su scala temporale reale.

## Aggiornamento 28/12/2026 (beta 1.2.0 in test6, non pubblicata)
- Applicate le risposte del questionario 07: Home con 'Now', fatti e certificazioni; Beyond work; intro di tutte le pagine; Contact con nota beta.
- Aperti: link profilo Coursera e ultimi certificati (chip nascosto), link diario SSI, loghi ufficiali UNIPD/ITIS (da fornire), foto Beyond/Projects, verifica traduzioni materie, pubblicazione in coda.

## Aggiornamento 29/12/2026 (beta 1.2.0 pubblicata)

- 1.2.0 = test6 promosso in `src` + Quest 2 (pagina R290 in detail-3, media in `src/media`). Nuove cartelle: `05 - ui-library`, `06 - archivio-test-validati`. Le sezioni sopra con 1.1.x sono storiche.

- 30/12 (29/12 sera): beta 1.2.1 pubblicata (q2.1 + libreria Quest 3).

- 29/12 sera: beta 1.2.2 pubblicata (q2.2 + stili q3.1); libreria in 05 - ui-library\libreria.
