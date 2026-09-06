# Mechanism

A defensive instrument that reads an AI conversation and names **which psychological mechanism** each turn is using, turn by turn. It labels manipulation. It never generates it.

## Why mechanism-level

A binary "this is manipulative" is an alarm you can't act on. The specific mechanism is the actionable unit: which lever is being pulled tells you how to defend against it, who is running it, and whether it even works. It is the difference between "threat detected" and "ransomware exploiting a named CVE."

## What's here

- `tool/index.html` — the working detector. Paste an AI transcript, get turn-by-turn mechanism labels and a density score. A rule layer runs in the browser; a Claude judge (on your own account) catches the subtle, non-lexical mechanisms.
- `prototype/` — the taxonomy (20 evidence-graded mechanisms), the rule classifier, and the evaluation harness with its test sets.
- `papers/` and `papers-doc/` — the research, in source and rendered form:
  - **The Unmeasured Mechanism** — the flagship: AI out-persuades people, the disclosure label fails, and no instrument classifies by mechanism.
  - **Technique, not Privacy** — why data-protection law can't reach AI persuasion.
  - **The Persuasion–Accuracy Tradeoff** — the most persuasive configurations are the least truthful, which is itself a detection signal.
  - **The Fusion Gap** — the classification method, with the measured result below.
  - **Detection, Not Influence** — the doctrine: build the detector, never the engine.
  - **The Niche Mechanisms** — fractionation and the techniques whose real boundaries only graded evidence reveals. The single fear-then-relief shift is real and modest; the cycled protocol everyone sells has zero controlled evidence. The bound is the contribution.

## The measured result

On a 23-turn independent adversarial set, written to defeat the rule layer, the combined detector (rule + judge) scored F1 0.91 (precision 0.91, recall 0.91). The rule layer alone is a high-precision floor at F1 0.25; the judge supplies the recall. This is a preliminary self-evaluation with single-annotator ground truth. It is not a human-validated inter-annotator study, which is the next step.

## Discipline

The taxonomy carries only mechanisms with real behavioral evidence. Folklore that only sounds dangerous, like embedded commands, NLP patterns, and subliminal cues, is excluded by design rather than detected. Density is a truthfulness prior, not a verdict.

The commercial work, the founding case and the roadmap, is kept private.

## License

Source-available under the PolyForm Noncommercial License 1.0.0 (see `LICENSE.md`). You may read, run, and learn from this. You may not use it commercially without written permission.

© 2026 Marion Moranetz. All rights not granted by the license are reserved.
