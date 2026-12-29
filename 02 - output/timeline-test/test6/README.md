# Technical README — portfolio beta 1.2.0

## Purpose

Static portfolio for Mattia Alverdi, published with GitHub Pages. The source is framework-free so it can be reviewed and maintained without a build toolchain.

## Architecture

- `index.html`: semantic structure, panel navigation, theme state, CV filename and runtime text loader.
- `styles.css`: dark/light themes, responsive layout, Git-style timeline, lateral panel transitions and the atom-style skills/languages cards.
- `source/content/content.json`: editable public text blocks.
- `profile.png`: approved transparent portrait.
- `cv_04.pdf`: public CV approved by the PM.

## Technical choices

- Plain HTML, CSS and JavaScript keep the site portable and GitHub Pages-compatible.
- Pannelli keep the portfolio compact instead of using one continuously scrolling page.
- CSS variables implement the dark/light theme consistently across panels.
- `localStorage` remembers the selected theme.
- `fetch("source/content/content.json")` loads editable text blocks through `data-content-key`.
- Inline HTML text is fallback content for direct-file preview or unavailable JSON.
- No backend, analytics, secrets or external runtime framework is used.
- `prefers-reduced-motion` disables non-essential movement.

## Editing text

Open `source/content/content.json` and change a value while preserving the key and JSON syntax:

```json
"hero.lede": "Your new hero paragraph."
```

The key must match an existing `data-content-key` attribute in `index.html`. Keep double quotes, comma separation and no trailing comma. Update the HTML fallback too if local `file://` preview must reflect the same text.

## Local preview

From `02 - output/site-prototype`:

```powershell
py -m http.server 8000
```

Open `http://localhost:8000/`. Use HTTP rather than `file://` so `fetch()` can load the JSON.

## Deployment

GitHub Actions publishes only the public HTML, CSS, profile, CV PDF and content JSON. The master’s thesis detail retains the INFN-LNL address and official website link without an institutional image. Internal prompts, logs and questionnaires are excluded.

Commit and push `main` to rerun Pages. Increment the beta label in `index.html` and `content.json` for every revision.

