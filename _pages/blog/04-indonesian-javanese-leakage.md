---
layout: "research-note"
title: "Did switching to Javanese expose the name?"
permalink: "/blog/indonesian-javanese-leakage/"
series: indonesian-pii
read_time: true
reading_words: 1630
part: 4
portfolio: true
note_date: "18 December 2026"
scope: "Study design. The sentences and counts are fictional. No bilingual validation or detector measurements have been completed for this comparison."
excerpt: "Match three versions of a message, count new leaks and recoveries, and compare changes across six kinds of personal information."
---

Suppose a support team replaces personal names with `[MASK]` before analysts see a conversation. On a formal request, the analyst receives this:

> Nama saya [MASK]. Mohon periksa paket saya.

On a message mixing Indonesian and Javanese, the analyst sees this:

> jenengku Sari, tolong cek paketku.

Both versions say roughly, “My name is Sari. Please check my package.” In the second version, the analyst can read the name. What made the redactor miss it?

The introduction changed. So did the capitalization, sentence boundary, degree of formality and wording of the request. Any of those differences might matter to a detector. I would start by writing a third sentence.

## The missing comparison

Here are three versions of the same invented request, this time before masking.

| Version | Message |
|---|---|
| A · Formal Indonesian | Nama saya Sari. Mohon periksa paket saya. |
| B · Informal Indonesian | namaku Sari, tolong cek paketku. |
| C · Informal Indonesian with Javanese | jenengku Sari, tolong cek paketku. |

The most useful sentence is B. It gives us a way to tell two stories apart.

If the redactor misses Sari in both B and C, we should investigate the move to informal writing. The switch in the introduction adds no new exposure for this occurrence. If the redactor protects Sari in B and misses her in C, we have a reason to look closely at the changed cue, *namaku* versus *jenengku*.

I would estimate the difference in leakage between **C and B** first. I would report **B minus A** separately, so a weakness on informal Indonesian remains visible. For a team whose customers already write informally, the distinction changes which examples to collect next.

The table is a proposal for bilingual reviewers. They could reasonably object to the wording, the degree of informality or the choice of Javanese variety. A neat one-word substitution is useful only if a speaker would actually write it in that situation.

## What counts as a switch?

[Hidayatullah and colleagues][language] distinguish Indonesian, Javanese, English and words containing material from more than one language in their study of written posts. Their annotations offer a starting point for asking where a switch occurs. Their [keyword-based sampling][sampling] also puts a limit on what we can infer about its frequency in a support queue.

For a controlled study I would ask bilingual writers to compose fictional messages for a specified reader. Rotate which version each writer drafts first. Give two other bilingual readers the messages in shuffled order, with the detector outputs hidden. Ask each reader to mark the words that led them to identify a switch and to describe how formal the message sounds.

Only after those judgments would I show the readers all three versions together. Did the same person make the request? Is it going to the same recipient? Did the writer keep the same name, the same number of mentions and the same reason for sharing the information?

I would mark where the changed words fell relative to the protected detail. Consider another possible C:

> namaku Sari, saiki tolong cek paketku.

Here *saiki* means “now.” The introduction to the name stays in Indonesian. The wording also adds a time cue. I would need to put *sekarang* in both A and B to preserve the request across all three versions. Even then, a switch later in the message tests a different possibility from replacing the words that introduce a name.

That concern has a precedent in a different task. [IndoRobusta, §§3.1–3.2][robusta] studies code-mixing for sentiment and emotion classification. The authors [discuss changes in meaning introduced by translation][robusta-limits]. For a redaction study, a rewrite that changes who owns the detail could change the correct answer itself.

## A redactor can get the type wrong and still protect someone

Take the name in B. Suppose a model labels `Sari` as an address, and the application masks every predicted address. A strict named-entity evaluation would count a type error. The analyst would see `[MASK]`. Both observations are useful.

Now suppose the same model labels only `Sar` as a name in C. It has recognized the right kind of detail, yet the analyst sees the final `i`. Both predictions fail the strict test. Only one leaves a letter visible.

