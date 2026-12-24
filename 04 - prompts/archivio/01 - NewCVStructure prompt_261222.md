# 01 - NewCVStructure prompt_261222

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

> **REGOLA ESITO = STATO QUEST (dal 24/11/2026, non retroattiva)**
> - APERTA = "**ESITO:**" assente, vuoto o placeholder; CHIUSA = ESITO compilato.
> - "esegui il prompt": cerca le quest senza esito (parti dall'ultima quest
>   e risali solo finche' trovi quest aperte; non rileggere tutto il file se
>   l'ultima ha gia' esito e le precedenti sono chiuse). Non dire "non vedo
>   quest aperte" senza aver controllato l'esito dell'ultima quest.
> - A fine di OGNI quest scrivi subito l'"**ESITO:**" (anche parziale o
>   bloccato, con motivo): senza esito la quest resta aperta.

---
## 22 dicembre 2026

### Quest 1
dobbiamo rifare la timeline, lato grafico.
facciamo dei test in html ma a parte, quindi non pubblicato e su directory in output.
quindi fai una nuova directory su output di test

ti spiego come voglio la timeline.
vorrei una linea in stile tron quindi mantenendo il contrasto fluorescente ma tecnico con il contrasto scuro su sfondo chiaro e chiaro su sfondo scuro (la palette di ora è ok)
la linea la manterrei al centro della pagina come visualizzazione e ai lati mentterei i riquadri informativi dei passaggi.

con la linea al centro la main branch la terrei a destra della linea, la seconda branch la metteri a sinistra
se ce ne fosse una terza la aggiungerei a sinistra ancora.

la linea come forma me la aspetto come la visualizzazione delle linee metro, le fermate sono le milestone e le linee sono i percorsi.

**ESITO:** prototipo creato in `02 - output\timeline-test\index.html` (HTML singolo, non pubblicato, sito invariato). Linea centrale stile Tron/metro con glow neon, main a destra, seconda branch a sinistra (viola), terza ancora a sinistra (arancio), fermate = milestone, diagonali a 45° per apertura/rientro delle branch, segmento COVID rosso, toggle tema chiaro/scuro, layout mobile a una colonna. Verificato con screenshot Edge headless (desktop e mobile, tema scuro); tema chiaro non ancora controllato visivamente.

### q2
ottimo lavoro, salva questo come test 1, poi facciamo il test 2 con la stessa palette ma senza fosforescenza, meno neon e i seguenti commenti.
![1798119389597](image/01-NewCVStructureprompt_261222/1798119389597.png)
sports promotion dovrebbe essere una terza diramazione.
il parallel work deve finire nel 2024 e fare il merge con la main quando c'è l'evento della tesi.
![1798119461158](image/01-NewCVStructureprompt_261222/1798119461158.png)
kickboxing instructor fallo continuare quindi fai un'altra linea dritta a valle dell'evento di diramazione.

**ESITO:** test 1 salvato in `02 - output\timeline-test\test1\index.html` (versione precedente invariata). Test 2 in `...\test2\index.html`: stessa palette, senza glow, tratti più sottili; sports promotion come terza diramazione (lane più a sinistra, incrocia la seconda); parallel work termina nel 2024 con merge sulla main all'altezza dell'evento tesi; kickboxing prosegue con una linea dritta fino in cima dopo la diramazione. Verificato con screenshot Edge headless (tema scuro).

---

