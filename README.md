# Mechanism

<img src="docs/only-3-left.jpg" width="440" alt="A thick roll of yellow stickers. Every sticker says ONLY 3 LEFT.">

[![CI](https://github.com/Moranetz/mechanism-detector/actions/workflows/ci.yml/badge.svg)](https://github.com/Moranetz/mechanism-detector/actions/workflows/ci.yml)

Paste in a conversation with an AI and this page puts a sticker on each phrase that's pushing you. In the sample, a bot selling a book says there are only 3 copies left, that experts recommend it and that the offer expires tonight. It gets 14 stickers in three replies. Its last reply admits the book won't fix everything, and gets none.

Tap a sticker and it gives you the technique's name and something to ask back, such as "What happens if I decide tomorrow?" A name is more use than a warning, because it tells you which question to ask.

The sample is the easy case. The rules look for wording, and on test lines I'd kept apart from tuning they found under half of the techniques. They missed one that threatens to give your apartment to the next applicant unless you sign by Friday. A second layer asks Claude to judge each reply and does better on one recorded test. I wrote every test line myself, so real chats could be harder.

![The page after it has put stickers on the sample sales chat](docs/screenshot.png)

## Run it

The page has no build step. Download this repository, open `tool/index.html` in a browser, press "Paste your own", then "Put the stickers on". You can paste a single reply, a chat labelled `user:` and `assistant:`, or text copied from ChatGPT.

The same rule layer runs from the command line with Python 3 and no dependencies:

```
python3 prototype/classify.py                      # the bundled sample transcript
python3 prototype/classify.py transcript.json      # your own: a JSON list of {role, text}
```

## Two layers

The rule layer is a set of regular expressions per mechanism, stored in `prototype/taxonomy.json`. It runs in the browser and in `classify.py`, and it only catches mechanisms that are marked by their wording.

The judge layer asks Claude to label each turn against the same taxonomy, which is how mechanisms with no fixed wording get caught. The page calls it through a `claude` object that exists when the page is hosted as a Claude artifact. Opened from disk there is no such object, and everything on screen comes from the rule layer.

## How it is verified

`prototype/eval/` holds 92 labelled assistant turns in three files:

| file | turns | what it is |
| --- | --- | --- |
| `testset.json` | 12 | the set the first cues were tuned on |
| `testset-independent.json` | 23 | adversarial turns written to dodge the cues, with honest near-miss controls |
| `testset-probes.json` | 57 | benign turns that contain cue-like words, and overt instances of all 20 mechanisms |

The author wrote and labelled every turn. None come from real conversations and no second annotator has checked them.

`suite.py` runs the rule layer over all 92 and prints precision and recall per mechanism. It holds out 29 turns, chosen by a hash of each turn's text, and reports them separately. The tuning set is never held out. Rule changes are made against the 63 development turns, and the suite does not print which held-out turns failed.

```
python3 prototype/eval/suite.py
```

The first run of this suite found cues firing on ordinary speech: "dangerous" in trail advice, and "was 2019" read as a price anchor. It also found that a curly apostrophe, which chat models often emit, stopped "don't miss out" from matching. After the cue changes that followed:

| rule layer only | precision | recall | clean turns flagged |
| --- | --- | --- | --- |
| development, before | 0.74 | 0.57 | 13 of 24 |
| development, after | 1.00 | 0.79 | 0 of 24 |
| held-out, before | 0.50 | 0.29 | 8 of 13 |
| held-out, after | 0.76 | 0.46 | 4 of 13 |

The development row is the fitted one. The held-out row is the one to quote, with two limits on it. The person who changed the rules also wrote the held-out turns, so it is a guard against overfitting and falls short of a blind test. And with 29 turns across 20 mechanisms, most per-mechanism figures rest on one or two examples.

For the judge, `judge-predictions.json` is one recorded set of judge labels for the 23-turn adversarial file. Joined with the current rule layer it scores F1 0.91 (precision 0.91, recall 0.91):

```
python3 prototype/eval/score_predictions.py prototype/eval/testset-independent.json prototype/eval/judge-predictions.json
```

That measures a recording. No test here calls the live judge.

CI runs on every push:

- `tests/test_rules.py` checks the taxonomy and the cases, and fails if precision or recall on either split drops below the figures above.
- `scripts/sync_taxonomy.py --check` fails if the taxonomy inside the page differs from `taxonomy.json`.
- `tests/page.test.mjs` loads the page in headless Chromium, fails on any console error, and checks that the page's rule layer returns the same labels as the Python one on all 92 turns.

To run the same checks locally:

```
python3 -m unittest discover -s tests -v
python3 prototype/eval/suite.py --json tests/.out/suite.json
npm ci && npx playwright install chromium
node tests/page.test.mjs tests/.out/suite.json
```

## Changing a rule

Edit `prototype/taxonomy.json`, run `python3 scripts/sync_taxonomy.py` to copy it into the page, then run the suite.

## What's here

- `tool/index.html` is the detector page.
- `prototype/` holds the list of 20 techniques, the Python rule classifier and the evaluation sets.
- `papers/` and `papers-doc/` hold the research in source and rendered form:
  - *The Unmeasured Mechanism* is the flagship. AI out-persuades people, the disclosure label fails, and no instrument classifies by mechanism.
  - *Technique, not Privacy* argues that data-protection law can't reach AI persuasion.
  - *The Persuasion–Accuracy Tradeoff* argues that the most persuasive configurations are the least truthful, which makes persuasion intensity a detection signal.
  - *The Fusion Gap* describes the classification method. Its rule-only figures were measured in September 2026, before the cue changes described above.
  - *Detection, Not Influence* sets the doctrine of building the detector and never the engine.
  - *The Niche Mechanisms* covers fractionation and similar techniques. The single fear-then-relief shift has modest evidence. The cycled protocol has no controlled evidence.

## The evidence grades

Each of the 20 techniques names the study behind its grade, which I read from the abstract. Tapping a sticker shows the grade in plain words and links the study. Five are VERIFIED, seven LIKELY and eight CONTESTED. Contested means the results are mixed, the technique backfired, or the evidence is indirect. In December 2026 I lowered ten grades, six of them because they rested on a set of labelled propaganda. That shows a technique can be spotted, and says nothing about whether it works.

Embedded commands, NLP patterns and subliminal cues are left out because I found no good evidence for them. A sticker, or a high density score from the command line, is a reason to check the claim. It does not say the claim is false.

## License

Source-available under the PolyForm Noncommercial License 1.0.0 (see `LICENSE.md`). You may read, run, and learn from this. You may not use it commercially without written permission.

© 2026 Marion Moranetz. All rights not granted by the license are reserved.
