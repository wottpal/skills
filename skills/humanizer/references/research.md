# Research behind the rules

For maintainers and for users who ask why a rule exists. Not needed during an edit. Sources were read on 2026-12-28. Some are preprints, most test English, and they measure detection. None of them tested this skill, so the step from "this gives AI text away" to "write it like this" is an editorial inference.

## Findings and what follows from them

| Finding | Source | Rule |
| --- | --- | --- |
| 176 structural features separated AI from human company blog posts at 97.0 macro-F1, and at 96.1 after each model reworded its own post. Typical: thesis and outline up front, old against new, a closing that restates | [SlopShape](https://arxiv.org/abs/2609.15369v3), 2026 | Shape first; rebuild machine drafts. Word-level baselines scored even higher on unedited text, so shape is the durable signal, not the strongest |
| Narrative choices alone separated AI from human stories at 93.2 macro-F1. AI stories over-explain themes and prefer tidy, single-track plots | [StoryScope](https://arxiv.org/abs/2604.03136), 2026 | Cut stated morals and tidy symmetry |
| Of 23 popular tells, five held up over seven 2026 models: "rather than" (4.3 times), lists of three (3.3; the automatic counter failed its human check, corrected 3.0), newer vogue words (2.9), flagged words (2.4), em dashes (2.1). Seven were more common in human replies, including "it's not X, it's Y" (0.63) and short fragments (0.24). The best tell is missing from 85% of model replies | [Ouyang](https://mnemosyneresearch.com/findings/what-gives-away-ai-writing), 2026, not peer reviewed | Priorities in `english.md`; clusters only |
| Tuned models used present participial clauses at 2 to 5 times and nominalizations at 1.5 to 2 times the human rate. Base models were closer to humans | [Reinhart et al.](https://arxiv.org/abs/2410.16107), PNAS 2025 | Verbs before nouns; cut interpreting tails. Ouyang could not confirm the participle finding for 2026 models |
| Commercial detectors often judge base-model text human and tuned-model text not. They seem to track traces of instruction tuning | [Xu et al.](https://arxiv.org/abs/2605.19516), 2026 | Remove the assistant voice: balance, hedging, explaining, closing offers |
| Frontier models that explain their verdicts cite hedged assertions and stated morals for AI, exact factual and technical detail for humans | [Desai et al.](https://arxiv.org/abs/2611.26216), 2026 | Substance rules |
| Five frequent LLM users misjudged 1 of 300 articles by majority vote, also after paraphrasing and "humanizing". Clues: vocabulary (53% of explanations), sentence structure (36%), grammar and punctuation (25%), originality (24%), quotations (22%), clarity (20%) | [Russell et al.](https://arxiv.org/abs/2501.15654), ACL 2025 | Word swaps are not enough |
| Over 284 linguistic features, 30 models, and 10 domains, many previously proposed indicators depended strongly on context. Lexical richness was the robust exception | [El Attar et al.](https://arxiv.org/abs/2606.04177), 2026 | No fixed thresholds |
| Genre shapes style more than human or model authorship, and prompts for human-like text hardly change the main differences | [Rallapalli et al.](https://aclanthology.org/2026.findings-emnlp.1375/), EMNLP Findings 2026 | Genre decides what is odd |
| Generation and editing leave different traces. Edited text is much harder to tell from human text than generated text | [Shan et al.](https://arxiv.org/abs/2608.27855), 2026 | Repair a person's text instead of regenerating it |
| Rewriting the surrounding text made four model judges approve a planted change of meaning 23 to 60 points more often. A checklist of commitments cut this by 24 to 76 points | [Kaliutau](https://arxiv.org/abs/2611.37726), 2026 | Commitment check in step 6 |
| Recent GPT models add caveats that the material does not support when asked to make a paper hold up under review | [Liao et al.](https://arxiv.org/abs/2610.11355), 2026 | No new caveats |
| Asking Mistral 7B to sound more human made its text easier to detect. The detector also flagged 76% of formal human writing | [Creanga and Dinu](https://arxiv.org/abs/2610.03110), 2026 | Do not fake a human; no score promises |

## German and other languages

| Finding | Source | Rule |
| --- | --- | --- |
| German and English, GPT-3.5: longer words and steadier sentence lengths. German output: standardized morphology and syntax with simpler vocabulary. In German PubMed texts, more sentences opened with "dabei", "darüber hinaus", "zudem", "des Weiteren", "zusätzlich" | [Shaitarova et al.](https://aclanthology.org/2024.swisstext-1.9/), SwissText 2024 | Connectors, Vorfeld |
| Three German corpora: AI texts use less concrete words. Bundestag speeches: AI versions vary sentence structure less, overlap more between sentences, use more first-person plural. Lexical diversity differs in both directions. Differences depend on genre more than language | [Baumartz et al.](https://arxiv.org/abs/2612.02824), 2026 | Concreteness first, no universal German marker list |
| 19 annotators, 9 languages, 87.6% accuracy. Gaps: concreteness, cultural nuance, diversity of length, structure, and mood; English mixed into other languages. Readers do not always prefer the human text | [Wang et al.](https://arxiv.org/abs/2502.11614), 2025 | `other-languages.md` |
| 不是X，而是Y: 2.5 to 9.2 times the human rate in five models. 53% of the labelled uses were correct but unneeded | [Peng et al.](https://arxiv.org/abs/2610.22249), 2026 | Keep a contrast if the context makes the rejected half a live alternative |
| Korean: spacing, part-of-speech diversity, and comma use separate human from AI text | [KatFishNet](https://arxiv.org/abs/2503.00032), ACL 2025 | Korean row |

I found no large German study that counts individual words, dashes, or modal particles against native writers and current models. Those parts of `german.md` rest on editorial practice and on the skills below.

## Limits of detectors

- Lightly AI-polished human text is often flagged ([Saha and Feizi](https://arxiv.org/abs/2502.15666)). Honest light edits of abstracts were flagged at 38 to 80% ([Karr et al.](https://arxiv.org/abs/2608.11256)).
- Early detectors consistently misclassified second-language English writing ([Liang et al.](https://arxiv.org/abs/2304.02819)).
- Current commercial detectors can be accurate on unedited AI text. That does not make a score proof for a single edited document.

The literature also describes attacks on detectors, such as optimizing against scores or swapping look-alike characters. The skill leaves them out on purpose because they make text worse or tamper with it.

## Skills reviewed

This skill is written from scratch. It takes ideas, not text, from:

- [blader/humanizer](https://github.com/blader/humanizer) 5.0.2 (MIT): protection rules, voice samples, "weak alone" signals
- [marmbiz/humanizer-de](https://github.com/marmbiz/humanizer-de) 5.28.4 (MIT; pattern catalog CC BY-SA 4.0, derived from Wikipedia): German pattern families, claim and persona protection, false positives
- [m-dohmen/kein-ki-sprech](https://github.com/m-dohmen/kein-ki-sprech) (MIT): German genre norms, Streckverben, connectors
- [Nanako0129/sepia](https://github.com/Nanako0129/sepia) (MIT): research ledger that led to many of the studies above
- [harshaneel/humanize](https://github.com/harshaneel/humanize), [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop), [farrashaykar/not-just-x](https://github.com/farrashaykar/not-just-x), [AIScientists-Dev/academic-humanizer](https://github.com/AIScientists-Dev/academic-humanizer) (all MIT): English patterns, rebuilding from notes, academic claims
- Wikipedia: [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and [Anzeichen für KI-generierte Inhalte](https://de.wikipedia.org/wiki/Wikipedia:Anzeichen_für_KI-generierte_Inhalte)

Deliberately not adopted: adding "soul" or opinions, plausible-sounding invented specifics, bans on all adverbs, passives, or dashes, and numeric targets for sentence length.

## Updating

Models change with each release, so the word lists age first. Check new measurements before adding a pattern, note the models and language tested, and delete rules that no longer hold.
