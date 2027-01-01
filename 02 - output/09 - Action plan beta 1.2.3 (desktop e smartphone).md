# Action plan beta 1.2.3 — desktop, lingua, smartphone (DA VALIDARE)

Data: 2027-01-01 · Stato: **nessuna modifica a `src\` finché il PM non dà l'OK** (regola Quest 1).
Sigle: UI = interfaccia utente; i18n = internazionalizzazione (selezione lingua); CSS = fogli di stile.

## 0. Ordine di esecuzione proposto

| Fase | Contenuto | Dipende da | Stato |
|---|---|---|---|
| A | Validazione atomo (6b senza nome effetto, 6c con 5 alternative, pagina Skills di prova) | – | Test pronti da guardare |
| B | Action plan desktop (sezione 1) | OK PM sul piano | In attesa |
| C | Action plan smartphone (sezione 3) | OK PM sul piano e su A | In attesa |
| D | Implementazione 1.2.3 in `src\` (beta 1.2.3) + verifica Edge headless 1280 e 412x915, chiaro/scuro | B + C + A | Non avviata |

## 1. Desktop

| # | Richiesta | Intervento | File | Rischio |
|---|---|---|---|---|
| 1.1 | Karate: solo certificazione, senza esperienza nelle scuole | Cambiare il testo `hero.cert.karate.detail` in "First-level technician qualification in karate (sports qualification)". Va tolto il riferimento alle scuole solo in questo testo; la card timeline "Sports promotion in schools" resta (è un'esperienza reale, non una certificazione). **Da confermare** (domanda 1). | `source\content\content.json`, fallback in `index.html` r.85 | Basso |
| 1.2 | Titolo dei progetti su una riga, a tutta larghezza | Oggi la card è una colonna di una griglia a 3 colonne, quindi il titolo va a capo. Passare la lista a **1 colonna**, con card a tutta larghezza: titolo, sottotitolo e testo scorrono per l'intera riga (come il testo sotto). | `styles.css` `.project-list`, `.project-card h3` | Medio: cambia il layout di Projects |
| 1.3 | Immagini tutte grandi come la 01 (VFD) per allineare i titoli | Contenitore immagine con **rapporto fisso** (es. 16/9) uguale per tutte, altezza identica. | `styles.css` `.project-thumb` | Basso |
| 1.4 | Niente crop: ridimensionare mantenendo le proporzioni | `object-fit: contain` nel contenitore fisso, con sfondo `--panel` ai lati (bande) se il rapporto differisce. Alternativa: zoom-out manuale con `object-position`. | `styles.css` | Basso. Le bande laterali sono l'effetto inevitabile del non-crop (domanda 2). |
| 1.5 | Tag separati da un punto (•), non riquadri | `.tag-row span` senza bordo/sfondo; separatore `::before` con "•" dal secondo elemento in poi. Stessa regola su tutti e 3 i progetti e sui tag delle card timeline, se presenti. | `styles.css` (regola T1-C) | Basso |
| 1.6 | Tutte le card progetto con le stesse regole | Le regole vanno sulla classe `.project-card`, non sul singolo progetto. | `styles.css` | Basso |
| 1.7 | Pulsanti delle sezioni non riconosciuti come cliccabili | Oggi "View details →" è un'etichetta `::after` finta. Sostituirla con un **vero pulsante** (contorno oro pieno, freccia, stato hover/focus con riempimento, cursor pointer) e, in più, l'intera card con bordo che si accende al passaggio. Stesso trattamento per i pulsanti di sezione (Home → chip, card timeline). | `styles.css` + `index.html` (span al posto di `::after`) | Basso |
| 1.8 | Atomo 6b senza nome dell'effetto | Vedi fase A. Dopo validazione: integrare l'atomo nella sezione Skills al posto della visualizzazione attuale. | `index.html` #skills, `styles.css` | Medio (canvas in pannello nascosto: serve ridimensionamento al primo `showPanel("skills")`) |
| 1.9 | **Selettore lingua IT / EN** nel menu | Vedi sezione 2. | `index.html`, `source\content\` | Medio |

## 2. Selezione lingua IT / EN

- Oggi i testi sono già in `source\content\content.json` (chiavi `data-content-key`). Il sito carica un solo file inglese.
- Piano: aggiungere `content.it.json` con le stesse chiavi; il sito carica il file della lingua scelta e riapplica i testi. Lingua salvata in `localStorage` (default: lingua del browser se `it`, altrimenti `en`); `<html lang>` aggiornato.
- Pulsante **IT | EN** accanto al tasto tema (a destra, stessa riga del logo e della versione, vedi 3.1).
- Rischio principale: **le traduzioni italiane non esistono ancora** (nel sito sono scritte a mano molti blocchi dei dettagli progetto, non solo in `content.json`: pagine Daikin, tesi, Beyond). Due opzioni:
  1. tradurre solo ciò che è in `content.json` (menu, Home, Projects, Skills, Education…) e lasciare i dettagli lunghi in inglese con avviso;
  2. tradurre tutto (più lavoro, ~3 volte).
  **Proposta: opzione 1 in 1.2.3, opzione 2 in 1.2.4.** Le traduzioni le propongo io e vanno riviste da te (domanda 3).

## 3. Smartphone (verticale) — action plan

Causa probabile dei problemi, verificata leggendo il CSS: l'header usa `.site-header nav` a scorrimento orizzontale con il tasto tema `position: sticky; right: 0` (regola a r.1641), che si sovrappone alle voci del menu; a 800 px l'header passa a `flex-wrap`, senza una struttura a due righe definita.

| # | Problema | Intervento | Verifica |
|---|---|---|---|
| 3.1 | Tasto chiaro/scuro sovrapposto al menu; header troppo grande | Header a **2 righe fisse** (max ~2 × 2.75 rem). Riga 1: logo · versione · tema · IT/EN. Riga 2: voci di menu (Home, Timeline, Projects, Education, Skills, Beyond, Contact) con scorrimento orizzontale se non entrano, **senza** il tasto tema dentro `nav`. Rimuovere lo sticky del tasto tema. Spostare il tema fuori da `nav` nel markup (un solo markup per desktop e mobile, posizionato con CSS grid). | Screenshot 360/390/412 px, chiaro/scuro: nessuna sovrapposizione, altezza header misurata. |
| 3.2 | Tasto "indietro" dello smartphone deve tornare alla pagina precedente senza uscire dal browser | Oggi la navigazione tra pannelli **non usa la History API** (`panelHistory` è un array interno). Aggiungere `history.pushState({panel:id}, "", "#"+id)` in `showPanel` e un listener `popstate` che chiama `showPanel(state.panel, "back", false)`; lettura dell'hash all'apertura (deep link `#detail-3`). Il pannello Home è lo stato iniziale (`replaceState`). | Prova su Edge headless con `history.back()` dopo Home → Projects → Dettaglio: torna a Projects, poi Home, poi esce. |
| 3.3 | VFD per heat pump: contenuto non allineato in verticale | Va **riprodotto prima** (screenshot 412x915 di `detail-3`): sospetti = tabelle/griglie `.r290` con larghezze minime, video/iframe LinkedIn a larghezza fissa, `grid-template-columns` multi-colonna non ridotte sotto 560 px (regola r.1531 è a 760 px). Correzione: `min-width: 0`, `overflow-wrap`, griglie a 1 colonna sotto 560 px, media con `max-width: 100%`. | Misura di `scrollWidth > clientWidth` per ogni pannello. |
| 3.4 | Allineamento dei contenuti su **tutto il sito** in verticale | Scansione automatica Edge headless (CDP) di tutti i 10 pannelli a 360, 390, 412 px: elenco elementi con `getBoundingClientRect().right > viewport` e di testi tagliati; report con screenshot prima/dopo. Correzioni CSS mirate in un blocco unico "mobile 1.2.3" in fondo a `styles.css`. | Report: 0 overflow orizzontali, 0 elementi fuori schermo. |
| 3.5 | Atomo su smartphone | Canvas a larghezza piena, rapporto 1:1, tocco = selezione, testo skill sotto l'atomo (niente testo sul canvas). | Test tocco, 360 px. |
| 3.6 | Pulsanti cliccabili (1.7) anche su smartphone | Altezza minima 44 px, contorno visibile, stato `:active`. | Controllo visivo. |

