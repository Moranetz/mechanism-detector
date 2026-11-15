# Rule classifier and evaluation sets

`classify.py` takes a chat transcript, a JSON list of `{role, text}` turns, and labels which mechanisms each turn of the target role uses. It prints a turn-by-turn list, a frequency profile and a tier-weighted density score. Python 3, no dependencies.

```
python3 classify.py                         # sample_transcript.json, assistant turns
python3 classify.py transcript.json user    # another file, another role
```

## What it does

- `taxonomy.json` lists 20 mechanisms, each with an evidence tier, a definition and a set of case-insensitive regular expressions. `classify.py` reads it, and `../scripts/sync_taxonomy.py` copies it into the web page.
- Before matching, curly quotes are straightened. A cue inside a double-quoted span counts as a mention of the phrase and is skipped.
- `classify_turn_llm()` is an empty stub for a model-based judge. In this directory nothing calls a model.

## Measurement

`eval/suite.py` runs the rule layer over the three labelled sets in `eval/` and prints precision and recall per mechanism for a development split and a held-out split. `eval/score_predictions.py` scores a file of recorded judge labels, alone and joined with the rule layer. The top-level README has the current figures and their limits.

## Where it stops

1. The labels come from one author. There is no second annotator and no agreement statistic.
2. The rule layer matches wording. A presupposition or a piece of flattery with no stock phrase passes through it.
3. English only.
