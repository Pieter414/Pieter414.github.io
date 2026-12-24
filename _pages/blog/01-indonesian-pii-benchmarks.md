---
layout: "research-note"
title: "What do Indonesian PII benchmarks actually measure?"
permalink: "/blog/indonesian-pii-benchmarks/"
series: indonesian-pii
read_time: true
reading_words: 2081
part: 1
portfolio: true
note_date: "18 December 2026"
scope: "Literature review and proposed experiment"
excerpt: "Two published scores rank the same detectors in opposite orders. Which score answers the analyst's question?"
---

Suppose you have to pick a redactor for an Indonesian customer support team. Before a conversation goes to an analyst, the system must hide the customer's personally identifiable information (PII). The analyst still needs to understand what went wrong with the delivery.

Here are two options from the [IndoPII-Bench reference results, `default` test][reference]. Both use zero-shot prompts. The benchmark maintainers report these scores.

| Detector | Strict F1, higher is better | Leakage, lower is better |
|---|---:|---:|
| `AIbnuHibban/gliner2.5-indonesian` v2 | 0.614 | 22.5% |
| `fastino/gliner2.5-multi-v1` | 0.633 | 35.7% |

Choose by strict F1 and you pick the second system. Choose by the fraction of personal details left exposed and you pick the first. **The order changes on the same test set.**

These are two rows from a larger table. They show a difference in the reported ordering. The table gives no uncertainty interval for either difference, and it cannot tell us which errors caused the reversal.

Now suppose customers switch between Indonesian and Javanese while describing a problem. Which score tells us how often the system will leave a name visible in those messages?

## What counts as a leak?

Start with two invented sentences. Both contain the same city.

> Aku lahir di Malang.\
> I was born in Malang.

> Aku mampir di Malang.\
> I stopped in Malang.

Under the [IndoPII annotation guidelines, rows `ADDRESS` and `BIRTH_PLACE`][guidelines], the first sentence gives someone's birthplace. The second mentions a stop on a trip. A city on its own does not constitute a street address. If a system hides every occurrence of *Malang*, it protects the birthplace and costs the analyst a potentially useful detail about the trip.

The first sentence also gives us a way to inspect the metrics. The expected answer, often called the *gold span*, is the word `Malang` with the label `BIRTH_PLACE`. Imagine four outputs from a system that replaces each detected span with a mask.

| Text after masking | What the detector labeled | Exact match? | Birthplace leaked? |
|---|---|---|---|
| `Aku lahir di [MASK].` | `Malang` as `BIRTH_PLACE` | Yes | No |
| `Aku lahir di [MASK].` | `Malang` as `ADDRESS` | No | No |
| `Aku lahir di [MASK]ng.` | `Mala` as `BIRTH_PLACE` | No | Yes |
| `Aku lahir [MASK].` | `di Malang` as `BIRTH_PLACE` | No | No |

The [published scorer][scorer] lets us work through each row by hand. Strict F1 combines precision (how many predictions were right) and recall (how many expected spans the system found). A prediction counts as right when its label and both boundaries match. The benchmark's partial match accepts an overlapping prediction with the correct label. That gives the third row credit even though the reader can still see the last two letters.

For leakage, the scorer combines the characters covered by the predicted spans. Each annotated occurrence counts as leaked if **any letter or digit in it remains visible**. Multiple predictions can cover a single value. A detector can also misclassify a birthplace and still hide it completely, as in the second row.

The last row removes the preposition *di* along with the birthplace. The scorer's overmask rate asks what share of masked letters and digits fell outside the gold spans. Here, two of the eight masked letters belonged to *di*. A system that deletes the whole conversation could do very well on leakage alone.

The [label filter][filter] drops both gold spans and predictions outside the requested labels. Ask the scorer to keep only `BIRTH_PLACE`, and it discards the `ADDRESS` prediction in the second row. Now the scorer sees an exposed birthplace even though the output the analyst received hid it.

To audit protection by type, I would keep the actual mask intact. For birthplaces, I'd divide the number of exposed birthplace mentions by the total number of annotated birthplace mentions. If a collection had none, I would report the count and leave the rate undefined. Otherwise the scorer's [default zero for an empty denominator][empty] could look like perfect protection.

## Which Indonesian text did the detector see?

[IndoPII-Bench offers three configurations][configs]. Each answers a different question.

