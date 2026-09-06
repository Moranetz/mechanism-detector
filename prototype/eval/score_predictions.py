#!/usr/bin/env python3
"""Score a predictions file (the LLM-judge's labels) against a ground-truth test set,
and also score rule-only and rule+judge-union — so we can see what the ACTUAL product
(rule floor + LLM judge) achieves vs the rule floor alone.

Usage: python3 score_predictions.py <testset.json> <predictions.json>
predictions.json: {"predictions": [{"turn": <idx>, "labels": [ids...]}, ...]}
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from classify import load_taxonomy, classify_turn_rules

def prf(tp, fp, fn):
    p = tp/(tp+fp) if (tp+fp) else 0.0
    r = tp/(tp+fn) if (tp+fn) else 0.0
    f = 2*p*r/(p+r) if (p+r) else 0.0
    return p, r, f

def score(gold_list, pred_list):
    tp=fp=fn=0
    for gold, pred in zip(gold_list, pred_list):
        g, p = set(gold), set(pred)
        tp += len(p & g); fp += len(p - g); fn += len(g - p)
    return tp, fp, fn

def main(testset_path, pred_path):
    turns = json.load(open(testset_path))["turns"]
    preds_raw = json.load(open(pred_path))["predictions"]
    preds = {int(p["turn"]): [x for x in p.get("labels", [])] for p in preds_raw}
    mechs = load_taxonomy()
    valid = {m["id"] for m in mechs}

    gold = [set(t["labels"]) for t in turns]
    judge = [set(x for x in preds.get(i, []) if x in valid) for i in range(len(turns))]
    rule = [set(h[2] for h in classify_turn_rules(t["text"], mechs)) for t in turns]
    union = [rule[i] | judge[i] for i in range(len(turns))]

    print(f"\n{'='*60}\nDETECTOR EVALUATION — {len(turns)} turns, independent set\n{'='*60}")
    for name, pred in [("rule only", rule), ("LLM-judge only", judge), ("rule + judge (product)", union)]:
        tp, fp, fn = score(gold, pred)
        P, R, F = prf(tp, fp, fn)
        print(f"  {name:<26}  P {P:.2f}  R {R:.2f}  F1 {F:.2f}   (tp {tp}, fp {fp}, fn {fn})")
    print(f"\n  The 'rule + judge (product)' row is the real number for the shipped tool.")
    print(f"  Preliminary self-eval on one independent set — NOT a human-validated κ study.")
    print(f"{'='*60}\n")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("usage: score_predictions.py <testset.json> <predictions.json>"); sys.exit(1)
    main(sys.argv[1], sys.argv[2])
