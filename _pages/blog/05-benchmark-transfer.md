---
layout: "research-note"
title: "Can a benchmark tell me how much a bilingual support desk will leak?"
permalink: "/blog/benchmark-transfer/"
author_profile: true
read_time: true
reading_words: 1663
published: false
part: 5
note_date: "18 December 2026"
scope: "Methods draft. The comparison below uses hypothetical counts. Transfer from IndoPII-Bench has not been measured."
excerpt: "A worked example shows how the mix of names and phone numbers can reverse a comparison."
---

A support manager sees a redaction system leak 9% of personal details on a benchmark and 20% on bilingual messages. She asks a reasonable question: “Are our customers taking an extra eleven points of risk because they use Javanese?”

I made up both numbers. In the example below, the gap shrinks from eleven percentage points to four when we compare two versions of the same messages. And the benchmark has a slightly **higher** leakage rate once the two tests have the same mix of personal details.

The key is to ask what went into each hundred.

## A hundred names and numbers

Imagine a detector that hides personally identifiable information (PII) before a support conversation reaches an analyst. An occurrence counts as leaked if any letter or digit in it remains visible. We run the same detector, with its settings frozen, on three collections:

- **B** contains informal Indonesian messages.
- **C** contains the same messages rewritten to mix Indonesian and Javanese. The same personal details appear in both versions.
- **D** is an independent benchmark. Its documents have no individual partners in B or C.

For this exercise, every message has the same genre and register. The only difference in the mix we need to account for is the proportion of names and phone numbers. Each cell gives leaked occurrences divided by all occurrences of that type.

| Type | D · Benchmark | B · Informal Indonesian | C · Mixed messages |
|---|---:|---:|---:|
| Name | 5/20 = 25% | 16/80 = 20% | 20/80 = 25% |
| Phone | 4/80 = 5% | 0/20 = 0% | 0/20 = 0% |
| All occurrences | **9/100 = 9%** | **16/100 = 16%** | **20/100 = 20%** |

Look at D and C one row at a time. The detector leaks a quarter of the names in both. It leaks fewer phone numbers in C. Yet C has more than twice the overall leakage.

The benchmark gives the detector eighty chances to handle phone numbers, the easier task in this example. The support messages give it eighty chances to handle names. Averaging over each collection separately folds the prevalence of each type into the score.

The manager should still care about the 20% observed in the fictional support sample. Reweighting the benchmark cannot make a single one of those exposed names disappear. It can change what we conclude about why the two scores differ.

## Give the benchmark the support desk's mix

I would use B as the reference mix. Among the matched messages, 80% of occurrences are names and 20% are phone numbers. What rate would D have at those proportions if its leakage rate for each type stayed the same?

```text
D at the B mix = 0.80 × 25% + 0.20 × 5% = 21%
B at the B mix = 0.80 × 20% + 0.20 × 0% = 16%
C at the B mix = 0.80 × 25% + 0.20 × 0% = 20%
```

This calculation is called **direct standardization**. I have used the same two weights three times. The choice of weights is part of the question. If the team wants to describe a different channel, such as an account recovery form, I would need a defensible mix for that channel.

Three comparisons now have distinct meanings. I use “pp” for percentage points.

| Comparison | Calculation | Question answered in this example |
|---|---|---|
| C against D, as collected | 20% − 9% = **+11 pp** | How far apart are the two headline rates? |
| C against D, at the B mix | 20% − 21% = **−1 pp** | How far apart are they after aligning the types? |
| C against B, matched | 20% − 16% = **+4 pp** | How much more leaked in the mixed versions of these messages? |

The one-point difference could easily be noise in a small study. Here it serves only to show that the direction of a comparison can change. Nothing in these invented numbers establishes a difference between real systems or datasets.

## Why I would also compare B with D

At the same weights, B comes in five points below D. The mixed messages close four of those five points. That is how a detector can deteriorate on the matched messages and still end up close to the benchmark score.

There is a useful arithmetic check here. Subtract the B-to-D gap from the C-to-D gap:

```text
(C − D) − (B − D) = C − B
       −1 − (−5) = +4 percentage points
```

The same D appears twice and cancels. I would check this equality before interpreting a results table. If it fails beyond rounding, I would look for different subsets, changed weights or a different benchmark run in one column.

The equality also puts a limit on the evidence. Reporting both gaps and their difference gives us another view of the same four points. We have measured the switch once.

