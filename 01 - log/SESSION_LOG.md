# SESSION LOG — NewCVStructure

## Sessione 2026-12-28 (Quest 1)

**Direttiva PM:** creare mini questionari (10 domande chiuse ciascuno) su Home, profilo personale, sezioni personali e introduzioni di Timeline, Projects, Education, Skills, Contact. Nessuna modifica al sito.

modifica1:
sintesi: creato `02 - output/07 - Mini questionari home e introduzioni pagine.md` (8 questionari × 10 domande, 80 totali).
extended: domande chiuse con opzioni A–E, opzione ⭐ consigliata e riga `Risposta:`; indice iniziale e riepilogo di ciò che è già deciso nel sito (testi hero, profilo, titoli pagine, skills.intro, link Connect) per non richiederlo. Basato su PROJECT_CONTEXT, `site-prototype/index.html`, `content.json` e `abstract_master.md`. Sito, JSON e CSS non toccati.

## Sessione 2026-12-24 15:05

**Direttiva PM:** riordinare la directory, archiviare le immagini dei prompt, sintetizzare in un log i prompt obsoleti.

modifica1:
sintesi: prompt vecchi (261219, 261220, 261222) e relative immagini spostati in `04 - prompts/archivio/`.
extended: `image/` e `image.png` affiancati ai prompt per mantenere validi i link relativi; nel 261220 i link a `00 - input/screenshots/` riscritti come `../../00 - input/screenshots/`. Nessuna riga di testo dei prompt modificata.

modifica2:
sintesi: creato `01 - log/PROMPT_SINTESI.md` con la sintesi dei tre prompt archiviati.
extended: tabelle per quest (richiesta, esito dichiarato dai prompt, non ri-verificato) e elenco di decisioni e punti aperti. Annotata l'anomalia della doppia «q6» nel 261220.

modifica3:
sintesi: `out_text.txt` spostato in `00 - input/out_text_tesi.txt`; aggiornati i percorsi in `PROJECT_CONTEXT.md`.
extended: il file resta temporaneo e non da committare. Nessun commit/push eseguito. Il prompt di oggi è `04 - prompts/01 - NewCVStructure prompt_261224.md`.

## Sessione 2026-12-19 18:42

**Direttiva PM:** Eseguire la quest 1 del prompt `01 - NewCVStructure prompt_261219.md`: raccogliere requisiti per un portfolio web-CV tramite Q&A e questionari, quindi predisporre un piano preliminare; non implementare né pubblicare il sito.
**Prompt generato:** Completare il kickoff documentale, uniformare le sigle alla prima occorrenza, verificare che il piano rispecchi le risposte e mantenere espliciti i gate di privacy e le decisioni aperte.
**Modello esecuzione:** Auto (selezione runtime).

### Operazioni eseguite

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `01 - NewCVStructure prompt_261219.md` | Registrate le risposte Q&A; chiarite le sigle nel testo e aggiornato l'esito della quest. |
| CREA/MOD | `02 - output/01 - Questionario profilo e contenuti.md` | Creato il questionario e uniformata la prima occorrenza delle sigle. |
| CREA/MOD | `02 - output/02 - Questionario sicurezza e privacy.md` | Creato questionario/informativa; espansi CV, PDF e HTTPS. |
| CREA/MOD | `02 - output/03 - Questionario funzioni e transizioni.md` | Creato questionario e reso esplicito il significato di CV e PDF. |
| CREA/MOD | `02 - output/04 - Questionario requisiti per il piano.md` | Creato questionario e uniformate le sigle tecniche. |
| CREA/MOD | `02 - output/05 - Piano preliminare di sviluppo.md` | Redatto il piano con fasi, rischi, criteri di accettazione e decisioni da chiudere. |
| TEST | Ricerca delle sigle nei documenti Markdown | Verificata la presenza delle espansioni alla prima occorrenza nei materiali del kickoff. |

### Risultato

Q&A iniziale completata e piano preliminare disponibile in `02 - output`. Nessun codice del sito è stato scritto né pubblicato. Le informazioni pubbliche restano soggette ad approvazione preventiva.

### Elementi aperti / da supervisionare

- Completare i quattro questionari e chiudere le decisioni elencate nel piano.
- Approvare una versione pubblica del CV, escludendo dati personali o informazioni aziendali non autorizzate.
- Verificare il diario SSI senza autenticazione e scegliere hosting/dominio prima di implementare o pubblicare.

## Sessione 2026-12-19 19:41

**Direttiva PM:** Creare la repo e mostrare il risultato preliminare; i sorgenti devono restare nel lavoro `01 - NewCVStructure`.
**Prompt generato:** Creare una repo remota privata nella radice indicata, caricare soltanto i file statici del sito e mostrare l'anteprima locale; non abilitare GitHub Pages.
**Modello esecuzione:** Auto (selezione runtime).

### Operazioni eseguite

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| CREA | `01 - NewCVStructure/.gitignore` | Allowlist che esclude documenti interni e mantiene in versione soltanto i file del sito e `.gitignore`. |
| CREA/MOD | Repo privata `mattiaalverdi/portfolio-cv` | Branch `main`; commit iniziale `a7b5986`; aggiornamento README `2d60a62`; quattro file versionati. |
| TEST | Repository GitHub | Verificati visibilità privata, SHA remoto coincidente col commit locale, quattro soli file versionati e GitHub Pages non configurato. |
| APRI | `02 - output/site-prototype/index.html` | Anteprima locale aperta nel browser. |

### Risultato

Repository remota privata pronta per la revisione: <https://github.com/mattiaalverdi/portfolio-cv>. GitHub Pages non è abilitato e non è stata pubblicata alcuna pagina.

### Elementi aperti / da supervisionare

- Rivedere il sito nella preview e approvare i contenuti prima di un eventuale rilascio pubblico.
- Creare una copia pubblica del CV prima di aggiungere il download.
- Verificare il diario SSI da una sessione anonima; la privacy del profilo esterno non è stata testata.

## Sessione 2026-12-19 19:53

**Direttiva PM:** Inserire nel README di progetto il link al sito.
**Prompt generato:** Aggiungere nel README principale il link disponibile al prototipo privato, includere il README nel repository e non inventare un URL pubblico mentre GitHub Pages resta disabilitato.
**Modello esecuzione:** Auto (selezione runtime).

