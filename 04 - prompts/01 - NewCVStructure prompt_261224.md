# 01 - NewCVStructure prompt_261224

## Utilizzo (PM)
Un file = un giorno. Scrivi qui sotto le tue richieste come "quest N"
(numerazione progressiva nella giornata), separate da una riga vuota.
Se sotto una quest trovi un blocco "DOMANDE AI (max 6)", rispondi
scrivendo la risposta subito sotto ogni domanda numerata.

## Utilizzo (AI)
- Riconosci il pattern `<cartella> prompt_yymmdd.md` in qualsiasi cartella del workspace.
- Se un file non rispetta questa formattazione, riformattalo senza perdere contenuto.
- Se in una quest mancano informazioni, apri un blocco "DOMANDE AI (max 6):" e attendi la risposta del PM.
- Aggiorna sempre "**ESITO:**" a fine quest quando il lavoro e' completato.

> **REGOLA ESITO = STATO QUEST**
> APERTA = "**ESITO:**" assente, vuoto o placeholder; CHIUSA = ESITO compilato.

---
## 24 dicembre 2026

### Quest 1
Analisi integrale del progetto CV e generazione di `PROJECT_CONTEXT.md` (10 sezioni, senza inventare, distinguendo implementato da pianificato) per riprendere il lavoro in una nuova sessione AI. Riportare qui i problemi emersi.

**Problemi emersi (dettaglio in `PROJECT_CONTEXT.md` §8):**

