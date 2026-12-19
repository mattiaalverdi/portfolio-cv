# Portfolio beta — anteprima e pubblicazione

Prototipo statico in inglese, compatibile con GitHub Pages, preparato sulla base delle quattro edizioni del Curriculum Vitae (CV) in Portable Document Format (PDF) (01–04). La beta aggiunge un avviso visibile e il download del CV 04 originale, secondo autorizzazione del PM. L'uso della foto profilo e le modifiche a timeline, animazioni e sezioni restano rinviati alla compilazione del questionario di approfondimento.

## Contenuti e cautele

- Pagina responsive, senza framework, moduli, analitiche o dipendenze esterne.
- La timeline rappresenta gli eventi una sola volta e in ordine cronologico; non tratta le revisioni del CV come esperienze distinte.
- Le informazioni su Daikin e sul progetto del drive sono sintetizzate; le nuove descrizioni tecniche restano da raccogliere e approvare.
- Il collegamento al diario Scuba Schools International (SSI) è riportato dalla scheda QR; l'accesso pubblico non è stato verificato.
- La copia pubblica del CV 04 è quella originale scelta dal PM. Il documento contiene dati personali.
- La repo sorgente `mattiaalverdi/portfolio-cv` resta privata. Il workflow di Pages copia nell'artefatto soltanto `index.html`, `styles.css` e `cv_04.pdf`, non i README, questionari, prompt o log.

## Anteprima e beta

Aprire `index.html` nel browser per l'anteprima locale. Il workflow è pronto, ma la pubblicazione è bloccata finché GitHub Pages non viene configurato in **Settings → Pages** con visibilità **Public** e sorgente **GitHub Actions**. Il token del workflow non ha potuto creare il sito; la URL prevista è <https://mattiaalverdi.github.io/portfolio-cv/> dopo la configurazione e un'esecuzione riuscita.

La beta non è la versione finale: le sezioni aggiuntive e le interazioni richieste saranno progettate dopo la compilazione e l'approvazione del questionario `06 - Questionario approfondimento Quest 5.md`.
