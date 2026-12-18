---
layout: "research-note"
title: "Two judges agree. What did they both miss?"
permalink: "/blog/can-we-trust-a-pii-judge/"
author_profile: true
read_time: true
reading_words: 1488
published: false
part: 3
note_date: "18 December 2026"
scope: "Methods draft. Independent human review is pending. The worked example uses invented decisions."
excerpt: "Two hypothetical judges achieve the same accuracy with very different consequences for the messages they approve."
---

Imagine two language models reviewing a synthetic Indonesian message before it enters a benchmark for personally identifiable information (PII).

> Paketnya buat Sari. Kalau dia belum pulang, titip ke Rina.  
> The parcel is for Sari. If she isn't home yet, leave it with Rina.

The proposed answer key highlights **Sari**. Both judges approve it.

I would want to see the review instructions before counting those two approvals as good news. If the copy is going to an analyst who should see neither person's name, both judges just missed Rina. If the task was merely to check whether the highlighted word was a name, both judges answered their question correctly.

That distinction matters when a team wants to use an automated judge to decide which examples can skip human review. The expensive error is a flawed example that gets through with everyone's approval.

## What decision are we delegating?

For this article, suppose a writer produces fictional messages and an answer key. A reviewer can **pass** a message or **hold** it for correction. The reviewer sees the intended audience and the rules for what to hide.

I would make the reviewer answer three questions separately:

1. **Is the annotation complete?** Mark missing personal details, wrong types, incorrect boundaries and details attributed to the wrong person.
2. **Does the masking decision fit the recipient?** Check which people the policy covers and which details the recipient needs to retain.
3. **Would someone write this here?** Assess register, plausibility and whether the message makes sense in the channel.

A fluent message can contain an unmarked name. A clumsy one can have perfect offsets. I would make a missing required redaction sufficient to hold a message, regardless of how well it reads. A single average score would let good prose compensate for a privacy defect.

I would also record “cannot decide” separately. If a reviewer cannot tell who will receive the message, that is useful information about the instructions. Quietly counting it as a pass would make the review process look more decisive than it is.

## Two ways to get 90% right

Here is an invented exercise. Two independent reviewers have examined 20 messages and resolved their disagreements. They would pass 18 and hold two. Compare two hypothetical automated judges against those decisions.

| Human decision | Judge A passes | Judge A holds | Judge B passes | Judge B holds |
|---|---:|---:|---:|---:|
| Pass, 18 messages | 18 | 0 | 16 | 2 |
| Hold, 2 messages | 2 | 0 | 0 | 2 |

Both judges agree with the final human decision on 18 of 20 messages. Judge A achieves this by approving everything. Judge B catches both defects and sends two acceptable messages back for review.

If the point of the judge is to save human effort, two questions immediately follow.

**How many known defects did the judge miss?** Judge A missed 2 of 2. Judge B missed 0 of 2. This denominator tells me about the judge's ability to catch problems.

**How many messages that passed still had a defect?** Judge A let 2 through among 20 approvals. Judge B let 0 through among 16 approvals. This denominator tells me about the collection I would release if I trusted the judge.

The second fraction can change when the quality of the incoming messages changes. If the writer improves, fewer defective messages reach the judge. A falling defect rate among approvals might simply mean that the judge had fewer opportunities to make a mistake.

Judge B also creates work: four messages need attention. I would ask how long those reviews took, how many resulted in a repair and how many acceptable examples the team discarded. Zero observed misses on two defects leaves plenty of uncertainty about the next batch.

## A human reference needs its own audit

People disagree about privacy. [RedactionBench, §3.2][policy] distinguishes details its policy treats as mandatory from those whose treatment depends on context. In its user study, [Table 3][disagreement] reports mean pairwise disagreement of 0.183 on mandatory entities and 0.329 on contextual entities.

Those figures describe the authors' study of redaction decisions. Our example asks whether a synthetic message and its answer key are fit for a benchmark. I would borrow one practice from that study: show where the disagreement occurs.

