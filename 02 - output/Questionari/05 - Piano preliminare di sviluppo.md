# Piano preliminare di sviluppo — portfolio web del Curriculum Vitae (CV)

**Stato:** bozza iniziale, basata sulla sessione di kickoff del 19/12/2026.  
**Perimetro corrente:** definizione del progetto; nessun sito è stato implementato o pubblicato.
**Responsabile del progetto (PM):** Mattia Alverdi.

## 1. Obiettivo

Realizzare un portfolio web professionale per presentarsi ad amministratori delegati (CEO), risorse umane (HR), recruiter e rete personale, favorendo nuove opportunità e mostrando capacità di *vibe coding*. Il tono visivo richiesto è futuristico ma minimalista, con transizioni tecniche e innovative.

### Prodotto minimo funzionante (Minimum Viable Product, MVP) proposto

- Pagina responsive con profilo, esperienze, competenze e progetti approvati.
- Collegamenti a LinkedIn, GitHub e al diario immersioni Scuba Schools International (SSI).
- Download del Curriculum Vitae (CV) in Portable Document Format (PDF), in una versione esplicitamente approvata per la pubblicazione.
- Repository dimostrativo del sito, se il PM conferma che il codice sorgente può essere pubblico.
- Nessun account, area riservata, database, modulo che raccolga dati o analitiche nella prima versione.

## 2. Decisioni già raccolte

| Area | Risposta del PM | Stato |
|---|---|---|
| Pubblico | CEO, HR, recruiter e amici | Confermato |
| Obiettivo | Nuove opportunità professionali e dimostrare capacità di *vibe coding* | Confermato |
| Sorgente contenuti | Google Drive | Confermato come sorgente, non come hosting automatico |
| Hosting | Confrontare alternative web | Da decidere |
| Diario SSI | Link e visibilità pubblica desiderati | Da verificare da sessione anonima/non autenticata |
| Aspetto | Transizioni tecnologiche; futuristico ma minimalista | Direzione confermata, dettagli da definire |
| Budget e aggiornamenti | Budget contenuto; aggiornamenti a cura del PM quando necessari | Confermato |

## 3. Architettura raccomandata da valutare

1. **Google Drive privato** come archivio di sorgenti, contenuti e PDF di lavoro. Non condividere pubblicamente la cartella di lavoro.
2. **Sito statico** su un servizio web da confrontare. Come prima opzione valutare GitHub Pages, dato il profilo GitHub e il desiderio di mostrare il codice; confrontare disponibilità, condizioni e costi correnti con almeno un altro servizio statico prima della scelta.
3. **Pubblicazione manuale con approvazione:** preparare il sito e il PDF, controllare contenuti e anteprima, poi pubblicare una copia approvata. Evitare la sincronizzazione automatica Drive→sito nella prima versione.
4. **Codice e contenuti separati:** repository del sito distinto dai documenti privati di Drive. Non inserire nel codice segreti, token, credenziali o dati non destinati al pubblico.
5. **Servizi minimi:** evitare backend e dipendenze esterne non necessarie. Le transizioni possono essere implementate con tecnologie web standard: HyperText Markup Language (HTML), Cascading Style Sheets (CSS) e JavaScript, senza introdurre un sistema di autenticazione.

L'hosting statico riduce i componenti da mantenere, ma non rende privati i file pubblicati. Il sito, il codice ospitato in un repository pubblico e il CV scaricabile devono essere considerati accessibili e copiabili da chiunque.

## 4. Protezione dei dati e rischi

**Correzione importante:** il fatto che serva l'accesso a un account per modificare LinkedIn, GitHub o SSI non limita ciò che i visitatori possono vedere sul portfolio. Un link pubblico può essere aperto, copiato o indicizzato; un PDF pubblicato può essere scaricato e conservato.

Prima della pubblicazione è quindi necessario un controllo puntuale dei contenuti. La rev.04 del CV contiene dati personali come data di nascita e indirizzo di residenza: si raccomanda di rimuoverli dalla copia pubblica, salvo scelta esplicita e consapevole del PM. Pubblicare solo recapiti professionali scelti; escludere informazioni aziendali riservate, dati di terzi e dettagli di progetto non autorizzati.

| Rischio | Mitigazione prevista | Limite residuo |
|---|---|---|
| Esposizione di dati nel CV o nei progetti | Revisione dei contenuti e versione pubblica separata dal CV di lavoro | Dopo la pubblicazione, copie e cache esterne potrebbero restare accessibili |
| Modifica non autorizzata dei sorgenti | Account protetti con autenticazione a più fattori (MFA), accessi minimi, approvazione prima della pubblicazione | Compromissione o perdita dell'account resta possibile |
| Condivisione accidentale di Drive | Cartella sorgente privata; pubblicare solo singoli artefatti approvati | Errori di configurazione o condivisione rimangono possibili |
| Codice o servizi di terze parti | MVP senza backend, moduli o analitiche; dipendenze ridotte e aggiornate | Hosting, browser e fornitori esterni possono avere incidenti |
| Intercettazione durante il trasferimento | Usare il protocollo di trasferimento ipertestuale sicuro (HTTPS) sul sito e sui collegamenti gestiti | HTTPS non nasconde i contenuti che sono stati pubblicati |
| Perdita del lavoro | Copia sorgente privata e versioni recuperabili del CV e del sito | Un backup non protegge da ogni guasto o compromissione |
| Link SSI non accessibile | Verificare il collegamento senza autenticazione prima del rilascio | Privacy o login richiesti da SSI possono limitarne l'accesso ai visitatori |

