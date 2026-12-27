# ACL 2027 via ARR: submission notes (prepared 26 Dec 2026)

Paper: `acl2027_presentation_priors.tex` -> `acl2027_presentation_priors.pdf`
Build: `tectonic acl2027_presentation_priors.tex` (from `paper/`). Do not build with the local TeX Live 2026 `pdflatex`: its lineno v5.7 prints the review line numbers inside the text columns (found by the Astra review, 27 Dec; the PDF was rebuilt and every page looked at).
Nothing has been submitted. No account was created and nothing was pushed or emailed.

## Rules, as read on 26 Dec 2026

Sources: 2027.aclweb.org and its main call, aclrollingreview.org (cfp, dates, authors, authorchecklist, responsibleNLPresearch), and the ACL portal first call of 6 Oct 2026.

| Point | What the pages say | Differs from the brief? |
|---|---|---|
| ARR deadline | 4 Jan 2027, 11:59 PM UTC-12 | No |
| Commitment deadline | 15 Mar 2027 on 2027.aclweb.org and the ARR dates page; the older portal post still says TBD | Now official |
| Notification | 7 May 2027; camera-ready 21 May 2027 | New |
| Conference | Kyoto, Japan, 17-22 Aug 2027 | New |
| Length | Long paper: 8 pages of content; references and appendices unlimited | No |
| Limitations | Mandatory, headed "Limitations", after the conclusion and before the references; not counted; a paper without it is desk rejected | No |
| Ethics section | Optional, not counted if placed at the end | - |
| Responsible NLP checklist | A form on OpenReview, not part of the PDF. One ARR page says it is in the submission form, another says a separate form due within 48 hours of the deadline | Yes: it is a form, so there is nothing to exclude from the page count |
| Template | Official ACL style (github.com/acl-org/acl-style-files), `review` option on | No |
| Anonymity | No names or affiliations; self-citations in the third person; repository links anonymised (Anonymous GitHub is named; Dropbox and Google Drive are not allowed) | No |
| Acknowledgments at review | Only a disclosure of generative AI use; people and grants wait for the camera-ready | New |
| Preprints | No anonymity period, but preprint status is declared on the form and "no preprint" is binding until meta-reviews | New |
| Dual submission | ARR will not consider a paper under review at a journal or another venue at submission time | Matters for the TIST row |
| OpenReview profiles | Every author needs a complete profile (ORCID, affiliation and education history, emails, conflicts; DBLP and Anthology links where relevant). The submitting author by the deadline, the others within one week | Yes: stricter than "a profile" |
| Reviewing duty | Each submission nominates one "qualified service contributor", who registers within 48 hours and may review up to 5 papers; a paper without one enters a lottery and may be desk rejected. The dates page also lists a reviewer registration deadline for all authors on 6 Jan 2027, while the authors page says registration is no longer compulsory | New, and the two pages disagree |

Not read: the ARR submission form page and the ACLPUB formatting page. Paper size is not stated on the pages read; the PDF is A4, which the ACL style sets.

## State of the PDF

- 12 pages in all. Content ends on page 7; Limitations starts on page 7; Ethics Statement, Acknowledgments and References start on page 8; appendices follow the references.
- `acl.sty` is byte-identical to the current official file. `acl_natbib.bst` was older than the official one and was replaced with it.
- Build: no undefined references or overfull boxes. One BibTeX warning (`geng2026control` has both volume and number).
- No author names, affiliations, emails or repository links in the PDF text or metadata. All fonts embedded.
- `aclpubcheck` was not run.

## Number check

`analyze_exp8_v2.py` was rerun from the raw outputs (10,080 + 5,040 + 5,520 + 1,680 rows). All tables and rate files came out identical to the committed ones. Every number in the text was then compared with `analysis_output/exp8_v2/summary.json`, the rate CSVs, the raw collection CSVs and `analysis_output/preference_mix/summary*.json`.

Corrected in the ACL source:

| Place | Was | Now | Reason |
|---|---|---|---|
| Study 1, residual markup for Llama 3.1 8B | 20.5% | 20.6% | 37 of 180 |
| Study 2, Qwen irrelevant-instruction interval | 5.6 to 23.6 | 5.6 to 24.2 | bootstrap, see below |
| Study 2, Llama 3.1 8B placement interval | 1.9 to 16.7 | 1.9 to 16.9 | bootstrap |
| Study 3, SFT-to-DPO intervals | 30.6 to 56.1; 36.7 to 75.0 | 31.1 to 56.7; 36.7 to 76.7 | bootstrap |

The bootstrap intervals changed by up to 2 points from run to run because the family order came from a Python set. `family_diffs` now sorts the prompts, three runs with different hash seeds agree, and `summary.json` was regenerated. Point estimates and p-values did not change. `tist2027_presentation_priors.tex` still carries the old values.

Not re-derived:
- The preference-mix numbers (Study 3, Table 5, appendix tables). The parquet files are not on this machine, so they were checked against the committed summaries only.
- "4-bit (affine, group size 64)": the code passes only `q_bits`; the rest are MLX defaults.

## Responsible NLP checklist: draft answers