| Configuration | What it lets a reader check | What to watch for |
|---|---|---|
| `default` | Detection across 21 personal-data types and 16 genres, including chats and forms | Language models wrote and checked the examples. |
| `real` | Recognition of names and addresses in existing prose | The source texts include news, Wikipedia, and reviews. The label set is narrower. |
| `challenge` | Whether a detector gets both members of a name-ambiguity pair right | Pair accuracy requires two correct decisions. It has a different denominator from leakage. |

The [construction notes][construction] describe lower-case chat nicknames, honorifics, and streets named after people. Those cases make the challenge set useful for a researcher worried about name ambiguity. The [limitations][limitations] also state that the benchmark covers written Indonesian and excludes regional languages and speech.

That boundary changes how I would use the scores. A chat genre gives the benchmark a place to test conversational language. The word *chat* by itself says nothing about which languages occur in a message, where a speaker switches, or whether the switch changes a useful clue next to a name.

There is evidence that people mix these languages in writing. Hidayatullah and colleagues [annotated Indonesian, Javanese, and English in tweets][tweets]. They even distinguished words containing material from two languages. Their [collection procedure][sampling] used keywords selected to find mixed-language posts. The study documents forms of mixing. Estimating how often they occur in customer support would require a different sample.

## Two meanings of context

The *Malang* example involves a linguistic question: what does the place name refer to in this sentence? A different question arises once everyone agrees what a detail means: should the recipient be allowed to see it?

[RedactionBench (§3.2)][rb-policy] separates mandatory redactions from contextual spans and the gaps between annotated spans. For contextual units in its user study, [Table 3][rb-table] reports a mean redaction rate of **47.7%** and a mean pairwise disagreement of **32.9%**.

The first number describes how often participants chose to redact. The second describes how often two reviewers made different decisions about the same unit. Imagine that everyone agrees to hide half the items and preserve the rest. The overall redaction rate would be half, yet reviewers would never disagree. Reading the first number as agreement would miss that possibility entirely.

The authors also [describe a limit of evaluating documents in isolation][rb-limits]. Earlier messages and the purpose of sharing a document can change its interpretation. For a first study of language mixing, I would fix the recipient and the masking policy. Otherwise a change in what people think deserves protection could look like a detector error.

## What controlled generation can tell us

The similarly named [REDACT benchmark (§3.3)][redact-design] varies nine aspects of synthetic documents, including language, code-switching, and the density of personal information. Its authors report coverage of 98.2% of possible pairs of settings. For example, a researcher can ask whether a particular format occurs with a particular difficulty level.

That percentage describes the sampling design. It cannot tell us how closely the texts resemble a particular community's writing. The [language list in Appendix G][redact-languages] includes neither Indonesian nor Javanese as a main language. The authors describe a way to hold entity values fixed while varying one setting. They [defer estimates of how those changes affect detectors][redact-limits].

This is the part of the design I would borrow. If a detector misses a name after a language switch, I want to know whether it found **that same name in that same situation** before the switch.

## What Indonesian studies have already tested

[IndoRobusta (§§3.1–3.2)][indorobusta] studies mixing Indonesian with languages including Javanese. Its tasks are sentiment and emotion classification. The authors [describe how translated words can change the intended meaning][indorobusta-limits]. That is a concrete reason to ask bilingual readers to check a pair before using it to measure redaction.

Two Indonesian studies come closer to the privacy question. The [Shadow AI abstract][shadow] describes formal, code-mixed, and slang prompts. It reports results for national identity numbers, credit cards, bank accounts, email addresses, and phone numbers. A [study of code-switched Indonesian speech][speech-abstract] reports problems with names split by speech recognition. A written-message experiment would remove that transcription step.

I could verify only the abstracts of those two papers. They leave me with a specific question for the full methods: did the authors compare the same personal details in equally informal messages, with and without Javanese?

## A comparison worth making

Consider three drafts of a fictional introduction. A bilingual reviewer would have a good reason to send this first attempt back.

| Version | Message |
|---|---|
| Formal Indonesian | Nama saya Bunga. Sekarang saya tinggal bersama ibu saya. |
| Informal Indonesian | namaku bunga, sekarang aku tinggal sama ibu. |
| Informal Indonesian with Javanese | namaku bunga, saiki aku tinggal karo ibu. |

Comparing the first and last messages folds several changes together. The capital letter disappears and *nama saya* becomes *namaku*. I would restore `Bunga` in both informal messages before scoring the triple, so the name itself stays exactly the same. Comparing the two informal versions then isolates two word changes: *sekarang* becomes *saiki* ("now") and *sama* becomes *karo* ("with").

