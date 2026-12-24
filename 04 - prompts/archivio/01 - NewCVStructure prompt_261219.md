# 01 - NewCVStructure prompt_261219

## Utilizzo (PM, Project Manager)
Un file = un giorno. Scrivi qui sotto le tue richieste come "quest N"
(numerazione progressiva nella giornata), separate da una riga vuota.
Se sotto una quest trovi un blocco "DOMANDE AI (max 6)", rispondi
scrivendo la risposta subito sotto ogni domanda numerata.

## Utilizzo (AI, intelligenza artificiale)
- Riconosci il pattern `<cartella> prompt_yymmdd.md` in qualsiasi cartella del workspace.
- Se un file non rispetta questa formattazione (separatori mancanti/errati,
  quest non numerate progressivamente, header assente), riformattalo
  secondo questo schema SENZA perdere contenuto (integra, non eliminare,
  a meno di superamento esplicito di una quest precedente).
- Se in una quest mancano informazioni per procedere in autonomia, apri un
  blocco "DOMANDE AI (max 6):" con al massimo 6 domande numerate, e attendi
  la risposta del PM scritta sotto ogni punto prima di eseguire le parti ambigue.
- Aggiorna sempre "**ESITO:**" a fine quest quando il lavoro e' completato.

> **REGOLA ESITO = STATO QUEST (dal 24/11/2026, non retroattiva)**
> - APERTA = "**ESITO:**" assente, vuoto o placeholder; CHIUSA = ESITO compilato.
> - "esegui il prompt": cerca le quest senza esito (parti dall'ultima quest
>   e risali solo finche' trovi quest aperte; non rileggere tutto il file se
>   l'ultima ha gia' esito e le precedenti sono chiuse). Non dire "non vedo
>   quest aperte" senza aver controllato l'esito dell'ultima quest.
> - A fine di OGNI quest scrivi subito l'"**ESITO:**" (anche parziale o
>   bloccato, con motivo): senza esito la quest resta aperta.

---
## 19 dicembre 2026

### Quest 1
l'obiettivo è strutturare una pagina web come Curriculum Vitae (CV), da questa web si puo accedere a LinkedIn, GitHub, e al diario immersioni Scuba Schools International (SSI) e allo scaricamento di un documento Portable Document Format (PDF) aggiornato del CV.

come voglio strutturare il sito web:
- base di lavoro la voglio in google drive in modo analogo a quanto fatto sul log ssi 
- come background e altro voglio un questionario .md di 10 min
- voglio un certo livello di protezione e quindi vorrei essere protetto che eventuali hacker non possano modificare informazioni sensibili o accederci in malomodo, fai quindi un questionario + informativa di 10 min in cui mi spieghi come poter fare queste cose e le vulnerabilità che lasci aperto e non
- un altro questionario di 10 min su come gestire traniszioni e altre features avanzate degne di un ingengere developer elettronico e system integrator come me
- fai un ultimo questionario di 5 min su quello che può servire nel piano di sviluppo del sito

agissci quindi come un team di sviluppatori che lavorano per me, e quidni come un kick off che si rispetti servono delle info per poter sviluppare tutto, quindi prima facciamo una sessione di domande e risposte (Q&A) per arrivare al quello che ti serve per fare quello che voglio.

attraverso i sondaggi sopra devi creare l'action plan di sviluppo.

dopo io implementerò tutto su drive con il tuo supporto ma sarà la fase finale

### DOMANDE AI (max 6)
1. **Pubblico e obiettivo:** a chi vuoi presentare il portfolio (recruiter, responsabili tecnici, clienti, rete professionale o altro) e qual è il risultato principale che vuoi ottenere?
   **Risposta PM:** amministratori delegati (CEO), risorse umane (HR), recruiter e amici; vuole presentarsi per nuove opportunità professionali e mostrare competenze di vibe coding.
2. **Contenuti pubblici:** quali sezioni e recapiti del CV possono essere pubblici? Quali dati personali, informazioni aziendali o dettagli di progetto devono essere esclusi? Non incollare dati riservati.
   **Risposta PM:** al momento ritiene pubblicabile tutto, motivando che la modifica dei profili richiede accesso agli account. Da non interpretare come protezione della visibilità dei contenuti pubblicati; applicare revisione dei dati prima del rilascio.
3. **Drive e pubblicazione:** confermi Drive come archivio/sorgente dei file? Il sito deve essere pubblicato su un hosting web dedicato oppure vuoi prima confrontare le alternative? Drive da solo non equivale a hosting web.
   **Risposta PM:** Drive come sorgente; confrontare hosting web. Budget contenuto.
4. **Diario SSI:** il link `https://my.divessi.com/mydivelog` deve aprire un diario pubblico o una pagina che richiede accesso? Confermi che sia il link/visibilità desiderati?
   **Risposta PM:** link e visibilità pubblica confermati; verificare comunque l'accessibilità senza login prima della pubblicazione.
5. **Esperienza e funzioni:** quali sono le tre funzioni più importanti? Che livello di animazioni/transizioni desideri e devono rispettare l'impostazione di movimento ridotto?
   **Risposta PM:** desidera transizioni tecnologiche e innovative, con stile futuristico ma minimalista. Priorità funzionali e movimento ridotto da dettagliare nel questionario.
