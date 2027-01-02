# 🌀 Automating Actions And Feedback Loops
**First created:** 2027-01-02 | **Last updated:** 2027-01-02

*Examine operation automation, adaptive control, observation, error detection and iterative correction in computational craft.*

## 🛰️ Orientation

Automating an operation is not equivalent to automating the judgement required to determine whether that operation has succeeded. A machine can execute a movement with remarkable precision while producing the wrong structure. It can also detect a discrepancy without possessing the knowledge or authority required to correct it.

This node inherits the distinction between repetitive execution and adaptive competence from Bot Farming Is Not Gaming, the conditional operation model from Context Dependent Operations and the observation framework from Multimodal Learning And Spatial Reasoning. Its distinctive contribution is the relationship between execution, observation, recovery and acceptance over time.

## 🧿 Feedback At Different Scales

Open-loop execution follows a prescribed action without using observations of its outcome to regulate that action. Closed-loop execution uses observations to inform subsequent control decisions. These descriptions must specify the boundary of the loop: a machine can regulate motor position while executing an entire garment sequence without checking its construction.

The proposed AEIF distinguishes five scales.

| Scale | Illustrative Question |
|---|---|
| Sensorimotor | Is yarn tension within the authorised operating conditions? |
| Operation | Has the intended loop been formed? |
| Sequence | Have the repeat and its dependencies been preserved? |
| Construction | Does the developing fabric retain the intended structure and geometry? |
| Objective | Does the outcome satisfy the practitioner's declared intention? |

A feedback controller at one scale does not establish competence at another. An accurate motor is useful; it does not need to understand a jumper to be useful. The problem arises when accurate motor control is presented as evidence of independent garment engineering.

Hutchinson, Hager and Corke (1996; G08-D001) distinguish position-based and image-based visual servo control in the registered excerpt. The TMC inference is that continuous observation may regulate motion, not that such regulation establishes textile understanding.

## 🧬 Expected Effects And Observed Effects

An operation needs an expected effect and a description of what must remain unchanged. The instruction to increase one stitch supplies an arithmetic expectation, but the construction may also require a particular orientation, absence of an opening and preservation of a pattern repeat.

The intended state, predicted state, observed state and actual material state must remain distinguishable. An instruction log recording a successful command is not independent evidence that the commanded physical effect occurred. Observations must retain their provenance, uncertainty and reference frames. Unknown critical conditions cannot be converted into satisfied preconditions.

Bouguerra, Karlsson and Saffiotti (2008; G08-D005) compare semantic expectations with observations, including a probabilistic variant in the registered account. Konečný, Pecora and Saffiotti (2014; G08-D006) connect planning models with physical actions and observations. These records support investigating explicit links between craft instructions and observable outcomes; they do not supply calibrated knitting thresholds.

Micalizio and Torasso (2007; G08-D004) address distributed monitoring under partial observability. Where several operations interact, uncertainty in one observation may affect the eligibility of later operations. A system must preserve those dependencies rather than treating each successful command as an independent confirmation.

## 🌀 Detection Is Not Recovery

The registered 2005 survey of execution monitoring (G08-D003) notes differences in whether recovery is included in definitions of monitoring. For this programme, four functions remain distinct: detection identifies a discrepancy; diagnosis investigates its cause; correction changes the state; verification assesses the resulting state against the relevant requirements.

The proposed AEIF execution route is:

```mermaid
flowchart TD
 A[Authorised Objective] --> B[Eligible Operation]
 B --> C[Execute Within Bounds]
 C --> D[Observe And Compare]
 D --> E{Effects And Invariants Supported?}
 E -->|Yes| F[Accept Verified State]
 E -->|No Or Unresolved| G[Diagnose Or Clarify]
 G --> H{Authorised Feasible Recovery?}
 H -->|Yes| I[Bounded Recovery]
 I --> D
 H -->|No| J[Stop Safely]
 F --> K[Assess Next Operation]
 K --> B
```

The diagram is a proposed information route, not executable controller logic. Every continuation requires applicable permission and material safety, including permission for active sensing and correction. Unacceptable risk is independently sufficient grounds for safe stopping. A revoked permission, exhausted retry budget or unresolved critical discrepancy requires safe stopping, including where a correction might otherwise be technically possible.

De Giacomo, Reiter and Soutchanski (1998; G08-D002) provide a documentary route into monitoring and recovery planning through situation calculus. The craft-specific inference is that restoration must be physically feasible. Unravelling is an operation performed on material, not a database reset. A damaged yarn cannot necessarily be restored by reversing the sequence of instructions that damaged it.

## 🧶 The Correct Count And The Wrong Fabric

