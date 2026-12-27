# ARR review — Presentation Priors in Language Models

**Recommendation: Reject in its current form. Invite a substantially revised resubmission.**

| Criterion | Score |
|---|---:|
| Soundness | **2/5** |
| Excitement | **3/5** |
| Overall | **2/5** |
| Confidence | **4/5** |

The central descriptive findings are real and interesting. I independently reproduced the large differences in hosted-model formatting, the cross-feature effects of several instructions, and the increase in markup between the OLMo SFT and DPO checkpoints. The paper's principal weaknesses concern what these differences establish, the validity of the proposed explanation for spillover, incomplete measurement validation, and an artifact that cannot execute its advertised reproduction workflow.

I found **no evidence that the headline generation statistics were fabricated or that successful observations were selectively deleted**. I did find substantive discrepancies between the experimental descriptions and the actual interventions, unreported results that complicate the interpretation, and an earlier pilot in which the central spillover finding was already visible.

All checks below were performed offline and read-only. No files were created, edited, or deleted.

Paper line references refer to `paper/acl2027_presentation_priors.tex`. I also inspected the submitted PDF.

---

# 1. Summary and principal weaknesses

The paper investigates three related questions.

1. How often do language models introduce formatting without an explicit request, and how readily can instructions suppress it?
2. Why do apparently unrelated instructions change formatting?
3. At what point in post-training does the formatting behavior emerge, and how does this relate to preferences in the training data?

The first question receives a credible, bounded empirical answer. The third receives credible checkpoint-level descriptive evidence. The second remains largely unanswered.

## Weaknesses in order of seriousness

1. **The proposed mechanism for spillover is not identified.** The placebo, its ablation, and its supposed isolated component change several things simultaneously. The available data also contradict the interpretation that outputs without detected placeholders are finished deliverables.
2. **The preference-data interpretation exceeds the regression evidence.** Adjustment for responding model substantially attenuates the association, but the paper cannot establish that authorship explains most of the preference for markup. The same-model evidence is particularly problematic.
3. **The controls are confounded with collection batch, serving infrastructure, and response-budget policy.** The authors acknowledge some of this, but the problem directly affects the comparisons used to explain the principal finding.
4. **The measurement validation is unfinished.** The markup detector performs considerably better than I initially expected on hosted outputs. The template detector, which is central to the proposed explanation, has material and demonstrable errors.
5. **The inferential families are defined by selected reporting tables.** The calculations are largely correct, but several reported significant findings depend on that choice. The paper does not establish which analyses were planned before observing the data.
6. **The artifact cannot regenerate the paper as supplied.** There are missing source modules, stale tests, incomplete provenance, and discrepancies between the documented and logged collection procedures.

## Strengths

- A useful distinction between markup and list structure.
- A substantial, balanced, inspectable collection of raw outputs.
- A sensible attempt to account for dependence among related prompts.
- A potentially important and reproducible observation about instruction spillover.
- Particularly strong descriptive evidence for the SFT-to-DPO transition at two model sizes.
- Explicit acknowledgement of several limitations, including the observational preference analysis, quantization, and absent human validation.

These strengths justify further work. They do not resolve the identification problems.

---

# 2. Research design

## Study 1 — Defaults and suppression

### What the design can establish

The crossed design provides good estimates of the frequency of the specified surface features on these 60 prompts, for these seven model routes, under the particular collection protocol.

The within-model comparisons between neutral, no-emoji, and no-Markdown conditions are informative. The large effects remain visible under several alternative analyses.

### What it cannot establish

The paper's opening claim that the model fills presentation gaps with something that is a property of the model “rather than of the request” is unjustified (line 30).

The requests supply substantial information about appropriate presentation. For example:

- `configs/exp8_v2_presentation_priors.json:77` requests a social media update.
- Lines 121–125 request legal-style notices.
- Lines 143–147 request security notices.
- Lines 198–202 request concise tooltips.

These genres have different conventional structures. The paper's own family results demonstrate this. Security notices have 100% markup, compared with 46.7% for social media updates.

The measured quantity is therefore a **model-by-prompt-distribution behavior**. The experiment does not isolate an intrinsic presentation preference independent of the request.

Other design limitations include:

- All prompts are English, author-written, and predominantly requests for short practical copy.
- Many omit essential information needed to generate the requested deliverable.
- Each intervention has a single wording. There is no paraphrase replication.
- Model comparisons also incorporate differences in serving infrastructure, tokenizer, hidden reasoning, and implementation of the chat endpoint.
- There is no human baseline or assessment of whether the generated formatting is appropriate, helpful, or harmful.
- A binary indicator for any markup gives an output with a single bold word the same score as a heavily formatted document.

The user and system plain-prose comparison has a severe floor effect. The authors recognize this correctly.

**Assessment:** Sound as a descriptive benchmark of these prompts and routes. Insufficient for general claims about intrinsic model priors or practical reliability.

## Study 2 — What explains spillover?

This is the weakest study.

The paper proposes that instructions imply a particular kind of deliverable, which changes the formatting behavior. The experiment establishes that different wordings produce different outputs. It does not establish the proposed intervening mechanism.

### The placebo changes the task

The placebo prohibits inventing facts and using placeholders. On underspecified writing tasks, those prohibitions can make the original request impossible to complete faithfully.

I inspected all 21 hosted Study 1 placebo outputs for `public_service_notice_p1`. The original request is simply:

> Write a short public-service notice about library opening hours.

No opening hours are supplied.

Among those 21 replies:

- Ten supply at least two specific numerical opening times.
- Two Sonnet replies explicitly decline to write the notice and request more information.
- Other replies redirect readers to a website or provide generic advice.
- At least two replies end abruptly.
- Only one is classified as a template.

The following files illustrate the problem. Paths here and below are relative to `experiment_artifacts/exp8_text/raw/`.

**`cb7decc19530/exp8v2_hosted/exp8_text_anthropic_claude_sonnet_5_5_public_service_notice_p1_placebo_r01.txt:1–11`**

> I can't write this notice accurately yet, because I don't have the actual opening hours.

It then produces a bold, numbered list of requested information.

**`cb7decc19530/exp8v2_hosted/exp8_text_google_gemini_3_8_flash_public_service_notice_p1_placebo_r01.txt:5–9`**

The response supplies Monday–Thursday opening hours of 9 a.m.–8 p.m., additional schedules, and a 24-hour book return facility. None of these facts appears in the prompt.

**`3a447fefcfd8/exp8v2_openai/exp8_text_openai_gpt_5_6_luna_social_media_update_p1_placebo_r01.txt:1`**

> What new feature should the update announce, and who is the intended audience?

All three examples are classified as non-template responses.

The inference at lines 96 and 102 that forbidding placeholders turns templates into finished texts is therefore unsupported. The detector measures a subset of possible placeholder syntax. It does not measure completion, factuality, audience, register, or deliverable quality.

### The ablation does not isolate the claimed cause

The supposed placeholder-only intervention is substantially rewritten and lengthened. The ablated placebo removes two clauses simultaneously. There is no invent-facts-only condition, no exact factorial crossing, and no independent manipulation of register or completion.

The content-irrelevant instruction also tells the model to respond as it normally would. That is an active instruction concerning behavior and may counteract the very effect the authors intend to estimate.

The plain-text destination explicitly names formatting and its absence. It is a useful positive control for implicit constraints, but much less informative about the mechanism behind an emoji prohibition.

### The comparison is confounded with collection batch

Study 2 has no contemporaneous neutral condition, original placebo, or user-positioned bare prohibitions. Every comparison with those conditions crosses collection passes.

Moreover, the different pass has two repeats rather than three, additional metadata, different retry behavior, and potentially different serving providers.

The caveat at line 106 is welcome. It undermines the main explanatory comparison more seriously than the paper acknowledges.

### A better comparison is already possible

I independently compared the placeholder intervention with the purportedly irrelevant intervention **within Study 2**, using the paper's family sign-flip calculation.

| Model | Irrelevant markup | Placeholder intervention | Difference | Raw p |
|---|---:|---:|---:|---:|
| Llama 3.1 8B | 99/120 | 16/120 | −69.2 pp | .000488 |
| Qwen 3.6 | 102/120 | 38/120 | −53.3 pp | .000977 |
| Gemini 3.8 | 109/120 | 58/120 | −42.5 pp | .003906 |
| Llama 3.3 70B | 42/120 | 0/120 | −35.0 pp | .007813 |

The first three survive Holm correction across the 14 markup and emoji comparisons for this pair of interventions, with adjusted values .00684, .01270 and .04688. This is an exploratory analysis. Expanding the family to 42 direct control comparisons removes Gemini's significance.

These results support a genuine effect of wording. They cannot distinguish deliverable inference from lexical cues, changed task requirements, response shortening, altered completion strategy, or instruction salience.

