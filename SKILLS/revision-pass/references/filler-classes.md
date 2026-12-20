# Filler classes

Each entry gives the structural position, the mechanism that fills it, the test that adjudicates a hit, and a worked case.

## Contents

1. [Series filler](#1-series-filler)
2. [Contrastive displacement](#2-contrastive-displacement)
3. [Composed mechanism](#3-composed-mechanism)
4. [Invented specificity](#4-invented-specificity)
5. [Unattributed attribution](#5-unattributed-attribution)
6. [Morphological gloss](#6-morphological-gloss)
7. [Elaboration filler](#7-elaboration-filler)
8. [Closing generalisation](#8-closing-generalisation)
9. [Symmetry filler](#9-symmetry-filler)
10. [Scope filler](#10-scope-filler)
11. [Chronology filler](#11-chronology-filler)
12. [Intensifier as evidence](#12-intensifier-as-evidence)
13. [Frame substitution](#13-frame-substitution)
14. [Register vocabulary](#14-register-vocabulary)
15. [False range](#15-false-range)
16. [Scene-setting opener](#16-scene-setting-opener)
17. [Summary sandwich](#17-summary-sandwich)
18. [Closing uplift](#18-closing-uplift)
19. [Example inflation](#19-example-inflation)
20. [Analogy compulsion](#20-analogy-compulsion)
21. [Structural inflation](#21-structural-inflation)
22. [Compromise reflex](#22-compromise-reflex)
23. [Completion overclaim](#23-completion-overclaim)

---

## 1. Series filler

**Position.** Final item of a three-or-more item list.

**Mechanism.** English signals a series with the comma after item one, because two items take "A and B" with no comma. The commitment to a third item therefore lands several tokens before the third item exists. The slot then wants something parallel in grammar and matching in force, and the cheapest available filler satisfies both without being true.

**Test.** Restate the final item alone, as its own sentence, with its own quantifier. Isolation removes the parallelism that hid the quantifier. Check the isolated form against a source before checking the earlier items.

**Case.** "…no global counting, no cardinality comparison across a structure, and no property sensitive to cycles is expressible." Isolated, item three reads: "GF cannot express any property sensitive to cycles." Guarded unravelling preserves every atom inside a single guarded tuple, so ∃𝑥∃𝑦∃𝑧 (R(𝑥,𝑦,𝑧) ∧ E(𝑥,𝑦) ∧ E(𝑦,𝑧) ∧ E(𝑧,𝑥)) is a guarded sentence that detects a triangle. Verdict: overbroad. The narrow version holds — GF cannot express acyclicity of a relation as a whole, and GF detects cycles that lie inside a guard.

---

## 2. Contrastive displacement

**Position.** The trailing caveat slot after a bare claim.

**Mechanism.** A strong claim leaves a syntactic position open for qualification. A negated alternative fits that position, reads as qualification, and closes it. The pressure that would have produced the true qualification is discharged. This class does more damage than the others, because it removes content rather than adding it.

**Test.** Name who asserted the negated half. Where nobody did, cut it, then ask what qualification the vacated position wanted.

**Case.** "2EXPTIME-completeness is a real lower bound, not an artefact of the known algorithms." No asserter. The vacated position wanted the arity condition: Grädel proved GF satisfiability 2EXPTIME-complete in general and EXPTIME-complete for bounded arity (*On the Restraining Power of Guards*, JSL 64, 1999). The unqualified sentence is wrong for bounded arity.

---

## 3. Composed mechanism

**Position.** The clause after "because", "since", "which is why", "this explains".

**Mechanism.** The connective asserts that a mechanism exists and opens a slot for it. A mechanism composed backwards from the effect fits the slot as well as the true one, and reads better, because it was built to fit.

**Test.** Ask whether the mechanism was read off evidence or constructed to explain the effect. Then ask what the mechanism predicts beyond the case at hand, and check one such prediction. A composed mechanism usually predicts nothing else, or predicts something false.

**Case.** "The guarded fragment is decidable because guards keep quantification local." The clause sounds like a mechanism. The actual result runs through invariance under guarded bisimulation and the resulting tree-like model property, which supports a tree-automaton decision procedure. Locality is a gloss on the syntax, and it does not carry the proof.

---

## 4. Invented specificity

**Position.** Any figure, date, version, page number, or proper name in a sentence with no citation.

**Mechanism.** A specific number reads as evidence of having consulted something. The generation process supplies plausible magnitude without consulting anything, and a plausible magnitude is indistinguishable from a checked one at the surface.

**Test.** Attach a source in the same sentence or the next. Where no source is available, cut the figure and write the qualitative claim, or cut the claim.

**Note.** The risk scales with plausibility. A figure that looks obviously wrong gets checked. A figure that looks right does not.

---

## 5. Unattributed attribution

**Position.** Sentence-initial credibility framing.

**Mechanism.** "Studies show", "researchers have found", "it is widely accepted", "the field moved on" — each grants a claim the authority of a source without naming one. The construction also converts an outcome into an argument, which is a separate error: a prior outcome is data about an attempt, not a verdict on a design space.

**Test.** Name the source. Where none exists, cut the framing and let the claim stand or fall on its own. Where the claim is about a prior failure, replace the outcome with the mechanism: X failed because of Z, and this case does or does not inherit Z.

---

## 6. Morphological gloss

**Position.** Immediately after a technical term's first appearance, in an appositive or "which is" clause.

**Mechanism.** A term's morphology suggests a meaning. The gloss slot wants a short definition, and morphology supplies one at no cost. Terms of art whose name predates or diverges from their definition are where this fails.

**Test.** Check the gloss against the term's definition in a source, never against the term's parts.

**Cases.** "Guarded fragment" glossed as "the fragment where formulas guard against undecidability" — the guard is an atom relativising a quantifier. "Free variable" glossed via freedom. "Normal subgroup" glossed via typicality. "Regular expression" glossed via regularity of form.

---

## 7. Elaboration filler

**Position.** The sentence after a strong claim.

**Mechanism.** A strong claim opens an expectation of support proportional to its strength. Where support is thin, the slot fills with restatement in different words, or with a consequence that follows from the claim rather than evidence for it.

**Test.** Ask whether the second sentence adds a fact or repeats the first with new vocabulary. Restatement gets cut. A consequence presented as support gets relabelled or cut.

---

## 8. Closing generalisation

**Position.** Final sentence of a paragraph or section.

**Mechanism.** The closing position reads as summary, so its content gets processed as already-established rather than as newly asserted. Content that would draw scrutiny mid-paragraph passes unexamined here, and the position also invites a widening of scope beyond anything the paragraph supported.

**Test.** Move the sentence to the top of the paragraph and read it as an opening claim. Where it would need support in that position, it needs support in this one.

---

## 9. Symmetry filler

**Position.** The incomplete cell of any parallel structure — a table row, an enumeration, an "on the one hand / on the other" pair, a comparison with an empty side.

**Mechanism.** Parallel structures make gaps visible and make filling them feel like completion rather than assertion. A comparison table with an empty cell exerts more pressure than a missing sentence.

**Test.** Write "unknown" or "no equivalent" in the cell and read the structure again. Where the structure still works, the fill was filler. Asymmetric structures are legitimate output.

---

## 10. Scope filler

**Position.** Quantifiers and frequency adverbs — "most", "typically", "generally", "in practice", "usually".

**Mechanism.** These words assert a distribution. Distributions require measurement. The word supplies the shape of a measured claim at no cost, and it is rarely challenged because it already sounds hedged.

**Test.** Ask what the denominator is. Where no population was measured, either name the instances observed and their count, or cut the quantifier and state the single case.

---

## 11. Chronology filler

**Position.** Origin stories, "was first introduced by", "has since", "the field then moved to".

**Mechanism.** Narrative sequence is generated fluently and is expensive to verify. Dates, orderings, and priority claims arrive in the shape of history without a source.

**Test.** Check dates and priority against a citation. Priority claims are the highest-risk item in this class, since they are commonly wrong in the secondary literature the model absorbed.

---

## 12. Intensifier as evidence

**Position.** Modifier attached to a claim that has no citation.

**Mechanism.** The modifier asserts the property the sentence should demonstrate. It also marks, reliably, the spot where a source was wanted and did not arrive.

**Test.** Delete the modifier. Read the remaining sentence. Where it now looks unsupported, it was always unsupported, and the modifier was doing the work of a citation. Go get the citation.

**Case.** "a real lower bound" — delete "real" and the sentence needs Grädel 1999. That need was present before the deletion.

---

## 13. Frame substitution

**Position.** The verb or preposition relating two technical items — the relation slot of a sentence whose subject and object are both named.

**Mechanism.** A conventionalized metaphor family fills the relation slot without the relation being worked out. The families are universal donors: any two relata fit, the sentence closes grammatical and confident, and the frame reads as precision while deferring the question it appears to answer — is the relation entailment, requirement, consequence, loss, addition, or mere co-occurrence? One frame word also recruits the rest of its family through local coherence, so a "buys" upstream produces an "exchange rate" downstream.

The families, with their signature vocabulary:

- **Economic** — buys, pays for, at the price of, cheap, earns, owed, for free, selling point, cashing, exchange rate, currency, dividend. The global instructions ban this family outright; this class is its audit-time counterpart and extends the same test to the neighbours below.
- **Force and mechanics** — tension between, friction, pulls in opposite directions, leverage.
- **Construction and load** — load-bearing, scaffolding, cornerstone, pillar, bedrock, builds on.
- **Light and vision** — sheds light on, illuminates, through the lens of, blind spot.
- **Combat** — attacks, defends, silver bullet, arsenal, battle-tested.
- **Organism and health** — suffers from, pathological, degenerate, well-behaved, healthy.
- **Key and unlock** — the key insight, unlocks, opens the door to, gateway, the secret to.

**Test.** Two steps. First, substitute a plain verb naming a candidate relation — requires, loses, adds, secures, comes from, explains — and read the sentence. Where nothing is lost, the frame was filler and the plain verb stays; where the substitution is underdetermined, the sentence never knew its own relation, and that is the finding. Second, exempt terms with a technical referent in context: payoff in game theory, resource in linear logic, cost in complexity bounds, strength in proof theory, well-behaved and pathological in their established mathematical senses, betting vocabulary in subjective probability. The exemption test is whether the term has a definition with real relata here, never whether the term is common.

**Cases.** "Transfer is bought with interaction, and the exchange rate is sharp" — the real relation is exclusion with a threshold, and the rewrite is "transfer and interaction exclude one another, and the boundary is sharp". "There is a tension between expressiveness and decidability" — the relation is a theorem (the extension makes satisfiability undecidable), and "tension" asserted conflict without stating it. "This result sheds light on the structure of the proof" — substitute "explains" and nothing is lost, which shows nothing was being explained. Against these, "the frame rule costs |D|² entries" survives, because the cost is a measured quantity, and "a family of logics" survives, because the kinship has a definition.

**Note.** A field whose subject matter uses a family literally licenses the metaphorical spillover in prose written beside it — linear logic's resources license "spend", game theory's payoffs license "bet". The adjudication boundary runs through single sentences, not through documents or fields.

---

## 14. Register vocabulary

**Position.** Anywhere; the word is the position.

**Mechanism.** A vocabulary stratum from promotional and abstract-writing registers marks generated prose regardless of what the prose says: delve, dive into, tapestry, landscape, navigate, realm, journey, harness, unleash, foster, cultivate, elevate, supercharge, holistic, multifaceted, plethora, myriad, boasts, a testament to, underscores, at the intersection of, ever-evolving, game-changer. Unlike an intensifier, a register word asserts nothing — it is residue of the register the sentence was generated in.

**Test.** Delete, or substitute the plain word ("use" for "harness", "area" for "realm"), with one check: a literal use — an actual journey, an actual landscape — is not a hit.

---

## 15. False range

**Position.** A "from X to Y" span in prose.

**Mechanism.** The endpoints are chosen for cadence and the span asserts a coverage nobody verified — two poles implying everything between, which is the series filler's shape stretched over a domain.

**Test.** Name three things strictly between the endpoints that the text actually treats. Where the text treats only the endpoints, state the endpoints as a pair and drop the span.

**Case.** "From ancient syllogistic to modern proof assistants" heading a survey that discusses Aristotle and Coq. The span promises the Stoics, the medievals, Frege; the text has none of them. The honest sentence names the two.

---

## 16. Scene-setting opener

**Position.** The first sentence of a document or section.

**Mechanism.** The blog-post lede establishes an atmosphere before any claim: "in today's", "in an era of", "in the world of", "rapidly evolving", "fast-paced". Register mimicry at the one position every reader must pass through.

**Test.** Delete the opening sentence. Where the document still starts correctly, the sentence was scene-setting.

---

## 17. Summary sandwich

**Position.** The closing paragraph, marked by "in conclusion", "in summary", "to summarize", "overall", "ultimately".

**Mechanism.** The document announces what it will say, says it, and restates it. The third copy inherits the authority of the preceding text while adding nothing, and the marker words flag it reliably.

**Test.** Compare the closing paragraph against the opening one. Where the mapping is sentence-for-sentence, cut the closing and let the last substantive section end the document. A closing that ranks, decides, or states a consequence not yet stated is a conclusion and stays.

---

## 18. Closing uplift

**Position.** The final sentence, carrying trend vocabulary: "will continue to", "will only become more", "remains to be seen", "the future of", "as the field evolves".

**Mechanism.** The last slot fills with a favourable, forward-facing, unverifiable trend. The closing-generalisation class catches scope widening; this is its temporal variant, asserting a trajectory rather than a universal.

**Test.** A trend needs at least two observations that establish a direction. Ask for them.

---

## 19. Example inflation

**Position.** Invented examples, especially in matched pairs or threes — Alice and Bob, Acme Corp, `foo`, "imagine a scenario where", "let's say".

**Mechanism.** The example slot wants an instance, and an instance built from the definition fits it perfectly — which is the problem, because such an example restates the definition in costume rather than stressing it. A real example exercises an edge: a place where the definition could fail.

**Test.** Ask what the example would decide between two readings of the claim. An example that no misreading would fail is the definition repeated. One real case outranks three invented ones; find the real case or keep one invented one and say it is invented.

---

## 20. Analogy compulsion

**Position.** An unprompted analogy — "think of it like", "it's like a", "much like a" — mapping the explained thing onto a domestic scene.

**Mechanism.** The analogy arrives because explanation-shaped text contains analogies, not because a mapping exists. The domestic scene loses exactly the distinctions that made the thing worth explaining.

**Test.** Write down the mapping: which part of the analogy corresponds to which part of the thing, and where does the correspondence stop? An analogy that survives has a mapping; a compulsive one has a mood.

---

## 21. Structural inflation

**Position.** Headers, bolded-label bullet lists, numbered lists, and tables, wherever prose was wanted; recap paragraphs restating the table above them.

**Mechanism.** Structure reads as thoroughness, so generation tuned for apparent helpfulness over-produces it. This class is adjudication-only; the scanner's bullet and arity statistics mark candidates.

**Test.** For a numbered list, swap items two and three; where nothing changes, the numbers were decoration. For a header, ask whether a reader would link to the section; where not, it is a paragraph with a label. For a table, ask whether any column would ever be scanned independently. For a recap, delete it and read on.

---

## 22. Compromise reflex

**Position.** The verdict slot of any evaluative passage offered two options.

**Mechanism.** The generated answer blends the options ("a hybrid approach combining the strengths of both") or presents a menu where a recommendation was wanted. The blend reads as judiciousness and is a refusal to rank. Its sibling is the appended "However..." paragraph manufacturing balance for a one-sided case.

**Test.** Ask what the hybrid loses from each parent; a real synthesis can answer, a split difference cannot. For a menu, ask which option the evidence in the document itself supports; where the document knows, the menu was deference.

---

## 23. Completion overclaim

**Position.** Any first-person claim of verification or completion in an artefact — a report, commit message, pull-request description, or changelog: "thoroughly tested", "all edge cases handled", "verified against the specification".

**Mechanism.** The claim of having checked is generated by the same process as the content, with the same fluency, whether or not the check happened. This converts an unchecked claim into an audit trail, which makes it the most dangerous class in this catalogue.

**Test.** Point to the run: the command, its output, the failing case that now passes. A completion claim with no pointable run gets rewritten as what was actually done, or deleted.
