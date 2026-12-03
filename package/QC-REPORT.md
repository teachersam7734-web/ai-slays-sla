# Second quality review

AI Slays SLA 2.1.0 · 3 December 2026

## Specialist review

Three GPT‑6.2 Astra reviewers assessed IELTS, lexicography, and pragmatics in parallel. A fourth GPT‑6.2 Astra reviewer independently exercised the integrated instructions and selected original items.

| Area | Finding | Correction |
|---|---|---|
| IELTS scope | The original bridge led to a few representative tasks. It lacked a route to expert-level practice, section-by-section planning, and a consistent basis for discussing Band 8–9 evidence. | Added the [Band 9 roadmap](source/refs/exams/band-9-roadmap.md), [advanced original practice](source/refs/exams/advanced-practice.md), and `/ielts`. P20 selects the applicable skill, format and difficulty, including from generic `/write`, `/read` and `/speak` requests. |
| IELTS scoring and formats | An original Reading key blurred an explicit negative statement with an unreported underlying outcome. In review, some advanced items also had conflicting answer-form directions or needed a more explicit text clue. | Corrected the [existing key](source/refs/exams/original-practice.md), scoped the Listening and Reading instructions by question, and clarified the disputed clues. The new banks separate candidate prompts, reader scripts and coaching notes. The [parallel advanced tasks](source/refs/exams/advanced-transfer.md) supply unseen material for both variants across all four skills. |
| CEFR interpretation | Learners could read “C2” as an exact conversion or assign it from one section. | Explain IELTS’s published overall relationship, with 8.5 and 9 in the C2 range and 8 borderline. Report the measured task and scope separately. [IELTS and the CEFR](https://ielts.org/organisations/ielts-for-organisations/compare-ielts/ielts-and-the-cefr) |
| Collocations and lexical choice | The corpus workflow did not teach learners to choose among attested pairings by sense, frame, variety and register. | The [collocations guide](source/refs/lexis/collocations.md) covers evidence and different patterns. The [thesaurus guide](source/refs/lexis/thesaurus-synonyms-antonyms.md) covers sense-specific alternatives, antonym relations, derivation and specialist vocabulary with original examples and exercises. |
| Pragmatics and connotation | Earlier setting guides offered little support for ambiguous indirect meaning, commitments, certainty, prosody, or preserving meaning when mediating across languages. | Added [meaning in interaction](source/refs/pragmatics/meaning-in-interaction.md) and [connotation and stance](source/refs/pragmatics/connotation-and-stance.md). The routes distinguish wording, plausible interpretation and actual listener evidence. They include clarification, repair, audience fit and transfer. |

## Conversation and item checks

The [advanced fixtures](tests/scenarios.json) extend the 2.0 suite with eight cases. They cover Academic and General Training routing, mini-set scoring, overall CEFR mapping, sense-specific lookups, collocations, uncertain intent and connotative effect. The [independent forward test](tests/qc-2.1-forward.md) records simulated turns and checks selected keys against their stimuli.

## Package validation

Eleven automated checks passed. They cover guide discovery, content parity across both native packages, the Claude web skill and ChatGPT fallback knowledge, P01–P23, manifests, ZIP structure, links, command discovery, and the fallback instruction budget. The ChatGPT manifest passed the official Agent Plugins 1.0.0 JSON Schema. Run `python -B validate.py` from the extracted full bundle after `python -B build.py`.

The conversation checks exercise the written workflow. Hosted installation and live audio behavior require tests on the target surfaces. See [known limits](KNOWN-LIMITS.md).