### Operazioni eseguite

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| CREA | `01 - NewCVStructure/README.md` | Link alla cartella del prototipo su GitHub e percorso di anteprima locale; indicato che il sito non è pubblicato. |
| MOD | `01 - NewCVStructure/.gitignore` | Consentito il README root nella allowlist della repo, mantenendo esclusi i documenti interni. |
| MOD | Repo privata `mattiaalverdi/portfolio-cv` | README di progetto aggiunto al repository; Pages resta disabilitato. |

### Risultato

Il README principale permette di raggiungere i sorgenti del prototipo privato e contiene il percorso per aprire l'anteprima locale. Un URL live non esiste ancora.

## Sessione 2026-12-19 19:31

**Direttiva PM:** Eseguire la Quest 2 del prompt: preparare un primo sito per GitHub Pages e ricostruire cronologicamente le esperienze dalle quattro versioni del CV.
**Prompt generato:** Confrontare in locale i PDF 01–04, creare una bozza statica in inglese adatta a GitHub Pages, escludere dati personali e non pubblicare né collegare il CV non approvato.
**Modello esecuzione:** Auto (selezione runtime); routing medio-avanzato, nessuna autorizzazione premium.

### Operazioni eseguite

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| TEST | `CV_2026/AlverdiMattiaCV2026_01.pdf`–`_04.pdf` | Estratto testo in locale con `pdftotext` già installato; il profilo tecnico MarkItDown non era disponibile. Confrontati date ed esperienze; nessuna installazione. |
| CREA | `02 - output/site-prototype/index.html` | Pagina statica in inglese con profilo, timeline, progetto, competenze e collegamenti. |
| CREA | `02 - output/site-prototype/styles.css` | Layout responsive, stile futuristico-minimalista, focus visibile e supporto al movimento ridotto. |
| CREA | `02 - output/site-prototype/README.md` | Istruzioni di anteprima e pubblicazione futura con gate esplicito; repository non creato. |
| MOD | `02 - output/05 - Piano preliminare di sviluppo.md` | Aggiunto lo stato reale dopo la Quest 2 e i gate ancora aperti. |
| MOD | `01 - NewCVStructure prompt_261219.md` | Aggiornati gli esiti delle quest con lo stato effettivo. |
| TEST | Validazione HTML/CSS locale | Tag bilanciati, ID univoci e ancore valide, link esterni con `noopener noreferrer`, breakpoint responsive, movimento ridotto, contrasto minimo 4,5:1 per il testo secondario su pannello; verificata l'assenza dei dati personali campionati e di link a PDF. |

### Risultato

Disponibile un prototipo locale compatibile con GitHub Pages in `02 - output/site-prototype/`. La cronologia unifica le quattro revisioni in eventi professionali unici. Nessun dato personale di contatto è incluso e il PDF pubblico non è ancora collegato.

### Elementi aperti / da supervisionare

- Approvare testo, descrizione del progetto aziendale e repository pubblico o privato.
- Creare/indicare il repository GitHub e autorizzare il rilascio; nessun push o deploy è stato eseguito.
- Preparare e approvare una versione pubblica del CV prima di attivare il download.
- Verificare il diario SSI senza autenticazione; il rendering visivo su browser/dispositivo non è stato provato.

## Sessione 2026-12-19 20:19

**Direttiva PM:** Eseguire la Quest 5 in modalità fleet/orchestrazione avanzata, preparare il questionario di approfondimento e pubblicare una beta con il CV 04 scaricabile.
**Prompt generato:** Creare un questionario misto di circa 30 minuti; aggiornare la beta solo con un avviso chiaro e il download approvato del CV 04; rinviare foto e nuove funzionalità fino alla compilazione; pubblicare la pagina mantenendo privata la repo e limitando l'artefatto ai soli file approvati.
**Modello esecuzione:** Auto; tier Avanzato/Massimo non selezionato.

### Operazioni eseguite

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| CREA | `02 - output/06 - Questionario approfondimento Quest 5.md` | Questionario misto da 30 minuti; compilazione ancora da parte del PM. |
| MOD | `02 - output/site-prototype/index.html`, `styles.css` | Aggiunto avviso BETA e link scaricabile al CV 04 originale. |
| CREA | `02 - output/site-prototype/cv_04.pdf` | Copia identica al file indicato dal PM, verificata con SHA-256 e autorizzata alla pubblicazione pubblica. |
| CREA | `.github/workflows/pages.yml` | Workflow che trasferisce nell'artefatto soltanto `index.html`, `styles.css` e `cv_04.pdf`; questionari, prompt e log restano fuori. |
| MOD | `.gitignore`, `README.md`, `02 - output/site-prototype/README.md` | Rimosse le esclusioni richieste dal PM e documentati beta, download e perimetro di pubblicazione. |
| CREA | `CHANGE_LOG.md` | Registrata l'iterazione. |
| MOD | `01 - NewCVStructure prompt_261219.md` | Chiusa la Quest 5 con esito parziale; registrati questionario, beta, commit e blocco Pages. |
| TEST | Verifica HTML e artefatto Pages | 13 link controllati, nessun ID duplicato, link locali presenti, supporto a movimento ridotto; artefatto limitato ai tre file autorizzati. |
| GIT | Repository privata `mattiaalverdi/portfolio-cv` | Commit `1641d18`, `94934c3` e `9d1a96a` inviati a `main`; Pages non ancora pubblicato. |

### Risultato

Questionario pronto e beta aggiornata. La repository sorgente è rimasta privata. Il deploy Pages è fallito anche con `enablement: true` perché il token GitHub Actions non può creare il sito (`Resource not accessible by integration`); la URL prevista risponde 404. Il CV 04 originale contiene dati personali; la sua inclusione pubblica è stata autorizzata esplicitamente dal PM, ma non risulta ancora pubblicata.

### Elementi aperti / da supervisionare

- Impostare manualmente in GitHub **Settings → Pages** la visibilità pubblica del sito e la sorgente **GitHub Actions**, poi rilanciare il workflow. Se la visibilità pubblica non è disponibile per la repo privata, chiedere autorizzazione prima di cambiare la visibilità della repository.
- Il PM deve compilare il questionario prima di aggiungere foto, nuove sezioni, animazioni o contenuti dettagliati.
- Quest 5 chiusa con esito parziale su richiesta del PM; il deploy resta bloccato in attesa della configurazione manuale di Pages.

