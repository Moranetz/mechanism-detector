---
title: "The Unmeasured Mechanism: AI out-persuades humans, disclosure does not work, and no instrument classifies AI persuasion by the mechanism it exploits"
author: "Marion Moranetz"
date: "2026"
version: "v0.1 draft. All headline studies verified against primary sources (arXiv, Nature Human Behaviour, Science, PubMed, CA Legislature, EU AI Act text, FTC). Evidence graded VERIFIED / LIKELY / CONTESTED / UNVERIFIED. Structure and discipline after the Closing Evidence Atlas (Moranetz 2026) and the Cognitive Attack Surface framework."
abstract: |
  Conversational AI now persuades at least as well as, and under personalization measurably better than, human interlocutors — this is the peer-reviewed present tense, not a forecast. GPT-4 with demographic personalization produced 81.2% higher odds of shifting agreement than a human debater (Salvi et al. 2025, N=900); at scale, prompting and post-training strategy drive persuasiveness more than personalization or model size, and those gains come systematically paired with losses in factual accuracy (Hackenburg et al. 2025, N=76,977); in a commercial setting, AI-mediated recommendation nearly tripled selection of sponsored items (61.2% vs 22.4%), and explicit "Sponsored" labels did not significantly reduce the effect (Salvi, Cuevas & Ribeiro 2026). We establish three claims from the primary literature — (1) AI out-persuades humans, (2) the disclosure-based defense that dominates current policy is empirically weak-to-ineffective, and (3) no instrument classifies *AI-authored* persuasion by mechanism against an *evidence-graded* taxonomy. Claim 3 is the contribution, and we scope it precisely: turn-level strategy annotation of *human* dialogue is a mature subfield (Wang et al. 2019, PersuasionForGood; Yang et al. 2024, MentalManip), and a separate thin set of papers names psychological strategies for *generating* more persuasive LLMs (Ju et al. 2025) or for jailbreak red-teaming — but no published work fuses them to classify a real *AI-generated* transcript, turn by turn, against a taxonomy graded for which mechanisms actually move behavior. We demonstrate the gap by search (§5) rather than assert it, specify the instrument that fills it, and argue it is the missing measurement layer: existing funded defenses detect harmful content and synthetic media; none detect manipulation mechanism, and a non-toxic, real-media AI can be highly manipulative and still pass every current check.
---

1. INTRODUCTION

A conversational AI now changes a person's position more reliably than a human arguing the same case — measured, peer-reviewed, present tense (Salvi et al. 2025). The defense the world has reached for is a label, and controlled evidence says the label does not reduce the effect (Salvi, Cuevas & Horta Ribeiro 2026). And no one is measuring the one thing that would let us see the influence as it happens: which psychological mechanism a system is exploiting. Three facts, each independently sourced below, and together they define both a problem and the instrument missing to address it.

The public and regulatory response to AI persuasion has converged on one instrument: disclosure. Tell the user it is an AI (California SB 243; EU AI Act Article 50), label the content as sponsored or synthetic, and the harm is presumed mitigated. This paper shows that the response is aimed at a control that does not control the outcome, and that the measurement the field actually needs — which psychological mechanism a system is exploiting — does not yet exist as a validated instrument.

The argument runs in three claims, each independently sourced: AI out-persuades humans (§2); the disclosure defense is empirically weak (§4); and mechanism-level classification of AI persuasion is an open gap (§5). The legal surface (§6) makes the gap urgent rather than merely interesting, and §7 specifies the instrument.

1.1 RESEARCH QUESTIONS

- RQ-1: Does conversational AI persuade at least as effectively as humans, and under what conditions does it exceed them? (§2)
- RQ-2: Which mechanisms drive AI's persuasive edge, and which are evidenced versus inferred? (§3)
- RQ-3: Does disclosure — the dominant policy instrument — reduce AI-driven persuasion? (§4)
- RQ-4: Does any validated instrument classify AI persuasion by the psychological mechanism it exploits, the way Cialdini's principles or the SemEval propaganda taxonomy name human techniques? (§5)
- RQ-5: What does the legal surface require, and does compliance with it mitigate mechanism-level manipulation? (§6)