| # | Problema | Dettaglio | Priorità proposta |
|---|----------|-----------|-------------------|
| 1 | Data Daikin errata nella timeline pubblicata | Il sito live riporta "2024 — Present"; il PM ha chiesto novembre 2024 (e kickboxing da settembre 2024). `timeline-test/test2` ha già "Nov 2024" | Alta |
| 2 | Promozione sportiva datata "2022 — 2022" | Periodo da correggere/confermare con il PM | Media |
| 3 | `content.json` non allineato con l'HTML | 53 chiavi su 176 non usate: tutte le `timeline.*`, `profile.*`, `detail.master.description`, `tag*`, `education.*.description`, `nav.personal`, `back.home.profile`. Timeline, elenchi materie e testo Personal sono scritti direttamente nell'HTML: modificare il JSON non cambia il sito | Alta |
| 4 | `README.md` radice obsoleto | Dice "deploy non eseguito", ma il sito live è alla beta 1.1.6 (HTTP 200) | Media |
| 5 | `CHANGE_LOG.md` fuori ordine | Due voci "Iterazione 7" | Bassa |
| 6 | `SESSION_LOG.md` fuori ordine e con caratteri `\t` corrotti nelle sessioni del 2026-12-24 | Da riordinare/pulire | Bassa |
| 7 | Repo pubblico con `.gitignore` vuoto | Tutto ciò che viene committato diventa visibile (es. `out_text.txt`, `image.png`, tesi in `00 - input`) | Alta |
| 8 | Contenuti mancanti nel sito | Link SSI `my.divessi.com/mydivelog` (c'è solo il portfolio subacqueo), immagini nei progetti, certificazioni in Home, progetti personali | Media |
| 9 | Abstract della tesi triennale non disponibile | Non va inventato: serve il testo dal PM | Media |
| 10 | Timeline `test2` non approvata | Interpretazione "kickboxing fino in cima" (`toTop`) non confermata; verifica visiva fatta solo in tema scuro | Media |
| 11 | Diritti immagini | Per le immagini della tesi servirà decisione del PM (immagine ufficiale LNL già rimossa in passato) | Da decidere |

**ESITO:** completato. Creato `PROJECT_CONTEXT.md` e aggiunta Iterazione 11 in `CHANGE_LOG.md`. Nessun commit/push.

### Quest 2
Test 1 della pagina progetti: sintesi tecnica della tesi magistrale (`00 - input\Alverdi_Mattia (1).pdf`), massimo 4 pagine A4 a scorrimento online, con immagini (sistema da automatizzare, prima/dopo, criostato e sistema a diluizione di elio, sfide tecnologiche). Prima come test in `02 - output`, non pubblicato.

fai una nuova cartella di skills per il progetto:
- per impaginazione e struttura di un sito, palette chiare
- comunicativa e lessicale per una buona struttura del testo
- ui del sito, usabile, chiaro diretto e intuitivo

cercale in https://github.com/github/awesome-copilot/ e scaricale.
non modificare nulla sul sito pubblicato.

in input ho riportato il CV di ottobre 2024 con le date precise di pizzeria, sport promotions e delle brevi descrizioni dei progetti.
integra le descrizioni e prendi come riferimento le date riportate.

il nuovo link del log di dive è https://mattiaalverdi.github.io/diving-portfolio/

ora devi pubblicare la nuova timeline del progetto sul sito. pubblica il test 2.


**ESITO:** parziale. Skill scaricate in `03 - skills\`; CV ottobre 2024 integrato nella timeline (date e descrizioni); link dive gia' presente; timeline test 2 integrata nel sito in locale (CSS `.metro*`, `content.json`, JS `drawMetro`), verificata con screenshot desktop/mobile, tema scuro/chiaro. NON ancora committata/pubblicata (attendo tua conferma su Quest 3, punto A). Pagina tesi Test 1: non ancora realizzata.

### Quest 3
fai un commit e un push su main, in modo che da altro terminale posso fare pull e riprendere gli update

Domande per chiudere i problemi della Quest 1 che richiedono una tua decisione (risposta: scrivi la lettera accanto a ogni domanda).

**A. Pubblicazione della nuova timeline (commit + push su main)?**
- A1 (consigliata) Pubblica ora: commit solo dei 5 file del sito + `.gitignore`, escluso il CV PDF
- A2 Prima rivedi tu in locale, poi pubblico
- A3 Pubblico dopo aver sistemato anche le immagini dei progetti
- A4 Non pubblicare per ora

**B. Cartella `00 - input` gia' pubblica (tesi 28 MB, foto, screenshot)?**
- B1 (consigliata) Lasciala, ma ignora i nuovi file personali (gia' fatto per CV ed estratti)
- B2 Rimuovi dal repo tutta la cartella `00 - input` (resta in locale)
- B3 Rimuovi solo il PDF della tesi
- B4 Riscrivi la storia git (sconsigliato)

**C. Diritti sulle immagini della tesi (INFN-LNL) per la pagina Test 1 e i progetti**
- C1 (consigliata) Uso solo figure mie (schemi, HMI, PLC) e nessuna foto LNL
- C2 Uso tutte le figure della tesi (hai l'autorizzazione)
- C3 Ridisegno schemi nuovi, senza figure della tesi
- C4 Nessuna immagine

**D. Immagini per la sezione progetti**
- D1 (consigliata) Le estraggo dalla tesi (prima/dopo, HMI, schema PLC) dopo la risposta C
- D2 Me le fornisci tu in `00 - input`
- D3 Solo bachelor (drone) con tue foto
- D4 Nessuna per ora

**E. Kickboxing: ramo viola con "Since Sep 2024" che parte da Nov 2024 (nodo in alto, `toTop`)**
- E1 (consigliata) Va bene com'e' (ramo parallelo che parte in alto)
- E2 Spostalo accanto alla tesi (Set 2024)
- E3 Fallo partire da Daikin senza diagonale
- E4 Rimuovilo dalla timeline

**RISPOSTE PM:**
a1 con la limitazione del html a pubblico non l'intera cartella di CV, solo i file necessari per sites.
b1 la lasciamo ma private (non pubblica su GitHub Pages)
c2
d1, della bachelor tesi ti manca la tesi adesso la cerco e la pubblico su git, quindi devi fare un pull, occhio per eventuali conflitti con i file locali che non so se sono stati pushati. ti ho fornito la sola presentazione in input, a partire da quella fai un altra pagina di test dove estrapoli immagini e diagrammi per la sezione progetti e il progetto stesso. (il nome della presentazione Presentazione_tesi_MattiaAlverdi.1)
e1


**ESITO:**
