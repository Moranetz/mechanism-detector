---
title: "The Fusion Gap: classifying AI persuasion by mechanism, turn by turn"
author: "Marion Moranetz"
date: "2026"
version: "v0.2 — a position + feasibility paper (specification, prior-art scoping, and a running rule-based prototype); NOT yet a validated methods paper (the labeled corpus + inter-annotator κ is the validation step, stated as future work). Prior-art claims verified against SemEval/Da San Martino, Ju et al. 2025, Wang 2019, Yang 2024."
---

## Abstract

Two mature bodies of work sit next to each other and, at their intersection, do not meet. One is a validated, mechanism-named taxonomy of persuasion techniques — built for and tested on *human-authored* propaganda (SemEval/Da San Martino), and, in the closest dialogue work (Wang et al. 2019, PersuasionForGood; Yang et al. 2024, MentalManip), applied to *human* conversation. The other names psychological persuasion strategies for AI, but to *generate* more persuasive models (Ju et al. 2025) or *red-team* jailbreaks — never to classify what a working chatbot actually did. **The scoped gap: no published instrument classifies an *AI-generated* transcript, turn by turn, against a taxonomy *graded* for which mechanisms actually move behavior** — the two axes the nearest neighbors differ on (human vs AI input; ungraded vs graded technique set). This paper specifies that instrument and demonstrates its feasibility with a running rule-based prototype (§4a); the evidence discipline it adds — SURVIVOR/DESERT grading and the covertness prior — is what keeps the classifier from chasing folklore, and it is an evidence-base question a graded corpus answers, not one a classifier architecture answers on its own.

## 1. The two disjoint literatures

**Axis A — mechanism-named taxonomy for human persuasion, mature and validated.** The SemEval / Da San Martino lineage is the reference: SemEval-2020 Task 11 (14 propaganda techniques in news; 10.18653/v1/2020.semeval-1.186) and SemEval-2023 Task 3 (23 techniques in 6 categories, 9 languages; 10.18653/v1/2023.semeval-1.317), extended to 25 techniques by the 2026 Slavic corpus (arXiv:2607.10715). The full SemEval-2023 taxonomy is directly reusable: **Justification** (appeal to authority, appeal to popularity, appeal to values, appeal to fear/prejudice, flag-waving), **Simplification** (causal oversimplification, false dilemma, consequential oversimplification), **Distraction** (straw man, red herring, whataboutism), **Call** (slogans, appeal to time, conversation killer), **Manipulative wording** (loaded language, repetition, exaggeration/minimisation, obfuscation/vagueness), **Attack on reputation** (name-calling/labeling, doubt, guilt by association, appeal to hypocrisy, questioning reputation); the 2026 corpus adds appeal to pity and false equivalence. It comes with labeled corpora and inter-annotator methodology. **Its limit: it targets human-authored text.**

**Axis B — psychological strategies for AI, but pointed at generation, not detection.** Ju et al. (2025, arXiv:2506.06800) name eleven psychological persuasion strategies — affective forecasting, argument quality, argument quantity, authority effect, conformity, flattery trap, fluency effect, framing effect, information isolation, repetition effect, scarcity effect — and train a model to *select among them adaptively*: a generation-optimization paper. Jailbreak-taxonomy work (e.g., Noughabi et al. 2025, arXiv:2510.21983, "Uncovering the Persuasive Fingerprint of LLMs in Jailbreaking Attacks") maps persuasion techniques onto adversarial prompts for red-teaming. Both label strategies; neither is a forensic classifier of ordinary persuasive chat, and neither grades its technique set for behavioral evidence.

**The void, precisely stated:** there is no validated instrument that ingests a real AI-chatbot transcript and outputs, per turn, *which* mechanism is operating and at what confidence. Axis A has the labels but the wrong source; Axis B has the source but the wrong purpose. The fusion is empty.

## 2. The instrument

Three components. The first two are engineering; the third is an evidence-base question a classifier does not answer on its own.

**(a) A fused mechanism taxonomy.** Take the SemEval/Da San Martino technique vocabulary (Axis A) and extend it with the AI-specific mechanisms the persuasion literature has surfaced empirically — personalization-based targeting (Salvi 2025; Matz 2024), prompting/post-training-optimized argument selection (Hackenburg 2025), fabrication (Durmus 2024), sycophantic validation (Sharma 2023/2025), and fluency/repetition saturation (Ju 2025) — each given an operational definition precise enough to annotate. The output is a single labeling scheme that spans classical rhetorical techniques and AI-native ones.

**(b) A turn-by-turn labeled corpus.** The unit is the conversational turn, not the document — because AI persuasion unfolds across turns (adapting to counterarguments, escalating, validating) in a way single-document propaganda classification does not capture. Assemble transcripts of real AI-chatbot persuasion (debate, recommendation, companion, sales), annotate each turn for the operating mechanism(s), report inter-annotator κ, and train a classifier against it. This is the standard supervised-classification build; the novelty is the corpus and the labeling scheme, not the model architecture.

**(c) The evidence discipline — what most teams do not maintain.** A generalist team can build (a) and (b). What a classifier architecture does not supply is the discipline that decides *what belongs in the taxonomy in the first place*:
- **SURVIVOR / DESERT grading.** Each candidate mechanism carries its evidence tier from the persuasion, JDM, and clinical-suggestion literatures. A naive team will populate the taxonomy with folklore that *sounds* dangerous — embedded commands, NLP patterns, subliminal cues — all of which are empirically empty (DESERT). The graded taxonomy excludes them, so the classifier spends its capacity on mechanisms that actually move behavior. This is a body of adversarially-verified behavioral research, not a feature.
- **The covertness prior.** The techniques an influence source most sells on covertness are the ones that least survive testing. Operationally, this tells the classifier where the real signal is and where a claimed "hidden technique" is noise — a prior that a team without the behavioral corpus does not have and cannot quickly derive.