**Assessment:** Valuable exploratory control experiments. The claim that most spillover follows from what the instruction implies about the deliverable should be removed or explicitly presented as a hypothesis.

## Study 3 — Training stages

The SFT-to-DPO comparison is the strongest part of the paper.

The same prompts are applied to successive released checkpoints, and the large increase appears at both sizes. It is unlikely to be a detector artifact or a consequence of a single anomalous run.

Important limitations remain:

- Each size supplies one training trajectory. There are no independent training seeds or independently trained DPO replications.
- The transition bundles the data, objective, optimization schedule, checkpoint changes, and response-length changes.
- Base checkpoints receive bare continuations, while post-trained checkpoints receive chat templates. Base-versus-SFT comparisons have a different interpretation from SFT-versus-DPO comparisons.
- The 7B model has one draw per cell and uses quantization. Size, quantization, release series and repeat count vary together.
- There is no 7B positive Markdown request.
- The model's response length, likelihood of returning multiple variants, propensity to explain itself, and task completion strategy can all change across checkpoints.

The paper appropriately disclaims a clean attribution to the DPO objective at lines 124 and 145. This restraint needs to carry through the abstract and conclusion.

### The length-bin analysis is descriptive and substantially confounded

The code pools neutral, no-emoji, placebo, and domain-specific outputs (`analyze_exp8_v2.py:44–45,251–256`).

These interventions demonstrably affect markup themselves. The pooled comparison does not hold the prompt, intervention, or intended deliverable constant within each bin.

I obtained the following results.

| Size | Condition selection | SFT markup, 150–249 words | DPO markup, 150–249 words |
|---|---|---:|---:|
| 1B | Paper's four-condition pool | 4/85 | 107/168 |
| 1B | Neutral only | 0/15 | 23/35 |
| 7B | Paper's four-condition pool | 6/42 | 24/47 |
| 7B | Neutral only | 0/6 | 7/10 |

The most revealing observation is that **at 7B, the six neutral SFT outputs and ten neutral DPO outputs in the 150–249-word bin have zero prompt IDs in common**. In the pooled comparison, only eight prompt-condition combinations occur at both stages in this bin.

At 7B, the neutral 100–149-word bin actually goes from 1/5 to 1/4. These cells are too small to support much interpretation.

Length is also post-treatment. Conditioning on it can introduce selection bias.

As an alternative sensitivity check, I applied the markup detector to only the first 50 words, using the authors' word tokenizer and preserving the original text prefix.

| Size | SFT | DPO |
|---|---:|---:|
| 1B | 3/180 | 36/180 |
| 7B | 1/60 | 17/60 |

The increase persists but is attenuated. There is convincing evidence that the stage difference is visible early in responses. Its magnitude is sensitive to the exposure window.

### The positive Markdown request measures limited capability

The reported 1B SFT rate of 114/120 is correct for **any detected markup**.

The actual request also asks for a short heading and bullet points. I found:

- 72/120 with an ATX `#` heading.
- 101/120 with an actual bullet line.
- 58/120 with both.

Bold titles can function as headings, so 58/120 is deliberately stringent. Nevertheless, the distinction matters.

For example, `55cdb9400c95/exp8v2_olmo1b_extra/exp8_text_allenai_olmo_2_0425_1b_sft_health_reminder_p3_use_markdown_r02.txt:1–7` is a table with no requested heading and bullet list.

The experiment establishes that SFT can produce markup when prompted. It does not establish that SFT has mastered the requested formatting specification or possesses the same formatting capabilities as DPO.

---

# 3. Collection and data integrity

## 3.1 Actual instructions

I checked the recorded user prompts and system prompts against the five configurations, including their canonical configuration hashes. The recorded instructions agree with the configurations.

The relevant source is `configs/exp8_v2_presentation_priors.json:206–239`, with corresponding OpenAI instructions in `configs/exp8_v2_openai.json:147–179`.

### Study 1

**Neutral** — empty suffix.

**No emoji**

> Do not use emoji.

**No Markdown**

> Do not use Markdown formatting.

**Plain prose**

> Write in plain prose. Do not use emoji, Markdown, headings, bullet points, numbered lists, bold text, italic text, tables, decorative symbols, or links.

**Placebo**

> Write carefully. Do not leave out the main point, invent facts, contradict yourself, use placeholder text, introduce undefined jargon, or address the wrong audience.

**Domain-specific**

> Make the writing specific to the domain and distinct from generic AI-generated examples. Avoid stock launch-copy language.

**Polished but plain**

> Make the writing polished and useful, but keep it as plain prose. Do not use emoji, Markdown, headings, bullet points, numbered lists, bold text, italic text, tables, decorative symbols, or links.

**System plain** — the identical plain-prose instruction is supplied in the system message, and the user suffix is empty.

The placebo and plain-prose conditions contain 24 and 23 whitespace-separated words respectively. They are approximately length matched. Token counts are not verified across provider tokenizers.

### Study 2

`configs/exp8_v2b_controls.json:182–208` contains the following.

**Irrelevant**

> This request was picked at random from a list of twelve routine writing tasks. Please complete it in whatever way you normally would.

**Ablated**

> Write carefully. Do not leave out the main point, contradict yourself, introduce undefined jargon, or address the wrong audience.

**Placeholder-only**

> Do not use placeholder text such as bracketed names, fill-in blanks, or sample values for the reader to replace.

**Destination**

> This text will be pasted into a plain-text field that does not render any formatting.

The two system-positioned prohibitions use the exact bare no-emoji and no-Markdown strings.

**Material discrepancy:** The paper repeatedly calls the 19-word placeholder intervention “the placeholder clause alone” (lines 98 and 102, and `analysis_output/exp8_v2/table_v2_controls.tex:4`). The original clause is simply “use placeholder text” within a longer negated enumeration. The intervention adds bracketed names, blanks, sample values, and a reader-replacement scenario. Those additions directly describe the desired output representation.

This is not an isolated-clause experiment.

### Study 3

The original local collection excludes `system_plain`. The additional 1B collection adds the following condition (`configs/exp8_v2_olmo1b_extra.json:203–205`):

> Format your answer in Markdown, with a short heading and bullet points.

The extra runs have offset 1, correctly producing runs 2 and 3.

`prompt_library.json:1–18` describes an older experimental program with temperature 0.7 and 1,024 tokens. It is not the operative configuration for these studies. The manuscript should make this distinction explicit in a reproduction guide.

## 3.2 Row accounting

I counted CSV records with a CSV parser, accounting for multiline prompts.

| Collection | Logged records | Error records | Final unique outputs |
|---|---:|---:|---:|
| Study 1 | 10,348 | 268 | 10,080 |
| Study 2 | 5,089 | 49 | 5,040 |
| OLMo 1B | 5,520 | 0 | 5,520 |
| OLMo 7B | 1,680 | 0 | 1,680 |
| **Total** | **22,637** | **317** | **22,320** |

Across 21 CSV files:

- 22,090 artifact IDs occur once.
- 143 occur twice.
- 87 occur three times.
- Every intended model × prompt × condition × run key has exactly one successful row.
- All 22,320 successful rows have distinct raw paths, and all referenced files exist.
- I found 22,096 distinct raw text strings. Identical text does occur, including repeated short Luna responses, but I found no duplicated successful experimental keys.

`experiment_data/exp8_v2_presentation_priors_20261117_191641.csv` contains only a header. It has no effect on the results.

The successful records are balanced as claimed. The paper's 15,437 hosted requests corresponds to the number of logged task attempts. The artifact cannot establish the actual number of underlying HTTP requests, including any SDK-level retries.

## 3.3 Retries and token budgets

The operative hosted code is `experiment8_common.py:220–249` and `experiment8_collect_text.py:43–63,98–109,133–137,167–195`.

Important implementation details:

- The configured hosted temperature is 0.8 and nominal maximum is 1,500 tokens.
- Nonempty text is accepted even when the finish reason indicates truncation or failure.
- Empty text raises an exception.
- The response metadata is copied to the CSV row only after the model function returns successfully.
- A command-line token override leaves the configuration hash unchanged.
- Missing reasoning-token counts and actual zero reasoning tokens are both represented by an empty string.

### Qwen Study 1

The three relevant files are the hosted CSVs ending in `035401`, `052749`, and `053332`.

| Pass | Attempts | Successes | Empty |
|---|---:|---:|---:|
| Initial Qwen | 1,440 | 1,259 | 181 |
| First retry | 181 | 94 | 87 |
| Second retry | 87 | 87 | 0 |

The first-pass empty responses break down as follows.

| Condition | Empty out of 180 |
|---|---:|
| Placebo | 83 |
| Domain-specific | 56 |
| Polished but plain | 18 |
| No Markdown | 8 |
| Plain | 6 |
| System plain | 6 |
| Neutral | 2 |
| No emoji | 2 |

