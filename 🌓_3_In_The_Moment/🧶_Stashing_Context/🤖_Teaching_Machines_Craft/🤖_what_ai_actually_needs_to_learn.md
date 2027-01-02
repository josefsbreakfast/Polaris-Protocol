# 🤖 What AI Actually Needs To Learn
**First created:** 2027-01-01 | **Last updated:** 2027-01-01
*Examine the information and capabilities required for reliable computational craft.*

---

## 🛰️ Orientation

A knitting pattern is not a complete description of knitting. It is a communication between people who already possess some of the knowledge required to interpret it. The apparent simplicity of the instruction is often the consequence of considerable expertise on both sides of that communication.

Teaching a machine craft therefore involves more than collecting patterns, photographing finished garments or translating abbreviations into executable commands. It involves identifying what the practitioner knows, what the construction requires, what can be observed, what remains uncertain and what the machine is authorised to do.

This node introduces the computational acquisition, representation, execution and validation of specialist knowledge. It connects the earlier Stashing Context work on practitioner authority, discoverability and computational tools to the specific problem of learning craft. Knitting is the continuous worked example, not a claim that every craft shares its material or procedural characteristics.

## 🧠 Knowledge Is Not A File Format

The distinction between possessing knowledge and articulating it is central to Polanyi's *The Tacit Dimension* (G01-D001). The situated learning research of Lave and Wenger (G01-D002–003), Suchman's work on situated action (G01-D004–005), and Hutchins' distributed cognition research (G01-D006) provide complementary routes into the problem. These are documentary foundations, not experiments establishing a particular machine-learning architecture.

A practitioner may know that a stitch feels wrong before being able to explain precisely why. A learner may understand an explanation but still be unable to reproduce the movement. A pattern may distribute information between a chart, written instructions, markers and the fabric itself. The relevant knowledge is not necessarily located in a single document or even in a single person.

The proposed Practitioner Knowledge Representation Framework (PKRF) separates ten dimensions. They are overlapping descriptions of competence, not a ladder on which a practitioner must progress.

| Dimension | Example |
|---|---|
| Declarative | Know what a purl stitch is. |
| Procedural | Know how to form it. |
| Conditional | Know when to select it. |
| Perceptual | Recognise stitch orientation. |
| Sensorimotor | Coordinate needles and yarn. |
| Diagnostic | Identify an incorrectly formed stitch. |
| Corrective | Recover a dropped stitch. |
| Anticipatory | Identify a future shaping conflict. |
| Distributed | Use markers, charts, tools and other practitioners. |
| Social | Understand teaching practices and conventions. |

Tacitness and embodiment cut across these dimensions. Neither should be treated as a residual category into which all difficult information can be deposited. Some information is simply undocumented; some can be articulated with appropriate elicitation; some requires practice or physical observation. The distinction is itself a research question.

## 🧬 One Instruction, Several Operations

Consider the instruction *increase one stitch*. Its numerical effect is clear: the count should increase by one. Its physical implementation is not necessarily clear. A left-leaning lifted-strand increase, a right-leaning increase, a yarn over and knitting into the front and back of an existing stitch can all increase the count by one. They do not produce identical structures.

The practitioner may need to preserve a lace repeat, avoid an eyelet, maintain a rib sequence, select a layer in double knitting or establish the local orientation of a Möbius construction. A method that is suitable in one context may be unsuitable in another. A pattern may explicitly prescribe a technique; where it does not, the machine should not mistake an unspecified preference for permission to invent one.

The proposed Context-Dependent Operation Model (CDOM) distinguishes procedural, structural, material, geometric, execution, intentional, practitioner and permission states. It also distinguishes intended, predicted, observed and actual states. An actual physical condition may remain unknown even when the predicted state is internally consistent.

Formal task representation and operator preconditions provide useful foundations (G02-D001–003; G03-D001). The craft-specific inference is that numerical equivalence must not be mistaken for structural equivalence. The operation contract therefore includes expected effects, invariants, observation requirements and failure routes as well as the method itself.

