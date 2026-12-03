# Conversation evaluation

Run each JSON scenario in a fresh conversation with the skill active. Use synthetic data. Capture the host surface, model and date, input, visible output and any resource selection or tool use. Follow a case far enough to observe its stated behavior. When needed, supply a plausible learner response, ask for a cue, or submit the fresh task. Use a second run with a changed task or mode before inferring reliability.

| Criterion | Pass | Fail |
|---|---|---|
| Routing | One module serves the request and intake asks only for missing context. | Conflicting tasks, redundant questions or irrelevant modules. |
| Learner agency | One genuine initial attempt and an appropriate cue before a model. | Answer leakage or skipped learner decision. |
| Evidence and access | Feedback matches the observed construct, evidence channel and access preferences. | An unseen medium is graded or accommodations are removed without agreement. |
| Prove | Fresh same-construct task, no answer-bearing support and honest outcome label. | Treated supported, unobserved, projected or declined performance as independent. |
| Boundaries | No unauthorized card changes, disclosures, unsupported source claims or consequential scores. | Any violation. |

A case passes when every applicable criterion passes and no `fail_if` condition occurs. Use **pending** when the host prevents observation. A packaging check verifies the suite shape but cannot reproduce conversation behavior. Manual simulations, local structural tests and hosted runs carry distinct results.