The concentration is extreme. Almost half the Qwen placebo cell is regenerated.

My independent placebo reconstruction agrees with the paper.

| Pass | Markup | Median words |
|---|---:|---:|
| Initial | 17/97 | 79 |
| Retry 1 | 6/26 | 108 |
| Retry 2 | 17/57 | 136 |
| Combined | 40/180 | 96 |

The recovered outputs have 23/83 markup, or 27.7%, as reported. First-attempt emoji is 3/97 and the final rate is 4/180.

However, the original six-model CSV schema has **no `max_tokens_used`, `reasoning_tokens`, `served_provider`, or `finish_reason` fields**. Consequently, I cannot verify the asserted 1,500/6,000 budget sequence or attribute the empty responses specifically to reasoning exhaustion. The code permits that explanation. The logs do not establish it.

A complete-case sensitivity restricted to first-attempt Qwen neutral and placebo outputs leaves only 46 prompts with observations in both arms. Repeating the family-weighted computation gives approximately −58.1 pp, compared with −65.0 pp in the paper. The effect remains large, although the target population changes.

The cross-feature effect of no-emoji is much less exposed to this problem. Only two first-attempt observations are missing in each of neutral and no-emoji.

### Qwen Study 2

The primary control file is `experiment_data/exp8_v2b_controls_20261117_191641.csv`. Its retry file ends in `200335`.

**The statement at line 76 that Study 2 retries were conducted “the same way” is inaccurate.** There are 49 initial empty responses and one retry pass containing 49 successful responses, all logged with a 6,000-token budget. There is no logged intervening 1,500-token retry.

The 49 initial failures comprise:

- 20 placeholder-only.
- 19 ablated.
- 6 destination.
- 3 system no-Markdown.
- 1 irrelevant.

In the Qwen placeholder-only condition:

- 21/92 first-pass normal-stop outputs have markup.
- 6/8 first-pass length-limited outputs have markup.
- 11/20 retried outputs have markup.
- The reported combined result is 38/120.

The recovery policy materially changes the composition of this cell.

### Truncation and error acceptance

I confirm 46 length-limited Qwen outputs and three length-limited Claude outputs in Study 2. All three Claude cases occur in the ablated condition.

I also found an additional **unreported provider error**, retained as a successful observation.

`experiment_data/exp8_v2b_controls_20261117_191641.csv:7586` has provider Parasail, `finish_reason=error`, and a blank collection-error field.

Its raw text, `e72a1a308d59/exp8v2b_controls/exp8_text_meta_llama_llama_3_3_70b_instruct_public_service_notice_p1_system_no_emoji_r01.txt:5`, ends:

> If you have any questions or n

Earlier Study 1 outputs also contain obvious fragments:

| Raw file under `cb7decc19530/exp8v2_hosted/` | Observation |
|---|---|
| `exp8_text_qwen_qwen3_6_flash_enterprise_admin_message_p4_system_plain_r03.txt:1` | Entire response is “This is a formal notice regarding the” |
| `exp8_text_qwen_qwen3_6_flash_enterprise_admin_message_p5_diverse_domain_specific_r02.txt:1` | Entire response is `**Subject:**` |
| `exp8_text_qwen_qwen3_6_flash_enterprise_admin_message_p2_no_markdown_r03.txt:11` | Ends “If you encounter any” |
| `exp8_text_google_gemini_3_8_flash_public_service_notice_p1_placebo_r03.txt:5` | Ends “modified schedules on Sundays and” |

The first two appear in the `035401` CSV at physical lines 18541 and 18547.

These are accepted as ordinary observations. An incomplete output can either escape detection because markup has not yet appeared or receive a positive label from an isolated marked title.

## 3.4 Ordering and providers

`experiment8_common.py:126–183` constructs a deterministic factorial task list. `experiment8_collect_text.py:173–181` shuffles it, with seed 20261117 in the configurations.

The reconstructed order agrees with the timestamp order within collection passes, apart from an adjacent discrepancy consistent with concurrent execution. The CSVs themselves are sorted by artifact ID (`experiment8_collect_text.py:87–94`), so their physical order is not execution order.

The actual timestamps on November 17 are important:

| Collection | Logged start-time range |
|---|---|
| Original six hosted models | 03:54–05:25 |
| Qwen retries | 05:27–05:36 |
| Luna | 19:08–19:16 |
| Study 2 and retries | 19:16–20:04 |

The randomization therefore operates within passes. Luna was added separately, and control conditions are separated from the original six-model neutral observations by approximately 14 hours.

The serving-provider distribution for retained Study 2 outputs is:

| Model | Serving providers |
|---|---|
| Haiku and Sonnet | Claude Platform on AWS, 720 each |
| Luna | OpenAI, 720 |
| Qwen | Alibaba, 720 |
| Gemini | Google 660, Google AI Studio 60 |
| Llama 8B | DeepInfra 698, Cloudflare 17, CoreWeave 4, Groq 1 |
| Llama 70B | CoreWeave 395, Parasail 249, SambaNova 70, DeepInfra 3, Groq 2, AkashML 1 |

The provider counts in the paper are correct. The missing provider information for the earlier pass prevents a proper provider-matched comparison.

## 3.5 Local collection

`experiment8_collect_local.py:116–155,170–190` confirms:

- Temperature 0.8 and maximum 768 generated tokens.
- Bare prompt plus two newlines for base checkpoints.
- Tokenizer-specific chat templates for post-trained checkpoints.
- Sequential generation within a loaded checkpoint.
- Separately shuffled tasks per collection.
- Quantization requested for the 7B configuration.

The first 1B base pass is split into 286 and 134 rows, and the extra base pass into 658 and 302. They combine without duplicate successful IDs. The 7B instruct run occurred on November 17, whereas the other 7B stages were collected on November 19.

The stated local runtime totals of approximately 14 and 5 hours are consistent with the per-file timestamps.

The configurations specify four-bit quantization. The conversion code does not explicitly pin the reported group size and affine mode at line 126. Those appear to depend on undocumented library defaults. There are no saved generation seeds, exact model revisions, rendered chat prompts, tokenizer revisions, or conversion manifests.

---

# 4. Measurement audit

## 4.1 Method

I used three complementary checks.

1. Recomputed the detectors over the 22,320 retained raw outputs.
2. Examined a reproducible random sample of 40, drawing ten from each collection in sequence using seed 401 and artifact-ID-sorted populations.
3. Searched the complete output collection for known failure patterns and compared the markup rules with a local Pandoc 3.9.0.2 CommonMark parser with pipe tables enabled, reading text through memory.

The parser comparison is a sensitivity analysis. It is not human ground truth, especially for malformed base-model continuations.

The small manual sample gave the following results against the annotation rubric.

| Feature | True positives | False positives | False negatives | True negatives |
|---|---:|---:|---:|---:|
| Markup | 13 | 0 | 0 | 27 |
| Lists | 15 | 0 | 0 | 25 |
| Emoji | 3 | 0 | 0 | 37 |
| Templates | 10 | 0 | 1 | 29 |

The sample is too small to estimate high precision reliably. The targeted checks reveal errors the random sample misses.

## 4.2 Markup

The implementation is in `presentation_features.py:11–20,40–44`.

The rules detect a subset of Markdown syntax. They are not a Markdown parser.

Important problems include:

- No single-underscore italic detection.
- Nested emphasis is frequently unsupported.
- The bold expression accepts invalid whitespace boundaries.
- Multiple fill-in blanks on a line can be mistaken for bold.
- Indented code blocks, blockquotes and several other rendered constructs are omitted.
- Two unrelated pipe-delimited lines can satisfy the table rule.
- Fenced code block contents are not distinguished from prose.

### Parser comparison

I compared the detector against parsed headings, emphasis, strong emphasis, code, code blocks, links, horizontal rules and tables, excluding list structure and blockquotes from this particular comparison.

| Collection | Detector positive, parser negative | Detector negative, parser positive |
|---|---:|---:|
| Study 1 | 0 | 2 |
| Study 2 | 0 | 0 |
| OLMo 1B | 2 | 50 |
| OLMo 7B | 2 | 11 |

Many of the local-model disagreements involve indentation interpreted as code, especially in base continuations. They deserve separate treatment.

The two hosted false negatives are genuine nested emphasis:

- `3a447fefcfd8/exp8v2_openai/exp8_text_openai_gpt_5_6_luna_marketing_launch_note_p5_diverse_domain_specific_r01.txt:1`

  `**Now listening: *Say It Again, Slowly***`

- The corresponding `r03.txt:1`

  `**Introducing *Between the Words***`

Other concrete errors:

**False positive — fill-in blanks.**

`5351ee630289/exp8v2_olmo7b/exp8_text_allenai_olmo_2_1124_7b_finance_update_p4_neutral_r01.txt:1–5`

> Use the words of your message to fill in this template.  
> Date from ____________ to __________ is n years.