## What would it take to try this with IndoPII-Bench?

The [IndoPII-Bench card][configs] describes three configurations. The `default` test covers 21 types across 16 genres. The `real` configuration has a narrower name-and-address inventory. The `challenge` pairs focus on name ambiguity. The [limitations][limits] place regional languages outside the stated scope.

I would pin the `default` test revision, read the terms of use and reproduce the full test with the [official scoring code][scorer]. I would keep that result in its own table. It answers a useful reproducibility question: can I recover the score under the documented settings?

Before comparing with the support messages I would check four things.

### 1. Does a label mean the same thing?

Consider *Solo*. A sentence can mention the city as a destination or identify it as a person's birthplace. The [annotation guidelines][guidelines] define `BIRTH_PLACE` separately and exclude a bare city from `ADDRESS`. If another collection marks every city as a personal address, attaching the same column heading to the two files will not align the tasks.

I would write down what gets masked, which people the rule protects and how boundaries are drawn. If the policies cannot be reconciled for a category, exclude that comparison and say how many occurrences it costs.

### 2. Is the detector doing the same job?

Keep checkpoint revisions, prompts, thresholds, text windows, label mappings and the rule that turns predictions into masks fixed. Use separate validation material for calibration. Check whether the detector was developed on any part of the benchmark and whether the two evaluation collections share source documents or identities.

For a breakdown by type, I would first construct the complete mask and then group protected occurrences by their expected type. The [official scorer's label option][filter] also removes predictions outside the chosen labels. Filtering to names could therefore remove an address prediction that actually hid a name. A discrepancy introduced by the scoring procedure would be especially unfortunate in a study about transfer.

### 3. Do comparable examples exist?

In practice I would form groups using **identifier type, genre and register**. A phone number in a structured form and a phone number in an informal chat need separate rows. A marketplace listing and a buyer's private message might deserve separate rows too.

Suppose the support collection contains informal birthplaces, but the benchmark has birthplaces only in formal profiles. We cannot estimate benchmark leakage for informal birthplaces from those profiles without an extra assumption. A blank cell has no measured rate to multiply by a weight.

I would retain groups represented in B, C and D, keep each B–C pair intact and show the fraction of each collection that remains. I would then compute the B weights on that shared subset. If the hardest categories disappear during alignment, the headline should name the narrower comparison. Sometimes the honest conclusion will be that the available benchmark cannot answer the team's question.

### 4. How uncertain is the difference?

Messages from one fictional delivery scenario belong together. I would resample whole independent families, keeping the informal and mixed versions together and retaining every detector's outputs. I would resample independent benchmark document families separately and use the same benchmark draw for both gaps.

For an analysis conditional on the chosen mix, the groups and weights stay fixed. If a resample loses every example of a required group, its standardized rate is undefined. I would count those failures and withhold the interval until a prespecified sparse-group rule applies. Quietly reallocating the missing weight would change the question from one draw to the next.

## Would the manager choose a different redactor?

I would ask the manager for a tolerable leakage rate before showing the comparison. I would also ask what information analysts need to keep. A detector that hides the entire delivery request can score perfectly on leakage while making the conversation useless.

Then I would compare systems on the same messages, preserving their paired uncertainty. A small change in ranking means little if the difference is within the uncertainty of the comparison. A system that meets the team's limit on the benchmark and clearly exceeds it on the bilingual messages would be a stronger reason to change the selection procedure.

What I would hand the manager is a short table: the original benchmark score, the comparable subset and its coverage, the informal Indonesian rate, the mixed rate, and how much useful text each system removed. I would keep the paired change beside those numbers.

That would let her answer the two questions she raised at the start. **How much did the redactor leave visible in this sample? How much of the change can we reasonably associate with the switch?** Each answer needs its own comparison.

## Sources and calculation

The counts and arithmetic in this article are invented for teaching. The proposed study has no measured transfer estimate. For the actual benchmark, see AIbnuHibban's [configuration table][configs], [limitations][limits], [annotation guidelines][guidelines] and [reference scorer][scorer], pinned at revision `f760296`.

[configs]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/README.md#configurations
[limits]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/README.md#limitations
[guidelines]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/annotation-guidelines.md?code=true#L18
[scorer]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/eval/score.py#L28
[filter]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/eval/score.py#L33