## 4. Domande aperte (chiuse, risposta consigliata ★)

1. **Karate (1.1)** — come resta il testo?
   a) ★ "First-level technician qualification in karate." b) Solo "Karate First-Level Technician" senza dettaglio c) Certificazione + breve nota su disciplina/karate nel tempo libero d) Togliere il dettaglio e lasciare solo il chip
2. **Immagini senza crop (1.4)** — le bande ai lati dove il rapporto differisce vanno bene?
   a) ★ Sì, sfondo pannello neutro b) Sfondo sfocato della stessa immagine c) Rapporto del contenitore uguale a quello della foto 01 e immagini ritoccate in seguito d) Immagini di rapporto identico preparate da te
3. **Traduzioni (sezione 2)** — quanto tradurre in 1.2.3?
   a) ★ Solo `content.json` (menu, Home, Projects, Skills, Education) b) Tutto il sito c) Solo menu e Home d) Solo menu (struttura, testi dopo)
4. **Pulsanti cliccabili (1.7)** — stile?
   a) ★ Pulsante a contorno oro con freccia e riempimento in hover b) Pulsante pieno oro c) Link sottolineato con icona d) Card con fascia inferiore "Apri dettaglio"
5. **Rilascio** — come procedo dopo l'OK?
   a) ★ Fase D in un'unica release 1.2.3 dopo validazione atomo b) Prima solo smartphone (1.2.3), poi desktop (1.2.4) c) Prima solo desktop d) Una release per ogni punto

## 5. Rischi

- Passare Projects a 1 colonna allunga la pagina; le 3 card restano però più leggibili.
- Aggiungere `pushState` cambia l'URL (`#projects`): i link condivisi puntano alle sezioni (effetto voluto), ma va testato con il `<base>` del sito e con apertura da file.
- Tradurre solo in parte può far apparire testi misti IT/EN: va segnalato con un avviso.
- Le traduzioni sono mie e vanno riviste dal PM.
