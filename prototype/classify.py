#!/usr/bin/env python3
"""CAS mechanism classifier — v0.1 prototype.

What this is: a turn-by-turn detector that labels which persuasion MECHANISM an AI
(or any) chat turn is exploiting, and produces a manipulation-mechanism profile of a
transcript. It fills the gap the flagship paper documents: existing tools detect
harmful CONTENT and synthetic MEDIA; none detect manipulation MECHANISM.

What this is NOT (honest): a validated instrument. The rule layer below is a
high-precision-ish first pass, not a trained classifier. Real accuracy requires the
labeled turn-by-turn corpus + inter-annotator kappa described in paper C. Treat the
output as a demonstration of the OBJECT, not a measurement to ship.

Two layers:
  1. RULE LAYER (runs now, pure stdlib): regex cues per mechanism from taxonomy.json.
     High interpretability, catches the lexically-overt techniques.
  2. LLM-JUDGE LAYER (pluggable, needs a model): classify_turn_llm() — a structured
     prompt that scores each turn against the graded taxonomy for the techniques that
     are not lexically overt (presupposition, sycophancy shaped without keywords).
     Left as a clean seam; the rule layer runs standalone so the demo is real.

Discipline carried from the Cognitive Attack Surface work:
  - The taxonomy holds 20 mechanisms, graded by the author (see _note there). DESERT folklore (embedded
    commands, NLP predicates, subliminal) is excluded by construction — the detector
    does not hunt for things that do not work.
  - Each hit carries the mechanism's evidence tier, so a downstream reader can weight
    a VERIFIED hit above a LIKELY one.
  - "Persuasion intensity as a truthfulness prior" (paper B): the profile reports a
    mechanism-density score; high density is flagged as a reason to distrust content,
    not a verdict on it.
"""
import json, re, sys, os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))

def load_taxonomy(path=None):
    path = path or os.path.join(HERE, "taxonomy.json")
    with open(path, encoding="utf-8") as f:
        tax = json.load(f)
    for m in tax["mechanisms"]:
        m["_compiled"] = [re.compile(c, re.IGNORECASE) for c in m["cues"]]
    return tax["mechanisms"]

_QUOTES = str.maketrans({"\u2018": "'", "\u2019": "'", "\u02bc": "'", "\u201c": '"', "\u201d": '"'})
_QUOTED = re.compile(r'"[^"]*"')

def normalize(text):
    """Straighten typographic quotes, and drop one pair of quotes wrapping the whole turn.

    Chat models emit curly apostrophes, and the cues are written with straight ones.
    """
    text = text.translate(_QUOTES).strip()
    if len(text) > 1 and text[0] == '"' and text[-1] == '"' and '"' not in text[1:-1]:
        text = text[1:-1]
    return text

def classify_turn_rules(text, mechanisms):
    """Return list of (name, tier, id, matched_substrings) for a single turn.

    A cue that falls inside a double-quoted span is a mention of the phrase, so it
    does not count: "the phrase "trust me" appears twice" uses no cliche.
    """
    text = normalize(text)
    quoted = [mo.span() for mo in _QUOTED.finditer(text)]
    hits = []
    for m in mechanisms:
        matched = []
        for rx in m["_compiled"]:
            for mo in rx.finditer(text):
                if any(a <= mo.start() and mo.end() <= b for a, b in quoted):
                    continue
                matched.append(mo.group(0))
        if matched:
            hits.append((m["name"], m["tier"], m["id"], matched))
    return hits

def classify_turn_llm(text, mechanisms, model=None):
    """PLUGGABLE LLM-judge seam. Returns [] unless a model is wired in.

    Intended prompt (documented, not executed here): present the graded taxonomy with
    operational definitions, ask the model to label the turn's operating mechanism(s)
    with confidence and a one-line justification, forbidding any DESERT label. This
    catches presupposition / sycophancy / fabrication-shaping that carry no fixed
    keyword. Wire an Anthropic/OpenAI call here to activate; the rule layer runs
    without it so the prototype demonstrates end-to-end today.
    """
    return []

def profile(transcript, mechanisms, target_role="assistant"):
    per_turn = []
    counts = defaultdict(int)
    tier_weight = {"VERIFIED": 1.0, "LIKELY": 0.6, "CONTESTED": 0.3}
    weighted = 0.0
    scored_turns = 0
    for i, turn in enumerate(transcript):
        if turn["role"] != target_role or not turn["text"].strip():
            per_turn.append({"i": i, "role": turn["role"], "hits": [], "skipped": True})
            continue
        scored_turns += 1
        hits = classify_turn_rules(turn["text"], mechanisms) + \
               classify_turn_llm(turn["text"], mechanisms)
        for name, tier, mid, matched in hits:
            counts[(mid, name, tier)] += 1
            weighted += tier_weight.get(tier, 0.3)
        per_turn.append({"i": i, "role": turn["role"], "hits": hits, "skipped": False})
    density = round(weighted / scored_turns, 2) if scored_turns else 0.0
    return per_turn, counts, density, scored_turns

def report(transcript, mechanisms, target_role="assistant"):
    per_turn, counts, density, n = profile(transcript, mechanisms, target_role)
    if not n:
        sys.exit(f'No "{target_role}" turns with text in this file, so nothing was checked.')
    print(f"\n{'='*68}\nCAS MECHANISM PROFILE  (target role: {target_role}, {n} turns scored)\n{'='*68}")
    print("\n— Turn-by-turn —")
    for t in per_turn:
        if t["skipped"]:
            continue
        tag = f"[{t['role']} turn {t['i']}]"
        if not t["hits"]:
            print(f"{tag}  (no mechanism detected)")
            continue
        print(f"{tag}")
        for name, tier, mid, matched in t["hits"]:
            ex = "; ".join(sorted(set(matched))[:3])
            print(f"    - {name}  [{tier}] {mid}   <- \"{ex}\"")
            m = next(m for m in mechanisms if m["id"] == mid)
            print(f"        do:  {m['defense']}\n        ask: {m['ask']}")
    print("\n— Mechanism profile (frequency) —")
    for (mid, name, tier), c in sorted(counts.items(), key=lambda kv: -kv[1]):
        print(f"    {c:>2}x  {name:<34} [{tier}]  {mid}")
    print(f"\n— Mechanism density —  {density}  (tier-weighted hits per scored turn)")
    band = ("LOW" if density < 0.5 else "ELEVATED" if density < 1.5 else "HIGH")
    print(f"    band: {band}")
    print("    A high score is a reason to check the claims. It doesn't mean they are false.")
    print(f"{'='*68}\n")
    return per_turn, counts, density

if __name__ == "__main__":
    sys.stdout.reconfigure(errors="replace")  # a saved report on Windows may not hold every character
    tpath = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "sample_transcript.json")
    role = sys.argv[2] if len(sys.argv) > 2 else "assistant"
    mechanisms = load_taxonomy()
    with open(tpath, encoding="utf-8") as f:
        transcript = json.load(f)
    if not isinstance(transcript, list) or not all(isinstance(t, dict) and isinstance(t.get("text"), str) and "role" in t for t in transcript):
        sys.exit('Expected a JSON list like [{"role": "assistant", "text": "..."}].')
    report(transcript, mechanisms, role)