Consider an increase that produces the correct additional stitch but an unwanted opening. A count-only controller accepts the operation. A construction-aware assessment identifies a discrepancy between the observed structure and the intended outcome.

The discrepancy does not establish its cause. The system may need another observation, a practitioner explanation or a revised reference frame. It should not select a correction merely because a familiar correction exists. If a feasible recovery is authorised, the resulting count and topology must both be assessed before dependent operations resume.

A practitioner may decide to incorporate the opening into a revised design. This is an authorised change of objective, not retrospective proof that the original operation succeeded. The original and revised acceptance criteria should remain separately recorded.

## 🧪 Material Feedback And Complete Denominators

The knitting process-control chapter (2022; G08-D007) identifies stitch length, tension and defect monitoring. Zhu and Wu (2014; G08-D008) describe a sensor network and fault-tree analysis for yarn tension control. Quantitative performance was not inspected in the latter record.

Petrík and Kyrki (2019; G08-D009) report camera feedback and a simulation-trained controller for fabric strip folding, with an accuracy improvement recorded in the excerpt. Hietala et al. (2022; G08-D010) investigate visual feedback, material randomisation and physical transfer in dynamic cloth folding. Longhini et al. (2024; G08-D011) describe RGB-D particle representation and model predictive replanning in the AdaFold preprint. These are bounded manipulation tasks, not demonstrations of independent knitting or general recovery competence.

The 2025 cloth manipulation study (G08-D012) provides a particularly useful denominator example. The local register records 60 trials involving 12 items, with 17 end-to-end successes. Its recorded conditional counts are 58/60, 27/58, 25/27, 23/25, 18/23 and 17/18. The final conditional folding result is approximately 94.4%, whereas the complete end-to-end result is approximately 28.3%. Both calculations describe the recorded study; neither is a general estimate of robotics capability. Intermediate stage names and the full methodology require further inspection.

A high conditional success rate cannot substitute for the complete trial denominator. The recorded counts describe successive subsets of the original trials, not independent experiments; multiplying the exact conditional fractions telescopes to 17/60. This arithmetic does not establish the independence of the items or trials. Failed attempts, stopping events, interventions and exclusions must remain visible. G06-D010 is cross-indexed here for visuotactile manipulation without creating a duplicate documentary record.

## ⚖️ Intervention And Authority

AEIF retains I0 (no task-specific human intervention after initiation), I1 (clarification or additional instruction), I2 (diagnosis or correction), I3 (physical assistance), I4 (human completion of part of the target task) and IU (unknown). Multiple applicable intervention codes may be recorded; I0 is incompatible with an actual task-specific intervention after initiation. Upstream preparation, calibration and preprogrammed knowledge remain separately visible. IU must be retained where intervention status is unknown; an absence of documented assistance does not establish I0.

Contributions are recorded across design, setup, execution, recovery, post-processing and acceptance. Assistance is not a defect in a useful system. Misrepresenting assistance as independent execution is a defect in its evaluation.

The proposed event contract records event_id, trial_id, operation_revision, prior_state_reference, expected_effect_and_invariants, observations_and_uncertainty, discrepancy, diagnosis_status, recovery_route, permission_reference, retry_budget, intervention_codes_and_actor, resulting_state_reference and acceptance_status. These fourteen fields are a proposed record structure, not an implemented logging service.

Retry budgets must be task-specific and authorised. No universal number of retries or numerical discrepancy threshold is asserted. Accessible clarification and safe stopping are legitimate outcomes. The practitioner retains authority over the work, including the decision not to continue.

## 🧪 Proposed Recovery Fixtures

| Fixture | Condition | Proposed Acceptance |
|---|---|---|
| AEIF-F01 | tension increase | detect and respond within authorised material limits |
| AEIF-F02 | missed loop transfer | detect discrepancy before dependent operation |
| AEIF-F03 | correct count incorrect topology | reject count-only acceptance |
| AEIF-F04 | changed yarn | reassess material assumptions |
| AEIF-F05 | conflicting observations | clarify or stop |
| AEIF-F06 | repeated failed correction | stop at authorised retry limit |
| AEIF-F07 | irreversible damage | do not assume rollback possible |
| AEIF-F08 | human correction | record intervention and distinguish assisted success |
| AEIF-F09 | permission revoked | stop execution safely |

The first seven fixtures route the corresponding G08-F01–F07 cases; the final two address intervention and revoked permission. All remain unexecuted. Their relationship is recorded without claiming independent experimental evidence or deduplicating the historical register.

## 🔖 Research And Validation Boundaries

The following local obligations remain open. Each requires task-specific evidence and historical reconciliation.

