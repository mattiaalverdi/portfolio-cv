# portfolio-cv prompt_261228

## Utilizzo (PM)
Un file = un giorno. Scrivi qui sotto le tue richieste come "quest N"
(numerazione progressiva nella giornata), separate da una riga vuota.
Se sotto una quest trovi un blocco "DOMANDE AI (max 6)", rispondi
scrivendo la risposta subito sotto ogni domanda numerata.

## Utilizzo (AI)
- Riconosci il pattern `<cartella> prompt_yymmdd.md` in qualsiasi cartella del workspace.
- Se un file non rispetta questa formattazione (separatori mancanti/errati,
  quest non numerate progressivamente, header assente), riformattalo
  secondo questo schema SENZA perdere contenuto (integra, non eliminare,
  a meno di superamento esplicito di una quest precedente).
- Se in una quest mancano informazioni per procedere in autonomia, apri un
  blocco "DOMANDE AI (max 6):" con al massimo 6 domande numerate, e attendi
  la risposta del PM scritta sotto ogni punto prima di eseguire le parti ambigue.
- Aggiorna sempre "**ESITO:**" a fine quest quando il lavoro e' completato.
- **Obsolescenza prompt (dal 17/12/2026):** alla PRIMA iterazione della sessione, nella
  cartella "04 - prompts" sposta in "04 - prompts\archivio" tutti i prompt log con data
  precedente a oggi (anche se hanno quest aperte: segnalale al PM). Poi applica la FIFO:
  se i prompt log presenti in "04 - prompts" (esclusa "archivio") superano 5, elimina i
  piu' vecchi (per data nel nome) fino a 5; la FIFO vale anche su "archivio" (max 5 file).

