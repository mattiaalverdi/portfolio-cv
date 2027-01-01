# portfolio-cv prompt_270101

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
## 01 gennaio 2027

### Quest 1
  

feedback del sito visualizzazione desktop:
1. HOME
   1. Karate First-Level TechnicianSports qualification behind my work as a karate instructor in primary schools. (la certificazione non è arrivata a valle dell'esperienza nelle scuole, quindi metti solo la certificazione senza menzionare l'esperienza nelle scuole)
2. projects
   1. ![1798817758397](image/portfolio-cvprompt_270101/1798817758397.png)
      1. il titolo non dovrebbe andare a capo dovrebbe andare avanti per l'intera largehezza di pagina, come il testo sotto.
      2. vorrei che le immagini siano tutte della stessa dimensione del progetto 01 del vfd in modo che tutti i titoli siano allineati ![1798817851933](image/portfolio-cvprompt_270101/1798817851933.png)
      3. non croppare le immagini tagliadnole ma ridimensionale tramite zoom in/out mantenendo le proporzioni.
      4. le sezioni qui ![1798817933633](image/portfolio-cvprompt_270101/1798817933633.png) vorri fossero riportate con il punto che li divide come sotto: ![1798817952567](image/portfolio-cvprompt_270101/1798817952567.png)
      5. naturalmente applica le stesse regole anche agli altri progetti.
      6. i pulsanti delle sezioni cliccabili, non si capisce che sono cliccabili.


gli effetti degli atomi in 6b mi piacciono, però non far vedere il nome dell'`effetto sull'atomo, lascia solo l'effetto visivo. 
poi fai una version 6c di test in cui mi mostri altre 5 alternative di animazione.
fai una pagina di prova con la versione 6b di skills in output di progetto prima di implementarlo nel sito.

prepara l'action plan di modifica del sito con le altre not e che ti ho dato.
una volta validato l'atomo facciamo la 1.2.3 nel mentre vai con test delle skills.

ita eng manca nel menù di navigazione, va aggiunta la possibilità di selezionare la lingua.

feedback del sito visualizzazione smarphone:
1. il taso chiaro scuro è sovrapposto al menù, va corretto in modo che non interferisca con la navigazione; mettilo alla stessa altezza del logo e della versione, facciamo in modo da non fare un header enorme, mi bastano 2 righe
   1. una con logo, versione, visualizzazione chiaro/scuro e lettura it/eng
   2. seconda riga le pagine del menu home.
2. è possibile integrare la funzione degli smartphone che quando torni indietro ti torna alla pagina precedente senza uscire dal broswer?
3. projects:
   1. nel vfd per heatpumt c'è un problema di allineamento con smartphone verticale, non riesco a vedere correttamente il contenuto, va corretto.![1798819788097](image/portfolio-cvprompt_270101/1798819788097.png)
   2. verifica prima di tutto l'allineamento dei contenuti con smartphone verticale per tutto il sito!

il sito da smartphon eè un po critico. 
per favore fai un action plan per risolvere i problemi di visualizzazione su smartphone.
non implementare le modifiche prima di avere l'ok delláction plan e del test su atomi per desktop.


**ESITO:** Parziale, in attesa di validazione PM (nulla modificato in src). Creati: action plan `02 - output\09 - Action plan beta 1.2.3 (desktop e smartphone).md` (5 domande chiuse); test atomi `05 - ui-library\tests\decisione-6c-atomi-alternative.html` (5 alternative, senza nome effetto); pagina Skills di prova con atomo 6b (derivato da decisione-6b-atomi-effetti) senza nome effetto `02 - output\skills-test\test1\index.html`. Prossimo passo: OK PM su atomo e piano, poi implementazione 1.2.3.


