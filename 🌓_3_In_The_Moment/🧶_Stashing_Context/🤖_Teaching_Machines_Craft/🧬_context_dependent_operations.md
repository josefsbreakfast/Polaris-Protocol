# 🧬 Context Dependent Operations
**First created:** 2027-01-02 | **Last updated:** 2027-01-02
*Formalise how identical instructions can require different operations depending on construction state, materials and intended outcomes.*

---

## 🛰️ Orientation

Increase one stitch. Four words, one arithmetic consequence and several possible physical operations. The instruction does not necessarily tell us which strand to manipulate, which direction the increase should lean, whether an opening is desirable or how the additional stitch should participate in the next pattern repeat.

This is not a defect in arithmetic. It is the difference between specifying an outcome and specifying an operation capable of producing that outcome under particular conditions. A practitioner interprets the instruction within a construction. A computational system must establish enough of that context to do likewise, or recognise that it cannot yet make the decision.

The proposed Context-Dependent Operation Model (CDOM) developed in pass 26 provides a representation for this problem. It is an architectural proposal, not an implemented knitting controller.

## 🧿 The Same Count Is Not The Same Construction

Let N denote the number of live stitches within a specified counting boundary. An ordinary single increase can be represented as N′ = N + 1. That equation describes one property of the resulting state; it does not specify its topology, appearance or mechanical behaviour.

| Candidate Method | Typical Effect | Context Required |
|---|---|---|
| M1L | Left-leaning lifted-strand increase | Suitable intervening strand and local orientation |
| M1R | Right-leaning lifted-strand increase | Suitable intervening strand and local orientation |
| Yarn Over | Additional loop, usually an eyelet | Opening compatible with intended structure |
| Knit Front And Back | Increase within an existing stitch, usually a visible bar | Suitable existing stitch and acceptable texture |

These descriptions assume conventional techniques and orientation. They are not universal guarantees about the appearance of every yarn, fabric or modified method. In particular, an increase that is appropriate in one fabric may disturb the repeat or alter the intended appearance of another.

The arithmetic is useful precisely because it is narrow. It can establish the expected count change without pretending to establish the whole construction. A correct answer to the arithmetic question must not be promoted into a correct answer to the engineering question.

## 🧬 Representing Construction State

CDOM retains eight dimensions of context. Propositions within each dimension may be supported, contradicted, unknown or conflicting. A state record is not a claim that every dimension has been observed.

| ID | Dimension | Illustrative Information |
|---|---|---|
| CS01 | Procedural | Row, round, repeat and pending operations |
| CS02 | Structural | Loop connectivity, mounting and layer membership |
| CS03 | Material | Yarn characteristics, tension and conditioning |
| CS04 | Geometric | Local orientation, dimensions and shaping |
| CS05 | Execution | Completed attempts, discrepancies and recovery history |
| CS06 | Intentional | Intended appearance, fit and functional outcomes |
| CS07 | Practitioner | Available tools, preferred techniques and accessible alternatives |
| CS08 | Permission | Authorised actions and applicable restrictions |

The model also distinguishes intended, predicted, observed and actual states. A pattern may describe the intended structure. A compiler may predict the effect of a sequence. A photograph may provide evidence about part of the result. None is automatically identical to the actual physical state.

This distinction matters when information is missing. An unobserved strand is not necessarily absent. An estimated stitch orientation is not necessarily established. A practitioner's intention is not a fact that can simply be inferred from the geometry of a garment.

## 🛠️ From Instruction To Operation Contract

Hierarchical task-network planning provides a documentary route into task decomposition and formal procedural semantics (G02-D001–D003). STRIPS supplies a related account of operators with applicability conditions and effects (G03-D001). These sources motivate a separation between a requested outcome, its constituent tasks and the methods available to achieve them. They do not establish that the proposed craft representation is adequate.

CDOM proposes eleven operation contract fields:

