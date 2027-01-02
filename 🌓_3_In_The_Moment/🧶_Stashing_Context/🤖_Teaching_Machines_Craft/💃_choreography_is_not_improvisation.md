# 💃 Choreography Is Not Improvisation
**First created:** 2027-01-02 | **Last updated:** 2027-01-02
*Distinguishing prescribed movement, learned repertoire and contextually appropriate adaptation in computational craft.*

---

## 🛰️ Orientation

A machine can reproduce a sequence without possessing the judgement that originally made the sequence appropriate. This is not a criticism of choreography, nor an assertion that improvisation occurs without preparation. It is a distinction between the specification of an activity and the competence required to respond when its circumstances change.

Craft makes that distinction unusually tangible. A pattern can prescribe a sequence of stitches; a practitioner must still interpret the material in front of them. The sequence is useful precisely because it communicates an intention through an established repertoire. It cannot necessarily anticipate every variation in yarn, tension, orientation or construction history.

This node develops the movement and improvisation research within G05, following the distinction between repetitive execution and adaptive competence established in *Bot Farming Is Not Gaming*. The analogy is analytical: human dance research is not evidence that a computational system can knit.

## 🧠 Repertoire Is Not A Script

A repertoire is a collection of available techniques and relationships between them. A script specifies a particular sequence. A practitioner may acquire both, and a prescribed sequence may itself demand considerable judgement during execution.

The local documentary register records Hagendoorn's discussion of real-time movement composition through structured improvisational tasks (G05-D004). Ravn's investigation of dance improvisation also identifies openness and spontaneity within prescribed dance (G05-D005). These accounts caution against treating choreography and improvisation as mutually exclusive mechanisms.

Ravn and Høffding's two expert case studies describe deliberate control alongside spontaneity (G05-D006). The limited case-study scope matters: these accounts illuminate possible relationships between agency and movement, rather than establishing a universal mechanism of expertise.

Shimizu and Okada's study of improvised street dance records recombination of practised movements and the creative use of some errors (G05-D007). Improvisation need not mean inventing every movement anew. The practitioner may compose a response from a repertoire acquired through considerable prior work.

The computational question is consequently not simply whether a system can store more movements. It is whether it can recognise which movements are eligible, how they may be combined, and whether the resulting activity satisfies the relevant intention.

## 🧶 The Fabric Is A Participant In The Problem

Consider a practitioner knitting an established lace repeat. The pattern specifies a sequence of operations whose relationship produces a particular structure. The practitioner encounters a discrepancy: the expected loop is not where the instructions imply it should be.

Repeating the next instruction may compound the error. Selecting a different movement without understanding the discrepancy may do the same. The useful response begins by establishing what is known about the current construction and what remains uncertain.

| Circumstance | Prescribed Sequence | Contextual Response |
|---|---|---|
| Expected loop structure | Continue the repeat | Verify the relevant preconditions |
| Unexpected tension | Continue the same movements | Assess material behaviour and adjust within permitted bounds |
| Missing loop | Execute the next instruction | Diagnose the discrepancy before selecting recovery |
| Ambiguous orientation | Assume the usual working direction | Establish the local reference frame |
| Revised design intention | Complete the original sequence | Clarify the new requirements and assess feasible alternatives |

These examples are illustrative. They are not tested recovery procedures or instructions to perform an intervention on an actual garment. The appropriate response depends on the construction and the practitioner's authority.

A fabric is not an interchangeable backdrop against which a sequence takes place. Its changing structure is part of the state upon which subsequent operations depend. The material consequences of earlier movements constrain the movements available later.

## 🌀 Adaptation Is Not Arbitrary Variation

Improvisation is not a licence to disregard requirements. A novel movement may be inappropriate; a familiar movement may be exactly what the circumstances demand. Novelty is not a substitute for adequacy.

The proposed G05 adaptation model can be expressed as a cycle of repertoire, changed conditions, assessment, adaptive selection and validation. It inherits the conditional operation selection of CDOM and the bounded execution and recovery rules of AEIF.

| Stage | Question |
|---|---|
| Repertoire | Which techniques are available and applicable? |
| Changed Conditions | What differs from the expected state? |
| Assessment | Which observations support that interpretation? |
| Adaptive Selection | Which eligible response satisfies the authorised objective? |
| Validation | Did the response achieve its intended effects while preserving relevant invariants? |

Where critical information is unknown or conflicting, clarification or stopping may be the appropriate response. A system should not be rewarded for producing movement merely because movement is observable.

The distinction between a correction and a design change is particularly important. An unexpected eyelet might become an intentional design feature if the practitioner chooses to incorporate it. That does not make every accidental opening a successful improvisation. An authorised change of intention must be recorded separately from satisfaction of the original requirements.

## 🧿 Practice, Variation And Transfer

The local register records two timing experiments by Lee, Magill and Weeks in which random variable practice offered stronger support for schema-theory predictions than blocked practice (G05-D009). The register also records Van Rossum's critical review of 63 studies and 73 experiments, which found limited and inconsistent support for the variability-of-practice hypothesis (G05-D010).

These records must be read together. They do not establish that introducing arbitrary variation necessarily improves learning, or that a computational training curriculum based on variable textile practice will produce reliable transfer.

The distinction is relevant to evaluation design. Repeating a familiar sample can establish performance under familiar conditions. Varying a parameter may establish performance over a declared range. An unfamiliar construction or material may require a different assessment. A claim of trained policy transfer requires held-out evaluation without retraining or task-specific policy updates; performance after such updates answers another question. Adaptation within a trial must be declared separately from changes to the trained policy.