| Item | Answer | Where / justification |
|---|---|---|
| A1 Limitations | Yes | Limitations |
| A2 Risks | Yes | Ethics Statement (Risks) |
| B1 Cite creators of artifacts | Yes | Sections 2, 3 and 6 (OLMo 2, Tulu 3, hosted models named in Table 1) |
| B2 Licence or terms | Yes | Ethics Statement (Artifacts and terms of use). Licences read from Hugging Face on 26 Dec 2026: checkpoints Apache 2.0, preference mixes ODC-BY 1.0 with partly non-commercial subsets. The licence of the authors' own artifact is not stated: authors to choose one |
| B3 Use consistent with intended use | Yes | Ethics Statement (Artifacts and terms of use) |
| B4 Personal information check | Yes | Ethics Statement (Artifacts and terms of use): says no check was made on the public mixes and only aggregate counts are reported |
| B5 Documentation of artifacts | Yes | Section 3 and Table 1; the artifact contains prompts, outputs and scripts |
| B6 Statistics | Yes | Table 1 (outputs per collection), Section 3 |
| C1 Parameters and compute budget | Yes | Appendix C. Hours come from output timestamps (about 14 h at 1B, 5 h at 7B); authors to confirm the machine |
| C2 Experimental setup | Yes | Section 3 (temperature, token budgets, repeats); no hyperparameter search was run |
| C3 Descriptive statistics | Yes | Section 3 (Inference), Tables 2-5: intervals, exact tests, Holm correction |
| C4 Packages | Yes | Appendix C. The MLX and PyArrow versions were not recorded and the paper says so; add them if known |
| D1-D5 Human annotators or participants | N/A | None used. The annotation set in the artifact has not been labelled |
| E1 AI assistants | Yes | Acknowledgments |

## What the authors must do themselves

1. Every author: a complete OpenReview profile (ORCID, affiliation and education history, emails, conflicts, DBLP or Anthology link if any). The submitting author before 4 Jan; the others by 11 Jan.
2. Submit on OpenReview, ARR January 2027 cycle, before 4 Jan 2027, 11:59 PM AoE; choose ACL 2027 as the preferred venue, a topic area and contribution types.
3. Fill the Responsible NLP checklist form (within 48 hours of the deadline at the latest).
4. Name the service contributor and have that person register within 48 hours; check whether the 6 Jan reviewer registration applies to all authors.
5. Upload the anonymised artifact as supplementary material or as an Anonymous GitHub link. The paper says one accompanies the submission.
6. Commit the reviewed paper to ACL 2027 by 15 Mar 2027.

## Open author decisions

1. TIST: ARR does not take a paper that is under review at a journal. If the TIST manuscript was ever submitted, withdraw it before 4 Jan; "on hold" is not covered by the rule.
2. Author list and order, and who is the service contributor. This repository belongs to a co-author's account, so confirm all authors.
3. Preprint status on the form. "We do not intend to release" is binding; "we are considering" is the safe choice.
4. Artifact: confirm it is anonymised (no names, paths or repository history) and how it is supplied. `artifact/tist2027_external_review/` was not audited here.
5. The Acknowledgments sentence says the authors recomputed all reported numbers from the artifact. Confirm it is true as worded, and that "code development, critique, and drafting" describes the AI use.
6. Read the new Ethics Statement paragraphs (Risks; Artifacts and terms of use) and Appendix C, added 26 Dec: confirm the risk wording, the machine used, and supply the MLX and PyArrow versions and a licence for the authors' artifact if wanted.
7. Whether to carry the four corrected intervals and the 20.6% into the TIST manuscript.
8. A related ACL-family or concurrent submission by the same authors must be cited as anonymous and listed in the "concurrent submissions" field; confirm there is none overlapping this paper.

## Model review

`acl2027_astra_review_2026-12-27.md`: from-scratch review by GPT-6.3 Astra (Codex CLI, ultra effort, read-only, anonymous packet of PDF, source and tables). Soundness 2, Excitement 3, Overall 2, confidence 4; recommends revise and resubmit. Its numeric audit found no wrong headline number. Not yet acted on, except the line-number defect.

Wording corrections from the review (its section 4.2, plus the within-model sentence) were applied on 27 Dec; its weaknesses W1-W8 are otherwise open.

`acl2027_astra_research_review_2026-12-27.md`: second review by GPT-6.3 Astra (ultra, read-only) of the whole artifact: code, configs, all output rows and raw outputs. Same scores (2/3/2, confidence 4). Its "broken imports" finding is an artefact of the review packet, which left out `experiment7_common.py`, `experiment5_policy_compliance.py` and `analyze_post_training_priors.py`; all three are in the repo. Not yet acted on.

## Changes after the whole-research review (27 Dec)

Done from existing data: mechanism and preference claims rewritten as descriptive; control-against-control tests, the joint 98-test Holm family, the OLMo placebo reversal, list residuals under the bare prohibition, neutral-only length bins and a looser template rule added to `analyze_exp8_v2.py` (`sensitivity` block of `summary.json`) and quoted in the paper; June 2026 pilot, Study 2 retry policy, the retained provider-error row and known detector errors disclosed; "placeholder clause alone" renamed. The new numbers match the reviewer's independent recomputation. Content now ends on page 8 (13 pages in all).

Still open, needs new data or labels: human annotation of the 300 items; a single-pass rerun of the controls with separate clauses; re-analysis of the preference mixes (needs the parquet files: prompts that asked for formatting, same-model pairs, penalty sensitivity).
Still open, no new data: detector rules themselves are unchanged (errors are disclosed, not fixed); stale tests `tests/test_exp8_analysis.py` and `tests/test_score_annotation.py`.
