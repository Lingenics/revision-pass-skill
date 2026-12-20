# Revision Pass Skill for LLMs

**This is a revision tool invoked that finds gaps in writing and asks, one at a time, whether anything true went into them.** It was built especially for drafts written with an AI assistant. 

Two kinds of false statement end up in a draft:

1. **False statements to be double checked against sources.** 
2. **Filler text put in by LLMs for no good reason other than to fill a slot.** 

**A skill.** `SKILL.md` holds instructions for an AI coding assistant — Claude Code and tools like it. The assistant loads them when you ask it to revise, check or tighten a piece of writing. You never run this yourself. You ask for a revision and the assistant picks the skill up. It then works the way described here, instead of giving your draft an ordinary read. 

**The LMM reads the skill and calls the scanner.**

**A scanner.** `scan.py` is one Python file that imports nothing outside the standard library. It reads a Markdown file and prints the places worth looking at, with the question to ask at each. It needs Python 3.12 or newer.

**The LMM reads the scanner output and makes revisions, does aditional fact checking, and cleans up LLM-style prose.**

## Where each part lives

The skill sits in `revision-pass-skill/`, in the layout an assistant loads it from.

- `revision-pass-skill/SKILL.md` — the entry point. What filler is, where it grows, and the procedure for working through a draft.
- `revision-pass-skill/references/filler-classes.md` — the full catalogue of LLM fillers to check.
- `revision-pass-skill/scripts/scan.py` — the scanner.

## Apache License 2.0

Copyright © 2026 LINGENIC LLC, WYOMING, USA. The terms are in `LICENSE`.

