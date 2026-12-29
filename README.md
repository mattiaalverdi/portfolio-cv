# Portfolio web del Curriculum Vitae (CV)

Repository pubblica del lavoro `01 - NewCVStructure`.

## Prototipo beta

[Apri i sorgenti del prototipo su GitHub](https://github.com/mattiaalverdi/portfolio-cv/tree/main/src/).

Per l'anteprima locale, aprire `src\index.html` nel browser.

**Stato:** beta 1.2.2 pubblicata su GitHub Pages (https://mattiaalverdi.github.io/portfolio-cv/). Il sito usa pannelli navigabili, tema chiaro/scuro, timeline a metropolitana (SVG disegnato da JS, date dal CV di ottobre 2024) e contenuti modificabili da `source/content/content.json`. Branch di lavoro locale `master`; il workflow Pages parte da `main` (`git push origin master:main`).

Struttura: `00 - input` (materiale di partenza, non pubblicato su Pages), `01 - log`, `02 - output` (`src` = sito pubblicato, `05 - ui-library` = guida di design e test UI, `06 - archivio-test-validati` = test validati archiviati; `src/media` = video R290), `03 - skills`, `04 - prompts`. Il CV PDF e gli estratti di testo sono esclusi da `.gitignore` (dati personali).

Il workflow pubblica soltanto `index.html`, `styles.css`, `cv_04.pdf`, `profile.png` e `source/content/content.json`. Le altre cartelle sono nel repository ma non nel sito. Per il contesto completo vedere `PROJECT_CONTEXT.md`.

Per modificare i testi del prototipo e provarli in locale, seguire le istruzioni tecniche in `src\README.md`.