| Field | Function |
|---|---|
| identity | Identify the operation and revision |
| intent | Specify the requested outcome |
| preconditions | Establish conditions required for eligibility |
| parameters | Represent operation-specific inputs |
| method | Describe the candidate physical procedure |
| expected_effect | Describe predicted changes |
| invariants | Identify properties that must be preserved |
| observation | Specify evidence needed to assess effects |
| failure_route | Establish clarification, recovery or stopping routes |
| provenance | Identify knowledge sources and transformations |
| permission | Establish authority for the proposed operation |

W3C PROV-O (G02-D004) provides a documentary foundation for provenance relationships between entities, activities and agents. Provenance does not itself confer permission. Knowing where an operation description originated does not establish a right to acquire, reuse or execute it.

The proposed selector first resolves intent and constraints, then enumerates candidate methods. Required preconditions are classified as supported, contradicted, unknown or conflicting. Contradicted candidates are excluded; unknown or conflicting candidates are deferred. Expected effects and invariants must then be assessed. Unresolved material preferences or insufficient evidence require clarification. Physical execution requires explicit applicable permission. Observed effects must be verified before the resulting state is accepted; discrepancies route to recovery.

A supported precondition is not a guarantee of success. The evidence must be adequate for the particular operation and its consequences.

## 🧶 Construction Changes The Question

The same increase instruction can occur in several distinct construction contexts. The following examples are proposed test conditions, not reports of completed experiments.

| Construction | Additional Context |
|---|---|
| Stocking Stitch | Intended lean, placement and surface appearance |
| Ribbing | Knit and purl alignment and subsequent repeat |
| Lace | Whether an eyelet is intended and how increases interact with decreases |
| Cables | Neighbouring stitches, crossing order and shaping |
| Double Knitting | Layer membership and paired structural relationships |
| Circular Knitting | Round boundary and local direction of work |
| Möbius Construction | Local orientation and the construction path |

In ribbing, an additional stitch may be required for shaping without being immediately compatible with the existing repeat. In lace, an opening may be the intended result rather than a defect. In double knitting, the counting convention must establish whether it refers to individual live loops, paired stitches or another defined unit. A count increase in the wrong layer cannot be accepted merely because the total is correct.

A Möbius construction makes the inadequacy of an assumed global orientation particularly apparent. The operation must refer to the local working direction and construction path rather than importing a flat-work convention without checking it.

These are not seven different arithmetic problems. They are seven different contextual problems that may share an arithmetic expression.

## 👁️‍🗨️ Knowing Enough To Select An Operation

Planning under partial observability and probabilistic robotics (G03-D002–D003) provide documentary routes into uncertainty about state. CDOM does not implement a probabilistic planner or claim calibrated estimates. It retains explicit unknowns and conflicts so that missing evidence is not silently converted into certainty.

Consider an intended left-leaning increase without an eyelet. M1L is a candidate, but its eligibility depends on a suitable strand, the relevant orientation and the surrounding structure. If a photograph does not establish these conditions, the system may request a local description or another adequate observation. The Multimodal Observation And Material State Model supplies the proposed interface for this process.

If the intended outcome is unresolved, obtaining a better photograph may not help. The missing information may be a design preference rather than a physical observation. Asking the practitioner is an appropriate computational response, not an admission that the entire architecture has failed.

## 🌀 Formal Correctness And Physical Adequacy

Knitout, compiler research and machine-knitting representations (G02-D005–D010) demonstrate documentary approaches to representing instructions, dependencies, yarn paths and hardware translation. The register records fabricated examples in G02-D008 and a reported transfer algorithm proof in G02-D006; neither establishes general craft competence. These achievements are bounded by their representations and machinery.

The UFO instruction graph research (G02-D011) is particularly relevant because the local register records that a valid control sequence may differ topologically from its input. A valid instruction sequence is not necessarily a faithful structural translation. The parametric sweater project (G02-D012) supplies a further route into measurement-driven instructions and reported machine testing, not a demonstration of general hand-knitting competence.

Yarn-level simulation, stitch meshes and inverse procedural modelling (G03-D004–D006) provide complementary routes into material mechanics, neighbourhood dependencies and image-based inference. Their recorded limitations matter: qualitative comparisons are not independent replication; interactive modelling is not autonomous state recovery; inference of repeating stitch grids is not a complete reconstruction of construction history.