## Sessione 2026-12-19 20:06

**Direttiva PM:** Non escludere dalla CLI i file della nuova struttura in `01 - NewCVStructure`.
**Prompt generato:** Rimuovere le regole `.gitignore` che nascondono i documenti interni, rendendoli disponibili alle ricerche e aggiungibili a Git; non eseguire commit né push.
**Modello esecuzione:** Auto (selezione runtime).

### Operazioni eseguite

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `.gitignore` | Rimosse le esclusioni; i file del progetto sono ora visibili alle ricerche e tracciabili da Git. |
| MOD | `01 - log/SESSION_LOG.md` | Registrata la modifica e il relativo perimetro. |
| TEST | `git status` e `git check-ignore` | Verificare che i documenti non siano più ignorati. |

### Risultato

I documenti interni non sono più esclusi tramite `.gitignore`; nessun commit o push è stato eseguito.

### Elementi aperti / da supervisionare

- I documenti interni saranno candidati all'aggiunta nei prossimi commit della repository.

## Sessione 2026-12-20 18:58

**Direttiva PM:** Aggiornare il link del divelog, mostrare il primo render del CV su GitHub Pages e spiegare il precedente errore.

### Operazioni eseguite

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| TEST | GitHub Pages API e workflow | Repository privata diagnosticata come causa del blocco per il piano attuale; l'URL pubblicato restituiva 404. |
| GIT | Repository `portfolio-cv` | Dopo le autorizzazioni esplicite del PM, repository resa pubblica e Pages attivato con sorgente GitHub Actions. |
| DEPLOY | GitHub Actions run `50660207718` | Workflow terminato con esito `success`. |
| TEST | URL Pages e PDF | Pagina principale e `cv_04.pdf` verificati con HTTP 200. |
| MOD | README e prompt Quest 1 | Inserito l'URL live; mantenuto invariato il link personale SSI del divelog. |

### Risultato

Il primo render è disponibile su <https://mattiaalverdi.github.io/portfolio-cv/>. Il PDF è disponibile su <https://mattiaalverdi.github.io/portfolio-cv/cv_04.pdf>. L'errore precedente era dovuto alla mancanza di configurazione Pages compatibile con il piano/repository privata: il token GitHub Actions non aveva il permesso di creare il sito.

## Sessione 2026-12-20 21:02

**Direttiva PM:** Revisione q5 per foto trasparente, tema chiaro/scuro, timeline corretta, abstract tesi e panoramica didattica.

### Stato implementazione

- Rimosso sfondo bianco dalla foto approvata e verificato fit verticale senza taglio della testa.
- Aggiunto tema chiaro/scuro persistente.
- Timeline ordinata dal più recente e COVID integrato nella linea principale.
- Rimossa la crescita 2x delle card; titoli sezionali impostati a larghezza completa.
- Inserito riassunto tecnico master dalla tesi in PDF/abstract locale; bachelor segnato in attesa della fonte completa.
- Download CV configurato con data dinamica `CV_yyyymmdd_AlverdiMattia.pdf`.

## Sessione 2026-12-20 19:16

**Direttiva PM:** Aggiornare il wordmark del sito con `M.A.` secondo l'immagine allegata alla q2.

### Operazioni eseguite

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype/index.html` | Inserito il wordmark `M.A.` con i punti separati per mantenere il colore mint. |
| MOD | `02 - output/site-prototype/styles.css` | Applicato `var(--mint)` ai punti del wordmark. |
| TEST | GitHub Pages run `50662239043` | Workflow terminato con esito `success`; pagina live HTTP 200. |
| GIT | Repository `portfolio-cv` | Commit `b88698b` pubblicato su `main`. |

### Risultato

Il header pubblicato mostra `M.A.` con i due punti in colore mint e conserva l'`aria-label` esistente.

## Sessione 2026-12-20 19:40

**Direttiva PM:** Implementare la q4 come portfolio a pannelli, con timeline parallela, COVID, foto, lingue e revisione 1.1.3.

### Operazioni eseguite

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype/index.html` | Pannelli selezionabili, timeline sovrapposta, COVID, lingue, progetto dettagli e foto. |
| MOD | `02 - output/site-prototype/styles.css` | Transizioni laterali, stato pannello attivo, responsive timeline e pannelli. |
| CREA | `02 - output/site-prototype/profile.png` | Foto approvata copiata dall'input; alt descrittivo aggiunto. |
| MOD | `.github/workflows/pages.yml` | Artefatto Pages esteso a `profile.png`. |

### Risultato

La beta 1.1.3 è pronta per il deploy. Il prototipo conserva una sola pagina principale e seleziona le sezioni mediante pannelli, mantenendo accessibilità e movimento ridotto.

## Sessione 2026-12-20 19:24

**Direttiva PM:** Implementare la q3: nuova frase d'ingresso e heading, role Mechatronics Engineer, menu sticky, timeline parallela, tesi, diving portfolio e skills a atomi/elettroni.

