# Statistik-Kochbuch für Python

One static page (`index.html`): a guide from exam question to recipe, attribute types, 14 tested
Python recipes for descriptive statistics, probability, hypothesis tests and regression.

Task cards (`### K<n>` in the Markdown) are rendered whole, in code-campus style, one cell per task type; recipes (`### R<n>`) form the toolbox below.

`index.html` is generated (needs `markdown`, e.g. the study-vault-tools venv): `python3 build.py <Klausur-Kochbuch.md>` fills `template.html` with the
code blocks of the Markdown cookbook, which are tested against the course datasets. Edit text and
layout in `template.html`, code in the Markdown, then rebuild. Never edit `index.html` by hand.
