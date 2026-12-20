---
name: revision-pass
description: Audits and revises existing prose for false filler — content that entered the text through sentence shape, parallelism, or discourse convention rather than through evidence. Covers the cadence triad, the contrastive that displaces a qualification, invented specificity, unattributed attribution, composed causal mechanisms, morphology-guessed glosses, closing generalisations, frame substitution — metaphor families (economic, force, light, construction, combat, organic, key-and-unlock) standing in the relation slot where a real relation belongs — and the register-level classes: register vocabulary, false ranges, scene-setting openers, summary sandwiches, closing uplift, example inflation, analogy compulsion, structural inflation, the compromise reflex, and completion overclaim. Use this skill whenever asked to revise, review, check, tighten, fact-check, or edit a draft; whenever asked "is this right", "what's wrong with this", or "why does it read like that"; whenever prose arrives for critique; and as the finishing pass on any long expository or technical piece before it ships. Prefer this over an unaided read, because filler survives unaided reads by construction. Do not use it for code review or short factual lookups.
---

# Revision pass

## What false filler is

Prose carries two kinds of false content.

The first kind comes from a false belief. The writer thought something wrong and wrote it down. An unaided read catches this whenever the reader knows better.

The second kind is filler. A structure opened a slot, and the slot got filled from what fits rather than from what is known. No belief was ever held, so no belief was ever checked. Filler survives an unaided read because it never presents as a claim under consideration — it presents as the completion of a pattern the reader is already inside.

This skill targets the second kind. The method is positional. Filler grows in predictable places, so the audit finds the places first and adjudicates second. Word-level bans get evaded by rewording. Position-level detection does not.

## Where filler grows

Twelve positions carry most of it. Read `references/filler-classes.md` for the full catalogue with tests and worked cases.

1. **Final item of a series.** The comma after item one commits the sentence to three or more items before item three exists.
2. **Second half of a contrast.** `not X but Y` occupies the syntactic slot where a qualification belongs, and closes it.
3. **Clause after a causal connective.** "because", "since", "which is why" open a mechanism slot. A plausible mechanism fits it as well as the true one.
4. **Sentence after a strong claim.** The elaboration slot demands content proportional to the claim.
5. **Paragraph-final position.** A closing generalisation inherits force from everything above it and gets read as summary rather than as assertion.
6. **Gloss following a technical term's first appearance.** A term's morphology supplies a plausible definition. "Guarded fragment" invites a guess about guarding.
7. **Any parallel structure with an incomplete row.** Tables, enumerations, "X does A, Y does B, Z does ___".
8. **The relation slot between two named technical items.** A metaphor family — economic, force, light, construction, combat, organic, key-and-unlock — fills the verb position without the relation being worked out. "X buys Y", "tension between X and Y", "X sheds light on Y" each accept any relata and defer the question they appear to answer. The test is substitution: a plain verb (requires, loses, adds, explains) that loses nothing shows the frame was filler, and terms with a technical referent in context (payoff, resource, cost with a measure) are exempt.
9. **Document and paragraph boundaries.** The first sentence attracts scene-setting ("in today's..."), the closing paragraph attracts the summary sandwich ("in conclusion" marking a third copy of the opening), and the final sentence attracts uplift — an unverifiable favourable trend ("will only become more important").
10. **Spans and examples.** "From X to Y" asserts a coverage chosen for cadence; invented examples (Alice, Acme, "imagine a scenario") restate the definition in costume instead of exercising an edge; the unprompted analogy ("think of it like a recipe") maps onto a domestic scene and loses the distinctions that mattered.
11. **The verdict slot.** Offered two options, generation blends them ("a hybrid approach") or returns a menu where a recommendation was wanted; the appended "However..." paragraph manufactures balance for a one-sided case.
12. **Claims of diligence.** "Thoroughly tested", "all edge cases handled" — verification claims generated with the same fluency as the content, whether or not the check ran. The test is a pointable run: command, output, the failing case that now passes. Register vocabulary (delve, tapestry, landscape, harness) is the degenerate case of all of these — words that assert nothing and delete on sight.

## Procedure

### Step 1 — Scan for positions

```bash
python scripts/scan.py <draft.md>
```

The scanner emits two things.