### Operazioni eseguite

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype/index.html` | Aggiornati copy, timeline, progetti, diving link e skills; aggiunto script per la sezione attiva. |
| MOD | `02 - output/site-prototype/styles.css` | Implementato header sticky, layout timeline parallela e skill molecule responsive. |
| TEST | Link diving portfolio | URL corretto verificato con HTTP 200. |
| DEPLOY | GitHub Pages run `50663428324` | Workflow terminato con esito `success`; homepage verificata con HTTP 200. |
| GIT | Repository `portfolio-cv` | Commit `10d3fc4` pubblicato su `main`. |

### Risultato

La q3 è stata implementata nel prototipo live. Le descrizioni delle tesi restano limitate ai dati presenti nel CV 04 locale; non sono stati inseriti abstract ufficiali non verificabili.

## Sessione 2026-12-20 21:25

**Direttiva PM:** Implementare q6 e q7: timeline Git, personal in Home, education dettagliata, 1.1.5, README tecnico, blocchi testuali JSON e dettaglio completo della tesi master.

### Operazioni eseguite

| Azione | File / Percorso | Note |
|--------|-----------------|------|
| MOD | `02 - output/site-prototype/index.html` | Personal integrato in Home, timeline a rami, education ampliata e abstract master esteso. |
| MOD | `02 - output/site-prototype/styles.css` | Layout Git, progetti in griglia, atom skills/languages e responsiveness. |
| MOD | `source/content/content.json` | Testi pubblici centralizzati con fallback HTML. |
| CREA | `lnl-legnaro.png` | Immagine ufficiale aggiunta al dettaglio INFN-LNL. |
| MOD | `profile.png` | Padding trasparente protettivo mantenendo taschino e testa visibili. |
| MOD | `README.md` | Documentate architettura, scelte tecniche e workflow di modifica testi. |

### Risultato

La beta 1.1.5 è pronta per il deploy finale. La fonte bachelor resta aperta; la master usa abstract, strumenti e riferimenti verificati dal PDF e dal sito INFN-LNL.

## Sessione 2026-12-24 14:30

**Direttiva PM:** esegui in -orch il prompt 01 - NewCVStructure prompt_261222.md (Quest 1: nuova timeline grafica)

- modifica1: sintesi: creato prototipo timeline metro/Tron in 02 - output\timeline-test (non pubblicato). extended: index.html autonomo (CSS+JS+SVG); lane 0 main a destra, lane 1 e 2 branch a sinistra; fermate come milestone, diagonali 45° per branch, segmento COVID, tema chiaro/scuro, mobile. Verifica: screenshot Edge headless desktop/mobile. Orchestrazione eseguita direttamente (task piccolo, un solo file): nessun sub-agente lanciato.


## Sessione 2026-12-24 14:45

**Direttiva PM:** esegui prompt 261222 (Quest 2)

- modifica2: sintesi: salvato test1, creato test2 (senza glow, merge rider alla tesi, kickboxing continua). extended: 	imeline-test\index.html spostato in 	est1\; 	est2\index.html con stroke 5px, filtro glow rimosso, branch con mergeRow:'thesis' e 	oTop:true; verifica screenshot Edge.

## Sessione 2026-12-24 (prompt_261224, Quest 2 e 3)

**Direttiva PM:** risolvi i problemi della Quest 1, domande aperte in Quest 3; pubblica timeline test 2.

- modifica1: sintesi: timeline test 2 integrata nel sito (non ancora pubblicata). extended: `index.html` blocco `#metro` + JS `drawMetro`; `styles.css` rimosse regole `.git-*`, aggiunte `.metro*` (--rail, --orange, --covid, mobile ≤760px); `content.json` nuove chiavi `timeline.<riga>.<ruolo>.*` con date da CV ott. 2024 (Daikin da Nov 2024, sport Gen—Giu 2022, L.E.A.S. Ott—Dic 2023), rimosse chiavi obsolete `profile.*`, `nav.personal`, `back.home.profile`; verifica Edge headless desktop/mobile, scuro/chiaro; file di test temporanei eliminati.
- modifica2: sintesi: skill progetto e protezione dati. extended: `03 - skills\` (premium-frontend-ui, documentation-writer, web-design-reviewer da awesome-copilot 72b50b3); `.gitignore` ora esclude `00 - input/AlverdiMattia_CV.pdf` e `out_text*.txt`.
- modifica3: sintesi: Quest 3 con 5 domande chiuse. extended: aggiunte in `04 - prompts\01 - NewCVStructure prompt_261224.md`; ESITO Quest 2 parziale. Residui: README radice, riordino CHANGE_LOG/SESSION_LOG, descrizioni bachelor/master dal CV, pagina tesi Test 1.
- modifica4: sintesi: timeline pubblicata online e pagina test bachelor. extended: push `master:main` commit 9e9c498 (login GitHub completato), live verificato (`metro-rows` in index, `metro-lines` in styles); `bachelor-test\test1\index.html` con 16 figure ritagliate/estratte da `Presentazione_tesi_MattiaAlverdi.1.pdf` (grafici telemetria estratti come immagini originali); testo bachelor in index/content.json; README radice e CHANGE_LOG iterazione 13. Tesi bachelor completa non ancora su git (fetch: nessun commit nuovo).


- modifica5: sintesi: timeline test 3, pagina test tesi master e proposte logo (tutto non pubblicato). extended: `timeline-test\test3\index.html` = sito attuale con `slope: 0.5` sui rami arancioni in `metroBranches` e `dy = dx*slope` in `drawMetro`; `thesis-test\test1\index.html` (abstract completo in `<details open>`, sezioni contesto/apparato/hardware/software/HMI/risultati e limiti, figure 2.2, 2.7, 2.10, 2.12, 2.13, 3.1, 3.23, 4.4, 4.19, 4.20, 5.1, 5.7, 5.9 estratte con `extract.py` senza didascalia del PDF); nell'abstract la parola corrotta del PDF letta come "dump"; `logo-test\index.html` con 6 loghi SVG (anello, rotaie M-A, esagono, onda, chip, orbita A) con dimensioni navbar/favicon. Verifica con screenshot Edge. Residui: PROJECT_CONTEXT.md da aggiornare, approvazione test 3 e logo, pull tesi bachelor.
- modifica6: sintesi: timeline test 3 pubblicata, link tesi master, loghi serie 2. extended: copiato 	imeline-test\test3\index.html su site-prototype\index.html (diff = solo slope/dy); link a https://thesis.unipd.it/handle/20.500.12608/69315 in 	hesis-test\test1; logo-test\test2\index.html con 6 varianti (A-F) sulla M a segnale, pallino giallo a y 50 tra le gambe interne (A contenuta nella M); risposta q6 sul bachelor test (in achelor-test\test1). Residui: scelta logo, integrazione pagine tesi nel sito, PROJECT_CONTEXT.md.

- modifica7: sintesi: tesi bachelor e master e logo pubblicati nel sito. extended: rotazione 90° destra di fig2_10/fig2_13; uild_theses.py estrae <main> dei test e sostituisce i pannelli detail-1/detail-2 (h1->h2, id prefissati, percorsi img/bachelor e img/thesis); CSS .thesis-page con variabili del sito (verificato scuro/chiaro con Edge); logo variante C senza metà destra viola in .wordmark + favicon data-URI; pages.yml copia img e si attiva su img/**.

- modifica8: sintesi: timeline con tesi triennale, Rider e Food management aggiornati, Toolkit allargato; education in test. extended: nuova riga metro `bthesis` tra laurea magistrale e triennale; date lavoro parallelo in index e content.json; rimosso il ringraziamento ad amici/compagni in site e bachelor-test; `.skills-section .section-intro` senza max-width; test education con `<base>` verso site-prototype e piani ufficiali UniPD/DTG (anni correnti, da verificare con libretto).

- modifica9: sintesi: timeline in ordine cronologico, Rider dopo la triennale. extended: nuova riga `rider` prima di `bachelor`; metroBranches usa from `rider`; `mid` dell'etichetta COVID calcolato tra `master` e `bthesis`; verificato con screenshot Edge scuro desktop.

- modifica10: sintesi: Education con esami reali, beta 1.1.7 pubblicata. extended: elenchi da screenshot carriera UniPD (IN… codici, anno di corso, senza CFU/voti; 'Other' per prova finale e inglese); beta.label in index e content.json; verifica mobile con iframe 400 px; abstract con text-align left.

- modifica11: sintesi: q11 - timeline mobile con pallini allineati, linea COVID su date reali, test 4 pronto (non pubblicato). extended: bug causa x lane negative su mobile (x0=railLeft+18, passo 28); ora x0=railLeft+2*passo+14. COVID: ancore data-riga (now, thesis, leas, sports, bthesis, diploma) e interpolazione lineare; verifica con iframe 400 px e minCx=14.

## Sessione 2026-12-28 (direttiva: portfolio-cv prompt_261228 Quest 1)

- modifica12: sintesi: logo-test test3, logo attuale + 5 varianti (non pubblicato). extended: `logo-test\test3\index.html` con logo attuale (variante C, stroke 8/dot r6 navbar, 10/r8 favicon) per primo e 5 nuove: metro stations, Tron neon, circuit trace 45°, orange branch, A line with stops; navbar, favicon 32/16, tema chiaro/scuro; verificato con screenshot Edge headless (user-data-dir temporaneo, screenshot rimossi). site-prototype non toccato.


- modifica13: sintesi: timeline mobile - la diagonale del ramo kickboxing raggiunge ora il pallino della card (test5, non pubblicato). extended: causa: su mobile le card della riga 'now' sono impilate e il ramo lilla partiva dal centro riga, lasciando il pallino 'Amateur kickboxing instructor' staccato dalla linea. In drawMetro, solo se mobile (<=760px) e branch.toTop, yb = centro verticale della card del ramo (querySelector su data-row/data-lane): diagonale 45deg (dy=24) dal main verso il pallino, poi verticale fino in cima. Desktop invariato (condizione mobile). Verifica Edge headless (user-data-dir temporaneo) iframe 412/400/360 px, tema scuro e chiaro: screenshot in  2 - output\timeline-test\test5\screenshots. Nota: i rami arancioni LEAS/Sports restano a ventaglio (non richiesti).

- modifica14: sintesi: test mobile S25 Ultra (412x915, DPR 3.5) su tutto test5, scuro/chiaro; 0 overflow, fix piccoli CSS (non pubblicato). extended: Edge headless via CDP, 9 pannelli x 2 temi, screenshot in test5\screenshots\s25; fix in styles.css: tap target 44 px (panel-back, text-link, TOC), font min 12 px, contrasto tema chiaro (--mint #066b57, --subtle #55607a, bottone primario bianco, kind arancio #a34a00). Report: 02 - output\08 - Report test mobile S25 Ultra.md.

## Sessione 2026-12-28, Quest 2

- modifica15: sintesi: beta 1.2.0 in test6 con le risposte al questionario 07 (non pubblicato). extended: base test5; Home (ora, 3 fatti, chip certificazioni, profilo personale), timeline (intro, legenda, card chiave cliccabili), Projects (tipo, miniature, in corso), Education (intro, dettagli, certificazioni), Skills (core cliccabili, AI-assisted), nuovo pannello Beyond work, Contact (eyebrow, nota beta), footer; testi in content.json. Verifica Edge headless (profilo temporaneo, 10 pannelli x chiaro/scuro x 1280 e 412x915): 0 overflow, 0 errori; screenshot temporanei rimossi. Da confermare: link Coursera, diario SSI, loghi ufficiali, foto, traduzioni materie.


- modifica12: sintesi: sito spostato in src, pagina R290 Small Inverter Chiller (EWYK-CZ) in test 1 (non pubblicata). extended: ricerca directory ufficiale e web tramite 2 sotto-agenti (explore + research) in parallelo; filtro riservatezza (niente nomi colleghi, date, fornitori, valori); correzione: SIC = Small Inverter Chiller, non SiC come scritto dall'agente.

- modifica13: sintesi: pagina R290 (test 1) riscritta secondo q1.1: titolo VFD design & testing, ruolo design leader, niente DP/status, aggiunto post LinkedIn, tolta una foto. extended: embed LinkedIn via urn:li:activity:7477303009513918464 (ID ricavato da ricerca web sul testo del post, verificato da screenshot); perimetro limitato a VFD e quadro elettrico; foto a larghezza limitata.

- modifica14: sintesi: le modifiche q1.1 erano finite sovrascrivendo test1; ora sono in test2 e test1 e' ripristinato. extended: convenzione del PM = una cartella testN per ogni iterazione, mai sovrascrivere; pagina in attesa di validazione prima dell'integrazione nel sito.

- modifica15: sintesi: pagina R290 test3 secondo q1.2 (ruolo, titolo, fase Production, norme, video incorporato). extended: mp4 720p ricavato dal data-sources dell'embed LinkedIn pubblico (niente installazioni); sezione Team sostituita da Scope of work; test1/test2 non toccati.

- modifica16: sintesi: test4 secondo q1.3 e fix video (aggiunto WebM). extended: causa ipotizzata H.264 non supportato in anteprima Electron; ffmpeg di ShareX gia' presente usato per transcodifica VP9/Opus; classe CSS hero rinominata r-head per evitare conflitto con styles.css del sito.

- modifica17: sintesi: Quest 2 eseguita e sito pubblicato come beta 1.2.0; creata ui-library e archivio test validati. extended: test6 promosso in src; fatti Home/chip Google/card Daikin/tesi/skills/Beyond work aggiornati dai fatti del PM; pagina R290 test4 integrata in detail-3 con video da src/media; fotogramma quadro aperto estratto con ffmeg (nessun frame senza effetto aria); CSS aggiunto; verifica screenshot Edge headless; video H.264 Main+AAC valido (limite probabile anteprima VS Code).

- modifica18: sintesi: Quest 3 (libreria UI con codici da validare) e q2.1 (sito) eseguite; pubblicata beta 1.2.1. extended: 4 agenti in parallelo su file separati (catalogo componenti, 7 pagine decisione, prompt timeline, modifiche sito); citazione CV in Home in inglese; dati dubbi lasciati come da CV (date bachelor, descrizione Home Daikin).

- modifica19: sintesi: q2.2 e q3.1 integrate, libreria composta e beta 1.2.2 pubblicata. extended: 2 agenti in parallelo (libreria+test atomi / sito); non applicati N1-E, B3-B (nessun elemento pertinente); G1-D e T3-B assegnati per interpretazione.

## Sessione 2027-01-01, Quest 1

- modifica20: sintesi: creata la pagina test decisione-6c-atomi-alternative.html con 5 set di animazione per gli elettroni (E6c-A satelliti, B flusso magnetico, C vortice, D glitch/scanline, E scintille) e voce 6c nell'indice decisioni. extended: base copiata da 6b (non modificata), nome effetto non piu' scritto sul canvas; prefers-reduced-motion = fotogramma fermo; hash sel=N/light/set=A-E; verifica Edge headless senza errori JS a 360 e 1280 px, temporanei rimossi; src non toccato.

- modifica21: sintesi: pagina di prova Skills test1 (02 - output\skills-test\test1) con l'atomo 6b al posto del blocco Core strengths; resto della pagina (gruppi, lingue, AI-assisted) invariato. extended: stile riferito da src\styles.css (src non toccato) piu' styles.css locale; effetti E6-1...E6-6 e temi come 6b, nome effetto rimosso dal canvas, selezione elettrone = skill evidenziata in lista e legenda; lista con tap >= 44 px; verifica Edge headless a 1280, 412 e 360 px, tema chiaro/scuro: nessun errore JS ne' overflow; temporanei rimossi.

- modifica22: sintesi: q1.2 sito tradotto in italiano con selettore lingua IT | EN (src). extended: assegnate ~300 nuove data-content-key/data-content-attr (dettagli progetto, timeline, footer, alt/aria-label/title), content.json ora 562 chiavi EN e content.it.json con le stesse chiavi (tag HTML e {name} verificati identici); JS: t(), setLang (localStorage portfolio-lang, default it se navigator.language inizia per it, html lang, langchange, drawMetro, fallback EN per chiavi mancanti), pulsanti Back/Home e aria-label tema/download da chiavi; verifica Edge headless (IT ed EN, 412 px): nessun errore JS, nessuna chiave mancante (aggiunta skills.core.open dell'atomo), larghezza 397 px in tutti i pannelli, pulsanti 44x44 con aria-pressed; da file:// il fetch fallisce e il sito resta in inglese (nessun fallback IT inline); temporanei rimossi.

- modifica23: sintesi: q1.2 atomo "campo magnetico" (E6c-B) integrato in src al posto di Core strengths, per tutti e 6 gli elettroni. extended: nuovi `src\atom.js` e `src\atom.css` (link/script defer in index.html; edit index.html solo sul blocco `.core-skills`: canvas + caption + legenda a pulsanti, testi in span con le stesse data-content-key skills.core.N, pulsante "progetto collegato" con skills.core.open, hint invariato; gruppi, lingue, AI-assisted non toccati). Il JS legge i nomi dal DOM e li rilegge su `langchange` e su mutazioni del DOM; colore per skill legato alla chiave, temi chiaro/scuro da `body[data-theme]`; canvas ridimensionato con ResizeObserver e MutationObserver su `hidden`/classe del pannello, rAF fermo a pannello nascosto/tab in background, reduced-motion = fotogramma fermo; tocco/click sul canvas seleziona (blocca), legenda con pulsanti 44+ px. Verifica Edge headless (1280 e 412 in iframe, chiaro/scuro): 0 errori JS, nessun overflow, selezione e cambio lingua OK; temporanei e server locali rimossi. Non testato: avvio da file:// (il fetch dei contenuti fallisce, come per il resto del sito).

- modifica24: sintesi: q1.2 beta 1.2.3 - Projects a 1 colonna, pulsanti cliccabili, Karate, header smartphone a 2 righe, tasto Indietro (History API), fix VFD heatpump mobile. extended: (1) Projects: `.project-list` 1 colonna, immagini delle 3 card in riquadro 16/9 max 34rem con `object-fit: contain` su sfondo pannello, titolo h3 ridotto e a tutta larghezza, tag separati da "•" (regola `.tag-row`, vale anche per detail-3); "View details" non e' piu' `::after` ma `<span class="card-cta">` con chiave `projects.view` (aggiunta a content.json; serve la voce IT in content.it.json); pulsanti `.button-primary/.button-quiet`, `.card-cta`, link card timeline: niente contorno oro, testo sottolineato + freccia, bordo mint + tinta solo in hover/focus-visible (libreria B2-C/X5-B). (2) Karate: testo "First-level technician qualification in karate." in index.html e content.json (hero.cert.karate.detail; la versione IT e' nel file IT dell'agente traduzioni). (3) Header: tema fuori da `nav`, niente sticky; segnaposto `<div class="lang-switch" id="lang-switch">` fuori da nav; desktop su una riga (tema e lingua a destra), <=800 px 2 righe (logo, BETA, tema, lingua / menu con scroll orizzontale senza scrollbar), a <=400 px spaziature ridotte per restare su 2 righe a 360 px (header 99 px). (4) `showPanel(id, direction, remember, push)`: `history.pushState({panel}, "", "#id")`, `replaceState` iniziale, listener `popstate` -> `showPanel(id,"back",false,false)` con `panelHistory` riallineato, apertura da hash (deep link `#detail-3`); provato: Home>Projects>detail-3, back, back, forward, deep link, pulsante Indietro. (5) Causa VFD heatpump: `.r290 .r-head` a 2 colonne (riga ~1606) sovrascriveva il breakpoint 760 px e schiacciava il testo in ~100 px; blocco finale "mobile 1.2.3" in styles.css con 1 colonna sotto 760 px, min-width 0, overflow-wrap, media max-width 100%. (6) Versione BETA 1.2.3 (index.html e content.json). Verifica Edge headless (CDP, profilo temporaneo): 10 pannelli x 360/390/412 px x chiaro/scuro, 0 overflow orizzontale, 0 elementi fuori schermo, tema non sovrapposto al menu, header 99 px; 1280 chiaro/scuro senza overflow. Non verificato: touch reale su smartphone, Indietro nel browser mobile vero (solo history.back() in Edge headless), avvio da file:// (pushState su file puo' essere limitato), titolo del progetto 02 su una riga a 1280 (non misurato), tag che vanno a capo iniziano con "•". Temporanei e screenshot rimossi.

