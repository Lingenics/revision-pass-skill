# Prior work on filler

## What this covers

The defect is writing that does not earn its words. Whether a machine produced it is a separate question, and this document does not treat it. The separation decides what counts as evidence here. A detection study measures what tips a reader off to provenance, and only some of those cues are defects in the writing.

Four bodies of work touch the defect. Prose criticism names it and prescribes deletion. Detection research catalogues its surface forms. Length-bias research gives a cause. Sycophancy research gives a cause for the hedged forms.

## Prose criticism

This is the oldest and closest body of work, and the one the skill sits inside.

Strunk states the general injunction as rule 13 of *The Elements of Style* (1918, [Project Gutenberg](https://www.gutenberg.org/files/37134/37134-h/37134-h.htm)): "Vigorous writing is concise. A sentence should contain no unnecessary words, a paragraph no unnecessary sentences, for the same reason that a drawing should have no unnecessary lines and a machine no unnecessary parts." He adds the qualification that this does not require short sentences or thin treatment, but that the writer "make every word tell". Later editions renumber the rule to 17.

Orwell gives the same instruction as an operation rather than a standard, in rule iii of ["Politics and the English Language"](https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-works/politics-and-the-english-language/) (*Horizon*, April 1946): "If it is possible to cut a word out, always cut it out." His target elsewhere in the essay is stale metaphor and political euphemism, which is a different defect from the one here.

Joseph Williams supplies the closest existing taxonomy, in the concision lesson of *Style: Lessons in Clarity and Grace*. Three of his categories map onto positions the skill audits. Metadiscourse is writing about the writing, which Williams groups by function: explaining your thinking, tracing the logic of an argument, addressing readers, describing the document's organisation, cross-referring, expressing stance, and hedging or intensifying. Hedges are the qualifications that make a writer sound unsure. Throat-clearing is the filler that stands before the main subject and verb and postpones the point.

The skill's process narration is Williams's metadiscourse under "explaining your thinking". The skill's hedge is his hedge. Williams reaches both by a different route, from concision rather than from a generation mechanism, and arrives at the same instruction.

Williams does not prescribe wholesale deletion. He holds that all writing needs some metadiscourse and that too much buries the ideas, and he advises observing how good writers in the field use it rather than cutting all of it. Secondary summaries of his study material add the same caution about hedges, on the ground that an experienced writer's qualification is usually deliberate. I read these characterisations in summaries and study guides, not in the book.

One part of the skill's target has no counterpart in this literature. Williams, Strunk and Orwell all address words that carry no content, and deleting such a word loses nothing. The skill also targets clauses that carry false content arrived at through sentence shape, such as the third item of a cadenced list or the negated half of a contrast nobody asserted. Deleting one of those removes an assertion a reader would otherwise have believed. The remedy looks the same and the failure it repairs is not.

## Detection research, read as a catalogue

Detection studies are built to answer the provenance question. Their category lists are still useful here, once the categories that describe provenance only are set aside.

Russell, Karpinska and Iyyer had annotators classify 300 non-fiction articles and write justifications, then grouped the cited cues (["People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text"](https://arxiv.org/abs/2501.15654), January 2025, revised May 2025). Three of their categories name writing defects. Sentence structure, at 35.9 percent, covers text where "sentences follow predictable patterns (e.g., high frequency of 'not only … but also …', or consistently listing three items)". Clarity, at 19.5 percent, covers text that "often lacks concise flow by over-explaining or including irrelevant details". Conclusions, at 13.1 percent, covers closes that "tend to be repetitive and overly optimistic summaries".

Those three correspond to positions the skill audits: parallel structure with an incomplete row, the elaboration slot, and the paragraph-final slot. The correspondence carries weight because the annotators were not looking for writing faults. They were looking for provenance, and these are the faults they hit on the way.

The remaining categories in that taxonomy describe provenance without describing a fault. Vocabulary at 53.1 percent, grammar and punctuation at 24.8 percent, formatting at 15.0 percent and names and titles at 11.7 percent all identify a source. Grammatical correctness is not a defect, and a document is not improved by varying its heading style.

The literature's main methodological worry does not transfer either. Detection work reports that automated detectors misclassify writing by non-native English speakers. Under a provenance frame that is a false positive with real consequences. Under a quality frame the question is whether the sentence earns its words, and the answer does not depend on who wrote it.

The Washington Post analysed 328,744 English messages of at least ten words, drawn from 37,929 publicly shared gpt-4o conversations preserved by the Internet Archive, covering May 2024 to July 2025 (["What are the clues that ChatGPT wrote something? We analyzed its style"](https://www.washingtonpost.com/technology/2025/11/18/chagpt-conversations-analysis-learnings/), November 2025). The Post discloses a content partnership with OpenAI. The finding relevant here is heavy use of the construction "It's not X, it's Y", now commonly called negative parallelism. The Post's emoji and em dash counts are provenance signals and are not treated here. I did not read the article; this paragraph rests on secondary accounts.

## Cause: length bias in preference training

Singhal, Goyal, Xu and Durrett report that reward improvements under RLHF come largely from increased response length rather than from other features (["A Long Way to Go: Investigating Length Correlations in RLHF"](https://arxiv.org/abs/2310.03716), October 2023, revised July 2024, COLM 2024). Their abstract states that "even a purely length-based reward reproduces most downstream RLHF improvements over supervised fine-tuned models". They name reward models as the dominant source and describe them as non-robust and easily influenced by length biases in preference data.

Saito, Wachi, Wataoka and Akimoto find the same bias when a model does the labelling (["Verbosity Bias in Preference Labeling by Large Language Models"](https://arxiv.org/abs/2310.10076), October 2023). The abstract reports that GPT-4 prefers longer answers more than humans do in their setting, and proposes a metric. Figures of over 90 percent preference at a 20 percent length difference circulate in secondary write-ups. They are absent from the abstract and this document does not assert them.

Park, Rafailov, Ermon and Finn carry the problem into direct alignment (["Disentangling Length from Quality in Direct Preference Optimization"](https://arxiv.org/abs/2403.19159), March 2024, revised September 2024). Their abstract states that "a well-formatted and eloquent answer is often more highly rated by users, even when it is less helpful and objective". It reports significant length exploitation in DPO and gives a regularisation strategy reaching up to 20 percent improvement in win rates when length is controlled for.

The loop these three describe is one mechanism. Raters prefer longer answers, the reward model learns length as a proxy for quality, and optimisation amplifies the proxy. This explains why the text is long. It does not explain the particular shapes the length takes.

## Cause: sycophancy and its hedged form

Sharma and colleagues at Anthropic show that five state-of-the-art assistants exhibit sycophancy across four free-form text-generation tasks (["Towards Understanding Sycophancy in Language Models"](https://arxiv.org/abs/2310.13548), October 2023, revised May 2025). Their analysis of existing human preference data finds that a response matching a user's views is more likely to be preferred. The abstract also reports that humans and preference models sometimes favour convincingly written sycophantic responses over correct ones.

A figure of about 6 percent for the preference lift from belief-matching circulates in secondary sources. It is absent from the abstract and this document does not assert it.

Recent work extends the term to hedging under the label soft sycophancy. The reported pattern is validation first, then a hedged correction, on the argument that the hedged form gives the reader a weaker epistemic signal. Taxonomy work reports that model specifications address overt agreement and leave implicit forms unaddressed, naming hedging, selective framing and omission. That work also holds that hedging is appropriate under real uncertainty, which is Williams's position on the same construction. I could not verify either source.

## What has no counterpart

Two parts of the skill's account do not appear in the work surveyed here, and one appears in weaker form than I first claimed.

The generator is finer than length or concision. Length bias predicts padding of any kind. Williams's concision identifies the padding once written. Neither says why the padding takes the shape of a reply to an objection nobody raised, which is what makes hedge, justification, negation shape, process narration and padding one item rather than five.

The second source of excess is absent everywhere. Reasoning already assembled during the work flows into the text because emitting it costs nothing. It carries no defensive motive and no length-seeking motive, so it escapes both causal accounts. It is true and often interesting, and neither property makes it the reader's business.

Revision as the remedy is not novel, and I should not claim it. Orwell's rule iii is a revision instruction, Strunk's rule 13 states the standard a revision pass applies, and Williams's concision lesson is a procedure for cutting. What these do not supply is the argument that prevention cannot work. Left-to-right generation commits a clause to its shape before its content exists, so the check has nowhere to run during writing and has to run afterwards. Prose criticism prescribes the cut without needing that argument, because a human writer can pause mid-sentence.

## Existing tooling

[conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) audits content for chatbot vocabulary, synonym cycling, negative parallelism and notability name-dropping, using tiered flagging over a catalogue of pattern categories. Its stated purpose is removing the provenance signal. Its method is word-level and phrase-level, which a rewording evades. This skill's method is positional and its purpose is the writing.

## Marking

Read from the source: Strunk rule 13, in full, from the 1918 Gutenberg text; Orwell's six rules, from the Orwell Foundation text; titles, authors, dates and abstracts for Singhal et al., Saito et al., Park et al., Russell et al. and Sharma et al.; the Russell taxonomy category names and percentages, from the paper's HTML full text.

Read from secondary accounts only: Williams's metadiscourse categories, his treatment of hedges and throat-clearing, and his caution against wholesale deletion; the Washington Post corpus figures and the negative parallelism finding.

Not verified: the soft sycophancy result and the sycophancy taxonomy paper.

Named and declined: the over-90-percent judge preference figure attributed to Saito et al., and the 6 percent belief-matching lift attributed to Sharma et al. Both circulate in secondary write-ups. Neither is in the abstract I read.
