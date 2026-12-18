---
layout: "research-note"
title: "Did the synthetic message keep the right name?"
permalink: "/blog/synthetic-pii-generation/"
author_profile: true
read_time: true
reading_words: 1631
published: false
part: 2
note_date: "18 December 2026"
scope: "Methods draft. All Indonesian examples are invented."
excerpt: "A rewrite preserves every name and sends the flowers to the wrong person. Follow each mention through the final edit."
---

Imagine asking a writer for a short message about a flower delivery. Bunga sends the flowers. Sari receives them.

> Bunga kirim bunga ke Sari.  
> Bunga sends flowers to Sari.

Now imagine an editor trying to make the message sound more natural. The revised version comes back like this:

> Sari kirim bunga ke Bunga.  
> Sari sends flowers to Bunga.

Both names survived. Both appear exactly once. The package still contains flowers. A program that looks for the two expected strings will give the rewrite a clean bill of health.

The flowers are going to the wrong person.

This is a small example of a problem with synthetic benchmarks for personally identifiable information (PII). We invent details so that we know exactly what the system should hide. Then we edit the message, sometimes several times, and assume that the answer key survived the edits.

In the delivery example, the consequence depends on who will read the message. An analyst studying delivery delays might need neither name. A courier might need to see the recipient's name but have no reason to see the sender's. Under the second policy, swapping the sender and recipient changes which name the system should hide.

## What a placeholder can promise

One way to write a synthetic message is to start with a template:

```text
<sender> kirim bunga ke <recipient>.
```

I can assign fictional values to the slots and record where they land as I assemble the final string. This gives me an exact answer to a mechanical question: which characters did the renderer insert for `sender`?

It also leaves a question for a reader: does the sentence still describe that person as the sender?

Suppose an editor changes *kirim* (send) to *terima* (receive) and *ke* (to) to *dari* (from):

```text
<sender> terima bunga dari <recipient>.
```

Both slots remain intact, in the original order. Their names now contradict the meaning of the sentence. Even a perfect record of every replacement would preserve the wrong roles.

This matters if a benchmark compares two writing styles. A system might recognize the intended recipient in both versions. If the rewrite silently changed the recipient, we could end up counting the system's correct interpretation as a failure.

## Watch what happens after the last rewrite

Savkin, Ionov and Konovalov describe an instructive sequence in [SPY, Figure 1 and §3.1][spy-design]. They generate a question, add placeholders for details about its author, fill them with synthetic values and add other entities to the text. They want a detector to distinguish information that identifies the author from information that happens to look similar.

Their [Table 2][spy-counts] reports frequencies at successive stages. Here are three rows from the legal questions, in occurrences per text.

| Entity type | Placeholders after the second update | Entities in the final text |
|---|---:|---:|
| Name | 1.06 | 0.91 |
| Phone | 1.10 | 0.75 |
| Username | 1.14 | 1.30 |

Phone mentions become less frequent. Usernames become more frequent. If I had stopped counting at the second update, I would have described a different collection from the one the detector saw.

Subtracting 0.75 from 1.10 gives a drop of 0.35 phone mentions per text. How many of the original mentions survived? The table leaves that open. Imagine a batch with eleven phone mentions before editing and eight afterward. Eight originals might have survived. Or the editor might have kept five and added three new ones.

To answer the survival question, I need to follow each planned mention through the edits.

## An answer key for one delivery

Here is the record I would keep for the original sentence. Suppose this copy will go to a courier who needs the recipient's name. That is a policy for this example only.

| Occurrence | Text | Meaning | Action | Final offsets |
|---|---|---|---|---|
| `sender-1` | `Bunga` | Person sending the flowers | Mask | `[0, 5)` |
| `item-1` | `bunga` | Flowers | Keep as ordinary text | `[12, 17)` |
| `recipient-1` | `Sari` | Person receiving the flowers | Retain | `[21, 25)` |

I start counting at zero and stop just before the end position. In Python, `text[21:25]` must give me `Sari`. The middle row records a tempting false alarm for a separate check. It should never enter the list of personal names.

Two distinctions matter here.

First, the last two rows both stay visible for different reasons. The lowercase *bunga* in the middle of the sentence is an ordinary noun. *Sari* is a person's name that this recipient is allowed to see. If the message is later prepared for an analyst, I may need to change one decision while leaving the other alone.

Second, an occurrence needs its own identity. If a follow-up says *Bunga sudah bayar* (“Bunga has paid”), I give that second mention a new occurrence ID and link both mentions to the same fictional person. A redactor could catch the first and miss the second. A list of unique people would hide the failure.

