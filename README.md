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

Per step the analyzer also writes the complete Python cell (`buildCell`, recipe style, columns filled in, missing
imports listed in step 0), so Tim can compare it with his own. With data it computes the printed numbers in the browser
(`ST`: ddof=1, pandas' linear quantiles, average ranks for Spearman, t and F p-values via the regularized incomplete
beta) and fills answer sentences ("Antwort"), in English and in German (decimal comma), each block with its own copy
button that copies `**question**` plus the answer as a Markdown cell; an interpret-only step repeats the sentences of
the steps before.
Data comes from the paste field, the file input (a header-less file gets its names from `names=[...]` in the load cell,
first column dropped as index) or from number lists typed into the task (`income = [...]` + `DataFrame({...})`).
Checked against pandas/scipy on 2026-12-05: Euro coins (mean, std, CV, three one-sample t-tests), Ricci (F-test,
Student t, isin groups, ANOVA by Race), income/expenditure (cov, Pearson, Spearman), all equal to 6 digits.
"interpret its significance" without a test word (hypothesis, H0, α, p-value, test, significantly different) is read
as "meaning", not a test (`meaning` action, Deutung card 3 `#deutung-sig`).

Extended on 2026-12-06 (exam eve):
- File input reads CSV/TXT/TSV/DAT, `.xlsx`/`.xlsm` (own ZIP + `DecompressionStream`, first sheet, no library),
  ARFF and JSON. Old binary `.xls` is not supported.
- Python lists (`income = [...]`, optionally with `DataFrame({...})`) work in the data field too, not only in the task;
  step 0 then shows a ready cell that builds `data`. A numeric column named in a sentence with a unit ("measured in
  Euro cents") counts as metric instead of "unklar".
- Task text in lecturer notebook style is cleaned first (`cleanMd`: `**a)**`, emphasis, `$...$` LaTeX). Numbered
  bullets under a lettered part become sub-steps.
- Every named column gets its own statistics, with type rules (nominal: mode + value_counts; ordinal: no mean/std,
  with a reason sentence), units per column from the descriptions, a shape block (skew, 1.5·IQR outliers), axis titles
  in all chart code.
- Crosstabs (all/index/columns) and share questions (joint vs. conditional) are computed in the browser; correlation and
  regression loop over several columns or "A vs. B" pairs; two-sample t-test from lists with optional Levene;
  dice (course dice `die_fair`/`die_biased`), odds, expected value, law of large numbers, CLT, normal pdf.
- `PYR` reproduces Python's `random` (MT19937, `seed`, `random`, `randint`, `choices`, `sample`), so seeded
  samples print the same numbers as Python 3.12.
- Test bed: the 23 code-campus green boxes plus all exercises of the lecturer's `addEx.ipynb` (ex1a-ex7b) and an
  xlsx probe, run headless with puppeteer. Numbers checked against pandas/scipy/random: correlations, crosstabs,
  stds, Levene, t-tests, seeded samples.
- Raw UCI files: space-separated with quoted text (`auto-mpg.data`) become a table; known header-less files get their
  column names (`KNOWNCOLS`: auto-mpg, adult). Other header-less files show a hint in the file status.
- "Which variable makes a correlation meaningless?" (`nosense`) names the nominal/text columns; a scatter step with
  "compare" gets a sentence on trend and stripes.
- Answer sentences are short on purpose (Tim, 2026-12-06): number, meaning, one reason; no repeated question words,
  a unit-change step (cents) replaces the base sentence instead of adding to it. Keep new sentences in that style.
- Still by nature without computation: t-table look-ups and pure theory questions (hypothesis characteristics).

Dark mode: CSS variables under `html[data-theme=dark]`; follows the system setting until switched with the header
button, the choice is kept in `localStorage` (`kb-theme`). New colours go into variables, not into rules.

Code conventions (Tim, 2026-12-05): the table is called `data`, as on code-campus, never `df`; a column name goes straight
into the brackets (`x = data['Weight'].dropna()`), no extra `col = ...` line.

Each recipe has a collapsed "Worum geht's" block: the terms of its code-campus page in German with the English name,
one-line explanations and the matching green box. Written from the code-campus pages themselves (read 2026-12-05),
not from general knowledge; they live only in `template.html`.

Task cards (`### K<n>` in the Markdown) are rendered whole, in code-campus style, one cell per task type; recipes (`### R<n>`) form the toolbox below.

`index.html` is generated (needs `markdown`, e.g. the study-vault-tools venv): `python3 build.py <Klausur-Kochbuch.md>` fills `template.html` with the
code blocks of the Markdown cookbook, which are tested against the course datasets. Edit text and
layout in `template.html`, code in the Markdown, then rebuild. Never edit `index.html` by hand.