The programme therefore retains separate checks for arithmetic, structural topology, geometry, material behaviour and physical execution. A discrepancy after execution belongs to the Adaptive Execution And Intervention Framework. It must not disappear simply because the next instruction is available.

## ⚖️ The Practitioner Remains In The Loop

A system may identify an eligible operation without possessing authority to perform it. The permission dimension is deliberately separate from technical eligibility. A practitioner may prefer an alternative technique, decline additional observation or stop the construction altogether.

Accessibility also belongs within operation selection. An alternative movement or tool may satisfy the same structural and functional requirements. The conventional technique is not automatically the only acceptable method, and an accommodation need not require disclosure of medical information.

The purpose of representing context is to support judgement, not to make the practitioner subordinate to a machine's preferred implementation.

## 🔖 Research And Validation Boundaries

The eighteen local documentary records G02-D001–D012 and G03-D001–D006 provide the research routes used here. The original local registers were inspected during drafting and review; external publications were not reopened during either pass. Their recorded evidence consists of abstracts, specifications and selected excerpts, with full-source review and independent authentication outstanding. No evidence classification has been promoted.

| Obligation | Outstanding Requirement |
|---|---|
| G02-Q01 | Compare task decomposition with craft dependencies |
| G02-Q02 | Represent preconditions, effects and unknown state |
| G02-Q03 | Separate intended outcomes from methods |
| G02-Q04 | Represent branching, repetition and recovery |
| G02-Q05 | Record provenance and operation-specific permission |
| G02-Q06 | Compare textile-specific representations |
| G02-Q07 | Evaluate formal correctness against physical adequacy |
| G03-Q01 | Separate procedural, structural and material state |
| G03-Q02 | Distinguish observations, estimates and unknowns |
| G03-Q03 | Represent conditional eligibility and effects |
| G03-Q04 | Separate intention and permission from inferred state |
| G03-Q05 | Specify clarification, observation and stopping routes |
| G03-Q06 | Evaluate ambiguous textile observations |
| G03-Q07 | Reconcile textile evidence and historical overlap |

All fourteen remain open. CDOM-F01–F08 retain the seven construction contexts and an additional permission-denied or unknown condition. All are unexecuted. Historical routes to EOT06, EOT07 and EOT09 remain provisional. No selector has been implemented and no physical validation has been undertaken.

---

## 🌌 Constellations
🧬 🧶 🧿 🌀 ⚖️ — Conditional operations, material state and practitioner authority.

---

## ✨ Stardust
computational craft, procedural semantics, contextual operations, knitting increases, construction state, stitch topology, material behaviour, operation contracts, practitioner authority

---

## 🏮 Footer

*Context Dependent Operations* is a living node of the **Polaris Protocol**. It contributes to the archive by distinguishing numerical requirements from contextually appropriate physical operations and establishing proposed conditions for computational selection and validation.

> 📡 Cross-references:
>
> - [🤖 What AI Actually Needs To Learn](./🤖_what_ai_actually_needs_to_learn.md) — *foundational architecture*
> - [🧠 The Unwritten Pattern](./🧠_the_unwritten_pattern.md) — *conditional practitioner knowledge*
> - [👁️ Multimodal Learning And Spatial Reasoning](./👁️_multimodal_learning_and_spatial_reasoning.md) — *material observation and uncertainty*
> - [🌀 Automating Actions And Feedback Loops](./🌀_automating_actions_and_feedback_loops.md) — *execution and recovery*
> - [🧪 Physical Testing And Model Validation](./🧪_physical_testing_and_model_validation.md) — *claim-specific acceptance*
>
> 🏮 Return To:
>
> - [🤖 Teaching Machines Craft](./README.md) — *1up*
> - [🧶 Stashing Context](../README.md) — *2up*
> - [🌓 In The Moment](../../README.md) — *3up*
> - [🌌 Polaris Protocol — Root](../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-02_