> **REGOLA ESITO = STATO QUEST (dal 24/11/2026, non retroattiva)**
> - APERTA = "**ESITO:**" assente, vuoto o placeholder; CHIUSA = ESITO compilato.
> - "esegui il prompt": cerca le quest senza esito (parti dall'ultima quest
>   e risali solo finche' trovi quest aperte; non rileggere tutto il file se
>   l'ultima ha gia' esito e le precedenti sono chiuse). Non dire "non vedo
>   quest aperte" senza aver controllato l'esito dell'ultima quest.
> - A fine di OGNI quest scrivi subito l'"**ESITO:**" (anche parziale o
>   bloccato, con motivo): senza esito la quest resta aperta.
>
> **TRACKER LAVORO (dal 07/12/2026)**
> - Quando esegui un prompt (e a fine quest dopo aver scritto l'ESITO) lancia
>   python "08 - IssueTracker\run.py" --aggiorna --attiva "<cartella lavorata>" dalla root del workspace:
>   registra le quest aperte, archivia quelle con ESITO, aggiorna lo stato (In corso / Stand-by)
>   e rigenera i fogli in "08 - IssueTracker\src\fogli" (ISSUE_TASK_TRACKER.md, ISSUE_ARCHIVIO.md).
> - Se la quest indica una scadenza scrivila nel testo ("scadenza: AAAA-MM-GG");
>   senza scadenza la voce resta "non pianificata". Mail non lette: run.py --mail.

---
## 28 dicembre 2026

### Quest 1
fai un test 3 per il logo, inserisci quello attuale ed eventualmente altre varianti da valutare.

da smartphone non si vede ancora il la connessione pulita del istruttore di kick boxing, quindi prevededi una connessione con un segmento in diagonale in modo da raggiungerlo bene. (vedi i feedback e screen precedenti)
fai quindi un test della visualizzazione da smartphone con uno schermo di un s25 ultra per verificare la leggibilità e la disposizione degli elementi, falla pure dell'intero sito.

prepara dei mini questionari da 10 domande su cosa voglio far vedere in:
1.  pagina di home, 
    1.  nel profilo personale
    2.  eventuali nuove sezioni personali di hobby o altro.
2.  introduzione delle pagine:
    1.  timeline
    2.  projects
    3.  education
    4.  skills
    5.  contact  

**ESITO:** completato in test (nulla pubblicato). Logo test 3: `02 - output\logo-test\test3\index.html` (attuale + 5 varianti). Mobile: diagonale verso Amateur kickboxing instructor in `timeline-test\test5` (letto come ramo della riga "now"; i rami arancioni LEAS/Sports restano a ventaglio). Test S25 Ultra dell'intero sito: report `08 - Report test mobile S25 Ultra.md`, fix piccoli (tap target, font, contrasto chiaro) solo in test5; il tema chiaro cambia un po' anche su desktop. Questionari: `07 - Mini questionari home e introduzioni pagine.md` (8 x 10 domande). Screenshot S25 ~100 MB da eliminare dopo revisione. Prompt 261224 archiviato (ESITO già compilato).

### Quest 2
loco confermo la variante attuale.
la visuale da smartphone risulta leggibile e ben disposta, confermando la diagonale verso l'istruttore di kick boxing. procederei con la pubblicazione quando possibile. (senza fare mille pubblicazioni tienila in coda e quando pubblichiamo altro inseriscila)

ho compilato il 07 miniquestionario

poi vorrei fare la repo del cv privata ma il link pages pubblico rimane accessibile a tutti.

prepara il nuovo sito beta con avanzamento di versione a seguito dei feedback del miniquestionario.

**ESITO:** parziale/pronto in test, nulla pubblicato. (1) Logo attuale confermato, nessuna modifica. (2) Diagonale kickboxing e fix mobile S25 confermati: restano in coda e sono già inclusi in test6, da pubblicare insieme alla prossima release. (3) Beta 1.2.0 pronta in `02 - output\timeline-test\test6\` (home, profilo, nuova sezione Beyond work, intro di tutte le pagine; testi e punti aperti in `Questionari\08 - Testi e versioni.md`). Punti da confermare: link Coursera e diario SSI, loghi UNIPD/Marconi, foto, date Daikin, traduzioni materie. (4) Repo privata: GitHub Pages da repo privata richiede un piano Pro/Team/Enterprise; con piano Free il repo deve restare pubblico, e rendendolo privato il sito va offline. Anche con piano a pagamento il sito Pages resta pubblico (solo Enterprise Cloud permette accesso limitato). Non cambiata la visibilità: serve la tua decisione sul piano.

---

### Quest 2
ecco i commenti della review dei contenuti di ieri.
- questa info è sbagliata, sembra che lavori ancora in LEAS quindi non citarla qui. ![1798551916134](image/portfolio-cvprompt_261228/1798551916134.png)
- nella timeline:
  -  integra in modo migliore le info scritte con la legenda, sembra una ripetizione ![1798552010833](image/portfolio-cvprompt_261228/1798552010833.png)
  - prova a chiudere la parte scritta dicendo che sotto c'è la legenda con i dettagli corrispondenti.
  - nella sezione di lavoro in daikin fai tipo un elenco puntato con i progetti (attualmente solo uno) metti il titolo e una molto breve descrizione con il link di andare ai dettagli ![1798552108500](image/portfolio-cvprompt_261228/1798552108500.png)
  - la scritta key milestone vorrei avesse un colore differente, fai un test di timeline con diversi colori che attenzionano la milestone e anche diversi stili
  - nella master thesis fai capire che hai fatto pure design elettrico e meccanico oltre che automazione (2 frasi in tutto, manteniamo la sintesi)
- nei project:
  - belle le foto, in quella della master thesis metterei un criostato per evidenziare meglio l'aspetto sperimentale. quindi metteri la foto 2.7  o la 3.23. fai un test con la preview di entrambe.
  - in quella di VFD per heatpum metterei il chiller R290 SIC (EWYK-CZ) per evidenziare meglio il contesto del progetto.
    - magari se dal video riesci ad estrapolare uno screen del quadro elettico aperto inseirei quella, forniscimi una serie di frame che fanno vedere il quadro aperto. sarebbe questa ![1798555113466](image/portfolio-cvprompt_261228/1798555113466.png) però devi eliminare gli effetti celesti del flusso di aria. fai un paio di test di estrapolazione e visualizzazione.
  - la tesi di caratterizzazione ottima
  - NOTA GENERALE: FAI CAPIRE QUANDO UN RIQUADRO È CLICCABILE O NO. ad esempio questi sembrano cliccabili ma non lo sono ![1798555202626](image/portfolio-cvprompt_261228/1798555202626.png) sistema!
  fai un test di ui in cui mi mostri delle serie di riquadri iterativi e altri no e io decido quali vanno bene.
  - in bachelor thesis elimina i ringraziamenti.
- in education fai in modo di parafrasare meglio la intro. devo ancora vedere le frasi a parte ma questa non va bene ![1798555607410](image/portfolio-cvprompt_261228/1798555607410.png)
- ma scusa dal mio profilo linkedin non hai preso le certificazioni? eccole ![1798555702435](image/portfolio-cvprompt_261228/1798555702435.png) citale.. e metti work in progress: 
  - Google Project Management
  - High-Impact Workplace Communication Certification
- skills
  - ottima frase di apertura
  - sistema i core strenght, invece che vfd systems metterei custom PCB design, e anche thermal management/validation che puntano al vfd per heatpump (quelle in evidenza)
  - tutte quelle in project delivery mettile che puntano al vfd per heatpump
- beyond the work
  - nella parte di karate aggiungi questa descrizione, sistemala un po ma con questi contenuti: karate stile gojuryu lo faccio da quando ero bambino e ora sono cintura nera secondo dan, con qualifica di shidoin, e continuo a praticarlo regolarmente. da adolescente ho cominciato kug fu Wing Chun, che pratico ancora oggi e sono fascia marrone con qualifica di tai-sidai, e da qualche anno ho inserirto la kickboxing, che pratico e insegno.
  - aggiugni un minimo di descrizione anche per il diving: mi sono sempre piaciuti gli sprort acquatici e il contatto con il mare e il silenzio che si prova sott'acqua. dal 2022 ho scoperto il diving e continuo a praticarlo, non quanto spesso voglia
  - per il pond delle tartarughe inserisci che do due tartarughe trachemys scripta scripta, specificando che si tratta di tartarughe d'acqua dolce e che mi prendo cura di loro regolarmente.


Con una skill di ui per siti e di grafica per siti e portfolios fai una nuova cartella in `03 - LAVORI/99 - ExtraWork/portfolio-cv/xx - ui-library` dove inserire i test di UI con i riquadri iterativi e non iterativi, in modo da poter valutare quali vanno bene.
inoltre inserisci anche le palette di colori, l'obiettivo è standardizzare una mia libreria di stili per il portfolio. e che sia portatile.
quindi inserisci anche le palette colori a tema chiaro e scuro, con esempi di utilizzo nei riquadri iterativi e non iterativi, in modo da avere una guida completa per il design del portfolio. 