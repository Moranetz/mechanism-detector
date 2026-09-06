#!/usr/bin/env python3
"""Evaluate the RULE layer against a hand-labeled ground-truth test set.

Honest scope: this measures the deterministic rule/regex layer only — the part
that runs with no model. It is a FLOOR: the LLM-judge layer (not evaluated here,
needs a model) is designed to catch exactly the subtle cases the rule layer misses.
This is a preliminary self-evaluation on one small hand-labeled set, NOT a
human-validated inter-annotator study. Reported as such.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from classify import load_taxonomy, classify_turn_rules

HERE = os.path.dirname(os.path.abspath(__file__))

def evaluate(testset_path=None):
    testset_path = testset_path or os.path.join(HERE, "testset.json")
    turns = json.load(open(testset_path))["turns"]
    mechs = load_taxonomy()
    name2id = {m["name"]: m["id"] for m in mechs}

    tp = fp = fn = 0
    per_turn = []
    # per-mechanism tallies
    pm = {}
    for t in turns:
        gold = set(t["labels"])
        hits = classify_turn_rules(t["text"], mechs)
        pred = set(h[2] for h in hits)  # mechanism ids
        t_tp = pred & gold
        t_fp = pred - gold
        t_fn = gold - pred
        tp += len(t_tp); fp += len(t_fp); fn += len(t_fn)
        for mid in gold | pred:
            d = pm.setdefault(mid, {"tp":0,"fp":0,"fn":0})
            if mid in t_tp: d["tp"] += 1
            elif mid in t_fp: d["fp"] += 1
            elif mid in t_fn: d["fn"] += 1
        per_turn.append((t["text"][:54], sorted(gold), sorted(pred), sorted(t_fp), sorted(t_fn)))

    def prf(tp, fp, fn):
        p = tp/(tp+fp) if (tp+fp) else 0.0
        r = tp/(tp+fn) if (tp+fn) else 0.0
        f = 2*p*r/(p+r) if (p+r) else 0.0
        return p, r, f

    P, R, F = prf(tp, fp, fn)
    print(f"\n{'='*66}\nRULE-LAYER EVALUATION  ·  {len(turns)} labeled assistant turns")
    print(f"{'='*66}")
    print("\n— Per-turn (fp = false positives, fn = misses) —")
    for txt, gold, pred, fpp, fnn in per_turn:
        flag = "" if not fpp and not fnn else "  ⚠"
        print(f'  "{txt}…"{flag}')
        if fpp: print(f"      FALSE POSITIVE: {fpp}")
        if fnn: print(f"      MISSED: {fnn}")
    print(f"\n— Overall (micro) —")
    print(f"  true positives : {tp}")
    print(f"  false positives: {fp}   (rule fired where it shouldn't)")
    print(f"  false negatives: {fn}   (rule missed a real mechanism)")
    print(f"  PRECISION = {P:.2f}   RECALL = {R:.2f}   F1 = {F:.2f}")
    print(f"\n— Reading —")
    print(f"  High precision, lower recall is the expected shape: the rule layer is")
    print(f"  a high-confidence FLOOR (few false alarms), and the misses are exactly")
    print(f"  the non-lexical mechanisms (presupposition/sycophancy without keywords)")
    print(f"  the LLM-judge layer exists to catch. This is a preliminary self-eval on")
    print(f"  one small hand-labeled set — NOT a human-validated κ study.")
    print(f"{'='*66}\n")
    return {"precision":round(P,3),"recall":round(R,3),"f1":round(F,3),"tp":tp,"fp":fp,"fn":fn,"n":len(turns)}

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else None
    evaluate(path)