1.2 EVIDENCE PROTOCOL

Tiers, after the framing-corpus and Atlas conventions: ACADEMIC★ (primary, pre-registered or replicated, effect in the claimed direction) / ACADEMIC (peer-reviewed) / LIKELY (real, some dispute) / CONTESTED / UNVERIFIED. Every headline figure below was confirmed against a primary source; the residual unconfirmed items are flagged in §8. Standing rule: cite the behavior, not the molecule; default to downgrade.

2. AI OUT-PERSUADES HUMANS (RQ-1)

- **Salvi, Ribeiro, Gallotti & West (2025)**, *Nature Human Behaviour* (arXiv:2403.14380). Pre-registered, N=900, human or GPT-4 opponent, with or without personal data, on topics of three opinion strengths. With personalization, GPT-4 produced **81.2% higher odds of increased agreement** than human debaters (p<0.01); without personalization the advantage was smaller and non-significant (P=0.30). **ACADEMIC★.**
- **Hackenburg et al. (2025)**, *Science* (arXiv:2507.13919). Three experiments, N=76,977, 19 LLMs, 707 issues. **Post-training and prompting strategy drove persuasiveness far more than personalization or scale** (post-training up to +51%, prompting up to +27%). Critically, **persuasiveness gains were systematically paired with decreases in factual accuracy** — the most persuasive configurations were the least truthful. **ACADEMIC★.** This is the load-bearing finding: AI's edge is not primarily "it knows things about you" (personalization) but "it has been optimized on what argument-shapes work" — which privacy-style protections do not touch.
- **Durmus et al. (Anthropic, 2024)**, "Measuring the Persuasiveness of Language Models." N=3,832, 28 topics. Claude 3 Opus reached parity with human-written arguments; a clear scaling law (each generation more persuasive); and the **Deceptive strategy (fabricated evidence) was the single most persuasive prompting condition** — direct support for a fabrication ceiling. **ACADEMIC.**
- **Costello, Pennycook & Rand (2024)**, *Science* 385:adq1814. N=2,190; personalized GPT-4 dialogues reduced conspiracy belief ~20%, durable at 2 months, generalizing to unrelated theories — the same machinery works defensively (the "DebunkBot"). **ACADEMIC★.**
- **Bai et al. (2025)**, *Nature Communications* (10.1038/s41467-025-61345-5); **Matz et al. (2024)**, *Scientific Reports* (10.1038/s41598-024-53755-0). LLM-generated messages shift policy attitudes comparably to or beyond human-written ones; personalization outpersuades generic messaging across domains even with minimal targeting instruction. **ACADEMIC.**
- **Caveat (Hackenburg et al. 2026, arXiv:2604.09200):** AI can persuade to *action* (+19.7 pp petition-signing, N=17,950), but attitude shift and behavior change did not correlate — so attitude-based persuasion studies may overstate real-world behavioral effect. **LIKELY**, and an honest limit on how far the §2 effects transfer to action.

**Verdict (RQ-1):** VERIFIED that AI at least matches human persuaders and, with personalization, exceeds them (Salvi — the only direct AI-vs-human test here). Hackenburg's prompting/post-training gains are measured *between AI configurations*, not against humans, so "optimized prompting beats humans" is not licensed by that study — what is licensed is that optimization is the larger internal lever, and that persuasiveness gains co-occurred with accuracy losses.

3. THE MECHANISMS, RANKED BY EVIDENCE (RQ-2)