## 👁️‍🗨️ Learning To Read The Material

Recognising a knitted object is not the same as reconstructing its loop topology. Geometry, surface appearance, mechanical condition and construction history are related but distinct. A photograph may omit the reverse side, conceal a layer or make an intervening strand appear accessible when it is not.

The G06 register includes image-text learning, spatial reasoning, textile recognition and tactile observation research. G06-D005 records a knitting-symbol recognition system; G06-D008 records active tactile clothing-material perception. These are bounded examples of particular perceptual capabilities, not evidence that a system can independently interpret every knitted structure.

The proposed Multimodal Observation And Material State Model (MOMSM) preserves the source, reference frame, acquisition conditions, coverage and uncertainty of observations. It distinguishes an original observation from its derived interpretation. A photograph, a stitch count inferred from it and a chart generated from that count do not constitute three independent observations.

An accessible practitioner description may be adequate where an image is unavailable. Conversely, a description may not establish a hidden physical condition. The appropriate response is to identify the missing information and seek an authorised, task-adequate observation, not to demand every possible modality.

## 🌀 Learning To Recover

The automation of a movement is not the automation of judgement. A machine can execute a sequence repeatedly while remaining unable to detect an unexpected outcome. Feedback control research and textile manipulation studies (G08-D001–012) provide routes into the distinction between execution and adaptive execution.

The proposed Adaptive Execution And Intervention Framework (AEIF) separates detection, diagnosis, correction and verification. A correct stitch count accompanied by an unintended opening is a discrepancy, even if a numerical checker reports success. A corrective action must be assessed against material conditions and authorised limits. Restoring a software checkpoint does not reverse physical yarn damage.

A useful system must be able to stop. It must also be able to explain why it cannot establish a safe or appropriate next action. Repeated attempts are not evidence of learning merely because they are repeated.

Human intervention is part of the evidence. Clarification, diagnosis, physical assistance and human completion of a target operation must be recorded separately from machine execution. Collaborative craft is a legitimate achievement. There is no need to pretend that the person who made it possible was not there.

## 🛠️ A Proposed Learning Architecture

The six frameworks form complementary interfaces rather than a claim of a complete implementation.

| Framework | Function |
|---|---|
| PKRF | Represent contextual practitioner knowledge and its provenance. |
| CDOM | Select eligible operations against construction requirements. |
| MOMSM | Supply observations and uncertain material-state estimates. |
| AEIF | Coordinate bounded execution, recovery and intervention. |
| CBPVF | Evaluate claims using appropriate comparative evidence. |
| CAPGF | Establish permission, accessibility and practitioner governance. |

The proposed information flow is authorised elicitation, contextual representation, operation selection, bounded execution, observation, assessment and feedback. Governance applies throughout rather than appearing as an approval box after the machine has already acquired the information.

The architecture can support different computational approaches. A deterministic pattern checker, a language model assisting a practitioner and a physical knitting machine have different capabilities and failure modes. There is no requirement that one model perform every function. A transparent rule-based component may be more appropriate for a particular arithmetic constraint than a probabilistic generator.

## 🧪 Learning Must Be Demonstrated

The Comparative Benchmark And Physical Validation Framework (CBPVF) distinguishes documentary adequacy, formal consistency, computational execution, simulation, physical construction, independent replication and contextual transfer. These are claim-specific validation dimensions, not the archive's E1–E5 evidence classifications.

The G02 register records existing textile instruction representations, including Knitout and machine-knitting compilation research (G02-D005–008). These establish relevant technical approaches within their documented scope. They do not establish general hand-knitting competence. The G10 register distinguishes reproducibility, replicability and generalisability (G10-D001), and records research on effective context utilisation and benchmark contamination.

A model may reproduce a familiar pattern because it has encountered similar material. An independent evaluation should test unfamiliar constructions and variations while preserving the complete trial denominator. A successful demonstration should identify the equipment, materials, preparation, human assistance and acceptance conditions. A simulation should disclose the physical assumptions it omits.