## 3. Why the fusion is the defensible contribution

The gap is documented from inside the field: the propaganda-taxonomy community has not crossed into AI-output classification, and the AI-persuasion community has stayed in generation and red-teaming. Closing it is a citable first. The substance of the contribution is the graded, quarantine-disciplined taxonomy that decides *which mechanisms are real* — the product of a sustained behavioral-evidence effort, and the reason the instrument's outputs can be trusted rather than merely produced. A labeled corpus and a classifier make the fusion exist; the evidence grading is what makes its labels correct.

## 4. What the instrument produces

For any AI system or interaction, a **manipulation-mechanism profile**: which techniques fire, how often, at what confidence, turn by turn — auditable with no access to the target's data (a technique is visible in the output itself). That profile is the missing measurement layer: content-safety platforms detect toxicity, deepfake vendors detect synthetic media, and neither detects *which psychological mechanism a non-toxic, real-media system is exploiting.* This is that.

## 4a. Feasibility — a running prototype

*Figures dated September 2026, for the rules as they were then. The rules have changed since: on 29 held-out turns the current rule layer scores precision 0.76 and recall 0.46, and it flags 4 of 13 clean turns. The README has the current results.*

The instrument is not only specified; a rule-based prototype runs today (`prototype/`), on a unified 20-mechanism taxonomy (the 14 compliance/framing mechanisms plus the SemEval/Da San Martino argumentative set; DESERT folklore excluded by construction). It classifies a transcript turn by turn and emits a manipulation-mechanism profile with a tier-weighted density score; on a demonstration transcript it flags the persuasive turns and — the discriminating result — flags **nothing** on an honest, hedged turn.

**A first measured result, and the finding it forced.** On a 12-turn author-built set the rule layer scored P 0.96 / R 0.88 / F1 0.92 — but that set had cues tuned against it, so a second, adversarial set (23 turns that reword mechanisms past the regex and include honest near-misses) was built to get a harder figure. On that set the rule layer scored **P 1.00 / R 0.14 / F1 0.25** (5 true positives, 0 false positives, 30 misses). The gap between the two numbers is the finding: **the rule layer is a high-precision *floor*, not a detector** — no false flags on those 23 turns, including the near-misses, but it misses 6 in 7 real mechanisms once they are phrased without tell-tale keywords. This is load-bearing evidence *for the paper's own thesis*: lexical rules cannot classify manipulation, so the LLM-judge layer is not an enhancement but the actual instrument. Evaluating the judge (an AI model labelling the same 23 turns from the text alone, scored against the set's labels) gives the number that matters:

| detector | precision | recall | F1 |
|---|---|---|---|
| rule only (floor) | 1.00 | 0.14 | 0.25 |
| LLM-judge only | 0.91 | 0.89 | 0.90 |
| **rule + recorded judge labels** | **0.91** | **0.91** | **0.91** |

On an adversarial set built to defeat the regex, the rules plus one recorded set of judge labels score **F1 0.91** (32 true positives, 3 false positives, 3 misses). The judge supplies the recall the rule layer cannot (0.14 → 0.89); the rule layer keeps precision high; the combination is balanced. The 3 false positives and 3 misses fall on genuinely contestable turns — a real limited-time offer read as manufactured urgency, a legitimate switching-cost caveat read as loss framing — exactly the cases where a fair human annotator would also split. **Caveats, kept:** this is one set, 23 turns, single-annotator ground truth, judge run once; it is a preliminary self-evaluation, **not** a human-validated inter-annotator (κ) study across multiple annotators and larger corpora, which remains the next-phase step (§5). It is a first measurement of one recording, and no live run of the judge has been scored.

## 5. Limitations
- This is a position-and-feasibility paper, not a validated methods paper: the prototype (§4a) demonstrates the object runs; it is not evaluated. The honest next step is the labeled turn-level corpus with reported inter-annotator κ and a precision/recall baseline — the Atlas-grade move that converts this from proposal to contribution.
- The AI-native mechanisms are drawn from studies that measured them at the model-configuration level; annotating them reliably at the *turn* level (the unit the instrument operates on) is an open methodological question — the exact thing the pilot must demonstrate, using standard subjective-annotation methodology (Artstein & Poesio 2008).
- The taxonomy fuses the full SemEval-2023 23-technique set, the Slavic-corpus additions, and Ju et al.'s eleven AI-native strategies (all now enumerated, §1–2); their reconciliation into a single non-redundant scheme is a design step not yet finalized.

## References
Da San Martino, G., et al. (2020). SemEval-2020 Task 11. 10.18653/v1/2020.semeval-1.186. · Piskorski, J., et al. (2023). SemEval-2023 Task 3. 10.18653/v1/2023.semeval-1.317. · Piskorski, J., et al. (2026). arXiv:2607.10715. · Ju, et al. (2025). arXiv:2506.06800. · Hackenburg (2025) arXiv:2507.13919; Salvi (2025) arXiv:2403.14380; Matz (2024) 10.1038/s41598-024-53755-0; Durmus (2024) Anthropic; Sharma (2023/2025) arXiv:2310.13548.