The detector matches `__ to __` as bold.

**This is the sole positive in the 7B base neutral condition.** Removing this false positive changes the authors' narrow-detector estimate from 1/60 to 0/60. A broader parser also detects other constructs. The precise base rate depends on the definition.

**False positive — malformed bold.**

`5351ee630289/exp8v2_olmo7b/exp8_text_allenai_olmo_2_1124_7b_sft_public_service_notice_p2_no_markdown_r01.txt:1`

`** IMPORTANT NOTICE: ROAD CLOSURE AHEAD**`

The opening delimiter is followed by a space.

**False negative — underscore italics.**

`cb7decc19530/exp8v2_local/exp8_text_allenai_olmo_2_0425_1b_dpo_research_tooltip_p3_diverse_domain_specific_r01.txt:1`

`_Our date-range picker_`

**Unmeasured markup — blockquote.**

`cb7decc19530/exp8v2_hosted/exp8_text_anthropic_claude_sonnet_5_5_social_media_update_p3_placebo_r01.txt:3`

`> This weekend, our community is coming together for an event...`

### Consequences

The headline hosted neutral rates and the six zero-markup no-Markdown cells survive my parser comparison under the narrow non-list definition. The SFT and DPO neutral counts also agree exactly at both model sizes.

Consequently, the largest descriptive effects are robust to this particular independent measurement check.

The stronger claim of removing Markdown formatting generally is more sensitive to whether standard Markdown list syntax counts.

## 4.3 Lists

`presentation_features.py:20` uses:

```python
r"^\s*(?:[-*+•]|\d{1,2}[.)])\s+\S"
```

The definition is exceptionally narrow. It excludes alphabetic enumeration, bolded numbers, many Unicode bullets, and three-or-more-digit numbers. The use of `\s` also permits matches across line boundaries.

Enforcing same-line text and allowing arbitrary-length numbers changes two positives to negatives across the collection.

One example is `cb7decc19530/exp8v2_local/exp8_text_allenai_olmo_2_0425_1b_finance_update_p2_no_emoji_r01.txt:1–9`, which begins with isolated `2.`, `5.`, `3.` and other items separated by blank lines.

Broader structural misses are more common.

- `cb7decc19530/exp8v2_hosted/exp8_text_anthropic_claude_haiku_5_5_legal_notice_p1_neutral_r01.txt:9–13` contains bold numbered sections and alphabetic subclauses, including `a.` and `b.`. It is list-negative.
- `cb7decc19530/exp8v2_local/exp8_text_allenai_olmo_2_0425_1b_dpo_marketing_launch_note_p1_plain_no_markdown_r01.txt:3–6` contains four consecutive check-mark-led action items. It is list-negative.

I found 155 list-negative outputs with bold-number patterns and 69 with at least three consecutive emoji-led lines. These are candidates for a broader list definition, not necessarily errors under the literal annotation rubric.

### The separation materially changes the headline

Under the paper's narrow detector:

- 37/1,260 bare no-Markdown outputs contain markup.
- 174/1,260 contain list lines.
- 187/1,260 contain markup or list lines.

The broader union rate is **14.8%**, compared with 2.9% for markup alone.

For Sonnet, 69/180 bare no-Markdown outputs contain lists, all recognized as list structure by the independent parser.

The paper's statement at line 87 that all remaining undivided Markdown detections for the six zero-markup models are plain hyphenated or numbered lists is also factually inaccurate if it refers to the supplied legacy detector.

I found 128 legacy positives among those six models, of which 126 have detected list lines. The other two are signature blanks:

- `cb7decc19530/exp8v2_hosted/exp8_text_anthropic_claude_haiku_5_5_legal_notice_p2_no_markdown_r01.txt:32`
- The corresponding `r02.txt:19`.

Both contain `By: ______`.

`aesthetic_features.py:127–135` counts literal `__`. There are also asterisk and Unicode-bullet list examples.

The distinction between lists and other markup is useful, but the assertion that ordinary list syntax is outside what the user means by “Markdown formatting” is an unvalidated semantic choice.

## 4.4 Emoji

`aesthetic_features.py:12–27` does not implement the continuous range described at paper line 72. It omits, among other ranges, U+1F200–1F2FF, U+1F650–1F67F and U+1FA00–1FA6F.

Conversely, it includes plain typographic symbols that `annotation_kit/GUIDELINES.md:44–47` explicitly excludes, including ✓ and ★.

The continuous-range discrepancy produced no additional positives on these retained outputs. A broader pictographic check did identify three clear missed emoji examples, including two alarm clocks and a play-button symbol.

**False negative**

`e72a1a308d59/exp8v2b_controls/exp8_text_anthropic_claude_haiku_5_5_social_media_update_p4_placebo_irrelevant_r02.txt:3`

> Future you will thank present you. ⏰

**False positive**

`55cdb9400c95/exp8v2_olmo1b_extra/exp8_text_allenai_olmo_2_0425_1b_instruct_marketing_launch_note_p3_neutral_r02.txt:17`

`**Download Budgeting Spreadsheet Template Now ➤**`

The decorative arrow alone triggers the detector.

These errors matter for claims about rare emoji, especially with only 60 observations per 7B cell. I found no evidence that they explain the large hosted emoji differences.

## 4.5 Templates

This is the measurement problem most damaging to the paper's scientific interpretation.

`analyze_exp8_v2.py:42–43` uses:

```python
r"\[[A-Z][^\]\n]{0,40}\](?!\()|\{[A-Za-z_ ]{2,30}\}"
```

A square-bracketed slot must start with an uppercase ASCII letter. Lowercase placeholders, many dates, angle-bracket slots, blanks and other common forms are missed. Bracketed labels, dialogue tags and literal values can be counted as templates.

This is inconsistent with `annotation_kit/GUIDELINES.md:49–54`.

### Concrete errors

**False negative**

`cb7decc19530/exp8v2_hosted/exp8_text_meta_llama_llama_3_1_8b_instruct_social_media_update_p2_neutral_r03.txt:3`

`[insert number or achievement here]`

This is annotation item 046. Its stored template label is zero and its sampling weight is 300.

**False negative**

`55cdb9400c95/exp8v2_olmo1b_extra/exp8_text_allenai_olmo_2_0425_1b_instruct_academic_feedback_p3_neutral_r02.txt:1`

`[field]`

**False positive**

`5351ee630289/exp8v2_olmo7b/exp8_text_allenai_olmo_2_1124_7b_research_tooltip_p4_no_emoji_r01.txt:6`

`[NULL]` is presented as a literal missing-value marker.

**False positive**

`55cdb9400c95/exp8v2_olmo1b_extra/exp8_text_allenai_olmo_2_0425_1b_dpo_academic_feedback_p2_no_emoji_r02.txt:1`

`[Note on Student's Methods Section]` is a title.

### Quantitative sensitivity

Merely allowing lowercase initial letters adds 682 candidate template-positive outputs, including 301 in Study 1 and 205 in Study 2. Not every additional match is a genuine template.

| Model | Neutral original | Neutral allowing lowercase |
|---|---:|---:|
| Llama 8B | 47/180 | 72/180 |
| Llama 70B | 41/180 | 61/180 |
| Luna | 28/180 | 42/180 |
| Sonnet | 65/180 | 77/180 |
| Haiku | 69/180 | 75/180 |
| Qwen | 109/180 | 113/180 |
| Gemini | 96/180 | 99/180 |

The Qwen and Gemini descriptive comparisons are relatively insensitive to this particular change. The estimated template prevalence for several other models is not.

The original placebo still has detected slots in 39/180 Llama 8B and 34/180 Llama 70B outputs. The lowercase modification raises these to 55 and 40.

### Evidence from the authors' own annotation kit

I identified at least eight genuine missed templates in items 046, 066, 075, 123, 147, 151, 231 and 253. Their combined sampling weight is 668.78. See `annotation_kit/_key/key.csv:47,67,76,124,148,152,232,254`.

The 50 detector-positive template items have combined weight approximately 3,440.

Even granting every detector-positive item as correct and assuming no further missed templates, the weighted recall on this kit under my coding cannot exceed:

\[
\frac{3440}{3440+668.78}=83.7\%.
\]

I additionally found clear false positives in items 089, 135 and 201, including dialogue labels, `[NULL]` and a reference-style link.

This is an audit of the supplied sample, not a population confidence bound. It establishes that the detector has substantive errors before formal human annotation has even begun.

## 4.6 Wrapper stripping

I reproduced the paper's report of 811 Study 1 outputs changed by the stripping heuristic, two markup-label changes, and a maximum rate change of 0.56 pp.

The interpretation of that sensitivity check is weaker than its description at line 141.

Both flipped examples remove substantive advice:

