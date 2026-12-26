# ACL Rolling Review — ACL 2027, Long Paper

**Paper:** *Presentation Priors in Language Models: Default Markup, Instruction Spillover, and Preference Data*

**Recommendation:** Reject in its current form. Revise and resubmit.

The paper contains a potentially publishable empirical finding about the emergence of unsolicited markup during post-training. Its strongest result is that the 1B supervised fine-tuned model produces markup in 95% of outputs when explicitly requested, despite producing it in only 2.2% of neutral outputs. The subsequent increase to 46.1% after DPO is interesting.

The central problems are unvalidated measurement, inadequate identification of the proposed spillover mechanism, and overinterpretation of the preference-data regression. There is also a serious PDF rendering defect.

I reviewed the PDF, LaTeX source, and all ten generated table sources. The raw observations, analysis scripts, and annotation artifact described in the paper are absent from the supplied packet. Consequently, some statistical results can be checked for internal consistency but cannot be independently reproduced. Line references below refer to the numbered PDF unless explicitly identified as TeX lines.

---

## 1. Summary

The paper introduces *presentation priors*, defined as surface-form regularities exhibited by language models when users leave presentation unspecified. It distinguishes Markdown markup from list structure and investigates three questions.

- **Study 1 (§4).** Across seven hosted models, 60 prompts, eight conditions, and three repetitions, default markup rates range from 38.3% to 100%. A bare Markdown prohibition eliminates detected markup for six models. Instructions concerning emoji or content also suppress markup.
- **Study 2 (§5).** Additional controls suggest that the semantic implications of instructions, particularly requirements to avoid placeholders or produce text for a plain-text destination, explain much of the observed spillover.
- **Study 3 (§6).** Across released OLMo 2 checkpoints at 1B and 7B, unsolicited markup increases sharply between SFT and DPO. Chosen responses in the corresponding preference datasets contain more markup than rejected responses. Conditioning on response length and generator identity substantially attenuates the estimated association.

The paper recommends evaluating default presentation, intervention effects, and residual constraint violations separately.

## 2. Strengths

1. **The research question is useful and underexplored.** Evaluating what models produce spontaneously complements conventional instruction-following benchmarks. The distinction matters for generated text that will be transferred into other applications.

2. **The strongest training-stage experiment is convincing descriptively.** The 1B elicitation condition in Table 4 distinguishes an existing ability to generate markup from a propensity to use it without prompting. This is considerably more informative than simply comparing base and instruct checkpoints.

3. **The experimental design goes beyond a model survey.** The placebo ablations, destination condition, system-placement comparison, and stage-wise analysis demonstrate an effort to investigate explanations.

4. **The authors recognize several important inferential problems.** In particular, they cluster by prompt family, correct for multiple comparisons, acknowledge statistical power limitations, and explicitly discuss quantization, provider variability, and the observational nature of the preference data.

5. **The numerical reporting is largely internally consistent.** Independent reconstruction of the main counts and contrasts reveals no substantial arithmetic fabrication or widespread transcription problem.

---

## 3. Weaknesses, in decreasing order of seriousness

### W1. The principal measurement has never been validated

**§1, lines 58–65; §3, lines 169–178; §4, lines 246–260; Limitations, lines 529–541; Tables 2 and 6.**

Every substantive finding depends on the accuracy of hand-written detectors. The authors explicitly acknowledge that none has been validated against human judgments.

This is particularly serious because the paper makes a methodological contribution out of distinguishing markup from lists. Several decisions are contestable.

- Hyphenated and numbered lists can be legitimate Markdown syntax.
- Markup inside literal code and markup intended for rendering are conflated.
- The specified Unicode ranges include symbols that need not function as emoji and omit some emoji sequences.
- Bracketed and braced expressions need not be placeholders.
- The detectors may have very different error rates on short hosted-model responses, base-model continuations, and heterogeneous preference-training responses.

The wrapper-removal sensitivity analysis in Limitations addresses only one narrow source of error.

