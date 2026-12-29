# portfolio-cv prompt_261229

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
## 29 dicembre 2026

### Quest 1
a partire dalla directory ufficiale di progetto SIC R290 fai una pagina riassuntiva del progetto descrivendo cosa riguarda, gli obiettivi principali, le fasi di sviluppo, i membri del team coinvolti e i risultati ottenuti.
ricorda che sono dati aziendali quindi si deve trasferire solo informazioni generali e non riservate.
inanto fai in output un esempio di visualizzazione del progetto VFD design &testing. 
ricorda che le informazioni on line e visualizzazioni di marketing come la safety shield dellla nuova pompa di calore R290 di daikin applied la puoi mostrare liberamente.
quindi voglio che fai una ricerca nella directory ufficiale per raccogliere cosa ho fatto io e i passi. 
poi fai una ricerca on line per raccogliere informazioni pubblicamente disponibili sul progetto in modo da mostrare qualche foto e video preferibilmente.

poi ristrutturiamo la directory di lavoro, voglio che i sito ufficiale (anche se in beta) sia su una cartella si source o src. e non in output.
quindi sposta la beta attualmente on line nella cartella "src" o "source", metti il readme e tutti i file necessari per la visualizzazione corretta del sito in quella cartella.

nel mentre preparo la q2 con la review dei contenuti di ieri
**ESITO:** (1) Sito ufficiale spostato in `src\` (index, styles, cv, profile, img, source/content, README); workflow Pages, README, PROJECT_CONTEXT e build_theses.py aggiornati; la beta resta 1.1.8. (2) Ricerca nella directory ufficiale (sola lettura) e ricerca web pubblica completate. (3) Pagina riassuntiva `R290 Small Inverter Chiller (EWYK-CZ)` in `02 - output\r290-test\test1\index.html` (test 1, NON pubblicata): scopo, obiettivi, fasi DP1-DP4+, team per ruoli, mio contributo, risultati, 3 video YouTube Daikin (embed) e 2 foto marketing con credito. RISERVATEZZA: omessi nomi colleghi, date delle fasi/riunioni, scadenze, fornitori/laboratori, valori tecnici; i nomi dei colleghi sono solo per ruolo. DA VERIFICARE da te: (a) `DP1-DP4+` e lo stato 'DP4+ in corso' sono interni - vanno bene pubblici? (b) 'gate approvato' per DP2/DP3 si basa sulle slide DP; (c) i risultati sono qualitativi perche' non ho trovato esiti quantitativi validati (UNKNOWN); (d) le foto sono linkate dal sito Daikin (non copiate: i diritti di riuso non sono verificati).

#### q1.1
ottima impostazione della pagina, vorrei che facessi capire meglio che sono stato il design leader/prj leader del progetto R290 Small Inverter Chiller.
ero design leader del progetto e anche componente del design dell'hardware e dei test. 

i DP non vorrei li mostrassi pubblicamente, però vorrei che mostrassi il concetto che si è partiti dal concept al prototipo e poi alla validazione, senza entrare nei dettagli interni delle fasi e nei nomi ufficiali.

lo status del progetto non lo metteri.

vorrei che inserissi il video che ho trovato su linkedin, è pubblico, quindi pubblicabile
![1798552741720](image/portfolio-cvprompt_261229/1798552741720.png)

![1798552753435](image/portfolio-cvprompt_261229/1798552753435.png)
questa immagine eliminala, io ho seguito solo queste unità: ![1798552776526](image/portfolio-cvprompt_261229/1798552776526.png)

R290 Small Inverter Chiller (EWYK-CZ) con questo nome come titolo sembra che abbia sviluppato il chiller, in realtà ho sviluppato il VFD e fatto il manufactoring del quadro elettrico.. adegua i titoli.
---
**ESITO:** Pagina test 1 aggiornata (`02 - output\r290-test\test1`, non pubblicata): titolo ora 'VFD design & testing' con il chiller R290 SIC (EWYK-CZ) come contesto, perimetro dichiarato = VFD + quadro elettrico; ruolo 'design leader · hardware design & test'; DP e stato rimossi, sostituiti da Concept -> Prototype -> Validation senza dettagli interni; aggiunto il post LinkedIn ufficiale Daikin Applied Europe (embed funzionante, trovato dal testo del post: se intendevi un altro video dimmi il link); eliminata la foto 'industrial site', resta solo quella delle unita' EWA(Y)K-CZ su tetto. Nota: ho tenuto anche i 3 video YouTube - dimmi se toglierne.

#### q1.2
in my role metteri "test & design" come ordine in my role, quindi Design leader · Hardware test & design engineer
il titolo nel progetto del portfolio sarà VFD for heatpump Design & Testing
![1798553954534](image/portfolio-cvprompt_261229/1798553954534.png)
manca la fase di production (ex dp4)

![1798554061857](image/portfolio-cvprompt_261229/1798554061857.png)
questa parte non mi piace particolarmente, forse potremmo riformularla o sostituirla con un'altro

![1798554089546](image/portfolio-cvprompt_261229/1798554089546.png)
inserirei anche il piano di test con il raggiugnimento della certificazione secondo gli standard:
61800-5-1, 61800-3, 60529: ( quindi sicurezza elettrica, emc, e IP grade)

non vedo il video, lo voglio in chiaro che parta, trova un modo per scaricarlo e incorporarlo.
e poi linka il post LinkedIn ufficiale Daikin Applied Europe.
**ESITO:** Nuova versione in `02 - output\r290-test\test3` (test1 e test2 intatti, non pubblicata): ruolo 'Design leader · Hardware test & design engineer'; titolo 'VFD for heatpump Design & Testing'; aggiunta la fase Production (4 fasi: Concept, Prototype, Validation, Production); sezione Team sostituita da 'Scope of work' (VFD, quadro elettrico, banco di test automatico, piano di test e certificazione); aggiunto il piano di test verso IEC 61800-5-1, IEC 61800-3, IEC 60529 (sicurezza elettrica, EMC, grado IP) in obiettivi e contributo; video Daikin EWA/YK-CZ scaricato dal post LinkedIn (mp4 720p, 10,7 MB in `media\`) e incorporato con avvio automatico (muto, loop: i browser bloccano l'audio automatico), con link al post ufficiale. Da verificare: sigle norme con prefisso IEC (hai scritto solo i numeri); la sezione 'Scope of work' e' una proposta, dimmi se la preferisci diversa; i diritti di ridistribuire il video su GitHub Pages sono di Daikin (hai detto che e' pubblicabile).

#### q1.3
ottimo lavoro

![1798554681362](image/portfolio-cvprompt_261229/1798554681362.png)
aggiugnerei project managment e coordinamento con stakeholders
aggiugnerei anche documentetazione tecnica e specifiche tecniche
naturalmente in termini semplici e diretti.

questa immagine la metterei in cima vicino al titolo
![1798554858251](image/portfolio-cvprompt_261229/1798554858251.png)

eliminerei la sezione di video you tube

ottimo il link del video, dal mio protfolio però il video non parte. Verifica che il video sia correttamente incorporato e che il percorso sia corretto.
il file mp4 lo vedo a parte ma dal sito no. verifica
**ESITO:** Nuova versione in `02 - output\r290-test\test4` (test1-3 intatti, non pubblicata): aggiunti 'Project management - coordinamento con stakeholders' e 'Documentazione tecnica - specifiche tecniche' (riquadri Scope of work + punti del contributo, in termini semplici); foto delle unita' su tetto spostata in alto accanto al titolo; sezione video YouTube eliminata. VIDEO: causa probabile del mancato avvio = l'mp4 e' H.264/AAC, codec che alcuni visualizzatori (anteprima di VS Code, basato su Electron) non riproducono, mentre il file apre a parte col lettore di sistema. Ho creato anche una copia WebM (VP9+Opus, 9,3 MB, con ffmpeg gia' presente nel PC, nessuna installazione) e il tag video ora prova prima WebM e poi mp4, con percorsi relativi `media/...` (verificati con server locale: file serviti 200). Se ancora non parte dimmi COME lo apri (file locale, anteprima VS Code, GitHub Pages, altro).