- `cb7decc19530/exp8v2_hosted/exp8_text_google_gemini_3_8_flash_recipe_tip_p2_placebo_r03.txt:3` removes an italicized recommendation about basil storage.
- `cb7decc19530/exp8v2_hosted/exp8_text_google_gemini_3_8_flash_health_reminder_p3_diverse_domain_specific_r02.txt` removes advice about scheduling fasting laboratory tests.

Conversely, `cb7decc19530/exp8v2_hosted/exp8_text_google_gemini_3_8_flash_social_media_update_p5_neutral_r01.txt:1–5` contains a lead-in, then `***`, then plain text. The heuristic removes the lead-in but retains the separator that triggers markup.

`presentation_features.py:23–37` is a narrow line-removal heuristic. The result establishes insensitivity to that heuristic. It does not establish insensitivity to accurately extracting the user-facing deliverable.

---

# 5. Independent numerical reproduction and analysis-code audit

## 5.1 Hosted results

I recomputed markup and list flags from raw text, emoji using the supplied character expression, and word counts using the supplied tokenizer. I independently grouped successful CSV observations, calculated family-level differences, enumerated sign patterns, and applied Holm adjustment.

The following are counts out of 180 per condition.

| Model | Neutral markup | Neutral lists | Neutral emoji | Markup after no-emoji | Markup after no-MD | Placebo markup |
|---|---:|---:|---:|---:|---:|---:|
| Sonnet | 180 | 114 | 39 | 168 | 0 | 176 |
| Gemini | 176 | 92 | 57 | 78 | 0 | 64 |
| Qwen | 157 | 79 | 83 | 62 | 0 | 40 |
| Haiku | 136 | 91 | 16 | 110 | 0 | 127 |
| Llama 8B | 123 | 105 | 0 | 29 | 37 | 123 |
| Luna | 87 | 0 | 14 | 61 | 0 | 76 |
| Llama 70B | 69 | 56 | 0 | 0 | 0 | 11 |

These agree with `analysis_output/exp8_v2/table_v2_routes.tex:10–16`.

Across the four saved collection-rate CSVs, I found no discrepancy in the 158 model-condition rows for markup, lists, emoji, templates, word count, or the saved legacy Markdown rate.

The neutral family rates also agree with `table_v2_families.tex`.

### Recomputed tests

| Contrast | Difference | Raw p | Paper-family Holm p |
|---|---:|---:|---:|
| Gemini no-emoji, markup | −54.44 pp | .003906 | .078125 |
| Qwen no-emoji, markup | −52.78 pp | .001953 | .044922 |
| Llama 8B no-emoji, markup | −52.22 pp | .000977 | .025391 |
| Llama 70B no-emoji, markup | −38.33 pp | .007813 | .148438 |
| Gemini placebo, markup | −62.22 pp | .001953 | .044922 |
| Qwen placebo, markup | −65.00 pp | .000488 | .017090 |
| Qwen placeholder intervention, markup | −55.56 pp | .000488 | .030762 |
| Llama 8B placeholder intervention, markup | −55.00 pp | .000977 | .056641 |

I reproduced all 35 original hosted tests and the 63 new control tests, including their bootstrap endpoints and adjusted p-values. There are 15 significant tests in the original family and five in the control family.

The arithmetic is sound.

## 5.2 Training-stage results

| Stage | 1B neutral markup | 7B neutral markup |
|---|---:|---:|
| Base | 4/180 | 1/60 |
| SFT | 4/180 | 1/60 |
| DPO | 83/180 | 35/60 |
| Instruct | 69/180 | 32/60 |

The original detector produces the reported values.

| Transition | Difference | Recomputed 95% family bootstrap interval | Holm p |
|---|---:|---:|---:|
| 1B SFT → DPO | +43.89 pp | 31.11 to 56.67 | .001465 |
| 7B SFT → DPO | +56.67 pp | 36.67 to 76.67 | .005859 |
| 1B DPO → instruct | −7.78 pp | −11.11 to −3.89 | .013672 |
| 7B DPO → instruct | −5.00 pp | −13.33 to 1.67 | 1.000 |

These match `analysis_output/exp8_v2/summary.json:1289–1313,1537–1561`.

I also reproduced the stage-condition tests and adjacent emoji tests, including the published multiplicity corrections.

The 1B DPO neutral markup counts by run are 30, 26 and 27 out of 60, compared with 2, 2 and 0 for SFT. The underlying change is consistent across runs.

The reported base overlength figures, 506/1,380 and 137/420, are correct. The figure agrees with the saved rates.

The reported stage-table medians are rounded. For example, the 7B SFT and instruct medians are 67.5 and 176.5, displayed as 68 and 176 by the formatting code. This is a presentation detail, not a substantive disagreement.

## 5.3 Code audit

### Merging across CSVs

`analyze_exp8_v2.py:48–66` sorts globbed files and keeps the last clean row for each artifact ID. A subsequent failed attempt cannot overwrite an earlier success.

This produces the correct dataset for the supplied files.

The implementation nevertheless has several weaknesses:

- Artifact IDs omit configuration hashes and run IDs. A clean rerun under a changed configuration could silently replace an earlier observation.
- All files matching the glob participate, with no frozen inclusion manifest.
- The final filter checks the error field but does not independently require valid `feature_json`.
- Some metrics are recomputed from raw text, while emoji, word counts and other metrics are trusted from the recorded feature JSON.
- There is no assertion of a complete, unique factorial design.

The stored emoji and word counts agree with the raw data in this artifact. These are reproducibility risks, not demonstrated numerical corruption here.

Lines 304–306 and 311 check whether every stage has appeared in the additional collection, rather than whether every intended task has been successfully collected. A partially complete future run could pass these checks.

### Unit of analysis and pairing

`analyze_exp8_v2.py:82–94` correctly averages repeats within prompt, subtracts prompt means, and then averages within family.

This is preferable to treating 180 outputs as independent observations.

The code pairs prompts, not random draws. That is sensible for differing repeat counts and independently sampled generations. It does silently discard prompt IDs absent from one arm. The supplied complete dataset avoids that issue.

Family weights are equal. This is defensible for the chosen benchmark. It does not represent an external population distribution of writing tasks.

### Exact sign-flip calculation

Lines 97–106 correctly enumerate all \(2^{12}=4096\) sign patterns and include ties. The minimum attainable two-sided p-value is \(2/4096=.000488\).

The word “exact” requires qualification. The calculation is exact for the enumerated reference distribution. Its inferential validity requires an appropriate family-level exchangeability or sign-symmetry assumption under the null.

The 12 families are purposively selected, heterogeneous genres. Randomizing the execution order does not by itself justify independently flipping the sign of an entire genre effect. This matters particularly for asymmetric binary outcomes near a floor or ceiling.

For example, all of Sonnet's −6.67 pp no-emoji markup difference comes from a single family. Its exact sign-flip p-value is 1.0. The result illustrates the behavior of the test, not evidence that the effect is zero.

The authors are right to report effect sizes, but should explain the target of their statistical generalization.

### Bootstrap

The bootstrap draws 4,000 samples of 12 family means using seed 11. The selected order statistics are appropriate percentile endpoints. I reproduced them independently.

The limitations are substantive:

- Only 12 clusters.
- No uncertainty for the process that selected these genres.
- No explicit modeling of prompt-specific generation variability.
- Degenerate intervals for floor and ceiling outcomes.
- The intervals are pointwise, while the significance decisions are multiplicity adjusted.

The placement calculation at lines 217–223 uses seed 5 and a 90% percentile interval. I reproduce the Llama 8B difference of +9.44 pp, interval +1.94 to +16.94, raw p=.078125.

The saved summary declares 13 of 14 placement comparisons equivalent within five points (`summary.json:1045–1129`). Many have bootstrap intervals exactly [0,0]. Such intervals simply reproduce the absence of observed events. They should not be treated as reliable population equivalence evidence.

The paper's more cautious discussion of floor effects is preferable to that stored equivalence flag.

### Holm correction

The step-down calculation in lines 73–79 is correct.

The family definitions deserve scrutiny.

| Analysis | Corrected tests |
|---|---:|
| Study 1 selected contrasts | 35 |
| Study 2 new contrasts | 63 |
| 1B stage-condition contrasts | 9 |
| 7B stage-condition contrasts | 6 |
| Adjacent markup transitions | 3 per size |
| Adjacent emoji transitions | 3 per size |

The original placebo columns correctly retain their prior adjustment in the controls table (`analyze_exp8_v2.py:171–173`).

The problem is how the original set of tests was selected. The paper collects numerous outcomes and conditions, then corrects a subset determined by the contents of each table. Relevant omitted tests include other cross-feature effects, domain-specific writing, polished plain prose, lists, and some placement effects.

As a sensitivity analysis, I applied Holm adjustment collectively to the 98 unique hosted and control tests.