More importantly, **the paper announces a blinded 300-item validation set but reports no validation results**. Having prepared the evaluation and deferred its execution is difficult to justify when the entire contribution depends on its outcome.

The authors need weighted precision, recall, agreement, and error breakdowns by feature and important data strata. They should demonstrate that the central conclusions survive plausible detector errors.

### W2. Study 2 does not establish the proposed explanation for spillover

**§5, lines 284–369; Table 3; §7, lines 501–507.**

The paper repeatedly concludes that most spillover is attributable to what instructions imply about the deliverable. The design does not establish this.

The main problems are as follows.

- **The relevant comparisons are not tested directly.** The paper tests each control against neutral, then interprets differences in the resulting effect sizes and significance decisions as evidence about mechanisms.
- **The supposedly irrelevant instruction is an active intervention.** Asking a model to respond as it normally would explicitly encourages its default behavior. It also differs substantially in syntactic form from a sequence of prohibitions.
- **The ablation removes two clauses together.** The experiment cannot separate the independent effects of avoiding invented facts and avoiding placeholders, or their interaction.
- **The neutral and control conditions were collected in different passes.** Provider and batch variation are therefore confounded with several central contrasts.
- **The destination condition explicitly communicates a formatting requirement.** Its success is unsurprising and provides weak evidence about the interpretation of unrelated prohibitions.

Only five of the 63 new tests in Table 3 survive Holm correction. Four involve the near-explicit plain-text destination. Only one concerns a placeholder-only intervention.

The strongest available evidence for the proposed mechanism would come from direct contrasts within Study 2. For example, comparing the placeholder-only and irrelevant instructions implies markup reductions of approximately 53.3 points for Qwen and 42.5 points for Gemini. These contrasts should be tested directly.

The comparison restricted to finished neutral outputs (lines 296–300) is also problematic. Template status is an outcome of generation affected by the intervention. Conditioning on that outcome changes the composition of the comparison groups and does not identify a mediated or remaining causal effect.

The evidence establishes instruction-dependent spillover. The explanation offered for that spillover remains preliminary.

### W3. The preference analysis overstates what generator adjustment establishes

**§1, lines 82–87; §6, lines 450–492; §7, lines 510–513; Tables 5, 10 and 11.**

The paper presents the attenuation of the markup odds ratio after controlling for generator identity as evidence that most of the raw preference gap is attributable to which models wrote the responses.

This is too strong.

Generator identity is associated with response quality, verbosity, task suitability, correctness, and many unmeasured aspects of style. Adding generator indicators changes the statistical comparison. The change in a logistic regression coefficient cannot, by itself, quantify how much of an association is explained by a particular variable.

The most revealing result is buried in the text.

| 7B preference pairs | Chosen-only markup | Rejected-only markup | Raw matched odds ratio |
|---|---:|---:|---:|
| All | 90,141 | 31,627 | 2.850 |
| Same generator | 1,662 | 1,912 | 0.869 |
| Different generators, reconstructed | 88,479 | 29,715 | 2.978 |

The entire net raw markup advantage in the 7B mix comes from different-generator pairs. This is a strong descriptive finding.

However, same-generator pairs constitute only 5.29% of all pairs and 2.94% of markup-discordant pairs. Their unadjusted estimate cannot determine whether the pooled, length-adjusted estimate of 1.28 represents a within-generator association.

The assertion at lines 485–486 that the residual preference “is not a within-model effect” is therefore unsupported.

There is an additional conceptual problem. The preference analysis apparently includes responses to prompts that might explicitly request Markdown, structured output, or code. Such examples need not measure the unsolicited presentation behavior studied elsewhere in the paper.

The authors should provide comparable same-generator analyses for both mixes, stratification by whether formatting was requested, and sensitivity to source dataset and generator composition.

### W4. The claimed contribution from separating lists and markup is insufficiently demonstrated

**§1, lines 58–65 and 88–96; §4, lines 235–260; Tables 2 and 6.**