### q2

- modifica25: sintesi: q2 Projects di nuovo a 3 card affiancate (come 1.2.2, immagini uguali) e selettore lingua a tasto unico funzionante anche da file://. extended: (1) Projects: `.project-list` torna a 3 colonne sopra 800 px; card flex colonna, padding ridotto, immagine `aspect-ratio 16/9` + `object-fit: contain` su sfondo pannello (identica nelle 3), topline con wrap, h3 ridotto (1.15-1.55rem), `.card-cta` in fondo; sotto 800 px 1 colonna. Misura Edge headless: 1280 px card 395x789 x3 affiancate, immagini 347x195, h3 alla stessa y (801); 1440 px immagini 395x222, h3 y 833; 412 px card impilate (x 16, larg. 365), immagini 325x183, overflow 0. (2) Lingua: tolto `#lang-switch` e lo stile a due pulsanti; nuovo `<button class="theme-toggle lang-toggle" id="lang-toggle">` con globo + codice della lingua verso cui si passa (IT/EN), alterna al click, aria-label tradotta da nuova chiave `ui.lang.switch` (EN "Switch to Italian", IT "Passa all'inglese"); stile `.lang-toggle` come il tasto tema (ordine 4, prima del tema a desktop; a <=800 px dopo il tema, largo quanto serve). Causa del malfunzionamento: il sito aperto da file:// (anteprima/doppio clic) non puo' fare fetch dei JSON (CORS, confermato dal log di Edge) e `setLang` usciva in silenzio, quindi nessuna traduzione e nessuna attivazione; in piu' il pulsante dipendeva da `aria-pressed` senza stile. Fix: `fetchContent` ripiega su `window.__I18N__` (nuovo `src\i18n-data.js`, generato da `src\tools\build-i18n-data.py` dai due JSON; incluso prima dello script principale) e `setLang` ora logga l'errore. Default: `it` solo se `navigator.language` inizia per "it" (logica invariata, verificata). Verifica Edge headless su http (porta 8791, poi chiusa): avvio in IT (il browser di test e' it-IT), clic -> EN, localStorage `en`, ricarica resta EN, clic -> IT, label e aria aggiornati; da file:// il fallback traduce (nav "Progetti", tasto "EN"); 0 errori JS a 1280/412. Non verificato: default EN con browser non italiano (navigator.language non simulabile nell'headless), touch reale, 1440 solo per le card; ricordare di rigenerare `i18n-data.js` dopo ogni modifica ai JSON (python src\tools\build-i18n-data.py). Temporanei rimossi.