First, the arity distribution: how many lists the document holds at each length, counted over bullet runs and over prose comma-series separately. This is a document-level reading and it sizes the work below. A distribution clustered at three says the lists were chosen by sentence shape, so every list needs adjudication. A spread distribution says the arities came from the evidence, and the per-list checks then run on the flagged positions alone. The bullet figure is a count. The prose figure is inferred from punctuation and reads high at three, so confirm it by reading before acting on it.

Second, a worklist of flagged positions with a test attached to each. It finds positions, not errors. A high hit count on a good draft is normal, and every hit still needs adjudication.

Options: `--json` for machine-readable output, `--only triad,contrastive` to filter classes. The `arity-cluster` class carries the clustering finding when one fires.

Where no file exists (prose pasted into the conversation), write it to a temporary file and scan that. Do not skip the scan on the grounds that the text is short.

### Step 2 — Build the claim inventory

For each flagged position, extract the unit as a standalone proposition. This step does the work, and skipping it is what makes revision passes fail.

Isolation is the operation. A triad item restated on its own line, with its own quantifier, loses the protection the cadence gave it:

- In context: "…so no global counting, no cardinality comparison across a structure, and no property sensitive to cycles is expressible."
- Isolated: "GF cannot express any property sensitive to cycles."

The isolated form is checkable in a way the in-context form is not, because the reader now sees a quantifier attached to a subject. The in-context form hid the quantifier inside a rhythm.

### Step 3 — Adjudicate each unit

Three tests, applied in this order.

**Provenance.** Name where this unit came from: a source in hand, memory, or the sentence. Where the answer is "the sentence", the unit is filler and goes to step 4 regardless of whether it happens to be true.

**Verification.** Check the unit against a source. Tool-checkable claims get checked. Claims from memory get checked when they enter a comparison, including the ones that feel too obvious to check.

**Dependency.** Delete the unit. Does any later sentence rely on it? A unit that nothing depends on, and that no source supports, gets cut with no replacement.

### Step 4 — Assign a verdict

Four verdicts, and each has one action.

| Verdict | Condition | Action |
| --- | --- | --- |
| **True, sourced** | Check passed, source found | Keep. Attach the source inline. |
| **True, unsourceable** | Holds on reasoning, no source available | Keep. Mark unchecked in one line, positioned with the claim. |
| **Overbroad** | A narrower version holds | Rewrite to the narrow version. State the case count. |
| **False or empty** | Check failed, or no content survives isolation | Cut. Then look at what the cut exposed. |

The fourth verdict has a second half that gets skipped. Cutting a contrastive clause vacates a syntactic position, and that position often existed because a qualification belonged there. Ask what the sentence needed before checking the next item.

### Step 5 — Revise

Apply the verdicts in reverse document order, so earlier line numbers stay valid.

Where a cut leaves a paragraph shorter than its neighbours, leave it shorter. Length matching is itself a filler generator.

### Step 6 — Report

Produce two artifacts: the revised text, and a findings table.

```markdown
| Line | Class | Unit (isolated) | Verdict | Basis |
| ---- | ----- | --------------- | ------- | ----- |
| 14 | negated-series | GF cannot express any property sensitive to cycles | False | Guarded unravelling preserves atoms inside a guard; ∃𝑥∃𝑦∃𝑧 (R(𝑥,𝑦,𝑧) ∧ E(𝑥,𝑦) ∧ E(𝑦,𝑧) ∧ E(𝑧,𝑥)) detects a triangle |
| 15 | contrastive | The 2EXPTIME bound is not an algorithmic artefact | Empty | No asserter; vacated position wanted the arity condition (Grädel, JSL 64, 1999) |
```

State the count of units audited alongside the count found faulty. A pass that reports only its hits gives no information about coverage.

## Calibrating the audit

Not every flagged position holds filler. Three items are correct when three are supported, and a contrast is correct when someone asserted the negated half.

The failure mode in the other direction is real: an audit that cuts every triad produces prose with a two-item ceiling and loses true content. The test decides, and the shape only selects what gets tested.

Where the audit finds nothing faulty at a position, record it as audited and move on. Do not manufacture a finding to justify the pass.

## Auditing your own output

Self-audit runs worse than audit of another writer's text, because the same generation process that produced the filler also produces the judgment that the filler reads fine. Fluency is the shared cause.

Two adjustments help. Run the scanner rather than rereading, since the scanner has no access to the intent that made the sentence feel right. And check the units that feel most settled first, because confidence in an unchecked claim is the specific condition the gate exists for.