6. **Vincoli di progetto:** hai dominio, scadenza, budget indicativo o vincoli sugli account/servizi? Chi aggiornerà contenuti e PDF, gestirà la pubblicazione e approverà il risultato?
   **Risposta PM:** budget contenuto; aggiornerà personalmente quando necessario. Dominio, scadenza e responsabilità di pubblicazione/approvazione da definire.

**ESITO:** Q&A iniziale completata e piano preliminare redatto; uniformate le espansioni delle sigle nei materiali. I questionari hanno ricevuto risposte ma restano parzialmente incompleti: alcuni requisiti e decisioni vanno ancora chiariti.


### quest 2
ho risposto ai sondaggi prepara un primo tentativo di sito su github pages 
prendi le info di exoerence dalle 4 versioni di CV in mdo che siano storiche.

**ESITO:** Creato in `02 - output/site-prototype` un prototipo statico in inglese, compatibile con GitHub Pages, con timeline cronologica basata sul confronto locale dei quattro PDF del CV. La bozza non è stata pubblicata né caricata su GitHub; i dati personali sono esclusi e il download del CV resta disattivato in attesa di una copia pubblica approvata. Restano da approvare repository/visibilità, contenuti e rilascio; l'accessibilità pubblica del diario SSI non è stata verificata.

### Quest 3
ok, crea la repo e mostrami il risultato preliminare

**Risposta PM:** gli scr li voglio dentro il lavoro 01

**ESITO:** Creata la repo privata `mattiaalverdi/portfolio-cv` con radice locale in `03 - LAVORI\01 - NewCVStructure`; caricati soltanto `.gitignore` e i tre file del sito (`index.html`, `styles.css`, `README.md`) sul ramo `main` (HEAD `2d60a62`). La preview locale è stata aperta nel browser. GitHub Pages non è abilitato; il PDF pubblico resta disattivato.

### Quest 4
nel readme di progetto inserisci il link al sito

**ESITO:** Aggiunto al README di progetto un link alla cartella dei sorgenti del prototipo nel repository privato e il percorso per aprire la preview locale. Specificato che non esiste ancora un indirizzo web pubblico perché GitHub Pages è disabilitato.



### quest 5
aggiungi la mia foto profilo
fai delle transizioni laterali per entrare nei pannelli di timeline e gli altri

vorrei che la timeline sia ordinata in ordine cronologico 

dopo prepara delle sezioni di questionari e di sviluppo in quanto voglio aggiungere molti dettagli nei vari progetti. 

banalmente mi immagino la pagina principale con la mia foto profilo e il menu in alto e la bella visualizzazione che c'`e ora con i miei principi in una visualizzazione come gli elettroni di un atomo

poi una breve presentazione iniziale 

da qui se vorrei che fosse necessario far scegliere all'utente dove andare:
- timeline
- progetti
- riferimenti esterni
- progetti personali
  - nei progetti personali aggiungerei il mio laghetto delle tartarughe

nella timeline uno può passare sopra con il mouse nei riquadri e si apre un po  di più con più dettagli l'elemento.
nella timeline affianca la dove ci sono due eventi assieme, ad esempio rider e università bachelor, affiancali per far vedere che ho fatto due cose.
poi secondo me segna con una linea rossa/arancio il periodo covid.

idem nella pagina progetti 
descrizione più dettagliata e tecnica con riferimenti esterni a documenti e produzioni

progetti personali lasciamolo work in progress

nella pagina principale aggiugnerei percorso di studio e certificazioni in breve


per questo fai un nuovo questionario che serve come supporto alla produzione di tutto questo materiale.
ö
misto domande aperte e chiuse
deve durare 30 minuti circa

quindi non generare nulla prima della compilazione del questionario

nel mentre pubblica una versione beta del sito e fallo capire nell'interfaccia, non mi sembra di aver visto nella prima versione il link al download del cv_04 in pdf

**ESITO:** Quest chiusa con esito parziale. Creato il questionario misto di 30 minuti in `02 - output/06 - Questionario approfondimento Quest 5.md`. La beta mostra l'avviso BETA e il download del CV 04 originale; la copia è nella repo sorgente privata `mattiaalverdi/portfolio-cv`. Commit pubblicati su `main`: `1641d18`, `94934c3`, `9d1a96a`. Il workflow Pages trasferisce solo `index.html`, `styles.css` e `cv_04.pdf`, non questionari, prompt o log. Il sito pubblico non è online: l'ultimo run (`50529091985`) è fallito con `Resource not accessible by integration` e l'URL previsto restituisce 404. Per sbloccarlo, impostare manualmente **Settings → Pages → visibilità Public / sorgente GitHub Actions** e rilanciare il workflow; non rendere pubblica la repo senza ulteriore autorizzazione. La foto scelta (`CV_2026\fotoTessera_AlverdiMattia_2024.png`), nuove sezioni, timeline e transizioni restano rinviate alla compilazione del questionario.