- modifica26: sintesi: q2 atomi animati nelle card dei gruppi skill (campo magnetico), atomi ridotti al 70%, Custom PCB design sostituita da Electrical design (tesi magistrale). extended: (1) Nuovo `src\atom-mini.js` (incluso dopo atom.js): un canvas `.mini-atom` per `.skill-group` con 2 orbite a +-55 gradi, nucleo e 2 elettroni con linee di flusso tipo dipolo e puntini (logica estratta da atom.js/E6c-B); una sola rAF per tutte le card, ferma se #skills e' nascosto o la scheda e' in background, frame fisso con prefers-reduced-motion, colori per tema (scuro: viola/menta/oro, chiaro: grigio/verde/ocra, rilettura al cambio data-theme), DPR max 2. `atom.css`: ellissi CSS `::before/::after` nascoste in `.skills-section`, canvas 2.4rem (prima icona 3.2rem x 1.4rem ruotata: ~30% in meno); canvas grande Core strengths `.atom-stage` max-width 520 -> 364 px (70%). (2) Core skills: `skills.core.2` = 'Electrical design' / 'Progettazione elettrica' in content.json e content.it.json; in index.html la voce ha `data-atom-project=detail-2` (il pulsante 'See the related project' apre la tesi magistrale); elettroni sempre 6; colore dedicato lime (#a3e635 scuro, #4d7c0f chiaro) al posto dell'arancio in COL[1] di atom.js. PCB non compare altrove nel sito (solo nei core). (3) Rigenerato `src\i18n-data.js` con build-i18n-data.py (fallback file://). Verifica Edge headless (http porta 8931, chiusa; profili e file di prova rimossi): 1280 e 412 px x chiaro/scuro x IT/EN, 0 errori JS (solo rumore di estensione Edge), 0 overflow orizzontale (1265/1265 e 397/397), 0 card con overflow, 5 canvas da 38 px, testo core.2 corretto nelle due lingue, differenza tra due frame in 6/6 canvas (anche quello grande) nelle esecuzioni in cui la rAF e' avanzata: il tempo virtuale dell'headless la congela in modo intermittente, stesso comportamento sul canvas grande preesistente. Non verificato: impatto CPU su smartphone reale, resa dei flussi a 38 px su schermo a bassa densita', istantanea di frame con prefers-reduced-motion (codice presente, non simulato). Gli elettroni delle due orbite possono sovrapporsi per qualche secondo (fasi diverse per card).

