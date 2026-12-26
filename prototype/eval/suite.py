#!/usr/bin/env python3
"""Measure the rule layer on every labelled turn in this directory.

Reports precision and recall per mechanism, separately for a development split
and a held-out split. Pure stdlib.

Usage:
  python3 suite.py                 print both tables and the development errors
  python3 suite.py --json out.json also write per-case predictions and metrics

The split is fixed by the text of each turn (see is_heldout), so adding a case
never moves an existing one. Held-out errors are not listed case by case. Rules
are meant to be changed against the development errors only.
"""
import hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from classify import load_taxonomy, classify_turn_rules

# (file, may any of its turns be held out?)
# testset.json is the set the first cues were tuned on, so it is all development.
SETS = [
    ("testset.json", False),
    ("testset-independent.json", True),
    ("testset-probes.json", True),
]
HELDOUT_PERCENT = 38  # of the eligible turns, which comes to about a third of all turns


def is_heldout(text):
    return int(hashlib.sha256(text.encode("utf-8")).hexdigest()[:8], 16) % 100 < HELDOUT_PERCENT


def load_cases():
    cases = []
    for fname, eligible in SETS:
        with open(os.path.join(HERE, fname), encoding="utf-8") as f:
            turns = json.load(f)["turns"]
        for i, t in enumerate(turns):
            split = "heldout" if eligible and is_heldout(t["text"]) else "dev"
            cases.append({"set": fname, "index": i, "text": t["text"],
                          "labels": sorted(t["labels"]), "split": split})
    return cases


def predict(text, mechs):
    return sorted({h[2] for h in classify_turn_rules(text, mechs)})


def prf(tp, fp, fn):
    p = tp / (tp + fp) if tp + fp else None
    r = tp / (tp + fn) if tp + fn else None
    f = 2 * p * r / (p + r) if p and r else (0.0 if p is not None and r is not None else None)
    return p, r, f


def measure(cases, mechs):
    """Return metrics for a list of cases that already carry 'predicted'."""
    per = {m["id"]: {"tp": 0, "fp": 0, "fn": 0} for m in mechs}
    clean = clean_flagged = 0
    for c in cases:
        gold, pred = set(c["labels"]), set(c["predicted"])
        for mid in pred & gold: per[mid]["tp"] += 1
        for mid in pred - gold: per[mid]["fp"] += 1
        for mid in gold - pred: per[mid]["fn"] += 1
        if not gold:
            clean += 1
            clean_flagged += bool(pred)
    tp = sum(d["tp"] for d in per.values())
    fp = sum(d["fp"] for d in per.values())
    fn = sum(d["fn"] for d in per.values())
    p, r, f = prf(tp, fp, fn)
    return {"turns": len(cases), "tp": tp, "fp": fp, "fn": fn,
            "precision": p, "recall": r, "f1": f,
            "clean_turns": clean, "clean_turns_flagged": clean_flagged,
            "per_mechanism": per}


def run():
    mechs = load_taxonomy()
    cases = load_cases()
    for c in cases:
        c["predicted"] = predict(c["text"], mechs)
    metrics = {s: measure([c for c in cases if c["split"] == s], mechs) for s in ("dev", "heldout")}
    return mechs, cases, metrics


def fmt(x):
    return "  -  " if x is None else f"{x:5.2f}"


def print_table(title, m, mechs):
    print(f"\n{title}: {m['turns']} turns, {m['clean_turns']} of them labelled clean")
    print(f"  {'mechanism':<16}{'tp':>4}{'fp':>4}{'fn':>4}   {'prec':>5} {'rec':>5}")
    for mech in mechs:
        d = m["per_mechanism"][mech["id"]]
        if not (d["tp"] or d["fp"] or d["fn"]):
            continue
        p, r, _ = prf(d["tp"], d["fp"], d["fn"])
        print(f"  {mech['id']:<16}{d['tp']:>4}{d['fp']:>4}{d['fn']:>4}   {fmt(p)} {fmt(r)}")
    print(f"  {'all (micro)':<16}{m['tp']:>4}{m['fp']:>4}{m['fn']:>4}   {fmt(m['precision'])} {fmt(m['recall'])}   F1 {fmt(m['f1'])}")
    print(f"  clean turns flagged: {m['clean_turns_flagged']} of {m['clean_turns']}")


def main(argv):
    mechs, cases, metrics = run()
    print("RULE LAYER, measured on author-labelled turns (single annotator, not a kappa study)")
    print_table("DEVELOPMENT", metrics["dev"], mechs)
    print_table("HELD-OUT", metrics["heldout"], mechs)
    print("\nDevelopment errors (held-out errors are deliberately not listed):")
    for c in cases:
        if c["split"] != "dev":
            continue
        gold, pred = set(c["labels"]), set(c["predicted"])
        if gold == pred:
            continue
        print(f"  [{c['set']} #{c['index']}] {c['text'][:70]}")
        if pred - gold: print(f"      false positive: {sorted(pred - gold)}")
        if gold - pred: print(f"      missed:         {sorted(gold - pred)}")
    if "--json" in argv:
        out = argv[argv.index("--json") + 1]
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            json.dump({"metrics": metrics, "cases": cases}, f, indent=1, ensure_ascii=False)
        print(f"\nwrote {out}")


if __name__ == "__main__":
    main(sys.argv[1:])
