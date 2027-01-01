# CHANGE LOG — NewCVStructure

## Iterazione 33 — 2027-01-01 (q3: Turtle Pond, frammenti)

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| CREA | `src/turtlepond/_frag-card.html`, `_frag-detail.html`, `_frag-i18n.json` | Card 04 e dettaglio `detail-4`, chiavi EN/IT da unire a content*.json |
| CREA | `src/turtlepond/turtlepond.css`, `turtlepond.js` | Stili specifici, lightbox e viewer zoom/pan |
| CREA | `src/tools/gen_turtlepond_frag.py` | Generatore dei frammenti |
| CREA | `src/img/turtlepond/` | Foto full e thumb, 3 SVG infografica, card.jpg |
| MOD | `.github/workflows/pages.yml` | Trigger e copia di `turtlepond.css/js` in `public/turtlepond/` |


## Iterazione 33 — 2027-01-01 (q2.1: Turtle Pond come 4° progetto)

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `src/index.html` | card 04, section detail-4, overlay, link CSS/JS, pulsante Beyond work, originLabels beyond, fix deep link (hash letto prima di replaceState) |
| MOD | `src/styles.css` | Projects in griglia 2x2 sopra 800 px |
| MOD | `src/source/content/content.json`, `content.it.json` | +184 chiavi Turtle Pond, `back.origin.beyond`, `projects.intro` a 4 progetti |
| MOD | `src/i18n-data.js` | rigenerato |
| DEL | `src/turtlepond/_frag-*` | frammenti integrati |
## Iterazione 32 — 2027-01-01 (q2.1: beta 1.2.4)

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `src/source/content/content.it.json` | ~37 testi IT umanizzati, beta 1.2.4, chiave `skills.languages.title` |
| MOD | `src/source/content/content.json` | beta 1.2.4, chiave `skills.languages.title` |
| MOD | `src/i18n-data.js` | rigenerato |
| MOD | `src/index.html` | card Languages, icone `.btn-icon`, `fitHeader()`, BETA 1.2.4 |
| MOD | `src/styles.css` | header a 1-2 righe con safe-area, pulsanti uniformi |
| MOD | `src/atom.css`, `src/atom.js` | Core strengths compatto; reset atomo su mouse/touch uscita |
## Iterazione 31 — 2027-01-01 (q2: atomi animati nelle card skill, PCB -> Electrical design)

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| CREA | `src/atom-mini.js` | Canvas animato (flusso magnetico) per ogni `.skill-group`, una rAF, pausa se Skills nascosto, frame fisso con reduced-motion. |
| MOD | `src/atom.css` | Ellissi CSS nascoste, `.mini-atom` 2.4rem (-30%); `.atom-stage` max 364 px (-30%). |
| MOD | `src/atom.js` | Colore core 2 lime al posto dell'arancio. |
| MOD | `src/index.html` | Core 2 = Electrical design -> detail-2; script atom-mini.js. |
| MOD | `src/source/content/content.json`, `content.it.json` | `skills.core.2` Electrical design / Progettazione elettrica. |
| MOD | `src/i18n-data.js` | Rigenerato dai JSON. |

## Iterazione 30 — 2027-01-01 (q2: Projects a 3 colonne, tasto lingua unico)

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `src/index.html` | `#lang-switch` sostituito da `<button id="lang-toggle" class="theme-toggle lang-toggle">`; `renderLangSwitch` e click a tasto unico; `fetchContent` con fallback `window.__I18N__`; include `i18n-data.js`. |
| MOD | `src/styles.css` | `.project-list` a 3 colonne (1 sotto 800 px), immagini 16/9 contain; `.lang-toggle` al posto di `.lang-switch`. |
| MOD | `src/source/content/content.json`, `content.it.json` | Nuova chiave `ui.lang.switch`. |
| CREA | `src/i18n-data.js`, `src/tools/build-i18n-data.py` | Fallback per file:// generato dai due JSON. |