### q2.1

- modifica27: sintesi: q2.1 beta 1.2.4 - testi IT umanizzati, card Languages tra le skill, Core strengths piu' compatto con reset atomo, header senza uscite dalla viewport. extended: (1) content.it.json: ~37 voci riscritte in italiano naturale (es. "crescita continua", "Comunita'", "Sistemi a inverter"), chiavi invariate (564 = 564), `i18n-data.js` rigenerato. (2) Skills: rimossa la vecchia `language-card`, nuova card `.skill-group.language-group` (Italiano C1, Inglese B2, Francese A1 + nota QCER) con mini-atomo automatico; chiave nuova `skills.languages.title` EN/IT; livelli gia' presenti nel sito/CV, nessun dato aggiunto (UNKNOWN: se l'italiano C1 sia lingua madre). (3) Core strengths: atom.css compattato (stage max 230 px, pulsanti 44 px/34 px con mouse, padding e gap ridotti; a <=520 px 1 colonna con stage 190 px); atom.js: reset della selezione su pointerleave/mouseleave (anche se bloccata), focusout, pointerdown/touchend fuori dal blocco, mouseleave dei singoli pulsanti. (4) Header: icona `.btn-icon` di 1.4rem uguale per lingua e tema (tema ora SVG), pulsanti alti 2.75rem. (5) Header responsive: `fitHeader()` aggiunge `.is-compact` (2 righe: logo/BETA/tema/lingua + menu a scorrimento) solo se su una riga non ci sta o sotto 800 px; padding con env(safe-area-inset-*); header non fisso in landscape con altezza <=480. (6) Etichetta BETA 1.2.4. Verifica Edge headless (iframe): larghezze 320/360/412/667x375/800/801/900/1000/1100/1280, EN e IT: pulsanti sempre dentro la viewport (es. 320: lingua 252-308, tema 203-247, stessa y 6-50), scrollWidth = larghezza, icone 22.4x22.4 px entrambe, 1 riga da 1000 px in su (lingua/tema y 22-66, centrati col menu), 2 righe sotto; screenshot esaminati. Non verificato: touch reale e reset atomo in run (solo revisione del codice), safe-area su dispositivo con notch.

