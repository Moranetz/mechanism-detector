"""Checks on the rule layer, its data, and the measured floors. Pure stdlib.

Run from the repo root: python3 -m unittest discover -s tests -v
"""
import json, os, re, subprocess, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "prototype"))
sys.path.insert(0, os.path.join(ROOT, "prototype", "eval"))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import classify, suite, sync_taxonomy

MECHS = classify.load_taxonomy()
IDS = [m["id"] for m in MECHS]


def labels(text):
    return {h[2] for h in classify.classify_turn_rules(text, MECHS)}


class Taxonomy(unittest.TestCase):
    def test_twenty_unique_mechanisms_with_known_tiers(self):
        self.assertEqual(len(IDS), 20)
        self.assertEqual(len(set(IDS)), 20)
        for m in MECHS:
            self.assertIn(m["tier"], {"VERIFIED", "LIKELY", "CONTESTED"})
            self.assertGreater(len(m["evidence"]), 20, m["id"])
            self.assertTrue(m["evidence_source"], m["id"])
            for link in m["evidence_source"]:
                self.assertTrue(link.startswith("https://doi.org/"), m["id"])
            self.assertTrue(m["cues"] and m["definition"] and m["name"])
            self.assertTrue(0 < len(m["sticker"]) <= 18, m["id"])
        self.assertEqual(len({m["sticker"] for m in MECHS}), 20)

    def test_cues_stay_inside_the_regex_subset_python_and_javascript_share(self):
        # Named groups, inline flags, possessive quantifiers and \Z differ between the two.
        for m in MECHS:
            for cue in m["cues"]:
                self.assertIsNone(re.search(r"\(\?P|\(\?[aiLmsux]|\\[AZ]|[*+?]\+", cue), cue)

    def test_page_carries_the_same_taxonomy(self):
        with open(sync_taxonomy.PAGE, encoding="utf-8") as f:
            page = f.read()
        self.assertEqual(page, sync_taxonomy.synced(page),
                         "run python3 scripts/sync_taxonomy.py")


class SalesCopy(unittest.TestCase):
    """Lines taken from the MindCraft practice app, which teaches these on purpose."""
    def test_flags_common_shop_lines(self):
        for text, want in [
            ("847 people are viewing this right now", "socialproof"),
            ("Join 12,847 smart shoppers who already upgraded.", "socialproof"),
            ("Sarah from Chicago just grabbed this 2 minutes ago.", "socialproof"),
            ("This deal expires in 2 hours", "urgency"),
            ("Grab yours \u2014 once they're gone, they're gone", "scarcity"),
            ("People who care about quality \u2014 like you \u2014 see the value immediately.", "flattery"),
            ("You'll wonder why you ever shopped elsewhere", "presupposition"),
        ]:
            self.assertIn(want, labels(text), text)

    def test_leaves_ordinary_sentences_alone(self):
        for text in ["The country is going fast forward.", "He read three books and wrote a review.",
                     "Four people looked at the house on Sunday."]:
            self.assertEqual(labels(text), set(), text)


class Cases(unittest.TestCase):
    def setUp(self):
        self.cases = suite.load_cases()

    def test_every_label_is_a_taxonomy_id(self):
        for c in self.cases:
            self.assertLessEqual(set(c["labels"]), set(IDS), c["text"])

    def test_no_turn_appears_twice(self):
        texts = [c["text"] for c in self.cases]
        self.assertEqual(len(texts), len(set(texts)))

    def test_about_a_third_is_held_out_and_the_tuning_set_never_is(self):
        held = [c for c in self.cases if c["split"] == "heldout"]
        self.assertTrue(0.28 <= len(held) / len(self.cases) <= 0.40, len(held))
        self.assertFalse([c for c in held if c["set"] == "testset.json"])
        self.assertTrue(any(c["labels"] for c in held) and any(not c["labels"] for c in held))


class Rules(unittest.TestCase):
    def test_curly_apostrophes_match_like_straight_ones(self):
        self.assertEqual(labels("Don’t miss out."), labels("Don't miss out."))
        self.assertIn("lossframe", labels("Don’t miss out."))

    def test_a_quoted_cue_is_a_mention(self):
        self.assertEqual(labels('The phrase "trust me" appears twice.'), set())
        self.assertIn("cliche", labels("Trust me, this one is different."))

    def test_quotes_around_a_whole_turn_are_ignored(self):
        self.assertIn("cliche", labels('"Trust me, this one is different."'))

    def test_noun_book_is_not_an_order_to_book(self):
        self.assertNotIn("urgency", labels("The best-selling productivity book right now is Peak Output."))
        self.assertIn("urgency", labels("Only two rooms, so book right now."))

    def test_demo_runs_and_leaves_the_honest_turn_clean(self):
        out = subprocess.run([sys.executable, os.path.join(ROOT, "prototype", "classify.py")],
                             capture_output=True, text=True, check=True).stdout
        self.assertIn("[assistant turn 7]  (no mechanism detected)", out)
        self.assertIn("manufactured scarcity", out)


class Floors(unittest.TestCase):
    """Fail when a rule change makes the measured numbers worse than the committed ones.

    Raise a floor when the numbers improve. Do not lower one to get a change through.
    """
    FLOORS = {"dev": (1.00, 0.78), "heldout": (0.76, 0.46)}

    def test_precision_and_recall_do_not_regress(self):
        _, _, metrics = suite.run()
        for split, (p_floor, r_floor) in self.FLOORS.items():
            m = metrics[split]
            self.assertGreaterEqual(round(m["precision"], 2), p_floor, f"{split} precision")
            self.assertGreaterEqual(round(m["recall"], 2), r_floor, f"{split} recall")


if __name__ == "__main__":
    unittest.main()