Queste misure riducono i rischi ma non possono garantire sicurezza assoluta. Il diario SSI e i profili esterni mantengono le proprie impostazioni e regole di accesso.

## 5. Action plan proposto

| Fase | Attività | Dipendenza / uscita |
|---|---|---|
| 0 — Raccolta requisiti | Completare i quattro questionari in `02 - output` (10 + 10 + 10 + 5 minuti) e chiudere le decisioni aperte | Risposte PM |
| 1 — Contenuti e privacy | Selezionare CV pubblico, recapiti, progetti pubblicabili, lingua e testi; approvare una checklist di esclusione dati | Approvazione esplicita dei contenuti |
| 2 — Scelta hosting | Confrontare opzioni statiche per costo, dominio, aggiornamento, repository pubblico/privato e accessi; confermare il ruolo di Drive | Scelta PM prima della pubblicazione |
| 3 — Struttura e prototipo | Disegnare sezioni e navigazione; definire palette, tipografia, card e transizioni coerenti con lo stile futuristico-minimalista | Wireframe/prototipo approvato |
| 4 — MVP | Implementare pagina responsive, contenuti, collegamenti LinkedIn/GitHub/SSI e download del PDF approvato; documentare il repository come dimostrazione di *vibe coding* | Hosting e contenuti approvati |
| 5 — Verifica | Testare mobile/desktop, tastiera, contrasto, movimento ridotto, link, download, accessibilità del diario SSI e assenza di dati/credenziali non pubblicabili | Checklist di accettazione superata |
| 6 — Pubblicazione e passaggio | Pubblicare con HTTPS; consegnare procedura manuale di aggiornamento, backup e ripristino; il PM approva il rilascio | Approvazione finale PM |

**Transizioni e accessibilità:** prevedere effetti brevi e sobri; rispettare la preferenza di movimento ridotto del dispositivo e garantire navigazione da tastiera. Grafici o animazioni di progetti saranno aggiunti solo se il loro valore supera il costo di manutenzione e non rivelano informazioni riservate.

## 6. Criteri di accettazione preliminari

- Una pagina leggibile e utilizzabile su smartphone e desktop.
- Stile approvato dal PM; transizioni non invasive e movimento ridotto rispettato.
- Collegamenti LinkedIn, GitHub e SSI testati senza autenticazione, oppure indicazione chiara se il servizio richiede login.
- PDF pubblico approvato, scaricabile e privo dei dati che il PM decide di escludere.
- Nessun contenuto aziendale riservato, credenziale, token o dato di terzi nel sito o nel repository pubblico.
- Sorgente di lavoro conservata privatamente in Drive; pubblicazione manuale verificabile e reversibile.
- Backup recuperabile e istruzioni di aggiornamento consegnate al PM.

## 7. Decisioni ancora necessarie

1. Compilare i quattro questionari; in particolare specificare contenuti/progetti pubblicabili e le funzioni davvero prioritarie.
2. Scegliere quali recapiti e dati personali includere; raccomandazione iniziale: non pubblicare data di nascita né indirizzo di casa.
3. Verificare il diario SSI da una finestra anonima e decidere cosa mostrare se il link richiede un account.
4. Scegliere dominio e hosting dopo il confronto dei costi e delle condizioni aggiornate.
5. Definire contatto (nessun modulo nella prima versione salvo necessità), lingue, data obiettivo e criterio di approvazione.
6. Decidere se il repository del sito sarà pubblico per mostrare il *vibe coding*; in ogni caso non inserirvi segreti o materiali aziendali.

## Aggiornamento — esecuzione Quest 2 (2026-12-19)

- I quattro questionari contengono risposte, ma restano parzialmente incompleti; non trattare i campi vuoti come decisioni approvate.
- Per il primo tentativo è stato realizzato un prototipo statico in inglese e compatibile con GitHub Pages: `02 - output/site-prototype/`. Usa una timeline cronologica ricavata dal confronto delle quattro edizioni del CV e non richiede framework, backend o servizi esterni.
- I PDF storici 01–04 sono stati estratti localmente con `pdftotext` già installato. Le prime due edizioni hanno periodi professionali sostanzialmente coincidenti; le versioni 03–04 aggiornano la descrizione delle responsabilità e il nome del progetto del drive a tre motori. Le revisioni non sono state conteggiate come esperienze distinte.
- Il prototipo non include data di nascita, indirizzo, telefono o email, non distribuisce i PDF e descrive in modo generale il progetto aziendale. Il download del CV resta sospeso finché una copia pubblica non viene revisionata e approvata.
- La radice locale del repository è `01 - NewCVStructure`; la allowlist `.gitignore` e i commit contengono il README di progetto, i tre file del sito e `.gitignore`, non questionari, log o altri documenti interni. La repo remota privata `mattiaalverdi/portfolio-cv` è stata creata e caricata sul ramo `main`. GitHub Pages non è abilitato e il sito non è pubblicato.
- Prima di un rilascio pubblico servono l'approvazione dei contenuti, la verifica dei collegamenti e una copia pubblica del CV. La preview locale è stata aperta nel browser.

**Stato del piano:** prototipo locale pronto per revisione; pubblicazione e download del CV ancora subordinati alle approvazioni sopra indicate.