Consider two readers who both want to hold the parcel message. One points to the missing name *Rina*. The other believes *Sari* is the sender. They agree perfectly on the pass/hold decision and disagree about the repair. If we collect only their final votes, we lose the information needed to fix the example.

Here is the review order I would use:

1. Freeze the messages, the rubric, the allowed repairs and the rule that turns individual defects into a hold. Set aside fresh scenarios for any later confirmation.
2. Give two Indonesian-speaking reviewers independently shuffled packets. Hide the writer, model scores, other votes and system identities. For a bilingual collection, recruit reviewers who can assess both languages.
3. Have each person mark all personal details on the clean text, then compare their marks with the answer key. Save their original decisions, affected spans, reasons and uncertain cases.
4. Compare their decisions before discussion. Report the full pass/hold table, the frequency of each defect and agreement on exact span and type. Keep naturalness ratings separate.
5. Let a third reviewer resolve disagreements under the same rules. Record the reason for each resolution. If the rules need revision, identify and revisit all affected examples.
6. Only then compare the frozen automated judgments with the resolved human decisions.

A coordinator can keep the mapping from shuffled IDs to writers and judges. The reviewers have no need for it. An example still under dispute stays on hold, with its status visible in the accounting.

## Check what a judge could learn from the packaging

In [their study of chatbot evaluation, Table 2][position], Zheng and colleagues varied the order of two answers to investigate position bias. They found that some judges changed their choices when the order changed.

That experiment involved a choice between answers. A judge inspecting one annotated message faces a different task. I would test the version of the concern that applies here: can neighboring messages change a decision?

Take a small, separate development panel. Ask the same judge to review a message alone, at the beginning of a batch and at the end of a different batch. Freeze the rubric, prompt, model revision and decoding settings. Repeat the original arrangement too. Otherwise ordinary variation between calls could look like an effect of moving the message.

For each repeated message, record the direction of a changed decision and which defect appeared or disappeared. A model that changes its naturalness score by one point presents a different risk from a model that stops flagging an unmarked third party.

## Inspect some approvals

There is a trap in sending only disputed examples to humans. If both judges approve the parcel message and everyone moves on, nobody has a chance to find Rina.

I would set aside a random sample of the full stream for independent review, including unanimous approvals. I would also inspect a separate set chosen for disagreements and rare, consequential failures. The second set is useful for debugging. To estimate a rate for the full stream from unequal sampling probabilities, I would need the selection probabilities and an analysis that accounts for them.

If several versions come from the same delivery scenario, I would keep them together when estimating uncertainty. Twenty rewrites of the same situation can share the same mistake. I would also show how many independent scenarios actually contained a defect. A judge may have seen very few opportunities to demonstrate that it can catch one.

## What would justify changing the review process?

Before looking at the comparison, I would ask the team to specify the largest rate of missed critical defects it can tolerate and what evidence would make it keep full review. Then I would compare the judges on the same messages and count the reviewer time, retries and repairs each policy would require.

The useful outcome could be a narrow one. A judge might be good at finding malformed annotations and poor at spotting a missing third party. That could justify using it to suggest repairs while leaving approval with a person.

Independent human decisions for this project are still pending. There is no measured winner to report. The first thing I will look for when those decisions are available is a particular cell in the table: **the examples people would hold that the judge was ready to pass.**

## Sources

- Brynjólfsson et al. (2026). [RedactionBench][policy], arXiv v1. See [§3.2][policy] for the annotation units and [Table 3][disagreement] for the user study.
- Zheng et al. (2023). [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685v4). See [§3, Table 2][position] and [Appendix D.1][appendix] for the order experiment.

[policy]: https://arxiv.org/html/2606.18782v1#S3.SS2
[disagreement]: https://arxiv.org/html/2606.18782v1#S5.T3
[position]: https://arxiv.org/html/2306.05685v4#S3.T2
[appendix]: https://arxiv.org/html/2306.05685v4#A4.SS1