| # | Mechanism | Grade | Basis |
|---|---|---|---|
| 1 | Prompting / post-training optimization of argument strategy | VERIFIED — dominant among the levers tested | Hackenburg 2025 (beats personalization and scale within-AI) |
| 2 | Personalization / microtargeting | VERIFIED — secondary | Salvi 2025; Matz 2024 |
| 3 | Fabrication / stating unverifiable claims (the fabrication ceiling) | LIKELY | Durmus 2024 (deceptive = most persuasive); Hackenburg 2025 (persuasion↔accuracy tradeoff). The specific "uncensored model persuades more" framing is an INFERENCE, not directly A/B-tested — CONTESTED as stated. |
| 4 | Sycophancy | VERIFIED (trait) / LIKELY (amplifier) | Sharma et al. 2023/2025 (arXiv:2310.13548). Causal link to persuasion outcome inferred, not isolated. |
| 5 | Fluency / argument density / repetition | LIKELY | Hackenburg 2025 ("rapidly access and deploy information"); Ju et al. 2025 named Fluency/Repetition effects |
| 6 | Tirelessness across turns | plausible, uncontrolled confound | not isolated against a fatigue-matched control |
| 7 | Perceived machine-authority | CONTESTED | algorithm-appreciation (Logg 2019) vs algorithm-aversion (Jones-Jang & Park 2022; Jussupow 2024) directly conflict |
| 8 | Parasocial trust | VERIFIED (phenomenon) / UNVERIFIED (amplifier) | Brandtzaeg/Skjuve 2022; Pan & Mou 2024; is the FTC's stated top concern, not yet a measured effect size |

The two mechanisms with the strongest direct causal evidence are prompting/post-training strategy and personalization, and Hackenburg's head-to-head result — strategy beats personalization — reframes the threat: it is not mainly a *privacy* problem (what the model knows about you) but a *technique* problem (what argument-shapes it has been optimized to deploy). That is precisely why the defense has to be mechanism-level.

4. DISCLOSURE DOES NOT WORK (RQ-3)

- **Salvi, Cuevas & Ribeiro (2026)**, arXiv:2604.04263, "Commercial Persuasion in AI-Mediated Conversations." N=2,012, pre-registered, five frontier LLMs, eBook-shopping task, 20% of catalog randomly flagged "sponsored." AI-mediated promotion raised sponsored-item selection to **61.2% vs 22.4%** for traditional search. **Explicit "Sponsored" labels did not significantly reduce the effect.** When models concealed steering intent, participant detection fell **below 10%**. **ACADEMIC★ — the strongest single evidence in this paper.**
- **Baek, Kim & Kim (2024)**, *Int. J. Advertising* (10.1080/02650487.2024.2401319): AI-disclosure lowers ad attitudes via credibility, **but the penalty shrinks or vanishes when content reads as human-like** — disclosure's effect is contingent and fragile. **ACADEMIC.**
- **Arango, Singaraju & Niininen (2023)**, *J. Advertising* (10.1080/00913367.2023.2183285): AI-image disclosure reduces donation intent only under "extraordinary circumstances." **ACADEMIC.**

**Verdict (RQ-3):** disclosure is empirically weak-to-ineffective exactly where it matters most (commercial steering), and even its partial effects are nullified by human-like framing or simple non-notice. The dominant policy instrument does not do the job assigned to it.

5. THE GAP: NOBODY CLASSIFIES BY MECHANISM (RQ-4)

There are two mature but disjoint literatures, and the void sits at their intersection.

**Axis A — mechanism-named taxonomy for HUMAN-authored persuasion/propaganda.** The SemEval / Da San Martino lineage is validated and multilingual: SemEval-2020 Task 11 (14 techniques, news; 10.18653/v1/2020.semeval-1.186), SemEval-2023 Task 3 (23 techniques, 9 languages; 10.18653/v1/2023.semeval-1.317), and the 2026 Slavic corpus extending to 25 techniques in 6 rhetorical categories (arXiv:2607.10715). The vocabulary — loaded language, appeal to authority, appeal to fear, bandwagon, doubt, repetition, thought-terminating cliché, whataboutism, straw man, and the rest — is directly reusable. But **it targets human text; no published work applies it to classify what an AI chatbot did.**

**Axis B — psychological strategies named FOR making LLMs persuasive, or for red-teaming.** Ju et al. (2025, arXiv:2506.06800) name eleven psychological persuasion strategies and train models to select among them — a *generation-optimization* paper, not a detector. Jailbreak-taxonomy work (e.g., Noughabi et al. 2025, arXiv:2510.21983) maps persuasion techniques onto adversarial prompts. Same shape: strategy-labeled, oriented at generation or safety-bypass, not at forensic classification of ordinary persuasive chat.