The reinforcement-learning records in G05 provide complementary methodological routes: Mnih et al. report a common architecture evaluated across 49 Atari games (G05-D001), while Cobbe et al. distinguish training and testing levels and develop procedurally generated evaluation environments (G05-D002–003). These records do not demonstrate transfer from gaming or dance to textile construction.

## 🧪 Testing Contextual Adaptation

A proposed comparison should hold the intended outcome and acceptance criteria constant where possible, while declaring the conditions that change. Where the objective itself changes, record both the original and revised acceptance criteria rather than treating them as interchangeable. The existing five G05 test conditions provide a route for this comparison.

| Condition | Illustrative Textile Task | Evidence Required |
|---|---|---|
| Familiar Task | Established sample | Baseline outcome and intervention record |
| Parameter Variation | Revised repeat count | Correct adaptation within declared range |
| Unfamiliar Instance | Held-out construction | Independent evaluation without retraining for transfer claims |
| Environmental Change | Changed material behaviour | Observed discrepancy, response and verified outcome |
| Changed Objective | Authorised revised fit | Explicit revised requirements and acceptance |

A successful outcome must be distinguished from a successful demonstration edited around failures. Record unsuccessful attempts, uncertainty, setup and assistance, and retain the complete trial denominator. A practitioner who diagnoses a discrepancy, supplies the correction or physically completes an operation has contributed to the result.

AEIF distinguishes clarification (I1), diagnosis or correction (I2), physical assistance (I3), and human completion of part of the task (I4). I0 denotes no task-specific human intervention after initiation, not absence of upstream human knowledge or preparation. IU denotes unknown intervention status. These proposed codes require consistent trial boundaries and separate recording of design, setup, execution, recovery, post-processing and acceptance. Multiple intervention codes may apply; I0 must not be assigned to the same trial interval as I1–I4. Acceptance by a practitioner should be recorded separately from execution assistance.

## ⚖️ Improvisation Is Also Relational

Leach and Stevens' contemporary dance research records variation in self-reported idea counts and quality with task and collaboration (G05-D008). This is a bounded observation about the reported measures, not proof that collaboration always improves creative performance.

Computational craft likewise needs to distinguish contributions rather than assigning the whole result to whichever system produced the final output. A practitioner may supply the objective, interpret the material, select an alternative or reject a proposed correction. These contributions are part of the activity, not inconvenient noise in a demonstration.

Accessibility is also a reason to preserve alternatives. Different bodily techniques may achieve equivalent structural outcomes. A system should not mistake a familiar movement for the only acceptable movement, nor demand that a practitioner reproduce a particular bodily technique when an appropriate alternative is available.

The practitioner retains authority over changes to the intended outcome and permission for physical intervention. The machine does not acquire that authority by demonstrating an ability to vary its movements. Teaching a system to improvise should not mean teaching it to overrule the person whose work it is assisting.

## 🔖 Research And Validation Boundaries

This manuscript draws on the two existing G05 documentary registers. The recorded sources are excerpt-level inspections; the original external publications were not reopened during drafting or this manuscript review. The seven movement and improvisation records receive dedicated development here, while the three reinforcement-learning records provide complementary methodological context. No record is counted again.

| Obligation | Outstanding Requirement |
|---|---|
| G05-Q01 | Compare scripted, reactive and learned execution under matched tasks |
| G05-Q02 | Evaluate trained policy transfer on held-out tasks without retraining |
| G05-Q03 | Record independent evaluation conditions and contamination controls |
| G05-Q04 | Test declared perturbations and record recovery |
| G05-Q05 | Compare proxy measures with independent outcome criteria |
| G05-Q06 | Record assistance, retraining and intervention |
| G05-Q07 | Recover EOT02 original rows and assess the limits of the analogy |

All seven obligations remain open. Foundational adaptive expertise literature, commercial bot farming evidence and craft-specific transfer experiments remain outstanding. The proposed comparisons have not been executed. No empirical threshold, validated taxonomy or claim of independent textile competence is established here.

---

## 🌌 Constellations
🧠 🌀 🧶 🧿 — Learned repertoire, contextual judgement and material adaptation.

---

## ✨ Stardust
computational craft, choreography, improvisation, embodied cognition, learned repertoire, adaptive competence, variable practice, contextual adaptation, practitioner authority

---

## 🏮 Footer

*Choreography Is Not Improvisation* is a living node of the **Polaris Protocol**. It contributes to the archive by distinguishing prescribed movement from contextual adaptation and establishing proposed routes for evaluating both.

> 📡 Cross-references:
>
> - [🎮 Bot Farming Is Not Gaming](./🎮_bot_farming_is_not_gaming.md) — *repetition and adaptive competence*
> - [🧠 The Unwritten Pattern](./🧠_the_unwritten_pattern.md) — *embodied practitioner knowledge*
> - [🧬 Context Dependent Operations](./🧬_context_dependent_operations.md) — *conditional operation selection*
> - [🌀 Automating Actions And Feedback Loops](./🌀_automating_actions_and_feedback_loops.md) — *bounded recovery and intervention*
> - [🧪 Physical Testing And Model Validation](./🧪_physical_testing_and_model_validation.md) — *comparative evaluation*
>
> 🏮 Return To:
>
> - [🤖 Teaching Machines Craft](./README.md) — *1up*
> - [🧶 Stashing Context](../README.md) — *2up*
> - [🌓 In The Moment](../../README.md) — *3up*
> - [🌌 Polaris Protocol — Root](../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-02_
