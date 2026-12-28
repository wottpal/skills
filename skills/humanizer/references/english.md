# English

Use with the rules in `SKILL.md`.

## Contents

1. What is measured for English
2. Shape
3. Sentences
4. Words
5. Punctuation and format
6. By genre
7. Leave alone
8. Worked examples

## 1. What is measured for English

Popular lists of "AI tells" are partly wrong. One pre-registered comparison of seven 2026 models with human forum replies (Ouyang 2026) gives a useful order of priority:

| Habit | Model rate against human rate | Use |
| --- | --- | --- |
| "X rather than Y" | about 4 times | Check every one |
| Lists of three | about 3 times (the automatic count was unreliable) | Check every one |
| Newer favourites ("quietly", "load-bearing") | about 3 times, rare in both | Check clusters |
| "Delve", "crucial", "robust" and similar | about 2 times, driven by two models | Check clusters |
| Em dashes | about 2 times, from almost none to very many depending on the model | Follow the writer |
| Nominalizations | 1.7 times | Prefer verbs |
| Even sentence lengths | moderate | Fix if it reads flat |
| "It's not X, it's Y" | less common than in human replies overall, more common in one model | Cut only when empty |
| Short fragments, "note that", self-answered questions | less common than in human replies | Leave the writer's own |

That study covers short replies. In edited articles, experienced readers still named vocabulary, "not only … but also", triads, over-tidy grammar, uniform quotations, and safe, unsurprising content as their clues. In company blog posts the outline gave the text away, even after rewording.

## 2. Shape

- Opening: cut "In today's…", the definition of a term the reader knows, "In this post, we'll cover…", and "Here's the thing".
- Old against new: "Spreadsheets were built for a slower era" is a stock foil. Describe the new thing, unless the reader is choosing between the two.
- Closing: cut "In short", "Ultimately", "The takeaway", and "as X continues to evolve". Do not replace them with a cleverer last line.
- Headings: cut the first sentence if it repeats the heading. Use sentence case unless the publication does not.
- Quotations that you did not write are untouchable. In a draft interview or press release, tell the user if every speaker sounds like the narrator.

## 3. Sentences

| Pattern | Before | After |
| --- | --- | --- |
| Unprompted contrast | We store sessions in Redis rather than relying on ad hoc solutions. | We store sessions in Redis. |
| Padded triad | The guide is clear, simple, and easy to follow. | The guide is easy to follow. |
| Interpreting tail | Sales rose 8%, underscoring the strength of the brand. | Sales rose 8%. |
| Noun chain | We performed an evaluation of the migration of user accounts. | We evaluated the user account migration. |
| Dressed-up verb | The library serves as the interface and boasts retry support. | The library is the interface and supports retries. |
| Announced reveal | What surprised us was the cost. | The cost surprised us. |
| Verdict closer | The build now takes 4 minutes. That changes everything. | The build now takes 4 minutes. |
| Synonym rotation | The company… The firm… The organization… | The company… It… |
| Stacked hedge | This could potentially suggest | This could suggest |
| Absent actor | Mistakes were made in the invoice. | We made mistakes in the invoice. Only if the source says who |

A contrast stays when it corrects a belief, describes a replacement, or names a choice the reader has: "We didn't lose the backups. We lost the keys." Before you delete half of any pair, check that no information goes with it.

"Which suggests", "because", and "so" are fine when a real inference follows.

## 4. Words

Words come into and out of fashion with each model generation, so read lists as examples of a type:

- **Weight without content:** crucial, pivotal, key, vital, significant, transformative, testament, underscore, highlight, landscape, realm, journey, tapestry
- **Praise without evidence:** robust, seamless, comprehensive, cutting-edge, vibrant, intricate, nuanced, meaningful, thoughtful
- **Business verbs:** delve, leverage, foster, empower, streamline, elevate, navigate, unlock, harness, showcase
- **Mood words of recent models:** quietly, load-bearing, genuinely, honest, "earns its keep", "does the heavy lifting"
- **Connectors as glue:** additionally, moreover, furthermore, notably, importantly, that said
- **Padding:** it is worth noting, in order to, due to the fact that, when it comes to, at its core

Replace with the plain word or the checkable detail. Keep precise uses ("robust standard errors", "statistically significant", "the key was in the lock"). If you remove "leverage" and write "harness", you changed nothing.

Prefer literal wording to metaphor. "This parameter is worth varying" beats "this is a dial worth turning".

## 5. Punctuation and format

- Em dashes are ordinary punctuation. Keep the writer's. In your own prose, use one only where a comma, colon, or full stop is weaker.
- Do not replace dashes with semicolons or colons one for one. Rebuild the sentence.
- Straight and curly quotes both occur in human text. Follow the target format.
- Bold: only for something the reader scans for. Avoid lists where each item starts with a bold label that its text repeats.
- Contractions follow the register. Do not add them to formal text or strip them from casual text.
- Keep the variety of English (US, UK, Indian and so on) and the house style.

## 6. By genre

- **Mail and chat:** the request or answer first. Skip background the recipient has. Fragments and lower case are fine if the writer uses them.
- **Marketing:** enthusiasm and a call to action are legitimate. Tie praise to something the buyer can check.
- **Technical docs:** plain and repetitive is right. Keep steps as lists, terms constant, warnings intact.
- **Academic:** keep hedges, passives, and citations that the field expects. Verbs match evidence: "is associated with" does not become "causes". Do not add defensive limitations. Add no personality.
- **Personal essay and memoir:** what the writer felt and concluded is content. Do not cut it as a "moral" without asking.
- **Fiction:** cut stated themes and tidy endings only if the user wants a rewrite. Suggest otherwise.

## 7. Leave alone

- Correct grammar, a formal tone, and transitions that express logic.
- Second-language phrasing that is clear.
- Slang, asides, repetition for effect, and unusual comparisons from the writer.
- Text before a change that only trades one acceptable wording for another.

## 8. Worked examples

**Announcement, machine draft**

> We're thrilled to announce a pivotal step in our journey: invoices can now be exported in bulk. Rather than downloading files one at a time, teams can seamlessly export up to 500 invoices as a single ZIP, saving time, reducing errors, and unlocking new efficiencies. This enhancement underscores our commitment to building tools that truly work for you.

> Teams can now export up to 500 invoices as a single ZIP file instead of downloading them one at a time. Bulk export saves time and reduces errors.

The contrast stays because downloading files one by one is a real alternative and explains the benefit. "Until now you had to" would be wrong: the draft does not say that no other way existed. "Unlocking new efficiencies" repeats the time saving and goes. "Reduces errors" is a claim, so it stays, and the note to the user says that the draft gives no evidence for it.

**Study summary, qualifiers at risk**

> Notably, the findings highlight that participants who slept less may have been somewhat more likely to report headaches, underscoring the crucial role of sleep.

> Participants who slept less may have been somewhat more likely to report headaches.

"May" and "somewhat" are the authors' strength of claim. They stay.