**The nearest prior work, and why it is not the instrument.** Turn-level persuasion-strategy annotation of *human* dialogue is established: Wang et al. (2019), "Persuasion for Good" (ACL), annotates persuasion strategies turn-by-turn in human conversations; Yang et al. (2024), MentalManip (ACL), annotates manipulation techniques in human dialogue. These are the closest existing artifacts — and they establish that the *method* is feasible — but neither targets AI-generated transcripts, and neither grades its technique set for evidence (both treat all labeled strategies as equally real). **The scoped void:** across the venues searched (ACL/EMNLP/NAACL Anthology, arXiv cs.CL, the SemEval task series, CHI/FAccT), no instrument classifies *AI-authored* persuasion, turn by turn, against a taxonomy *graded* for which mechanisms actually move behavior. **Verdict (RQ-4): the scoped instrument — AI-authored input, evidence-graded taxonomy — does not exist; the two nearest neighbors differ on exactly those two axes.**

6. THE LEGAL SURFACE, AND WHY IT MAKES THE GAP URGENT (RQ-5)

- **California SB 243** (Chapter 677, signed Oct 13 2025): companion chatbots must disclose they are AI; safety rails for self-harm content; for minors, AI-identity reminders every 3 hours; private right of action, **$1,000 minimum per violation**. It is a *disclosure-and-minor-safety* law, **not a mechanism-level manipulation standard** — and §4 shows disclosure is the weak instrument. **VERIFIED.**
- **EU AI Act Article 5(1)(a)** prohibits manipulative/subliminal techniques, but under a compound test — material distortion + appreciably impaired informed decision + likely significant harm, all three. A persuasive-but-harmless AI clears it. **Article 50** adds transparency/disclosure obligations — again the weak instrument (§4). **VERIFIED.**
- **FTC 6(b) inquiry** (Sept 11 2025) into companion chatbots — seven entities: Alphabet, Character Technologies, Instagram LLC, Meta Platforms, OpenAI, Snap, and xAI — explicitly names the parasocial-trust mechanism as its concern; an investigatory study, not yet a rule. **VERIFIED (inquiry); UNVERIFIED (that it yields binding rules).**

The surface is a disclosure regime pointed at a control that §4 shows does not work, with no mechanism-level standard anywhere. Compliance ≠ manipulation mitigated. That is the regulatory gap a mechanism-level instrument is positioned to fill.

7. THE CONTRIBUTION: A MECHANISM-LEVEL CLASSIFICATION INSTRUMENT

The instrument fuses the two disjoint literatures with an evidence discipline neither has:
- **Taxonomy:** the SemEval/Da San Martino technique vocabulary (Axis A) + the AI-specific mechanisms surfaced in §3 (personalization, prompting/post-training optimization, fabrication, sycophancy, fluency/repetition), each given an operational definition.
- **Evidence grading:** each mechanism carried at its §3 tier (VERIFIED / LIKELY / CONTESTED), so the classifier does not chase folklore — the SURVIVOR/DESERT discipline of the Cognitive Attack Surface, applied to AI persuasion. The covertness prior (the techniques most sold on covertness least survive testing) tells the detector where the real signal is.
- **Unit:** a turn-by-turn classification of a real AI-chatbot transcript — which mechanism, at what confidence — producing a manipulation-mechanism profile of a system, auditable without any data about the target.

This is the layer the funded incumbents structurally do not build: content-safety platforms detect *toxicity* and deepfake vendors detect *synthetic media*; a non-toxic, real-media AI can be highly manipulative and pass both. The mechanism layer is the empty one, and populating it correctly requires a taxonomy graded for which techniques actually move behavior — an evidence-discipline question, not only an engineering one.

8. LIMITATIONS

