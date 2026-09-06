---
title: "A Technique Problem, Not a Privacy Problem: why data-protection law cannot reach AI persuasion"
author: "Marion Moranetz"
date: "2026"
version: "v0.1. Core empirical claim VERIFIED against Hackenburg et al. 2025 (Science). Legal claims general; verify specific statutes before publication."
---

## Abstract

The instinct behind most AI-persuasion regulation is that the danger comes from what the machine *knows about you* — your data, your profile, your microtargeting surface — and that the remedy is therefore data protection. The largest controlled study of conversational-AI persuasion to date does not support that instinct: **how the model was optimized (post-training and prompting strategy) drove persuasiveness more than personalization or scale did.** AI's persuasive edge, on the best evidence available, is not primarily a function of your data; it is a function of the argument-shapes the model has been trained to deploy. *Data-protection* law (GDPR, CCPA) regulates the former and cannot reach the latter. This paper makes a scoped case: AI persuasion is substantially a *technique* problem; data-protection law is structurally aimed at the wrong object; and while technique-facing law is beginning to exist (the EU DSA's dark-pattern rule, the UCPD, FTC Act §5), none of it yet carries a *mechanism-classification standard* — which is the actual gap, and the correct regulatory and defensive object.

## 1. The finding that reframes the problem

Regulators are building the defense against AI persuasion out of data-protection law. The largest study of that persuasion to date says data is not where the influence lives.

Hackenburg et al. (2025, *Science*; arXiv:2507.13919) ran three experiments — N = 76,977 participants, 19 LLMs, 707 political issues, claims fact-checked against a corpus of 466,769. The central result: **post-training strategy boosted persuasiveness by up to 51%, and prompting strategy by up to 27%, while personalization and model scale had markedly smaller effects.** In a direct decomposition of what makes an AI persuasive, *how it was optimized to argue* dominated *what it knew about the target*.

This is consistent from the other direction. Salvi et al. (2025, *Nature Human Behaviour*) found that GPT-4 *with* personalization produced 81.7% higher odds of shifting agreement than a human (p<0.01); without personalization, GPT-4 was directionally ahead but *not* significantly so (p=0.31). So the technique claim rests on Hackenburg's within-AI decomposition, not on a clean technique-only human-comparison — the honest weight is on the former. Matz et al. (2024, *Scientific Reports*) add that personalized messages outpersuaded generic ones *even when the model was given only minimal instruction* naming the trait to target — the lift comes largely from the model's argument-generation, not from a rich data profile. Personalization is real but, on this evidence, secondary to technique.

## 2. Why data-protection law cannot reach it — and why the technique-facing law that can still lacks the instrument

Data-protection law — GDPR, CCPA/CPRA, and the microtargeting-restriction proposals modeled on them — operates on one object: **personal data.** It governs collection, consent, purpose limitation, and the right to restrict processing. Its theory of harm is that influence flows *through your data*, so controlling the data controls the influence.

But if the persuasive edge is substantially a property of the *model's training and prompting*, then:
- A model that holds **zero** personal data about you can still deploy the optimized argument-shapes that carry a large share of the effect. Strip personalization entirely and, per Hackenburg, you remove the smaller lever and leave the larger one intact.
- The regulated object (your data) and the operative cause (the technique) are **different things**, so a data-protection regime that perfectly protects the first leaves the second largely untouched.
- Consent is the wrong instrument: you cannot meaningfully consent to a technique you cannot see, and disclosure — the consent-adjacent fallback — is separately shown not to reduce the effect (flagship §4: labels did not lower AI-driven persuasion).

**The honest complication, and why it strengthens the thesis.** A body of law *does* reach technique rather than data: the EU DSA's Article 25 prohibits dark patterns; the Unfair Commercial Practices Directive and FTC Act §5 reach deceptive/unfair *conduct*; Susser, Roessler & Nissenbaum (2019) is the canonical account of manipulation as a covertness-and-technique harm distinct from data misuse. So the claim is not "no law reaches technique" — it is narrower and sturdier: **the law that reaches technique has no way to *measure which technique*.** DSA Article 25 bans dark patterns but supplies no mechanism-classification standard to adjudicate them at scale; §5 reaches deception case by case with no instrument. Data-protection law is aimed at the wrong object; technique-facing law is aimed at the right object but lacks the ruler. Both point to the same missing thing.

## 3. The correct object is the mechanism

If the cause is technique, the regulable and detectable object must be technique. That means classifying, in a given AI interaction, **which persuasive mechanism is operating** — appeal to authority, manufactured scarcity, sycophantic validation, fabrication, fluency saturation, personalization-based targeting — independent of what data the system holds. A mechanism-level instrument audits the *behavior of the system*, not the *data about the person*, which is precisely why it reaches what data-protection law cannot.

This also resolves a jurisdictional problem data-protection law creates: personal data is territorial and consent-gated, so data-based rules fracture across borders and platforms. A technique is observable in the output itself, in any language, with no access to the target's data — so mechanism-level detection is auditable where data-based regulation is not.

## 4. The policy implication, stated plainly

The current regulatory surface — California SB 243's disclosure requirements, the EU AI Act's Article 50 transparency obligations, and the privacy regimes underneath them — is built on the data theory of harm. If the empirical finding holds (and it is the largest study we have), then **the dominant policy instruments are structurally mismatched to the dominant cause.** Protecting data does not protect against a technique that needs no data. The missing layer is not more consent or more disclosure; it is a standard for measuring the technique — a manipulation-mechanism standard that regulates and detects what the system *does*, not what it *knows*.

## 5. Limitations
- The claim rests centrally on one (very large, peer-reviewed) study; replication of the technique-beats-personalization decomposition would strengthen it, and a single result should not be treated as settled law.
- "Privacy law cannot reach it" is an argument about the *object* of these statutes, not a claim that privacy protection is valueless — data harms are real and separate.
- The behavioral-vs-attitudinal caveat (Hackenburg 2026: attitude shift may not predict action) applies here too; the effect sizes are mostly attitudinal.

## References
Hackenburg, K., et al. (2025). The levers of political persuasion with conversational AI. *Science*. arXiv:2507.13919. · Salvi, F., et al. (2025). *Nature Human Behaviour*. arXiv:2403.14380. · Matz, S. C., et al. (2024). *Scientific Reports*. 10.1038/s41598-024-53755-0.