A claim about garment fit requires appropriate physical and wearer-defined assessment. A mathematically correct circumference is not sufficient evidence of comfort, mobility or accessibility.

## 🧮 The Knowledge Has A Cost

The G04 register provides documentary foundations for treating codification as work (G04-D001–002, G04-D006–010): elicitation, formalisation, annotation, experimentation, validation and maintenance. Practitioner knowledge does not become economically negligible because it is transferred into a digital representation.

The Consent, Accessibility And Practitioner Governance Framework (CAPGF) distinguishes permission for acquisition, task use, retention, training, redistribution and commercial reuse. A practitioner who requests help with a pattern has not thereby authorised every subsequent use of their measurements, techniques or corrections.

Attribution and compensation require their own arrangements. Accessible participation requires alternatives that preserve the intended outcome rather than imposing one supposedly normal movement or observation method. Withdrawal and correction must be recorded honestly, including unresolved downstream copies and technical limitations. The framework does not establish legal compliance or promise removal from trained models.

## 🧿 Capability Is Conditional

The G10 context-capacity research, including *Lost In The Middle* (G10-D005) and *RULER* (G10-D006), provides historical evidence that accepting a long input and using its relevant information reliably are different achievements. It does not establish the performance of every contemporary model. Task-duration research (G10-D009–010) likewise cannot be transferred directly from software tasks to embodied craft.

The relevant question is not whether AI can knit in the abstract. It is which system can perform which task, under which material conditions, with which prior knowledge and assistance, and with what evidence of success. The answer may change as technology improves. The evaluation requirements remain useful precisely because they do not depend on a permanent technological ceiling.

## 🔖 Research And Validation Boundaries

This manuscript synthesises the local G01–G10 documentary registers and the six proposed frameworks. The programme records 112 documentary entries and 71 open candidate local obligations; entries are not necessarily independent publications. The original external publications have not been reopened for the drafting or local review passes. The underlying inspections are principally abstracts, public descriptions and excerpts. No physical fixtures have been executed and no evidence classification has been promoted.

The original standalone PKRF artifact and G07 pass 17 register remain unavailable; their embedded checkpoint representations are used with that limitation. Historical inheritance from the four preceding clusters remains provisional where original registers are unavailable. The reported historical denominator of 1,092 is not enlarged by these candidate local obligations.

The next nodes investigate the unwritten pattern, context-dependent operations, codification economics, repetitive execution, improvisation, multimodal perception, feedback, robotics, garment engineering, validation and capability limits in greater depth. The present node establishes their shared vocabulary rather than attempting to close their research questions.

---

## 🌌 Constellations
🧠 🧶 🧬 🛠️ 🤖 — Practitioner knowledge, contextual construction and accountable computational competence.

---

## ✨ Stardust
computational craft, practitioner knowledge, tacit knowledge, knitting, contextual operations, material state, adaptive execution, physical validation, consent

---

## 🏮 Footer

*What AI Actually Needs To Learn* is a living node of the **Polaris Protocol**. It contributes to the archive by establishing the conceptual and proposed architectural foundations of computational craft competence.

> 📡 Cross-references:
>
> - [🧠 The Unwritten Pattern](./🧠_the_unwritten_pattern.md) — *practitioner knowledge beyond written instructions*
> - [🧬 Context Dependent Operations](./🧬_context_dependent_operations.md) — *contextual operation eligibility*
> - [🧪 Physical Testing And Model Validation](./🧪_physical_testing_and_model_validation.md) — *claim-specific evaluation*
> - [⏳ The Limits Of Current Capability](./⏳_the_limits_of_current_capability.md) — *bounded capability claims*
>
> 🏮 Return To:
>
> - [🤖 Teaching Machines Craft](./README.md) — *1up*
> - [🧶 Stashing Context](../README.md) — *2up*
> - [🌓 In The Moment](../../README.md) — *3up*
> - [🌌 Polaris Protocol — Root](../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