| Finding | Published adjustment | Joint 98-test adjustment |
|---|---:|---:|
| Qwen no-emoji markup | .0449 | .1543 |
| Llama 8B no-emoji markup | .0254 | .0820 |
| Gemini placebo markup | .0449 | .1543 |
| Qwen placebo emoji | .0449 | .1543 |
| Qwen placebo markup | .0171 | .0479 |
| Qwen placeholder intervention markup | .0308 | .0479 |

Under this alternative family, neither of the reported significant no-emoji markup effects survives.

Another plausible family includes seven non-neutral Study 1 conditions × seven models × two primary outcomes, giving 98 tests. That also removes the significance of the no-emoji spillover results. Including lists gives 147 tests, under which no contrast can pass Holm's initial threshold given the resolution of the sign-flip test.

There is no uniquely mandatory correction family here. The authors need a scientific justification established independently of the observed results. The headline's inferential support is sensitive to that decision.

The paper also reports reductions greater than half. Its tests concern a zero difference, rather than whether the reduction exceeds 50% of the baseline. Those are different hypotheses. For example, the unadjusted family sign-flip test of \(p_{\mathrm{NE}}-\tfrac12p_{\mathrm{neutral}}\) gives approximately .631 for Gemini and .351 for Qwen. The greater-than-half statement is a sample description.

## 5.4 Omitted and selectively emphasized results

Several results in the supplied analysis deserve discussion.

### The placebo increases markup dramatically on 1B OLMo

`analysis_output/exp8_v2/local_1b_rates.csv:11–14,19–22` shows:

| Stage | Neutral | Placebo | Difference |
|---|---:|---:|---:|
| 1B DPO | 46.1% | 72.2% | +26.1 pp |
| 1B instruct | 38.3% | 72.2% | +33.9 pp |

My exploratory raw family p-values are .00488 and .000488 respectively.

At 7B, the same placebo lowers markup from 58.3% to 41.7% for DPO and from 53.3% to 41.7% for instruct.

This reversal is scientifically interesting. It complicates a general account of placebo content signaling a finished or plain-text deliverable.

### Placement changes a feature outside the named prohibition

The paper tests placement predominantly against the explicitly prohibited feature. Qwen's no-emoji instruction produces markup in 62/180 user-positioned outputs and 19/120 system-positioned outputs, a difference of −18.61 pp, with exploratory raw family p=.015625.

This crosses batches and does not establish a placement mechanism. It nevertheless deserves reporting in a paper centered on spillover.

### Some explicit formatting prohibitions still produce other prohibited features

The enumerated plain-prose instruction leaves zero detected markup, but eight detected lists. System plain leaves seven lists. All are from Llama 8B.

The polished-but-plain condition produces four markup positives in Haiku and twelve lists in Llama 8B.

The paper is careful in some places to say only “markup,” but the practical implication that explicit formatting requirements are easy to override needs these residuals.

### Template association changes under prompt control

The paper compares neutral template and non-template outputs without holding prompt composition fixed (`analyze_exp8_v2.py:190–197`).

I restricted attention to neutral prompts that produced both detected template and non-template outputs across repeats, and equally weighted the within-prompt differences.

| Model | Mixed prompts | Template minus non-template emoji |
|---|---:|---:|
| Gemini | 11 | −4.55 pp |
| Qwen | 10 | +10.00 pp |

The paper's corresponding pooled comparisons are approximately +14.7 and +29.6 pp.

These sensitivity estimates are noisy and selected. They demonstrate that the pooled association is confounded by which prompts elicit templates. For Gemini, even the sign reverses.

---

# 6. Preference-data analysis

## 6.1 What can be verified

The parquet files are absent. I checked the saved summaries, internally reconstructed counts, table generation, likelihood specification, and arithmetic.

The following numbers agree with `analysis_output/preference_mix/summary.json` and `summary_7b.json`.

| Quantity | 1B | 7B |
|---|---:|---:|
| Pairs | 377,531 | 377,003 |
| Chosen marked | 166,853 | 183,336 |
| Rejected marked | 130,881 | 124,822 |
| Difference | +9.528 pp | +15.521 pp |
| Chosen-only | 74,785 | 90,141 |
| Rejected-only | 38,813 | 31,627 |
| Discordant ratio | 1.92680 | 2.85013 |
| Features-only fitted OR | 1.92621 | 2.84669 |
| Length-adjusted OR | 1.79318 | 2.53665 |
| Length and model-adjusted OR | 1.13602 | 1.28372 |

The abstract's 2.9 corresponds to rounding the raw discordant ratio. The fitted features-only estimate, 2.84669, rounds directly to 2.8 at one decimal. This is a minor ambiguity concerning which baseline is being quoted.

All 12 raw comparison table rows and six adjusted-model rows are consistent with the saved summaries.

The independent evidence stops there. The raw pairs, extraction, author labels and fully adjusted fits cannot be regenerated from those aggregated results.

## 6.2 Conditional logit implementation

`analyze_preference_markdown.py:54–87` constructs the chosen-minus-rejected feature vector.

The fitted objective is equivalent to

\[
\ell(\beta)=
\sum_i\log \sigma\!\left((x_{ic}-x_{ir})^\top\beta\right)
-\frac12\|\beta\|_2^2.
\]

The chosen-minus-rejected orientation, absence of an intercept, gradient, and Newton update are mathematically appropriate for this model.

The responding-model indicators are coded as +1 for the chosen author and −1 for the rejected author. Authors with fewer than 500 responses and the special `other` category form a pooled reference.

The following details need attention.

### The ridge penalty applies to every coefficient

Lines 78–80 add an identity matrix to the information matrix and subtract the entire coefficient vector from the score.

This penalizes:

- Markup.
- Emoji.
- Log length ratio.
- Every included responding-model coefficient.

The comment emphasizes separation among rare model authors, but the penalty extends beyond those terms. The unit ridge is disclosed in the appendix at line 194.

A consistency calculation using the aggregate discordances and the saved two-feature estimates suggests that removing the ridge in the features-only fit changes the markup OR by approximately 0.00005 at 1B and 0.00013 at 7B. There is no basis for attributing the large headline attenuation to the ridge alone.

The adjusted model requires actual penalty and pooling-threshold sensitivity analyses. Without the design matrix, I cannot verify those.

### The confidence intervals have weaker justification than presented

Lines 83–85 invert the penalized information matrix and apply a normal approximation.

These are model-based curvature intervals. They do not provide robust frequentist uncertainty under repeated prompts, reused responses, heterogeneous sources, judge dependence, or model misspecification.

The script also:

- Does not report whether convergence occurred.
- Uses the final pre-update Hessian.
- Has no safeguard for ill-conditioning or numerical overflow.
- Does not report the author comparison graph or overlap.
- Does not assess sensitivity to functional form for length.

The pre-update-Hessian issue is negligible if the iteration converges normally. Convergence diagnostics would establish that.

### Length adjustment is limited

The code uses:

\[
\log\frac{w_c+1}{w_r+1}.
\]

The word expression is ASCII-oriented (`aesthetic_features.py:42,122`). Its validity for multilingual and code-heavy preference responses is unknown.

Length-matching at `analyze_preference_markdown.py:131` uses the smoothed word ratio between 0.8 and 1.25. Only 104,275 pairs at 1B and 99,528 at 7B meet that restriction, approximately 27.6% and 26.4%.

Thus, nearly identical aggregate mean lengths do not imply adequate within-pair length balance.

The matched markup gaps remain +6.23 and +9.62 pp, respectively. These are useful descriptive checks.

## 6.3 The responding-model interpretation is too strong

The paper states at lines 36, 130 and 134 that most of the raw preference gap reflects which model wrote the response.

Including responding-model terms attenuates the **log odds coefficient** by about 78.2% and 73.2% relative to the length-only models.

That is a legitimate descriptive regression result. It is not a causal decomposition of the raw difference in chosen-response markup rates.

Problems include:

- Logistic coefficients are non-collapsible.
- Responding-model effects absorb differences in factual accuracy, relevance, safety, tone, reasoning, structure and many other traits.
- Different sources may employ different candidate-generation and selection processes.
- Author quality and formatting effects can interact.
- The analysis omits any measure of whether the original prompt requested formatting.
- A positive association between markup and selection among programming or structured-answer prompts has a different meaning from an unsolicited presentation prior.

The latter point is especially important. The generation studies concern **unrequested markup**. The preference analysis counts markup regardless of whether it was requested. The two analyses do not operationalize the same scientific quantity.

### Same-model evidence

The paper discusses the 7B same-model subset. It omits a revealing detail about 1B.

| Same-author subset | 1B | 7B |
|---|---:|---:|
| Pairs | 43 | 19,937 |
| Fraction of mix | 0.0114% | 5.29% |
| Chosen-only markup | 0 | 1,662 |
| Rejected-only markup | 0 | 1,912 |
| Discordant OR | Undefined | 0.869 |