#### q1.2
**ESITO q1.2:** Eseguita. Beta 1.2.3 in `src\`: atomo campo magnetico (atom.js/atom.css), sito tradotto in italiano con selettore IT|EN (562 chiavi in content.json e content.it.json), Projects a 1 colonna con immagini uniformi e tag con punto, pulsanti sottolineati/bordo, header smartphone a 2 righe, tasto Indietro del browser (History API), fix allineamento mobile. Da validare dal PM: traduzioni e rendering su telefono.
A. valido l'efeftto campo magnetico dell'atomo in 6c.
B.  no, il punto 1.2: voglio sempre 3 card ma organizzate uguali, non che una ha l'immagine da 3cm e una da 1cm altrimenti in visualizzazione non vedo il titolo di tutti e 3, quindi propongo di uniformare le dimensioni delle immagini nelle card e mantenere il layout coerente per tutte e 3. ma smepre ogni progetto a card singola. 1.7 non serve contorno oro basta sottolineare il testo o evidenziare il bordo, come definito in libreria per i pulsanti e testo iterativo. si ho validato l'atomo con campo magnetico. per il punto 2 traduci tutto in italiano, valido io e ti fornirò i feedback in caso di traduzioni sbagliate. te intanto traduci tutto il sito, menù compresi. con questi commenti l'action plan B è validato.
C action plan smartphone validato

risposte alle domande:
1. a
2. a
3. b
4. c
5. a

### quest 2
**ESITO q2:** Eseguita e pubblicata (beta 1.2.3): https://mattiaalverdi.github.io/portfolio-cv/ . Tasto lingua unico stile tema (causa: fetch JSON bloccato da file://, ora fallback incorporato), Projects di nuovo a 3 card affiancate con immagini 16/9 uniformi, atomi animati (campo magnetico) nelle card Skills ridotti del 30%, Core: Electrical design al posto di Custom PCB design. Workflow Pages aggiornato con i file nuovi.

il tasto italiano inglese non funziona, non vedo la traduzione e nemmeno si attiva, ad ogni modo nel css c'è il tasto ita/eng adatto è simeile al tema chiaro scuro, non voglio due pulsanti separati.

in project versione desktop la visualizzazione è errata, ti avevo detto che volevo le 3 carda affaincate, dovevi solo ridimensionare le immagini. torna allo stato precedente della 1.2.2 ma con le immagini ridimensionate.

hai animato l'atomo sbaglaito.
io voglio questi atomi animati:
![1798824257075](image/portfolio-cvprompt_270101/1798824257075.png)

quelli delle card di skills

in realtà mi piace però è troppo grande, quindi riducili del 30% e togli la skill di custom pcb design.
e aggiungi electrical design correlata alla tesi magistrale.

con questi aggiornamenti fai il deploy on line così verifico da smartphone

#### q2.1
ottimo lavoro, per i progetti., ottimo lavoro col pulsante italiano/inglese
ci sono degli errori di traduzione poco fluida, te li giro però intatno fai un check generale del testo. in particolare community è comunità, poi crescita continua invece di cresere di continuo.
insomma umanizza e rendi più naturale la traduzione.

in skills metti pure languages come card con gli atomi.

la sezione in sklills di core strengths puoi ridurla un altro po, soprattutto in altezza, compattala.
fai in modo che se il mouse non punta più su una skill strength, l'animazione dell'atomo torni alla dimensione ridotta.

visualizzazione smartphone approvata.
l'unica cosa da sistemare è l'icona del pulsate tema chiaro scuro chè è molto più piccolad dell icona di italiano inglese.
sistemala e adattala alla dimensione del pulsante.
un altro bug, se metto lo schermo in orizzontale mantieni le due righe dell'intestazione dei pulsanti (italiano/inglese e tema chiaro/scuro) allineate correttamente.

un altro bug nella visualizzazione desktop(lo stesso dello smarphone in orizzontale): 
![1798826152950](image/portfolio-cvprompt_270101/1798826152950.png)
i pulstanti escono dalla visualizzazione.
metti dei margini di sicurezza per far in modo che se la finestra viene ridimensionata i pulsanti rimangano sempre visibili all'interno della visualizzazione.
quindi se hai sufficiente spazio fai 1 riga, altrimenti mantieni 2 se lo spazio non è sufficiente o non sei sicuro.
quindi stiamo nel giusto e cerca di mantenere sempre i pulsanti visibili e allineati correttamente sia in orizzontale che in verticale.

ora:
1. sistema secondo i commenti fatti
2. integra il progetto turtle pond che vedi nella directory 03 -turtlepond nel portfolio.
   1.  linka la pagina a tutte le pagine del portfolio dove è pertinente.
   2.  adegua lo stile della pagina al portfolio. quindi colori palette e css.

---