For each occurrence I would ask whether **any alphanumeric character is still visible**. This follows the [coverage rule in IndoPII-Bench][coverage]. To check names, I would combine all the spans that the application actually masks and then inspect every protected name against that combined mask. The [benchmark's optional label filter][filter] also filters predictions. Using that option to keep only names would erase the address mask in the first example.

I would track exact typed-span F1 and unnecessary masking alongside leakage. A system that deletes every word could hide Sari perfectly and leave the analyst unable to tell that a package went missing.

The unit is an occurrence. If the customer signs off with *Sari* a second time, both appearances count. Each needs a separate link to its counterpart in the other versions. A character offset cannot serve as that link: *jenengku* is longer than *namaku*.

## Follow the names that changed

Here is a made-up set of ten matched name occurrences. Read across the rows to see what happened to the very same mentions.

| In B | Protected in C | Leaked in C | Total |
|---|---:|---:|---:|
| Protected | 6 | 2 | 8 |
| Leaked | 1 | 1 | 2 |
| Total | 7 | 3 | 10 |

Two names leaked in B. Three leaked in C. The change is `30% − 20% = +10 percentage points`.

That one extra leak hides three changes. Two previously protected names became visible. One previously visible name became protected. We can recover the same net change by subtracting recoveries from new leaks and dividing by all ten occurrences:

```text
100 × (2 new leaks − 1 recovery) / 10 occurrences = +10 percentage points
```

Among the eight names protected in B, two became visible: 25%. Among the two names exposed in B, one recovered: 50%. Subtracting 50% from 25% would give the wrong sign for the overall change. Those fractions describe different starting groups.

I would read examples from both directions. A recovery might reveal a Javanese cue that helps the detector. It could also expose an annotation error that slipped through review.

## Which kinds of information change most?

My hypothesis is that names, addresses and birthplaces depend more on nearby words than national identity numbers (*NIK*), phone numbers and email addresses. A city can become someone's birthplace because a few words say they were born there. The [IndoPII annotation guidelines][guidelines] distinguish a birthplace from an address. An email address often carries recognizable clues inside the value itself.

There are obvious reasons this prediction could fail. An address can begin with an unmistakable street abbreviation. A bare string of digits can be hard to distinguish from an order number. I would want to see all six changes before interpreting either group.

The following arithmetic continues the fictional example. Each type has ten matched occurrences for ease of calculation.

| Type | Leaked in B | Leaked in C | C minus B |
|---|---:|---:|---:|
| Name | 2/10 | 3/10 | +10 pp |
| Address | 1/10 | 3/10 | +20 pp |
| Birthplace | 4/10 | 4/10 | 0 pp |
| NIK | 0/10 | 0/10 | 0 pp |
| Phone | 1/10 | 0/10 | −10 pp |
| Email | 0/10 | 1/10 | +10 pp |

The mean change for the first three types is +10 points. For the other three it is zero. The difference between those changes, called an **interaction**, is +10 points. A pooled calculation across all six types gives only +5 points, from 8 leaks to 11 among 60 occurrences.

In the study I would give each type equal weight within its group even if some occur much more often. A thousand phone numbers should not decide what we conclude about email. If there are no birthplaces, the six-type comparison stays unanswered. We can still report the changes we did observe.

## What would change my mind?

I would keep related scenarios, all their occurrences and all three versions together when resampling to estimate uncertainty. If several scenarios share a writer, I would account for that dependence too. Before the final test, I would specify how large a change would matter to the support team and how precisely the study needs to measure it.

Suppose leakage rises by a similar amount in both groups. That would give us reason to investigate the switch while weakening the case for special vulnerability among names, addresses and birthplaces. Suppose those three types leak more often in B but hardly change in C. I would look at their baseline difficulty. A wide interval compatible with both large increases and meaningful improvements would leave the question open.

The published [IndoPII-Bench limitations][limits] place regional languages outside its stated coverage. A matched study could give a team new evidence about particular kinds of bilingual writing. It would still take a separate comparison to decide whether the public benchmark systematically understates leakage in that setting.

The two messages at the start leave out the most useful question to ask about the exposed name: **what happened to Sari in informal Indonesian?**

## Sources

- Hidayatullah et al. (2023). [Corpus creation and language identification for code-mixed Indonesian-Javanese-English Tweets][language]. *PeerJ Computer Science*. See the [collection procedure][sampling] and [language annotation][language].
- Adilazuarda et al. (2022). [IndoRobusta: Towards Robustness Against Diverse Code-Mixed Indonesian Local Languages](https://aclanthology.org/2022.sumeval-1.5/). See [§§3.1–3.2][robusta] and [translation limitations][robusta-limits].
- AIbnuHibban. [IndoPII-Bench limitations][limits], [annotation guidelines][guidelines] and [reference scoring code][coverage], revision `f760296`.

[language]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10319257/#sec7
[sampling]: https://pmc.ncbi.nlm.nih.gov/articles/PMC10319257/#sec6
[robusta]: https://aclanthology.org/2022.sumeval-1.5.pdf#page=3
[robusta-limits]: https://aclanthology.org/2022.sumeval-1.5.pdf#page=5
[coverage]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/eval/score.py#L49
[filter]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/eval/score.py#L33
[guidelines]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/annotation-guidelines.md?code=true#L19
[limits]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/README.md#limitations