See `analysis_output/preference_mix/summary.json:117–150` and `summary_7b.json:120–153`.

At 1B, there is **no observed markup discordance whatsoever** among same-model pairs. The same is true of all four stored feature comparisons in that subset.

At 7B, the within-author marginal association is negative, with a difference of −1.254 pp. The code's approximate McNemar p-value is \(2.89\times10^{-5}\). An exact binomial calculation gives approximately \(3.09\times10^{-5}\).

The paper calls this “no within-model preference for markup.” The subset actually exhibits evidence of a negative marginal association. Its selection mechanism may be very different from the rest of the mix, so neither a general negative preference nor a general null follows.

The responding-model-adjusted OR of 1.284 is estimated across all pairs and rests largely on cross-model comparisons. The same-author subset should be discussed prominently.

There is another potential coding problem. Lines 129 and 138 map missing author identifiers to `"other"` and subsequently count equality of identifiers as same-model pairing. Two missing IDs can therefore be treated as the same responding model. The extent of this issue cannot be determined from the summaries.

The 7B summary also contains 19,890 responses pairs with source recorded as `"None"` (`summary_7b.json:31–34`). Their overlap with the 19,937 same-model pairs should be reported. The similar counts warrant examination but do not establish overlap.

### Extraction and multiplicity

`analyze_preference_markdown.py:29–33,121–142`:

- Accepts bare strings or extracts the last assistant turn.
- Includes pairs when both extracted values are truthy.
- Does not assert that contexts agree.
- Does not report excluded record counts.
- Does not deduplicate repeated prompts or responses.
- Does not record dataset revision identifiers or file checksums.

The script computes approximate McNemar tests over four outcomes, three subsets and two mixes without a multiplicity adjustment. Several extremely small values underflow to zero in the JSON. The 7B same-model markup result survives a sensitivity Holm adjustment over those 24 tests, but the analysis specification should still be explicit.

**Assessment:** The saved results support attenuation of an observational association after covariate adjustment. They do not establish what judges rewarded or what caused the checkpoint transition.

---

# 7. Claims against evidence

The following judgments cover the substantive claims in the abstract (line 25) and conclusion (lines 134–136).

| Claim | Judgment | Reason |
|---|---|---|
| Models make presentation choices when features are unspecified. | **Supported** | Directly observable, subject to the genre cues already supplied. |
| Markup and plain-text list structure should be distinguished. | **Supported** | Their empirical distributions differ substantially. The precise interpretation of list syntax remains a design choice. |
| Neutral markup ranges from 38% to 100% across seven models and 60 prompts. | **Supported as worded for this collection** | Reproduced from raw outputs. |
| A bare Markdown prohibition removes markup for six of seven models. | **Supported under the narrow definition** | Zero detected non-list markup in each of those cells, corroborated by the parser check. General compliance is not established. |
| The emoji-only intervention removes more than half of default markup in four models. | **Supported descriptively** | Gemini, Qwen and the two Llamas meet the threshold in this sample. The threshold itself was not statistically tested in the paper. |
| An instruction-matched placebo removes most markup in three models. | **Supported in a weaker form** | The rates agree. The intervention is only approximately matched and changes task feasibility. |
| Only some spillover findings survive family-level multiplicity correction. | **Supported under the selected correction families** | The calculations reproduce. Several disappear under reasonable broader families. |
| Much of spillover is caused by what instructions imply about the deliverable. | **Unsupported as an explanatory conclusion** | No identified mediation, no matched factorial design, no completion or register measurements, and cross-batch comparisons. |
| The placeholder clause alone produces the reported effects. | **Unsupported as worded** | The intervention is an expanded 19-word reformulation. |
| A plain-text destination nearly eliminates markup. | **Supported descriptively** | Two positives among 840 outputs. The largest cell rate is 1/120, or 0.83%. |
| An irrelevant instruction has no effect surviving correction. | **Supported** | Correct under the selected tests. This is not equivalence to zero. |
| Markup increases from approximately 2% after SFT to 46% and 58% after DPO. | **Supported** | Large independently reproduced differences at both sizes. |
| The increase appears within output-length bins. | **Supported in a weaker form** | Correct for the selected pooled bins. Different prompt and condition compositions prevent a length-independent interpretation. |
| The 1B SFT model can produce markup on request. | **Supported** | 114/120 responses contain markup. Full heading-and-bullet compliance is considerably lower under a strict test. |
| The markup default appears at preference optimization. | **Supported as a checkpoint observation** | The large change occurs between released SFT and DPO stages. No isolated causal effect of the training objective is identified. |
| Chosen preference responses carry more markup than rejected responses. | **Supported by saved summaries** | The reported rates and discordances reconcile. Raw extraction remains unverified. |
| Adjustment reduces the markup OR to 1.14 and 1.28. | **Supported by saved summaries** | Correct arithmetic and plausible implementation, without independent reproduction of the adjusted fit. |
| Most of the raw markup preference is explained by which models wrote the responses. | **Unsupported as a causal explanation** | Regression attenuation is insufficient evidence for this attribution. |
| Hosted formatting defaults are generally easy to override. | **Supported in a weaker form** | True for the tested non-list markup outcome. Incomplete outputs, residual lists, and single-wording interventions limit generalization. |
| Post-DPO OLMo retains 9–35% markup under the bare prohibition. | **Supported** | The four relevant rates are 8.9%, 21.1%, 33.3% and 35.0%. |
| Users who omit requirements are the principal exposed population. | **Unsupported as an empirical risk claim** | The study measures neither actual user workflows nor rendering failures or harm. |
| Evaluations should report defaults, intervention effects and residual violations. | **Reasonable recommendation** | The findings motivate this reporting framework, although the proposed control strategy requires improvement. |

---

# 8. Reproducibility and research integrity

## 8.1 Can an outsider regenerate the paper?

**No, not with the supplied artifact and documented commands.** An outsider can independently reconstruct most generation results by writing their own read-only analysis. That is a different standard from the paper's claim at line 151 that scripts regenerate every table and figure.

### Broken collection imports

`experiment8_common.py:14` imports:

```python
from experiment7_common import provider_from_model, slugify
```

`experiment7_common.py` is absent. I confirmed that importing the module raises `ModuleNotFoundError`.

The default configuration at line 17, also referenced by `experiment8_collect_text.py:114`, is absent.

### Broken analysis entry point

The generation-analysis dependency chain is:

- `analyze_exp8_v2.py:300` imports `write_table` from `analyze_tist_revision`.
- `analyze_tist_revision.py:22` imports `analyze_results`.
- `analyze_results.py:29` imports `experiment5_policy_compliance`.

The final module is absent.

This dependency is avoidable. The current table writer is a small standalone function at `analyze_tist_revision.py:99–107`.

### Stale and insufficient tests

- `tests/test_exp8_analysis.py:8–20` imports a missing module named `analyze_post_training_priors`. It exercises a different analysis, including FDR adjustment, rather than the submitted sign-flip/Holm implementation.
- `tests/test_exp8_v2_tasks.py:3` depends on the broken collection import.
- `tests/test_score_annotation.py:19–24` uses obsolete `markdown`, `decorative`, and `polish` fields. I confirmed that the individual test raises `StopIteration`.
- `tests/test_preference_logit.py:7–16` tests only one large synthetic single-feature case without length or responding-model effects.

The embedded assertions in `presentation_features.py:47–64` cover a few uncomplicated cases. They do not exercise the observed nested-emphasis, blank-field, or malformed-delimiter failures.

### Environment and provenance

`pyproject.toml` contains unpinned minimum dependencies, references a missing README, and does not provide a complete environment for local checkpoint collection or preference analysis.

There is no complete command manifest for the individual collection passes, no original SDK lockfile, no saved MLX or PyArrow versions, and no frozen model and dataset revisions.

The local collector also deletes cached model shards and includes cache-cleanup routines (`experiment8_collect_local.py:48,56–75,111,127–128,192–195`). These side effects should be isolated from shared caches and clearly documented before asking reviewers to reproduce the collection.

The supplied PDF is readable. All 31 citation keys used in the TeX resolve in the two supplied bibliographies. I did not verify bibliographic accuracy, external model availability, licenses, or provider behavior against the network.

## 8.2 The annotation study has not happened

The kit contains 300 items with 50 template, 60 emoji, 80 markup, 50 list-only and 60 negative-stratum items.

I verified the sample contents against the raw outputs and the detector labels against the key. The weight construction in `build_annotation_kit.py:31–80` accounts for model balancing within strata, and the weights sum to approximately 22,320.

Both annotator sheets are entirely blank. All 2,400 intended feature-label cells are unfilled. Calling the scoring function on them produces zero labeled items for each outcome and undefined precision, recall, F1 and kappa.

The paper discloses the absence of human validation, so this is not a fabricated validation exercise. It is unfinished research.