SPY makes a particular choice about whose information matters. Its authors [discuss the limits of that choice][spy-limits]. For delivery messages I would explicitly ask about the sender, recipient and anyone else named in the conversation. A roommate who accepts a package can have a privacy interest even if they never wrote a message.

## Take away the capital letters

The [construction notes for IndoPII-Bench][construction] describe a challenge set built around names with ambiguous uses, including lowercase nicknames in chat. Try a small version of that problem with our delivery:

> bunga kirim bunga ke sari.

If I search for `bunga` and keep the first match, I happen to get the sender right. Now let the writer put the item first:

> bunga ini dikirim oleh bunga untuk sari.  
> these flowers were sent by Bunga for Sari.

The same search now picks the item. It will even pass a check that compares the selected slice with the expected string. That is a particularly easy defect to miss in a review tool that highlights only the chosen occurrence.

I would keep the two versions together as a test for the annotation process itself. Before evaluating a detector, ask the annotation tool to show which `bunga` it would hide in each sentence. If the highlight always lands on the first match, fix the answer key first.

## Three checks I would run before scoring

### 1. Reconstruct the final text

After the last spelling change, I would compare every annotated slice with the value I intended to insert. Add a flower emoji and a space to the start of the original message. The first name now starts at position 2 in a Python string. A tool that counts UTF-16 code units will put it at position 3. A copy of yesterday's annotations will still start at 0.

A small test makes the convention explicit:

```python
text = "🌷 Bunga kirim bunga ke Sari."
assert text[2:7] == "Bunga"
assert text[14:19] == "bunga"
assert text[23:27] == "Sari"
```

When possible, I would derive these positions as I render the message. Searching for the first match after the fact becomes ambiguous as soon as several people share a name or a word appears twice.

### 2. Account for additions as well as deletions

For each planned occurrence, record whether it survived, disappeared, changed value or appeared more than once. Then read in the opposite direction: what did the writer add that the plan never mentioned?

Imagine the writer adds *Titip ke Rina kalau rumah kosong* (“Leave it with Rina if nobody is home”). The two original names still pass every check. A third person has appeared. If the policy requires masking Rina and the answer key omits her, the scorer overlooks a leak when the detector leaves her name visible. It counts a false positive when the detector hides it.

That is why I would have a reviewer mark personal details on a clean copy before showing the planned annotations. Starting from highlighted spans makes it easy to spend the entire review checking the things that were already found.

### 3. Read the message as the recipient

Give another reader the audience and the reason for sharing the text. Ask who sent the flowers, who should receive them and which details that reader needs. Then compare those answers with the intended roles and actions.

I would keep the failed drafts in the accounting. If the writer repeatedly loses the second person in a message, dropping every failed example can leave a collection of unusually easy single-person cases. Report how many scenarios were attempted, repaired, accepted and excluded, broken down by the kinds of mentions they were supposed to contain.

## The smallest useful audit

For a first audit I would pick a few cases with repeated names, names that double as ordinary words, and details belonging to third parties. I would also draw ordinary cases at random. The deliberately difficult cases tell me which checks can fail. The random sample is where I would start estimating how often those failures occur.

I would keep one final question on the review form: **After masking, can the intended reader still do the job?**

For this courier, the answer should be visible in a single line:

> [MASK] kirim bunga ke Sari.

The sender is hidden. The package still contains flowers. It is going to Sari.

## Sources

- Savkin, Ionov and Konovalov (2025). [SPY: Enhancing Privacy with Synthetic PII Detection Dataset](https://aclanthology.org/2025.naacl-srw.23/). NAACL Student Research Workshop. See [Figure 1][spy-design], [Table 2][spy-counts] and [Limitations][spy-limits].
- [IndoPII-Bench, construction notes][construction], revision `f760296`. The name-ambiguity challenge offers another setting in which to inspect a system's treatment of names in context. The delivery example above was written for this article.

[spy-design]: https://aclanthology.org/2025.naacl-srw.23.pdf#page=3
[spy-counts]: https://aclanthology.org/2025.naacl-srw.23.pdf#page=4
[spy-limits]: https://aclanthology.org/2025.naacl-srw.23.pdf#page=6
[construction]: https://huggingface.co/datasets/AIbnuHibban/indopii-bench/blob/f7602967ff3f3eccece235e633cf2d43c22ad6ff/README.md#construction
