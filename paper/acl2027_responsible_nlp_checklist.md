# Responsible NLP checklist: answers for the OpenReview form (ACL 2027, ARR January 2027)

Drafted 1 Jan 2027 against `acl2027_presentation_priors.tex` at commit ed526b10 and the question list on
aclrollingreview.org/responsibleNLPresearch, read the same day. The form is filled in OpenReview after
submission (48-hour grace period). Every "Yes" needs a section; every "No" needs a justification. Paste the
"Section / justification" text into the form.

Section numbers: 1 Introduction, 2 Related Work, 3 Data and Method, 4-6 Studies 1-3, 7 Discussion and
Conclusion; Limitations and Ethics Statement are unnumbered; Appendix C is Reproducibility Details.

## A. Every submission

| Item | Answer | Section / justification |
|---|---|---|
| A1 Limitations | Yes | Limitations (unnumbered section after Section 7). |
| A2 Risks | Yes | Ethics Statement, "Risks". |

## B. Scientific artifacts: Yes

| Item | Answer | Section / justification |
|---|---|---|
| B1 Cite creators | Yes | Sections 2 and 6 cite OLMo 2 and Tülu 3 (the checkpoints and preference mixes); the hosted models are named by version in Table 1 (Section 3). |
| B2 Licence or terms | Yes | Ethics Statement, "Artifacts and terms of use": OLMo 2 checkpoints Apache 2.0; preference mixes ODC-BY 1.0, with some subsets under other, partly non-commercial terms; hosted models used through their paid APIs. |
| B3 Intended use | Yes | Ethics Statement, "Artifacts and terms of use": the mixes are research artifacts and we only count surface features of their final responses, without redistributing them. Our prompts and outputs are released for research on model output formatting. |
| B4 Personal information / offensive content | Yes | Ethics Statement, "Artifacts and terms of use": the public mixes were not screened for personal information, are not redistributed, and only aggregate counts are reported. Our prompts are author-written and contain no personal information; the supplementary outputs were scanned for real names, local paths and credentials before release. |
| B5 Documentation | Yes | Section 3 and Table 1 (models, design, conditions); Limitations, "Models and prompts" (author-written English prompts in twelve genres of short practical writing); the supplement README lists every file. |
| B6 Statistics | Yes | Table 1 (outputs per collection; 377,531 and 377,003 preference pairs); Section 3, "Missing data". No train/dev/test splits: no model was trained. |

## C. Computational experiments: Yes

| Item | Answer | Section / justification |
|---|---|---|
| C1 Parameters, compute, infrastructure | Yes | Appendix C, "Models and compute": parameter counts where published; no training; local generation with MLX on Apple silicon, about 14 h (1B) and 5 h (7B); 15,437 hosted requests. Hosted compute is not observable. |
| C2 Setup and hyperparameters | Yes | Section 3 (temperature 0.8; 1,500 tokens hosted, 768 local; no system prompt outside the placement conditions) and Appendix C, "Settings": no hyperparameter search. 4-bit quantization of the 7B checkpoints: Limitations, "Training stage". |
| C3 Descriptive statistics | Yes | Section 3, "Inference": within-prompt differences averaged by family, exact sign-flip tests over twelve families, 95% bootstrap intervals, Holm correction, and a joint correction over all 98 hosted tests (Section 5). Rates pool all repeats; nothing is a best-of-runs figure. |
| C4 Packages | Yes | Appendix C, "Software": Python 3.12 standard library, NumPy 2.4.3, Matplotlib 3.10.8, PyArrow, MLX; the MLX and PyArrow versions were not recorded, as the appendix states. |

## D. Human annotators or participants

Use the variant that matches the submitted PDF.

**Variant 1: no labels reported (the PDF as it stands).** Answer the D question "No" and skip D1-D5.
Justification: "No human annotators or participants. The supplement contains a detector-validation annotation
set with guidelines, but no human labels are reported in this submission."

**Variant 2: labels collected and reported before submission.** Answer "Yes" and add the labelling to the
paper (Limitations, "Detectors") first.

| Item | Answer | Section / justification |
|---|---|---|
| D1 Instructions | Yes | Supplement: `annotation_kit/GUIDELINES.md` (full instructions) and `annotation_kit/label.html` (the labelling interface). |
| D2 Recruitment and pay | Needs your input | Who the two annotators are, and whether they were paid. |
| D3 Consent | No | The labelled items are model outputs generated from author-written prompts; no one's personal data is curated. |
| D4 Ethics review | No | Labelling model outputs for detector validation; no data about the annotators is collected beyond their labels. |
| D5 Annotator demographics | Needs your input | Basic background of the two annotators (e.g. fluency in English), or a justification for not reporting it. |

## E. AI assistants: Yes

| Item | Answer | Section / justification |
|---|---|---|
| E1 Use of AI assistants | Yes | Acknowledgments: generative AI tools were used as research assistance for code development, critique, and drafting; all reported numbers were recomputed from the artifact by the authors. |

## Open before the form is final

1. Licence for the authors' own artifact (prompts, outputs, code). The paper states none; B2/B3 read better
   with one line in the Ethics Statement (for example, code under MIT and data under CC BY 4.0).
2. Section D variant, and the D2/D5 facts if the labels are reported.
3. C4: MLX and PyArrow versions, if they can be recovered.
