# Statistik-Kochbuch für Python

One static page (`index.html`): a guide from exam question to recipe, attribute types, 14 tested
Python recipes for descriptive statistics, probability, hypothesis tests and regression.

"Notfall-Analyse" (collapsed, in the help zone): rule-based, no AI, runs only in the browser. It matches the task text
against the two term tables on the page (no second keyword list), and suggests an attribute type per column from the
pasted data (CSV/TSV, `df.to_clipboard`) and the column descriptions. Rules live in the analyzer block of `template.html`.
The task text becomes numbered steps (step 0 = load cell from the task; one step per instruction line, `a)` or question),
each with what to do (German, one code line, recipe link) and what to hand in, plus a final checklist. The scenario
above the instructions is folded away and only read for data set, unit, alpha, sides and n. Instruction words come from
its own list (`ACT`), not only from the term tables. Test bed: the 29 green box texts of code-campus as the browser
copies them (formulas arrive one character per line; `taskLines` glues them back).

Code conventions (Tim, 2026-12-05): the table is called `data`, as on code-campus, never `df`; a column name goes straight
into the brackets (`x = data['Weight'].dropna()`), no extra `col = ...` line.

Each recipe has a collapsed "Worum geht's" block: the terms of its code-campus page in German with the English name,
one-line explanations and the matching green box. Written from the code-campus pages themselves (read 2026-12-05),
not from general knowledge; they live only in `template.html`.

Task cards (`### K<n>` in the Markdown) are rendered whole, in code-campus style, one cell per task type; recipes (`### R<n>`) form the toolbox below.

`index.html` is generated (needs `markdown`, e.g. the study-vault-tools venv): `python3 build.py <Klausur-Kochbuch.md>` fills `template.html` with the
code blocks of the Markdown cookbook, which are tested against the course datasets. Edit text and
layout in `template.html`, code in the Markdown, then rebuild. Never edit `index.html` by hand.