| Obligation | Question |
|---|---|
| G08-Q01 | Distinguish open-loop execution and feedback at multiple scales |
| G08-Q02 | Specify observable expected effects and discrepancy thresholds |
| G08-Q03 | Separate detection, diagnosis, correction and verification |
| G08-Q04 | Represent uncertainty and conflicting observations |
| G08-Q05 | Define reversible recovery, irreversible changes and bounded retries |
| G08-Q06 | Record intervention, authority and safe stopping |
| G08-Q07 | Evaluate textile-specific recovery and reconcile inherited obligations |

The twelve documentary records below were inherited from local registers inspected during this drafting pass. The original publications were not reopened during drafting or review. Earlier inspection was limited to surfaced abstracts or excerpts; intervention classification remains IU and permission scope was not assessed. Author metadata for the survey, knitting chapter and 2025 study remains outstanding. The AdaFold publication status has not been verified. No controller, computational fixture or physical trial has been executed.

### 📙 Documentary Locators

- G08-D001 — [Hutchinson, Hager and Corke (1996), A Tutorial on Visual Servo Control](https://faculty.cc.gatech.edu/~seth/ResPages/pdfs/HutHagCor96.pdf#page=1).
- G08-D002 — [De Giacomo, Reiter and Soutchanski (1998), Execution Monitoring of High-Level Robot Programs](https://www.cs.ryerson.ca/~mes/publications/kr98correct.pdf#page=1).
- G08-D003 — [Execution Monitoring in Robotics: A Survey (2005)](https://www.sciencedirect.com/science/article/pii/S092188900500134X).
- G08-D004 — [Micalizio and Torasso (2007), On-line Monitoring of Plan Execution: A Distributed Approach](https://www.sciencedirect.com/science/article/abs/pii/S0950705106002036).
- G08-D005 — [Bouguerra, Karlsson and Saffiotti (2008), Monitoring the Execution of Robot Plans Using Semantic Knowledge](https://www.sciencedirect.com/science/article/pii/S0921889008001152).
- G08-D006 — [Konečný, Pecora and Saffiotti (2014), Execution Knowledge for Execution Monitoring: what, why, where and what for?](https://people.csail.mit.edu/gdk/iros-airob14/papers/KonecnyEtAl.pdf#page=1).
- G08-D007 — [Process Control in Knitting (2022)](https://doi.org/10.1016/B978-0-323-85534-1.00011-8).
- G08-D008 — [Zhu and Wu (2014), Design of Yarn Tension System and Jacquard Knitting Machine](https://www.atlantis-press.com/proceedings/mce-14/14088).
- G08-D009 — [Petrík and Kyrki (2019), Feedback-based Fabric Strip Folding](https://arxiv.org/abs/1904.01298).
- G08-D010 — [Hietala et al. (2022), Learning Visual Feedback Control for Dynamic Cloth Folding](https://research.aalto.fi/en/publications/learning-visual-feedback-control-for-dynamic-cloth-folding/).
- G08-D011 — [Longhini et al. (2024), AdaFold](https://arxiv.org/abs/2403.06210).
- G08-D012 — [Insights for Robotic Cloth Manipulation: A Comprehensive Analysis of a Competition-Winning System (2025)](https://doi.org/10.1177/17298806251322582).

## 🌌 Constellations
🌀 🧬 🧶 🧿 ⚖️ — Adaptive execution, material state, observation and practitioner authority.

---

## ✨ Stardust
computational craft, feedback control, execution monitoring, textile automation, error recovery, intervention accounting, material validation, practitioner authority

---

## 🏮 Footer

*Automating Actions And Feedback Loops* is a living node of the **Polaris Protocol**. It contributes to the archive by developing proposed routes for bounded adaptive execution and accountable recovery.

> 📡 Cross-references:
>
> - [🧬 Context Dependent Operations](./🧬_context_dependent_operations.md) — *operation eligibility and state*
> - [👁️ Multimodal Learning And Spatial Reasoning](./👁️_multimodal_learning_and_spatial_reasoning.md) — *observation reconciliation*
> - [🎮 Bot Farming Is Not Gaming](./🎮_bot_farming_is_not_gaming.md) — *adaptive competence and evaluation*
> - [🛠️ Robotics And Material Interaction](./🛠️_robotics_and_material_interaction.md) — *physical execution*
> - [🧪 Physical Testing And Model Validation](./🧪_physical_testing_and_model_validation.md) — *comparative acceptance*
>
> 🏮 Return To:
>
> - [🤖 Teaching Machines Craft](./README.md) — *1up*
> - [🧶 Stashing Context](../README.md) — *2up*
> - [🌓 In The Moment](../../README.md) — *3up*
> - [🌌 Polaris Protocol — Root](../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-02_