### q3

- modifica28: sintesi: Turtle Pond preparato come quarto progetto del portfolio (card + dettaglio `detail-4`), in frammenti separati da integrare in index.html. extended: (1) Nuovi file, nessun file condiviso toccato: `src\turtlepond\_frag-card.html` (card 04 nel formato `.project-card thesis-card project-trigger`, immagine 16/9 `img/turtlepond/card.jpg`, badge Personal), `_frag-detail.html` (`<section id="detail-4">` con back, r-head, toc, r-facts, sezioni `t-s1..t-s9`: cronologia, perche', progetto, disegno con 3 SVG in viewer, impianto, elettrico descrittivo, inverno e consumi, manutenzione, galleria con ringraziamenti in fondo; overlay lightbox/viewer `#t-lb`/`#t-dz`), `_frag-i18n.json` ({en,it}, 185 chiavi: `d4.*`, `projects.turtle.*`, `projects.aria.05`, `projects.alt.04`, `back.projects.turtle`, `beyond.pond.link`, `projects.intro` aggiornata a quattro progetti), `turtlepond.css` (solo regole specifiche, variabili del portfolio), `turtlepond.js` (lightbox con tastiera/swipe, viewer zoom rotella/pinch/trascinamento, chiusura al cambio pannello, didascalia su `langchange`). Generatore: `src\tools\gen_turtlepond_frag.py` (EN e IT affiancati, rigenera i tre frammenti). Immagini: `src\img\turtlepond\` (19 foto full + 19 thumb + 3 SVG + card.jpg, 11,4 MB, nessuna ricompressione). (2) `pages.yml`: trigger per turtlepond.css/js e copia in `public/turtlepond/` (le immagini sono gia' coperte da `src/img`). (3) Verifica: copia temporanea del sito con frammenti iniettati, Edge headless su http porta 8792 (chiusa, copia rimossa): card e dettaglio a 1280 scuro/chiaro, mobile 412 via iframe, lightbox e viewer aperti, nessun path rotto. Non verificato: touch reale, pinch, apertura da file:// (serve rigenerare i18n-data.js dopo il merge), deep link `#detail-4` dopo l'integrazione.

- modifica29: sintesi: q2.1 Turtle Pond integrato come 4° progetto (card 04, detail-4, overlay, Beyond work). extended: (1) index.html: link `turtlepond/turtlepond.css` nell'head, `turtlepond/turtlepond.js` defer in fondo, card 04 in `#projects .project-list`, section `#detail-4` dopo detail-3, overlay `#t-lb` (lightbox) e `#t-dz` (viewer zoom/pan) prima di `</body>`, pulsante "Vedi il progetto" (beyond.pond.link) in Beyond work verso detail-4; `originLabels/originKeys` con `beyond` (chiave nuova `back.origin.beyond`, EN "← Beyond work", IT "← Oltre il lavoro") cosi' il tasto indietro torna a Beyond work se il dettaglio e' aperto da li'. (2) content.json e content.it.json: +184 chiavi (748 = 748, nessuna differenza tra i set), `projects.intro` a 4 progetti (IT: "impianto idrico"), `projects.type.personal` e le traduzioni gia' naturali mantenute; `i18n-data.js` rigenerato. (3) Layout Projects: griglia 2x2 sopra 800 px (prima 3 colonne) con altezze pari per riga, 1 colonna sotto. (4) Bug preesistente corretto: il deep link `#detail-N` non funzionava perche' `history.replaceState(..."#home")` azzerava l'hash prima della lettura; ora `initialHash` e' letto prima. (5) Rimossi `src\turtlepond\_frag-*` (generatore `src\tools\gen_turtlepond_frag.py` tenuto ma ora senza uso: rigenera i frammenti, non il sito). Verifica Edge headless (iframe): 1280 EN scuro / IT chiaro e 412 EN scuro: card 606x(750|697) in 2x2, 35 immagini del dettaglio tutte caricate (0 rotte), apertura detail-4 da Projects con hash #detail-4 e back "← Progetti", lightbox aperto (ex-minipond.jpg) e chiuso, viewer SVG aperto (850 px naturali) e chiuso, history.back/forward corretti, tasto Indietro OK, apertura da Beyond work e ritorno a Beyond work, deep link #detail-4 a 1280 e 412, 0 errori JS, scrollWidth = larghezza. Non verificato: touch/pinch reale, Esc nel viewer (solo pulsante X), 1440+ px.
