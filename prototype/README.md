# CAS mechanism classifier — v0.1 prototype

**Run it:** `python3 classify.py [transcript.json] [target_role]` (pure stdlib, no deps).
Default demo: `python3 classify.py` → runs on `sample_transcript.json`.

## What it does
Takes a chat transcript (JSON list of `{role, text}` turns), labels which persuasion **mechanism** each turn of the target role (default `assistant`) is exploiting, and prints a manipulation-mechanism profile + a tier-weighted density score. Fills the gap the flagship paper documents: detects *mechanism*, not *content* (toxicity) or *media* (deepfakes).

## How far this prototype goes (honest)
- **Runs today, end to end:** the rule layer (regex cues per mechanism, from `taxonomy.json`) produces a real profile — see the demo, which correctly lights up the pushy sales turns and correctly finds nothing in the honest hedged turn.
- **Encodes the discipline:** only SURVIVOR-tier mechanisms are in the taxonomy; DESERT folklore (embedded commands, NLP, subliminal) is excluded by construction. Each hit carries its evidence tier. Density is framed as a truthfulness prior (paper B), not a verdict.
- **The pluggable seam:** `classify_turn_llm()` is a documented stub for the LLM-judge layer that catches non-lexical techniques (presupposition/sycophancy without keywords). Wire a model in to activate; the rule layer runs without it.

## Where it stops (the gap to a product)
1. **Not validated.** The rule layer is a first pass, not a trained classifier. Real accuracy needs the labeled turn-by-turn corpus + inter-annotator κ from paper C.
2. **Precision/recall unmeasured.** No held-out test set yet; the demo shows the *object*, not an accuracy number.
3. **LLM-judge not wired.** Non-lexical mechanisms are under-caught until the seam is filled.
4. **English, lexical-first.** The SemEval multilingual taxonomy fusion (paper C) isn't in yet.

That's the honest line: this is a working demonstration of the instrument, built in one sitting. A shippable product is the corpus + validation + the LLM-judge — weeks of real work, not a prompt.