The distinction is sensible as an operational choice, but the paper claims that it changes conclusions about formatting defaults and suppression without reporting the necessary comparison.

Table 2 reports neutral marginal list rates and intervention effects on markup. It does not report:

- the percentage of outputs containing only lists;
- the intersection of lists and markup;
- list rates under the Markdown prohibition;
- rates under a conventional combined Markdown detector.

Consequently, readers cannot reconstruct how much the headline conclusion changes under the competing definition.

The statement at lines 256–260 that remaining Markdown consists of plain lists also needs qualification. Llama 3.1 8B retains 20.6% detected markup.

This is an inexpensive analysis using existing outputs and should be central to the paper.

### W5. The abstract conflates the neutral stage comparison with a different length analysis

**Abstract, lines 23–28; §6, lines 398–422; Tables 4, 7, 8 and 9.**

The abstract associates the increase from approximately 2% to 46% and 58% with within-length-bin comparisons.

Those percentages describe the neutral condition overall. The length-bin tables pool neutral, no-emoji, placebo, and diversity conditions.

These are materially different estimands. At 7B SFT, for example, Table 9 contains six markup-positive outputs among 42 outputs of 150–250 words. There is only one markup-positive neutral response in the entire 7B SFT neutral sample. At least five of those six positives must therefore come from other conditions.

Moreover, output length is itself affected by post-training. Conditioning on it cannot establish independence from length or isolate a direct effect of DPO.

The main text acknowledges the latter limitation reasonably well. The abstract and conclusion should preserve that qualification.

### W6. The experiment does not support broad claims about model-specific defaults

**§1, lines 35–42; §3, lines 160–182; §4, lines 230–245; Limitations, lines 542–551.**

The paper describes presentation as a property of the model rather than the request. Its own results show substantial genre dependence.

The prompt collection consists of twelve author-selected English genres, with five variants per genre. A launch note, security notice, recipe tip, and research tooltip carry different conventional presentation expectations even when no syntax is explicitly specified.

There is no analysis of model-by-genre interaction, no independent prompt collection, and no human-written reference distribution. The paper also uses a single sampling temperature and a routing service whose providers were sometimes unknown.

The results establish behavior on this particular prompt distribution and serving configuration. General claims about stable presentation priors require broader evidence.

### W7. Qwen's condition-dependent missingness is substantial

**§3, lines 199–211; Tables 1–3.**

Qwen initially returned empty responses for 83 of the 180 placebo tasks, a failure rate of **46.1%**.

From the reported rates, the following counts can be recovered.

| Qwen placebo sample | Markup-positive | Rate |
|---|---:|---:|
| Successful first attempts | 17/97 | 17.5% |
| Recovered responses | 23/83 | 27.7% |
| Final combined sample | 40/180 | 22.2% |

The description “nearly unchanged” understates the selection problem. The recovered responses are appreciably different from the initially successful ones.

The large placebo effect probably remains descriptively important. Nevertheless, varying the generation budget in a condition-dependent manner compromises a clean intervention comparison. Report results by retry status and budget, and preferably rerun the affected contrasts at a common adequate budget.

### W8. Reproducibility and selective reporting remain incomplete

**§4, lines 214–229; Ethics Statement, lines 577–583; Appendix C; TeX lines 83, 100, 113, 117, 122, 161 and 170–185.**

The supplied materials do not contain the artifact described in the paper. In particular, the packet lacks the actual prompt set, raw generations, detector implementations, statistical scripts, and annotation set.

Even the exact enumerated plain-prose instruction is unavailable in the manuscript, preventing verification of the claimed instruction matching. The diversity and polished-prose conditions receive little or no substantive reporting.

The TeX source references external `../analysis_output/` paths, unavailable bibliography databases, and an unavailable figure file. The source packet is therefore not self-contained.

I cannot determine whether a separate submission artifact remedies these problems. It should be available to reviewers.

---