## Iterazione 29 — 2027-01-01 (q1.2, beta 1.2.3 sito)

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `src/index.html` | Header: tema fuori da nav, `#lang-switch`; card-cta nei progetti; History API in `showPanel`; Karate; BETA 1.2.3. |
| MOD | `src/styles.css` | Projects 1 colonna, immagini 16/9 contain, tag con "•", pulsanti senza contorno oro, header 2 righe su smartphone, blocco "mobile 1.2.3" (fix VFD heatpump). |
| MOD | `src/source/content/content.json` | `hero.cert.karate.detail`, `beta.label` 1.2.3, nuova chiave `projects.view`. |

## Iterazione 28 — 2027-01-01 (q1.2, traduzione IT)

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `src/index.html` | ~300 data-content-key/attr aggiunte; JS i18n (t, setLang, selettore IT/EN in #lang-switch, localStorage, langchange). |
| MOD | `src/source/content/content.json` | Chiavi EN estese a 562 (dettagli progetto, timeline, footer, aria/alt, meta, ui). |
| CREA | `src/source/content/content.it.json` | Traduzione italiana, stesse chiavi (da validare dal PM). |

## Iterazione 27 — 2026-12-29

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `src/index.html`, `src/styles.css`, `src/source/content/content.json` | Beta 1.2.2: q2.2 (centratura, spaziatura Education, frontpanel/backpanel in tesi master) + stili approvati q3.1. |
| CREA | `05 - ui-library/libreria/` | ui-library.css, componenti.html con gli stili approvati; README riscritto. |
| CREA | `05 - ui-library/tests/decisione-6b-atomi-effetti.html` | Test aperto: 6 effetti per gli elettroni (E6-1..6). |
## Iterazione 26 — 2026-12-29

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `src/index.html`, `src/styles.css`, `src/source/content/content.json` | Beta 1.2.1: feedback q2.1 (home, citazione, projects, education, skills, beyond work, bottone tema mobile). |
| CREA | `05 - ui-library/tests/catalogo-componenti.html`, `decisione-1..7-*.html`, `decisioni-indice.html` | Quest 3: catalogo con codici e test delle decisioni. |
| CREA | `05 - ui-library/timeline/PROMPT_TIMELINE.md` | Prompt sorgente della timeline. |
## Iterazione 25 — 2026-12-29

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `src/index.html`, `src/styles.css`, `src/source/content/content.json` | Beta 1.2.0: promossa la versione test6 in `src` + Quest 2 (fatti Home, chip Google, card progetto Daikin, tesi, skills, Beyond work, pagina R290 in detail-3). |
| CREA | `src/media/`, `src/img/daikin/quadro-aperto.jpg` | Video R290 (mp4/webm/poster) e foto quadro aperto dal fotogramma 64,75 s. |
| MOD | `.github/workflows/pages.yml` | Aggiunto `src/media` a paths e copia. |
| CREA | `05 - ui-library/` | README guida design, test UI, palette, logo, timeline, fotogrammi. |
| MOD | `06 - archivio-test-validati/` | Archiviati i test validati (r290 test3/test4 copiati: cartella originale bloccata da VS Code). |
## Iterazione 24 — 2026-12-29

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| CREA | `02 - output/r290-test/test4` | Q1.3: PM/stakeholder, documentazione tecnica, foto in alto, no YouTube, video WebM+mp4. |

## Iterazione 23 — 2026-12-29

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| CREA | `02 - output/r290-test/test3` | Q1.2: ruolo, titolo, fase Production, scope of work, norme IEC, video mp4 incorporato. |

## Iterazione 22 — 2026-12-29

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/r290-test/test2/index.html` (test1 resta la versione iniziale) | Q1.1: titolo VFD design & testing, ruolo design leader, niente DP/status, concept-prototipo-validazione, embed LinkedIn, rimossa foto industrial. |

## Iterazione 21 — 2026-12-28 (Quest 2, beta 1.2.0 — test6, non pubblicata)

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| CREA | `02 - output\timeline-test\test6\` | Copia di test5 (senza screenshots) con le risposte al questionario 07 |
| MOD | `test6\index.html` | Home (ora, fatti, certificazioni a chip, profilo personale, CTA CV); intro e legenda timeline, card chiave cliccabili; Projects (tipo, miniature, Daikin riservato, "in corso"); Education (intro, dettagli comprimibili, certificazioni, link alle tesi); Skills (core cliccabili → progetto, sezione AI-assisted); nuovo pannello Beyond work; Contact (eyebrow, risposte in IT/EN, nota beta); footer; JS (origine del back nei dettagli, chip, skill cliccabili, CV datato su tutti i pulsanti) |
| MOD | `test6\styles.css` | Stili della beta 1.2.0 (hero con ritratto compatto, fatti, chip, legenda, card, Beyond, mobile/chiaro/reduced-motion) |
| MOD | `test6\source\content\content.json` | `beta.label` BETA 1.2.0 e nuove chiavi (hero.*, home.profile.*, timeline.*, projects.*, education.*, skills.*, beyond.*, connect.*, footer.caption) |
| TEST | Edge headless | 10 pannelli × 2 temi × desktop 1280 / mobile 412x915: nessun overflow orizzontale, nessun errore JS |
| NOTA | `site-prototype` | Non toccato; pubblicazione in coda |


## Iterazione 24 — 2026-12-29

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| CREA | `02 - output/r290-test/test4` | Q1.3: PM/stakeholder, documentazione tecnica, foto in alto, no YouTube, video WebM+mp4. |

## Iterazione 23 — 2026-12-29

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| CREA | `02 - output/r290-test/test3` | Q1.2: ruolo, titolo, fase Production, scope of work, norme IEC, video mp4 incorporato. |

## Iterazione 22 — 2026-12-29

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/r290-test/test2/index.html` (test1 resta la versione iniziale) | Q1.1: titolo VFD design & testing, ruolo design leader, niente DP/status, concept-prototipo-validazione, embed LinkedIn, rimossa foto industrial. |

## Iterazione 21 — 2026-12-29

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype` -> `src/` | Sito ufficiale spostato in src (git mv). |
| MOD | `.github/workflows/pages.yml`, `README.md`, `PROJECT_CONTEXT.md`, `02 - output/build_theses.py` | Percorsi aggiornati a src. |
| CREA | `02 - output/r290-test/test1` | Pagina R290 Small Inverter Chiller (EWYK-CZ), solo info generali, non pubblicata. |

## Iterazione 20 — 2026-12-25

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| CREA | `02 - output/timeline-test/test4` | Test 4 timeline mobile (copia del sito). |
| MOD | `index.html` (drawMetro) | Mobile: x pallini/linee (passo 24, x0 = rail+62); COVID su scala temporale interpolata per date. |
| MOD | `styles.css` | Rail mobile 100 px; abstract tesi allineato a sinistra sotto 640 px. |

## Iterazione 19 — 2026-12-24

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype/index.html` | Education con insegnamenti reali (codice + nome) per anno; Prof.ssa Michieletto; BETA 1.1.7. |
| MOD | `index.html` (timeline) | Linea COVID sulle date dello stato di emergenza (31/01/2020 - 31/03/2022, 2 anni e 2 mesi); tooltip aggiornato. |
| MOD | `styles.css`, `content.json`, `README.md` | Stile elenchi corsi, testo tesi allineato a sinistra, versione beta 1.1.7. |

## Iterazione 18 — 2026-12-24

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype/index.html` | Rider su riga propria sopra la triennale (ordine cronologico per inizio); ramo viola da `rider`; etichetta COVID-19 tra magistrale e tesi triennale. |

## Iterazione 17 — 2026-12-24

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype/index.html`, `content.json` | Milestone Bachelor's thesis (Jun-Sep 2021); Rider May 2019-Sep 2021; Food management Sep 2021-Sep 2024; ringraziamenti agli amici rimossi. |
| MOD | `index.html` (timeline) | Linea COVID sulle date dello stato di emergenza (31/01/2020 - 31/03/2022, 2 anni e 2 mesi); tooltip aggiornato. |
| MOD | `styles.css` | Introduzione Toolkit a tutta larghezza. |
| CREA | `02 - output/education-test/test1` | Test insegnamenti triennale/magistrale (non pubblicato). |

## Iterazione 16 — 2026-12-24

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype/index.html`, `styles.css` | Pannelli tesi bachelor e master integrati (da test approvati), logo M-segnale in testata, favicon SVG, CSS `.thesis-page`. |
| CREA | `02 - output/site-prototype/img/` | Figure delle due tesi (bachelor, thesis). |
| MOD | `.github/workflows/pages.yml` | Pubblicazione della cartella `img`. |
| MOD | `02 - output/thesis-test/test1/img` | Fig. 2.10 e 2.13 ruotate di 90° a destra. |
| CREA | `02 - output/build_theses.py` | Genera i pannelli tesi dal HTML dei test. |

## Iterazione 15 — 2026-12-24

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype/index.html` | Timeline test 3 pubblicata (rami arancioni con pendenza 0.5). |
| MOD | `02 - output/thesis-test/test1/index.html` | Link alla tesi integrale (thesis.unipd.it). |
| CREA | `02 - output/logo-test/test2/` | Serie 2 di loghi: M a segnale con A nascosta e pallino giallo. |

## Iterazione 14 — 2026-12-24

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| CREA | `02 - output/timeline-test/test3/` | Timeline con rami L.E.A.S./sports a pendenza ridotta (basi dei triangoli separate); non pubblicata. |
| CREA | `02 - output/thesis-test/test1/` + `extract.py` | Pagina test tesi master (abstract a tendina, 6 sezioni, 13 figure dal PDF); non pubblicata. |
| CREA | `02 - output/logo-test/index.html` | 6 proposte di logo SVG; non pubblicate. |
## Iterazione 13 — 2026-12-24

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype/index.html`, `styles.css`, `source/content/content.json` | Timeline test 2 (metro SVG) pubblicata con date dal CV ottobre 2024; rimosse regole `.git-*` e chiavi obsolete; testo bachelor aggiornato dalla presentazione. |
| CREA | `03 - skills/` | Tre skill da awesome-copilot (72b50b3). |
| MOD | `.gitignore` | Esclusi CV PDF e `out_text*.txt` (dati personali). |
| GIT | `master -> main` | Commit `9e9c498`; deploy Pages verificato (timeline nuova online). |
| CREA | `02 - output/bachelor-test/test1/` | Pagina test tesi bachelor dalla presentazione (non pubblicata). |
| MOD | `README.md` | Stato e struttura aggiornati. |

## Iterazione 12 — 2026-12-24

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| CREA | `04 - prompts/01 - NewCVStructure prompt_261224.md` | Prompt log di oggi con i problemi emersi dall'analisi del progetto. |
| MOV | `04 - prompts/archivio/` | Spostati prompt 261219, 261220, 261222, cartella `image/` e `image.png`; nel 261220 i link agli screenshot puntano a `../../00 - input/screenshots/`. |
| CREA | `01 - log/PROMPT_SINTESI.md` | Sintesi dei prompt archiviati. |
| MOV | `out_text.txt` → `00 - input/out_text_tesi.txt` | File temporaneo, non da committare. |
| MOD | `PROJECT_CONTEXT.md` | Percorsi aggiornati alla nuova struttura. |

## Iterazione 11 — 2026-12-24

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| CREA | `PROJECT_CONTEXT.md` | Contesto operativo ricostruito da codice, log e prompt per la ripresa del lavoro in nuove sessioni. |
| CREA | `out_text.txt` | File temporaneo (estratto testo della tesi master) non destinato al commit. |

## Iterazione 1 — 2026-12-19

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `.gitignore` | Rimosse le esclusioni su richiesta del PM; i documenti locali sono accessibili alle ricerche CLI. |
| CREA | `.github/workflows/pages.yml` | Configurato il deploy di Pages con un artefatto limitato ai file pubblici del sito e al CV approvato. |
| MOD | `02 - output/site-prototype/index.html` | Aggiunto un avviso beta e il collegamento al download del CV 04. |
| MOD | `02 - output/site-prototype/styles.css` | Aggiunti stili responsivi per l'avviso beta e il link di download. |
| CREA | `02 - output/site-prototype/cv_04.pdf` | Copia identica al CV 04 indicato dal PM e autorizzato per la pubblicazione. |
| CREA | `02 - output/06 - Questionario approfondimento Quest 5.md` | Questionario misto di 30 minuti; funzioni e contenuti estesi rinviati alla compilazione. |
| MOD | `README.md`, `02 - output/site-prototype/README.md` | Aggiornati stato beta, URL previsto e perimetro dei file pubblicati. |
| GIT | Repository `portfolio-cv` | Commit `1641d18`: `feat: publish portfolio beta with CV 04 download`. |

## Iterazione 2 — 2026-12-19

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `.github/workflows/pages.yml` | Abilitazione esplicita di GitHub Pages tramite `configure-pages`; il primo tentativo si è fermato perché Pages non era ancora configurato. |
| TEST | GitHub Actions run `50528971750` | `configure-pages` ha restituito Not Found con enablement disattivato; retry con abilitazione esplicita. |
| GIT | Repository `portfolio-cv` | Commit `94934c3`: `fix: enable GitHub Pages for beta deployment`; il deploy resta bloccato dai permessi Pages. |

## Iterazione 3 — 2026-12-19

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `README.md`, `02 - output/site-prototype/README.md` | Documentato che il deploy è bloccato finché GitHub Pages non viene configurato manualmente; mantenuto l'avviso di non rendere pubblica la repo senza autorizzazione. |
| TEST | GitHub Actions run `50529091985`; URL Pages | `configure-pages` con `enablement: true` ha restituito `Resource not accessible by integration`; l'URL previsto risponde 404. Richiesta configurazione Pages da Settings. |
| GIT | Repository `portfolio-cv` | Commit previsto: `docs: record Pages setup blocker and beta status`. |

## Iterazione 4 — 2026-12-20

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| GIT | Repository `portfolio-cv` | Repository resa pubblica con autorizzazione esplicita del PM. |
| DEPLOY | GitHub Pages | Pages attivato con `build_type: workflow` e sorgente GitHub Actions. |
| TEST | Run `50660207718` | Workflow terminato con esito `success`; pagina principale e CV 04 rispondono HTTP 200. |
| MOD | `README.md`, `02 - output/site-prototype/README.md`, `01 - NewCVStructure prompt_261220.md` | Inserito l'URL pubblico verificato e chiusa la quest con esito completato. |

## Iterazione 5 — 2026-12-20

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype/index.html` | Header aggiornato con il wordmark `M.A.` e punti mint separati tramite `span`. |
| MOD | `02 - output/site-prototype/styles.css` | Aggiunto il colore mint ai punti del wordmark. |
| TEST | GitHub Pages run `50662239043` | Workflow terminato con esito `success`; homepage live verificata con HTTP 200. |
| GIT | Repository `portfolio-cv` | Commit `b88698b` pubblicato su `main`. |

## Iterazione 6 — 2026-12-20

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype/index.html` | Aggiornati hero, About, timeline parallela, progetti tesi/VFD, link diving e skills. |
| MOD | `02 - output/site-prototype/styles.css` | Aggiunto header sticky, menu attivo, timeline parallela, progetto list e skill molecule. |
| TEST | GitHub Pages run `50663428324` | Workflow terminato con esito `success`; homepage live verificata con HTTP 200. |
| GIT | Repository `portfolio-cv` | Commit `10d3fc4` pubblicato su `main`. |

## Iterazione 8 — 2026-12-20

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype/index.html` | Aggiunti tema chiaro/scuro, nome CV datato, timeline decrescente, abstract tecnico master e stato bachelor. |
| MOD | `02 - output/site-prototype/styles.css` | Rimossa ingrandimento delle timeline, titolo sezioni a larghezza completa, linee COVID e supporto tema chiaro. |
| MOD | `02 - output/site-prototype/profile.png` | Sfondo bianco reso trasparente e foto adattata al pannello senza ritaglio della testa. |
| MOD | `02 - output/site-prototype/index.html` | Aggiunta panoramica del percorso meccatronico e riassunto tecnico verificato della tesi master; bachelor lasciato esplicitamente incompleto fino alla fonte. |

## Iterazione 9 — 2026-12-20

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype/index.html` | Beta 1.1.5, Personal integrato in Home, timeline a rami, education dettagliata e dettagli master estesi. |
| MOD | `02 - output/site-prototype/styles.css` | Layout Git, progetti in griglia, skill senza wrap, language atom e dettaglio istituzionale. |
| MOD | `02 - output/site-prototype/source/content/content.json` | Aggiornato beta 1.1.5 e concept atomico di 50 parole. |
| CREA | `02 - output/site-prototype/lnl-legnaro.png` | Immagine ufficiale scaricata dal sito INFN-LNL. |
| MOD | `02 - output/site-prototype/profile.png` | Trasparenza e padding protettivo mantenuti senza taglio del taschino. |
| MOD | `02 - output/site-prototype/README.md` | Preparata guida tecnica e istruzioni di modifica dei testi. |

## Iterazione 10 — 2026-12-20 — q8

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype/index.html` | Rimossa l'immagine LNL dalla pagina dettaglio; indirizzo e link istituzionale conservati. Ordinati i rami della timeline dal più recente al più datato. |
| MOD | `02 - output/site-prototype/styles.css` | Ampliato il contenitore desktop, eliminato il layout a pannelli dimezzati, ripristinati trunk e rami rettangolari con segmento COVID rosso; rimosso l'effetto hover di spostamento/zoom. |
| MOD | `02 - output/site-prototype/source/content/content.json` | Aggiornata la revisione a beta 1.1.6. |
| MOD | `.github/workflows/pages.yml` | Rimossa l'immagine LNL dai trigger e dall'artefatto Pages. |
| MOD/DEL | `README.md`, `02 - output/site-prototype/README.md`, `02 - output/site-prototype/lnl-legnaro.png` | Aggiornati i riferimenti; immagine eliminata. |
| TEST | Verifiche locali | HTML/JSON, riferimenti all'immagine, ordine della timeline e configurazione del workflow verificati. Deploy non eseguito su richiesta (nessun commit/push). |

## Iterazione 7a — 2026-12-20

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype/index.html` | Beta 1.1.3, pannelli selezionabili, timeline parallela, COVID rail, riquadro lingue e foto profilo. |
| MOD | `02 - output/site-prototype/styles.css` | Transizioni laterali, layout pannello, timeline sovrapposta e adattamento mobile. |
| MOD | `.github/workflows/pages.yml` | Artefatto Pages aggiornato per includere `profile.png`. |
| CREA | `02 - output/site-prototype/profile.png` | Copia della foto approvata da `00 - input`. |

## Iterazione 7b — 2026-12-20

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype/index.html` | Convertita la pagina in pannelli navigabili (Home, Timeline, Projects, Education, Skills, Personal, Connect), con dettagli dedicati per tesi e progetto Daikin. Aggiunti COVID, timeline aggiornata, riquadro Languages e beta 1.1.3. |
| MOD | `02 - output/site-prototype/styles.css` | Aggiunte transizioni laterali, navigazione responsive, zoom delle schede timeline e supporto reduced-motion. |
| MOD | `02 - output/site-prototype/README.md` | Aggiornata la descrizione del prototipo e delle sezioni disponibili. |

