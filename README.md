# Statistik-Kochbuch für Python

One static page (`index.html`): a guide from exam question to recipe, attribute types, 14 tested
Python recipes for descriptive statistics, probability, hypothesis tests and regression.

"Notfall-Analyse" (collapsed, in the help zone): rule-based, no AI, runs only in the browser. It matches the task text
against the two term tables on the page (no second keyword list), and suggests an attribute type per column from the
pasted data (CSV/TSV, `df.to_clipboard`) and the column descriptions. Rules live in the analyzer block of `template.html`.

Each recipe has a collapsed "Worum geht's" block: the terms of its code-campus page in German with the English name,
one-line explanations and the matching green box. Written from the code-campus pages themselves (read 2026-12-05),
not from general knowledge; they live only in `template.html`.

Task cards (`### K<n>` in the Markdown) are rendered whole, in code-campus style, one cell per task type; recipes (`### R<n>`) form the toolbox below.

`index.html` is generated (needs `markdown`, e.g. the study-vault-tools venv): `python3 build.py <Klausur-Kochbuch.md>` fills `template.html` with the
code blocks of the Markdown cookbook, which are tested against the course datasets. Edit text and
layout in `template.html`, code in the Markdown, then rebuild. Never edit `index.html` by hand.
