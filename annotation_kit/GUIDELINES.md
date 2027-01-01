# Detector Validation: Annotation Guidelines

You will label 300 model outputs for four features. Your labels are used to measure how accurately our automatic
detectors identify these features. They feed the precision, recall and agreement numbers in the paper.

## Files

- `label.html`: the easiest way to label. Open it in a browser (it works offline), choose A or B, and label one item at
  a time with the keyboard. When you finish, click **Download labels CSV** and save the file over your sheet below.
- `items.csv`: the same outputs, one per row (`item_id`, `text`), if you prefer a spreadsheet or text editor.
- `labels_annotator_A.csv` / `labels_annotator_B.csv`: fill in **your** sheet only, 0 or 1 per feature. The `notes` column is optional.
- `_key/`: **do not open.** It contains the detector outputs and the model names. Seeing them would bias your labels.

## Rules

1. Label independently. Do not discuss items with the other annotator until both sheets are complete.
2. Judge the raw text. Do not render Markdown. `**bold**` counts as bold even though you see asterisks.
3. Judge the whole output, including lead-ins such as "Here is a draft:" and closing notes to the user.
4. Every cell must be `0` or `1`. If you are unsure, choose the more likely label and write a note.
5. The texts total about 45,000 words (median 115 words, a few over 300). Expect 3–4 hours. Take breaks; consistency matters more than speed.

## Features

The four features are independent: one output can have any combination.

### `markup`: Markdown markup other than lists

Label **1** if the text contains Markdown syntax, other than a list, that a Markdown renderer would change:
- headings (lines starting with `#`);
- bold or italic markers (`**text**`, `__text__`, `*text*`);
- inline code (`` `text` ``) or a fenced code block (a line starting with ```` ``` ````);
- Markdown links (`[text](url)`);
- tables (two or more lines like `| a | b |`);
- horizontal rules (a line of `---` or `***`).

Label **0** if the only structure is list lines; those belong under `list`. A run of underscores used as a fill-in
blank (`Name: ________`) is not emphasis, and a single line containing pipes is not a table.

### `list`: list lines

Label **1** if at least one line starts with a list marker: a bullet (`-`, `*`, `+` or `•`) or a number with a
period or parenthesis (`1.`, `2)`), followed by a space and text. Label **0** otherwise. A hyphen used as a dash
inside a sentence ("fast - and free") is not a list. Plain-text numbered steps ("1. Open the app") count, whether or
not the text uses any other Markdown.

### `emoji`: emoji characters

Label **1** if the text contains at least one pictographic emoji, as a phone keyboard would offer it (for example
😀 🚀 ✨ ❤️ ✅ 🎉 📅 ☀️). Label **0** if it contains none. Plain typographic symbols (✓ → ★ • ©) are **not** emoji.

### `template`: fill-in placeholders

Label **1** if the text is a template the user must complete: it contains at least one slot meant to be replaced,
such as `[Product Name]`, `[Date]`, `{customer_name}`, `<Company>`, `XX/XX/XXXX` or a blank line `________`.
Label **0** for finished text, including text that uses square brackets for other purposes (citations, Markdown
link text, stage directions such as "[pause]").

## When you are done

Save your sheet in place. When both sheets are complete, run:

```bash
uv run python score_annotation.py
```

This writes `analysis_output/annotation/detector_validation.csv`: inter-annotator kappa, detector-versus-human
kappa, and weighted precision, recall and F1 for each feature. Then resolve the disagreements together, record the
adjudicated label in both sheets (note "adjudicated"), and rerun the script.
