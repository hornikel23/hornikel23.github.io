# Statistik-Kochbuch für Python

One static page (`index.html`): a guide from exam question to recipe, attribute types, 14 tested
Python recipes for descriptive statistics, probability, hypothesis tests and regression.

"Notfall-Analyse" (collapsed, in the help zone): rule-based, no AI, runs only in the browser. Exam rule (lecturer, oral,
2026-12-06): an own page and tool are allowed and may be as strong as Tim wants; only a chatbot window is forbidden.
So the analyzer stays deterministic code in the page, never an LLM call. It matches the task text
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
- Exam eve, second pass (2026-12-06 evening, after Tim's task 8 failed when the raw `auto-mpg.data` was PASTED):
  - Pasted text goes through the same reader as a file (`readPasted`: whitespace tables, ARFF, JSON, known UCI names).
    Before, only the file input knew raw UCI files, so a paste made the first data row the header.
  - Raw whitespace files: a tab ends a field, quoted or tab-led text stays one field, unquoted text at the line end is
    merged; `print(data)` output (index column, `...`, footer) is read and flagged as cut (rows cut = numbers wrong).
  - Header detection: row 1 is data when its numbers sit in the numeric columns. Header-less data gets names from
    `KNOWNCOLS` when the task names the data set (`hint`) or two of its columns (raw UCI order and the ucimlrepo orders).
  - Live status under the data field ("erkannt: 398 Zeilen, 9 Spalten: …") and a red warning in the output when the task
    names a column of the data set that the data lacks, or column names look like numbers.
  - Task words are matched to columns: `model year` → `model_year`, typos (`hoursepower`), singular/plural (`word()`).
  - Crosstab roles from "X distributed within each Y" (Y = rows, normalize='index').
  - Plot lists ("Histogram | Relative Frequency | cumulated | Variable: horsepower", 2+ chart lines or a `|`): one chart
    per line with its options (no binning → `px.bar` of `value_counts`, relative → `histnorm='percent'`, cumulated,
    nbins, origin codes → names) and a numbered answer sentence each.
  - Unique values of numeric columns counted by value (`9.5` = `9.50`).
- Four answers on request only (Tim: "only what is asked, nothing beyond"); each needs its words in the task, the 47
  old cases print the same as before:
  - critical t value (`tcrit`: "critical value", "look up … t-table", `stats.t.ppf`): course way `stats.t.ppf(1 - alpha
    [/ 2], df)`, one-sided only when the task says so; inside a one-sample/two-sample test (df = n − 1 / `res.df`) or on its
    own from df, n and a given t value (also from the context lines). `ST.tcrit` inverts `ST.tp` (checked: 1.812, 1.961, 1.986).
  - prediction (`reg` + "predict/estimate … of 3000"): `model.predict(pd.DataFrame({x: [...]}))`, ŷ per value, a note when
    the value lies outside the data (extrapolation).
  - outlier rows ("which … outliers", "list/name the outliers"): the rows outside 1.5·IQR, with the name column if there is one.
  - normality (`normchk`: "check whether … normally distributed", "normality", "assumptions"): histogram + skewness,
    verdict sentence; with a test also the course rule (n > 30: t-test robust) and, for "assumptions", the other ones.
  - A text without any line that starts with an instruction becomes one step when it asks something ("… Determine …?").
- Every cell starts with the imports it uses (`import random`, `px`, `stats`, `np`, `pd`, …) and defines the task lists it
  uses but no cell has defined yet (`die_fair` used in step 1, given in step 3), unless the task's own load cell does. Before,
  imports were listed only in step 0, which exists only when the task has a load cell (dice task: no `import random`).
- Data Basics box "Attribute Types" (Tim's list has 25 boxes: 2 Data Basics + 23 Statistics; the test bed had only the 23):
  markdown tables (`| a | b |`) are read in the data field and, when that is empty, from the task text (`mdTable`; a table
  with a Description column stays a column description). Ordered words like High/Normal, cool/mild/hot are ordinal. A pure
  type question gets one answer sentence per column (nominal/binary, ordinal with its order, discrete, continuous with
  interval scale for temperature/year/date, else ratio).
- Still by nature without computation: pure theory questions (hypothesis characteristics).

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