## 4. Numerical consistency audit

**The headline arithmetic is sound.** The main discrepancies concern wording, estimands, and incomplete reporting rather than incorrectly calculated headline percentages.

### 4.1 Cross-checks that pass

| Claim | Source | Independent check | Verdict |
|---|---|---|---|
| Study 1 outputs | Table 1 | \(7\times60\times8\times3=10,080\) | Correct |
| Study 2 outputs | Table 1 | \(7\times60\times6\times2=5,040\) | Correct |
| OLMo 1B outputs | Table 1 | \(4\times60\times(7\times3+2)=5,520\) | Correct |
| OLMo 7B outputs | Table 1 | \(4\times60\times7=1,680\) | Correct |
| Hosted requests | Appendix C | \(15,120+317=15,437\) | Correct |
| Retry accounting | §3, Appendix C | \(181+87+49=317\) | Consistent |
| Neutral markup range | Abstract, §4, Table 2 | 38.3–100% | Correct |
| Complete bare suppression | Abstract, §4, Table 2 | Six of seven models | Correct |
| No-emoji removes over half | Abstract, Table 2 | Four models | Correct |
| Placebo removes most markup | Abstract, Table 2 | Three models | Correct |
| Family-level neutral totals | Tables 2 and 6 | Both imply 928 markup, 537 list and 209 emoji detections among 1,260 outputs | Correct |
| New control tests | Table 3 | \(7\times9=63\), five starred | Correct |
| 1B SFT–DPO increase | §6, Table 4 | \(79/180=43.89\) points | Correct |
| 7B SFT–DPO increase | §6, Table 7 | \(34/60=56.67\) points | Correct |
| 1B SFT requested markup | §6, Table 4 | \(114/120=95.0\%\) | Correct |
| 1B length-bin denominators | Table 8 | 720 outputs per stage | Correct |
| 7B length-bin denominators | Table 9 | 240 outputs per stage | Correct |
| 1B raw markup odds ratio | Tables 5 and 10 | \(74,785/38,813=1.9268\) | Correct to rounding |
| 7B raw markup odds ratio | Tables 5 and 11 | \(90,141/31,627=2.8501\) | Correct to rounding |
| 7B same-generator result | §6 | \(1,662/1,912=0.8692\) | Correct |
| Post-DPO residual range | §7, Tables 4 and 7 | Approximately 8.9–35.0% | Correct |

All seven neutral model rates, the individual spillover changes quoted in §4, the cited family extrema in §4 and Appendix A, the control changes in §5, and the stage rates and median lengths in §6 agree with their corresponding tables.

I also checked that the reported length-bin rates are attainable integer counts at their stated denominators. They are.

### 4.2 Mismatches and misleading numerical statements

| Location | Problem |
|---|---|
| Abstract, lines 23–28 | The 2% → 46%/58% figures are overall neutral rates. They are incorrectly attached to the within-length-bin result, which pools four conditions. |
| §3, lines 205–208 | Calling 17.5% versus 22.2% “nearly unchanged” obscures a 4.7-point difference and a substantially different recovered-response population. |
| §4, lines 256–260 | The statement that residual Markdown consists of lists requires an exception for Llama 3.1 8B, whose residual markup is 20.6%. |
| §5, lines 303–306 | The quoted irrelevant instruction contains 23 whitespace-separated words, compared with 24 in the original placebo. The asserted equal length needs a defined matching criterion. |
| §6, lines 454–456 | The means are described as the “same mean length,” but the reported values are 268 versus 267 and 269 versus 268 words. Say approximately equal. |
| Limitations, lines 552–555 | The statement that 1B used three outputs per prompt and condition omits the two-run use-Markdown exception. |
| Tables 8–9 | The printed bins 0–100, 100–150, 150–250, and 250– have ambiguous boundary inclusion. |

Several apparent discrepancies are simply rounding:

- Llama 3.1 8B's \(68.3-47.8=20.5\) corresponds to an underlying \(37/180=20.56\%\), correctly reported as 20.6%.
- The 1B instruct model's displayed \(38.3+60.8=99.1\) is consistent with \(119/120=99.17\%\), reported as 99.2%.
- The 7B SFT bare-prohibition rate of 18.3% is consistent with 11/60, despite the displayed rounded components summing to 18.4%.

### 4.3 Claims that cannot be independently checked

The supplied aggregate tables do not establish the reported family bootstrap intervals, most exact individual \(p\)-values, template frequencies and conditional rates, wrapper sensitivity, generator counts, fitted adjusted regression coefficients, or provider and truncation breakdowns.

Table 3 also reports system-minus-user differences for emoji without providing the underlying absolute violation rates. The claim that both placements leave at most 0.8% violations is therefore not fully verifiable from that table.

---

## 5. Statistical soundness

### 5.1 Family-clustered sign-flip tests — reasonable design, incomplete justification

**§3, lines 179–198.**

Averaging repetitions within prompt and then computing family-level contrasts is a defensible way to avoid treating 180 generated outputs as 180 independent tasks.

The enumeration is correct.

\[
2^{12}=4096,\qquad p_{\min}=\frac{2}{4096}=0.0004883.
\]

However, exhaustive enumeration makes the computation exact only under the appropriate null invariance assumptions. It does not automatically provide an exact test of a zero population mean.

The authors need to justify why the twelve family differences are independently sign-exchangeable under the null. This is especially important for:

- comparisons between independently collected batches;
- contrasts using different repetition counts;
- training-stage comparisons;
- sparse, bounded outcomes with many zero differences.

The twelve genres were also purposively selected. The population to which family-level inference generalizes is unspecified.

Report all twelve family differences for the principal contrasts and a leave-one-family-out effect-size analysis.

### 5.2 Holm correction — arithmetic is plausible, testing families need justification

**§3, Tables 2–4 and 7.**

Holm correction is appropriate for dependent tests provided the individual \(p\)-values are valid. The reported test counts are internally consistent.

An important consequence of the design is the severe discreteness of the adjusted results.

| Test family | Number of tests | Minimum possible first Holm-adjusted \(p\) |
|---|---:|---:|
| Table 2 | 35 | 0.0171 |
| Table 3 | 63 | 0.0308 |
| Table 4 | 9 | 0.0044 |
| Table 7 | 6 | 0.0029 |
| Adjacent stages | 3 | 0.0015 |

The repeated adjusted value of 0.031 in Table 3 is entirely plausible. It is the resolution floor.

With only eleven nonzero family differences, the smallest two-sided raw \(p\) is \(2/2048\). Even at the sixth Holm step in Table 3, this yields approximately 0.0566. The design is consequently incapable of detecting many large but genre-specific effects after correction.

The paper deserves credit for recognizing this issue. However, defining multiplicity families by which tests happen to appear in a table is arbitrary. The authors should distinguish confirmatory hypotheses from exploratory analyses and explain the treatment of omitted conditions, outcome types, model sizes, and adjacent-stage tests.

### 5.3 Bootstrap intervals — useful descriptive uncertainty, weak inferential foundation

**§3, lines 187–190; §5, lines 313–320 and 346–356; §6, lines 403–410.**

Resampling whole families preserves the relevant dependency structure. Twelve clusters are nevertheless a small sample for percentile bootstrap intervals, especially with bounded and sparse data.

The manuscript omits the number of bootstrap resamples and sufficient information to reconstruct the intervals.

The system-placement result is internally coherent. A 90% interval of 1.9–16.9 points can coexist with a two-sided \(p=0.078\). The interval is not contained within the proposed ±5-point equivalence margin, so the authors correctly decline to establish equivalence.

The paper should provide sensitivity to individual families and distinguish marginal confidence intervals from multiplicity-adjusted hypothesis tests.

### 5.4 Conditional logit — appropriate starting point, overstated interpretation

**§6, lines 450–492; Table 5; Appendix C.**