This pair has a weakness too. Both switches occur **after** the name, in another clause. If a detector gets both right, we still know little about what happens when the words that introduce a name change. A useful review would record where the switch occurs relative to the detail we expect the system to hide.

I would compare leakage for each type of information separately. My prediction is that names, addresses, and birthplaces will be more sensitive to changes in surrounding words than national identity numbers, phone numbers, and email addresses. The prediction could fail. An address can contain familiar structural clues, and a string of digits can be hard to classify without a nearby word.

The decisive comparison is the **change** for each type. If names already leak more often in informal Indonesian and both groups deteriorate equally after a switch, the evidence supports a difference in baseline difficulty. It gives little support to the proposed extra vulnerability of names.

## When would the public benchmark change a decision?

I would run the same detectors with the same settings on IndoPII-Bench and on the matched messages. First I would compare similar genres, registers, and personal-data types. A test full of forms could make a system look safer than a test full of chats simply because it encounters more numbers and fewer names. I'd give each category the same weight across tests, then check whether a gap already exists between the public benchmark and the informal Indonesian version.

If both informal versions show similar leakage and both differ from the public benchmark, blaming Javanese would be hard to defend. If the mixed version consistently exposes more of the same personal details, the support team has a reason to add a bilingual check before choosing its redactor. Wide uncertainty would leave that decision open.

I would ask the team to set an acceptable leakage limit before seeing the scores. Among systems that meet it with enough certainty, I'd check how often each removes details the analyst needs. That means measuring overmasking and reading cases where it matters. Losing *di* and losing the entire delivery location have different consequences, even if both count as unnecessary removal.

For the analyst waiting on a redacted conversation, there are two immediate questions. Can they still see the customer's birthplace? Can they still tell where the delivery stopped? A benchmark is useful to that team when its labels, scoring rules, and language coverage let them answer both.

## Sources

- AIbnuHibban. [IndoPII-Bench dataset card][configs], [annotation guidelines v1.0][guidelines], and [scoring code][scorer], revision `f760296`.
- Hidayatullah et al. (2023). [Corpus creation and language identification for code-mixed Indonesian-Javanese-English Tweets][tweets]. *PeerJ Computer Science*.
- Brynjólfsson et al. (2026). [RedactionBench][rb-policy]. arXiv preprint, version 1.
- Vats et al. (2026). [REDACT: A Systematically Controlled Multilingual Benchmark for Personal Information Detection](https://aclanthology.org/2026.emnlp-industry.204/). EMNLP Industry Track.
- Adilazuarda et al. (2022). [IndoRobusta: Towards Robustness Against Diverse Code-Mixed Indonesian Local Languages](https://aclanthology.org/2022.sumeval-1.5/). SUMEval.
- Simanjuntak et al. (2026). [Robustness of Sensitive Data Detection Against Indonesian Noisy Text in Shadow AI](https://doi.org/10.1109/ICISS71466.2026.11715055). ICISS. [Institutional abstract][shadow].
- Uliniansyah et al. (2026). [Evaluating Textual and Acoustic De-Identification for Code-Switched Indonesian Speech][speech]. IC3INA. Abstract only.

[reference]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/README.md#default-test
[guidelines]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/annotation-guidelines.md?code=true#L19
[scorer]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/eval/score.py#L28
[filter]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/eval/score.py#L34
[empty]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/eval/score.py#L72
[configs]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/README.md#configurations
[construction]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/README.md#construction
[limitations]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/README.md#limitations
[tweets]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10319257/#sec7
[sampling]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10319257/#sec6
[rb-policy]: https://arxiv.org/html/2606.18782v1#S3.SS2
[rb-table]: https://arxiv.org/html/2606.18782v1#S5.T3
[rb-limits]: https://arxiv.org/html/2606.18782v1#S6
[redact-design]: https://aclanthology.org/2026.emnlp-industry.204.pdf#page=3
[redact-languages]: https://aclanthology.org/2026.emnlp-industry.204.pdf#page=12
[redact-limits]: https://aclanthology.org/2026.emnlp-industry.204.pdf#page=7
[indorobusta]: https://aclanthology.org/2022.sumeval-1.5.pdf#page=3
[indorobusta-limits]: https://aclanthology.org/2022.sumeval-1.5.pdf#page=5
[shadow]: https://research.binus.ac.id/airdc/2026/11/robustness-of-sensitive-data-detection-against-indonesian-noisy-text-in-shadow-ai/
[speech]: https://doi.org/10.1109/IC3INA72033.2026.11714599
[speech-abstract]: https://openalex.org/W7220970502