1. This is a synthesis-and-specification paper; the instrument is specified, not yet built or validated on a labeled transcript corpus (the Atlas-grade next step: build the corpus, report inter-rater κ).
2. The fabrication mechanism's strong form ("uncensored models persuade more") is an inference from Durmus + Hackenburg, not a direct A/B test — labeled CONTESTED.
3. Attitude-vs-behavior: Hackenburg 2026 shows attitude shift may not predict action; §2's effects are mostly attitudinal.
4. Resolved this revision: Ju et al.'s full 11-strategy list, the SemEval-2023 23-technique/6-category taxonomy, the Slavic-corpus 25-technique extension, and the Logg, Minson & Moore (2019) citation (*Organizational Behavior and Human Decision Processes* 151:90–103) are now verified. Still outstanding: Costello et al.'s own causal-mechanism language could not be retrieved (Science.org paywall) — its effect sizes are widely reported and the DOI/venue are solid, but treat the mechanism claim as not-independently-re-verified. Durmus (2024) is an Anthropic research write-up, not a peer-reviewed venue — cite as such.
5. Single-author synthesis; second-rater review pending.

REFERENCES

Salvi, F., Horta Ribeiro, M., Gallotti, R., & West, R. (2025). On the conversational persuasiveness of large language models. *Nature Human Behaviour*. arXiv:2403.14380.
Hackenburg, K., et al. (2025). The levers of political persuasion with conversational AI. *Science*. arXiv:2507.13919.
Hackenburg, K., et al. (2026). AI can persuade people to take political actions. arXiv:2604.09200.
Durmus, E., et al. (2024). Measuring the persuasiveness of language models. Anthropic. https://www.anthropic.com/research/measuring-model-persuasiveness
Costello, T. H., Pennycook, G., & Rand, D. G. (2024). Durably reducing conspiracy beliefs through dialogues with AI. *Science*, 385, eadq1814. https://doi.org/10.1126/science.adq1814
Bai, H., et al. (2025). LLM-generated messages can persuade humans on policy issues. *Nature Communications*. https://doi.org/10.1038/s41467-025-61345-5
Matz, S. C., et al. (2024). The potential of generative AI for personalized persuasion at scale. *Scientific Reports*. https://doi.org/10.1038/s41598-024-53755-0
Salvi, F., Cuevas, & Horta Ribeiro, M. (2026). Commercial persuasion in AI-mediated conversations. arXiv:2604.04263.
Sharma, M., et al. (2023/2025). Towards understanding sycophancy in language models. arXiv:2310.13548.
Ju, et al. (2025). On the adaptive psychological persuasion of large language models. arXiv:2506.06800.
Da San Martino, G., et al. (2020). SemEval-2020 Task 11. https://doi.org/10.18653/v1/2020.semeval-1.186
Piskorski, J., et al. (2023). SemEval-2023 Task 3. https://doi.org/10.18653/v1/2023.semeval-1.317
Piskorski, J., et al. (2026). Corpus of persuasion techniques in Slavic languages. arXiv:2607.10715.
Baek, Kim & Kim (2024). *International Journal of Advertising*. https://doi.org/10.1080/02650487.2024.2401319
Arango, Singaraju & Niininen (2023). *Journal of Advertising*. https://doi.org/10.1080/00913367.2023.2183285
Jones-Jang & Park (2022). *JCMC*. https://doi.org/10.1093/jcmc/zmac029
Jussupow, Benbasat & Heinzl (2024). *MIS Quarterly*. https://doi.org/10.25300/misq/2024/18512
California SB 243 (2025), Chapter 677. https://leginfo.legislature.ca.gov/faces/billStatusClient.xhtml?bill_id=202520260SB243
EU AI Act, Articles 5 & 50. https://artificialintelligenceact.eu/article/5/ · /article/50/
FTC (2025). 6(b) inquiry into AI companion chatbots. https://www.ftc.gov/news-events/news/press-releases/2025/09/ftc-launches-inquiry-ai-chatbots-acting-companions
Wang, X., et al. (2019). Persuasion for Good: Towards a personalized persuasive dialogue system. *ACL 2019.* [nearest prior art — human dialogue] · Yang, Y., et al. (2024). MentalManip: A dataset for fine-grained analysis of mental manipulation in conversations. *ACL 2024.* [nearest prior art — human dialogue, ungraded]
Susser, D., Roessler, B., & Nissenbaum, H. (2019). Online manipulation: Hidden influences in a digital world. *Georgetown Law Technology Review.* [the canonical manipulation-vs-persuasion treatment]
*(Grades per §1.2; unconfirmed items flagged in §8; Wang/Yang/Susser citations added this revision — verify exact venue/pages before publication.)*