A pairwise conditional logit is an appropriate starting model because chosen and rejected responses share a prompt.

The specification should be written explicitly, for example,

\[
\Pr(A\succ B)=
\sigma\left[
\beta_M(M_A-M_B)
+\beta_E(E_A-E_B)
+\beta_L\log(L_A/L_B)
+\alpha_{g_A}-\alpha_{g_B}
\right].
\]

The current treatment leaves several concerns.

1. **Uncertainty.** The reported Wald intervals ignore prompt clustering. Repeated prompts and shared responses can substantially reduce effective sample size.
2. **Non-collapsibility.** Comparing logistic odds ratios across nested specifications does not yield a valid decomposition of the raw association.
3. **Generator heterogeneity.** Pooling generators with fewer than 500 responses may leave substantial residual confounding. The choice of threshold is unexplained.
4. **Regularization.** Appendix C discloses a unit ridge penalty. The manuscript should explain which parameters are penalized, how the variance estimate is computed, and whether results change without regularization.
5. **Functional form.** A linear coefficient on the log length ratio may inadequately capture length effects. Report a nonlinear sensitivity analysis.
6. **Dependence between mixes.** The authors appropriately acknowledge that the two preference mixtures are not independent replications.

The same-generator discordant counts yield a two-sided exact binomial \(p\) of approximately \(3.1\times10^{-5}\) under independent pairs, consistent with the reported \(p<0.001\). This calculation does not resolve the clustering problem.

**Overall statistical judgment:** The large SFT-to-DPO shift is credible as a descriptive checkpoint difference. The evidence for some spillover effects is persuasive. The proposed semantic mechanism and the attribution of preference differences to generator identity exceed what the reported analyses establish.

---

## 6. Missing related work and baselines

**§2 and Studies 1–3.**

The related work covers several appropriate areas, including format bias, reward hacking, superficial alignment, and prompt sensitivity. The principal deficiency is insufficient differentiation from the closest existing work.

### Related work requiring stronger engagement

- **Zhang et al. (2025), *From Lists to Emojis*.** The closest cited precedent. The paper should identify precisely which empirical findings extend this work beyond changing the evaluated models and prompts.
- **Long et al. (2025), on output-format bias.** Explain the relationship between their definition of format preference and the proposed presentation prior.
- **Lin et al. (2024) and LIMA.** The stage-wise results should be positioned more directly against the hypothesis that alignment primarily changes elicitation and stylistic token distributions.
- **Length bias and style-controlled evaluation.** The relationship between the proposed generator adjustment and previous attempts to disentangle style, length, and preference should be developed further.
- **Matched-pair inference and conditional choice modeling.** The statistical methodology needs supporting references, particularly concerning sign-flip validity, clustered inference, and conditional logistic regression.

I have restricted this assessment to the packet, so I am not claiming an exhaustive literature search for omitted publications.

### Missing experimental baselines

In priority order:

1. **A renderer-based Markdown baseline**, alongside the custom detector, with list-inclusive and list-exclusive variants.
2. **Human annotation of generated outputs**, including the promised stratified validation sample.
3. **A matched irrelevant prohibition**, preserving grammatical structure, negation, length, and instruction placement.
4. **Same-generator, length-adjusted preference comparisons** at both model sizes.
5. **A neutral-only and experimentally length-controlled stage comparison.**
6. **A second stage-wise model family**, such as Tülu 3 if suitable checkpoints are available.
7. **Human-written responses to the same prompts**, to contextualize whether the observed presentation choices are unusual or appropriate.

The first four are particularly important for acceptance.

---

## 7. Formatting and anonymity