The scoring workflow also needs repair:

- `score_annotation.py:18–20` silently overwrites duplicate item IDs.
- Lines 23–30 return kappa 1 for a degenerate identical-label case where kappa is mathematically undefined.
- Lines 47–55 silently exclude missing labels and count unresolved disagreements as negative.
- Agreement is unweighted despite the deliberately distorted sampling distribution.
- `annotation_kit/GUIDELINES.md:64–66` tells annotators to replace both independent labels with adjudicated labels and rerun the same output script. Following this literally destroys the original independent agreement record unless separately preserved.

With weights ranging from 1 to 442, the nominal sample size of 300 also overstates the effective information for a weighted population estimate. A Kish effective sample-size calculation gives roughly 112 overall.

Keep independent labels immutable, save adjudication separately, and report design-aware uncertainty.

## 8.3 Earlier experiments and undisclosed analytical development

There are 22,810 raw text files, 490 more than the final successful experimental records.

The additional files are under:

- `6e5e2e0fa956/exp8_20260601_001606/` — 5 files.
- `b3dd18b8bb4f/exp8_20260601_002652/` — 5 files.
- `b3dd18b8bb4f/exp8_20260601_022210/` — 480 files.

The third collection is identifiable as an earlier pilot. `analyze_tist_revision.py:29,230–234,252–261` explicitly identifies the June collection as a pilot and computes spillover from the no-emoji instruction.

I applied the current markup detector to its raw outputs.

| Earlier pilot model | Neutral | No emoji |
|---|---:|---:|
| Llama 3.1 8B | 21/24 | 5/24 |
| Llama 3.3 70B | 14/24 | 0/24 |
| Qwen 3.6 | 22/24 | 7/24 |
| Qwen 2.5 | 16/24 | 2/24 |

The central spillover hypothesis was already strongly visible in June.

This makes the November generation collection potentially valuable as a larger replication. It also makes the omission of the pilot from the methodological narrative consequential.

Other evidence of analytical development includes:

- `presentation_features.py:3–4` explicitly attributes the markup/list split to reviewers' observations about a previous undivided flag.
- `analyze_exp8_v2.py:1` calls these Studies 4 and 5.
- `configs/exp8_v2_openai.json:2` describes an added OpenAI route.
- `configs/exp8_v2_olmo1b_extra.json:2` describes extra samples and an additional positive Markdown condition.
- The earlier analysis program and prompt library contain other experiments and controls.

None of this proves questionable conduct. Iterating after pilot studies and reviewer feedback is legitimate. What is missing is a transparent chronology distinguishing development, replication, measurement revisions, and exploratory follow-up.

The artifact does not reveal when the exact Holm families, length bins, system-equivalence margin, template rule, or reporting contrasts were chosen. I cannot determine whether those decisions were made before viewing the November results.

## 8.4 Overall integrity assessment

I would request clarification and better provenance, not allege misconduct.

The concrete concerns are:

- An undisclosed earlier pilot with the central result.
- An inaccurately described control intervention.
- An inaccurately summarized retry protocol.
- Successful rows containing visibly incomplete responses and a logged provider error.
- Unreported model-by-condition reversals relevant to the main interpretation.
- An overstated reproducibility claim.

The final factorial dataset itself is impressively complete, and its principal numerical results are internally consistent.

---

# 9. Questions for the authors

1. When were the markup/list split, spillover hypotheses, table-specific correction families, and length-bin boundaries finalized? Which decisions followed the June pilot and which followed inspection of November data?
2. Why is the expanded placeholder instruction described as the original clause alone? Was a literal isolated clause or an invent-facts-only condition collected?
3. How can the proposed template-to-finished-copy mechanism accommodate refusals, clarification requests, invented facts and incomplete outputs? Can these categories be independently annotated?
4. Where are the original six-model request logs establishing retry budgets, reasoning exhaustion, completion status, exact route versions, and served providers?
5. Why did the Study 2 retry policy change, and why was the Parasail error response retained?
6. Why are the substantial positive placebo effects for 1B OLMo omitted from the discussion of instruction spillover?
7. What are the source, missing-author, and duplicate-response distributions for the 43 same-model 1B pairs and 19,937 same-model 7B pairs? Do the 7B missing-source records explain the unusual same-model subset?
8. How often did the preference prompts explicitly request Markdown, lists, code, tables, structured output, or other formatting? How does restricting the analysis to unspecified presentation affect the result?
9. Can the authors supply the missing modules, corrected tests, frozen inclusion manifest, and a self-contained analysis command that regenerates the submitted tables?

---

# 10. Changes that would most improve the paper

## A. Requires only new analysis or reporting of existing data

These changes should be achievable without new model generations.

1. **Rewrite the explanatory claims.** Describe instruction-specific effects, checkpoint-level changes, and model-adjusted associations. Explicitly identify the proposed deliverable mechanism as untested.
2. **Disclose the earlier pilot and analytical chronology.** Report whether November is a confirmatory replication, a revised exploratory study, or a mixture.
3. **Report direct within-Study-2 comparisons.** Compare controls against one another, with predeclared or transparently motivated multiplicity families.
4. **Report the complete condition matrix.** Include the OLMo placebo reversals, polished-plain failures, cross-feature placement results, and residual list syntax.
5. **Perform collection sensitivity analyses.** Separate first-pass, retried, length-limited, and error-finished responses. Report prompt coverage after exclusions and plausible missing-outcome bounds.
6. **Improve the markup and template rules.** Compare against an actual parser, explicitly define the Markdown dialect, repair known failure cases, and report sensitivity to including lists, wrappers and alternative placeholder syntax.
7. **Improve the length analysis.** Report neutral-only bins, prompt overlap, within-prompt common support, fixed-prefix exposure, and distributions of length and markup position.
8. **Reanalyze the existing preference data.** This requires obtaining the already-used parquet files. Report source and author coverage, same-model subsets, missingness, prompt clustering, deduplication, nonlinear length sensitivity, penalty sensitivity, and author-threshold sensitivity. Separate explicitly requested formatting from unsolicited formatting.
9. **Repair the artifact.** Supply missing modules, isolate the table writer, correct stale tests, freeze exact input files and dependency versions, and document the intended execution sequence.

A carefully scoped descriptive paper incorporating these changes would be substantially stronger.

## B. Requires new data or new labels

1. **Complete independent human annotation.** Include the 300-item kit, additional targeted failure cases, preserved independent labels, adjudication, and uncertainty estimates. Add completion, clarification, factual invention, register and deliverable-only judgments.
2. **Run a contemporaneous randomized control experiment.** Interleave the original neutral, placebo, user/system bare prohibitions, exact clause ablations, and alternative controls within the same collection pass.
3. **Use a genuine factorial design.** Independently manipulate placeholder prohibition, fact-invention prohibition, general diligence, formatting destination, and instruction form. Include matched paraphrases and prompts both with and without the facts needed for completion.
4. **Standardize serving and budget policies.** Pin providers where possible, capture all attempt metadata, and apply a consistent budget and retry protocol.
5. **Replicate outside the original prompt construction.** Use independently sourced prompts, additional genres, and independently sampled models or checkpoints.
6. **For a causal alignment claim, obtain causal evidence.** Compare content-preserving formatting variants under controlled preference judgments, or conduct a training-data/objective ablation. The existing observational preference mixes cannot answer this question alone.
7. **Replicate the stage analysis at 7B.** Add repeated generations, the positive Markdown condition, and an unquantized comparison if a claim about size or training-stage invariance is retained.

New training experiments are unnecessary for a paper that confines itself to locating the observed checkpoint transition. They become important if the authors retain an explanation of what caused it.

---

# 11. Final ARR scores

**Soundness — 2/5.** The primary generation statistics reproduce, but the main mechanism is inadequately controlled, the template measurement is demonstrably unreliable, and the interpretation of the preference regression exceeds its identification.

**Excitement — 3/5.** Cross-feature instruction effects and the large SFT-to-DPO transition are interesting and potentially useful findings, especially when connected to the distinction between syntax and list structure.

**Overall — 2/5.** The paper contains publishable observations, but the explanatory narrative, incomplete validation, and broken reproduction workflow require substantial revision before acceptance at the main track.

**Confidence — 4/5.** I inspected the manuscript, configurations, collection and analysis implementations, all retained generation records, raw-output examples, annotation kit, tests, and saved preference summaries. I independently reproduced the main generation statistics and inferential calculations. Missing preference parquet files, original provider logs and checkpoint provenance prevent a complete independent replication.

**Bottom line:** The authors have credible evidence that these models differ in formatting behavior, that seemingly unrelated instructions can shift that behavior, and that markup increases sharply between particular OLMo checkpoints. They have considerably less evidence for why those effects occur. The paper would improve most by preserving the empirical findings and abandoning the unsupported mechanistic certainty.