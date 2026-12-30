---
layout: research-note
title: What happens when a sentiment model can’t say “neutral”?
permalink: /blog/when-neutral-changes-the-winner/
series: indonesian-sentiment
part: 1
note_date: "2026-12-30"
read_time: true
scope: Early findings · Exploratory comparison on two public Indonesian sentiment tests
excerpt: NusaBERT led on IndoLEM when neutral counted as a miss. IndoBERTweet led when I required a positive or negative answer. What changed?
---

I ranked seven Indonesian sentiment models on the same 1,011 sentences from IndoLEM. **NusaBERT** had the highest average score when the models could say *neutral* and the test counted that as a miss. **IndoBERTweet** led when I required *positive* or *negative*.

I got both results from the same saved predictions. Only the rule for choosing an answer changed.

## The answer in second place

I fine-tuned all seven models, including [IndoBERTweet](https://aclanthology.org/2021.emnlp-main.833/) and [NusaBERT](https://aclanthology.org/2025.sealp-1.2/), on the same [SmSA](https://aclanthology.org/2020.aacl-main.85/) examples. SmSA has three labels: positive, negative and neutral. The [IndoLEM](https://aclanthology.org/2020.coling-main.66/) sentiment test has only positive and negative.

Here's an example I made up. Suppose the test labels this sentence negative:

> Sudah tiga hari, paket saya belum sampai.
>
> *It's been three days and my package still hasn't arrived.*

Imagine the model gives **neutral 0.50**, **negative 0.35** and **positive 0.15**.

- **Neutral allowed.** I take the highest score. Neutral counts as a miss because the test says negative. The sentence stays in the test.
- **Forced choice.** I compare only the negative and positive scores. Negative wins, so the model gets this one right.

Now swap the last two scores. The model still says neutral under the first rule. Under the second, it picks positive and still gets the sentence wrong. The runner-up matters.

## IndoBERTweet overtook NusaBERT in all three runs

I chose both scoring rules before evaluating the models. I picked these two models for a closer look after seeing the rankings, so the comparison is exploratory. I used one test split, IndoLEM's official fold 0, which mixes tweets and hotel reviews.

These scores average three training runs. The metric, macro-F1, gives equal weight to performance on positive and negative sentences. Higher is better.

<figure>
{% include neutral-choice.svg %}
<figcaption>On IndoLEM fold 0, both scores rose under forced choice. IndoBERTweet overtook NusaBERT.</figcaption>
</figure>

| Model | Neutral allowed | Forced choice |
| --- | ---: | ---: |
| IndoBERTweet | 0.5859 | 0.7811 |
| NusaBERT | 0.6089 | 0.7310 |

Both scores went up. IndoBERTweet gained enough to move ahead of NusaBERT in every run, though its lead varied from 0.0104 to 0.0882.

IndoBERTweet said neutral more often. When it did, its second choice agreed with the test label more often, too:

- **IndoBERTweet** chose neutral 36.56% of the time. Among those decisions, its second choice matched the test label 837 times out of 1,109, or 75.47%.
- **NusaBERT** chose neutral 31.06% of the time. Its second choice matched 639 times out of 942, or 67.83%.

I counted decisions across three runs, so the same sentence can appear three times. Each model chose its own set of sentences to call neutral. These counts can't tell me which model handles the same ambiguous cases better, or whether a reader would agree with the test label.

## Did the lead switch on product reviews?

[Syafika and colleagues](https://jurnalmahasiswa.com/index.php/jriin/article/view/4611) had already compared both rules on 5,305 product reviews after removing duplicates from PRDECT-ID. Their linear support vector machine stayed ahead of logistic regression under both rules.

I used all 5,400 reviews in [PRDECT-ID v1](https://doi.org/10.17632/574v66hf2v.1). Here the rule rarely came into play. IndoBERTweet picked neutral on 2.69% of decisions and NusaBERT on 3.60%.

| Model | Neutral allowed | Forced choice |
| --- | ---: | ---: |
| IndoBERTweet | 0.9443 | 0.9546 |
| NusaBERT | 0.9482 | 0.9615 |

The pair switched order in just one run (seed 13). NusaBERT had the higher average under both rules, but both leads were smaller than the variation across training runs. I’d treat those differences as noise. The comparison is inconclusive.

## What I'll put next to a score

Before I look at the rankings, I'll ask: **What will the application do with a neutral answer?**

If a dashboard shows neutral feedback separately, I'd want a test where people can label feedback neutral, too. If every message has to go into one of two queues, I'd report the forced choice and say how often it overrode the model's first answer.

Here's the line I'd want to see next to a benchmark result:

> IndoBERTweet on IndoLEM fold 0: 0.5859 macro-F1 with neutral counted as a miss, 0.7811 with a forced choice. The rule changed 36.56% of decisions.

<details markdown="1">
<summary>How I checked the comparison</summary>

I chose each model’s learning rate and stopping epoch on the SmSA validation split, then trained it again with seeds 13, 37 and 71. I calculated macro-F1 separately for each run. The gap below is **IndoBERTweet minus NusaBERT**. A positive gap favors IndoBERTweet. I calculated gaps before rounding the scores.

| Test and rule | Mean gap | 95% interval | Seed SD |
| --- | ---: | ---: | ---: |
| IndoLEM, neutral allowed | −0.0231 | [−0.0440, −0.0027] | 0.0026 |
| IndoLEM, forced choice | +0.0501 | [+0.0316, +0.0693] | 0.0389 |
| PRDECT-ID, neutral allowed | −0.0039 | [−0.0083, +0.0006] | 0.0099 |
| PRDECT-ID, forced choice | −0.0069 | [−0.0111, −0.0026] | 0.0088 |

The intervals show how the gap varied when I resampled groups of related examples, keeping both models and all runs paired. I used 10,000 bootstrap draws with seed 20261215.

Seed SD measures a different source of uncertainty: how much the gap varied across training runs. It's the standard deviation of the three gaps. In the last row, the average lead is smaller than that variation. That's why I'd treat it as noise even though the interval excludes zero.

Each interval describes one rule. I didn't test the change between rules or adjust for multiple comparisons or for choosing the pair after seeing the results.

An earlier comparison of released models on the same IndoLEM sentences helped me plan this one. I averaged the probabilities from [Nuansa Base](https://huggingface.co/0xrsydn/nuansa-base) and [Nuansa Large](https://huggingface.co/0xrsydn/nuansa-large) and compared that ensemble with Large alone. Base reports training on IndoLEM.

The gap (ensemble minus Large) was −0.0245 [−0.0424, −0.0066] with neutral allowed. It became +0.0020 [−0.0108, +0.0153] under forced choice. The second interval includes zero, so I'd treat the apparent ensemble lead as sampling noise.

</details>

## Sources and credit

I used the [IndoNLU release of SmSA](https://aclanthology.org/2020.aacl-main.85/), which credits [Purwarianti and Crisdayanti](https://arxiv.org/abs/2009.05720) for the source corpus.

The model and dataset papers linked above describe the resources. The scores here come from my own comparisons. [Mæhlum and colleagues](https://aclanthology.org/2024.cl4health-1.2/) also restricted the available answers to positive and negative in a binary evaluation. My question was whether that choice could change the order of two models on the same Indonesian test.

[PRDECT-ID v1](https://doi.org/10.17632/574v66hf2v.1) by Said Achmad, Rhio Sutoyo and colleagues is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). I used the full corpus with its original sentiment labels, left out the ratings and emotion labels, and report only aggregate results.