| Requirement | Assessment |
|---|---|
| Eight-page content limit | **Pass.** The main discussion concludes on page 7, line 527. |
| Limitations section | **Pass.** Explicitly present from line 528 and continuing onto page 8. |
| Double-blind anonymity | **Pass on the supplied evidence.** Anonymous byline, empty PDF author metadata, and no obvious identifying institutional details. |
| References and appendices | References begin on page 8. Appendices begin on page 10. The complete PDF has 12 pages. |
| Review formatting | **Serious defect.** Review line numbers overlap manuscript content. |
| Source portability | **Deficient.** Multiple required source dependencies are outside the supplied packet. |

### Major rendering problem

I verified the line-number issue by inspecting rendered PDF pages. It is a genuine visual defect.

- **Page 1:** Line numbers from the right column overlap the abstract.
- **Page 2:** Numbers 134–143 overwrite words in the left column, while numbers 084–093 interfere with the right column.
- **Page 6:** Numbers 421–428 are printed inside Figure 1.
- **Page 7:** Numbers overlap the preference-analysis results, including numerical values.

This materially reduces readability. The PDF should be rebuilt with a compatible ACL review template and line-numbering configuration, followed by visual inspection of every page.

Additional issues:

- Table 3 needs column-group headers identifying emoji and markup. The repeated `Orig.`, `Irr.`, `Abl.`, and `Ph.` labels are unnecessarily difficult to follow.
- Figure 1 is small, with an especially small legend.
- The anonymous AI-use acknowledgment does not appear to reveal identity. Its placement should be checked against the applicable submission instructions.
- The bibliography contains redundant arXiv identifiers and informal notes about alternative publication versions.

I find no demonstrated page-limit or double-blind violation under the rules specified in the brief.

---

## 8. ARR scores

| Criterion | Score | Justification |
|---|---:|---|
| **Soundness** | **2/5** | The central measurements are unvalidated, and the experimental controls and regression do not adequately support two of the paper's principal explanatory conclusions. |
| **Excitement** | **3/5** | The emergence of unsolicited markup after DPO despite existing elicited capability is interesting, although much of the wider formatting-bias story overlaps prior work. |
| **Overall assessment** | **2/5** | The paper contains promising empirical material but requires substantial measurement validation, stronger controls, and narrower interpretation before publication. |
| **Reviewer confidence** | **4/5** | I checked the manuscript, source tables, rendered PDF, and reconstructible numerical results, with remaining uncertainty arising from unavailable raw data and analysis code. |

## 9. Changes most likely to raise the scores

| Priority | Required change | Expected impact |
|---|---|---|
| **1** | Complete the blinded detector evaluation and report weighted accuracy, agreement, error categories, and sensitivity to alternative Markdown definitions. | Essential for soundness. |
| **2** | Rerun the critical control comparisons with interleaved conditions, fixed providers, common budgets, matched prohibitions, and separately manipulated placeholder and invention clauses. | Establishes whether the proposed spillover explanation is credible. |
| **3** | Reanalyze preference pairs using prompt-clustered uncertainty, comparable same-generator specifications at both sizes, source stratification, and explicit-format-request filtering. | Substantially improves the preference-data contribution. |
| **4** | Report list-only, markup-only, both, and combined rates under neutral and prohibition conditions. | Directly establishes the claimed measurement contribution. |
| **5** | Make the stage-wise elicitation result the paper's centerpiece. Add the 7B elicitation condition, neutral-only length analysis, and preferably a second model family. | Most likely to raise excitement and novelty. |
| **6** | Provide family-level contrasts, justified hypothesis families, bootstrap settings, complete condition results, and a reproducible anonymous artifact. | Improves statistical credibility and reproducibility. |
| **7** | Repair the PDF, correct the abstract's length-bin wording, and remove unsupported causal language throughout. | Necessary before resubmission. |

**Final assessment:** The paper currently tries to establish three things at once — the prevalence of presentation defaults, the pragmatic mechanism of instruction spillover, and the origin of those defaults in preference optimization. It succeeds most convincingly at documenting the first and locating a training-stage transition relevant to the third. A narrower paper centered on validated measurement and the capability-versus-default distinction, with the mechanism and preference analyses presented as exploratory evidence, would be substantially stronger.