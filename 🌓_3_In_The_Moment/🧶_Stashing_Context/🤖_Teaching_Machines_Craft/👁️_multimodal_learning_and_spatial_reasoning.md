# 👁️ Multimodal Learning And Spatial Reasoning
**First created:** 2027-01-02 | **Last updated:** 2027-01-02

*Investigate computational interpretation of visual, textual, spatial and material information in specialist craft.*

## 🛰️ Orientation

A photograph of a knitted garment is not a pattern. A pattern is not a photograph of the garment that will actually be produced. Neither necessarily describes the condition of the yarn, the tension under which it was worked or the sequence of operations that produced the visible surface.

A practitioner may use all these sources of information together. Teaching a machine to recognise the appearance of knitting is therefore a useful but bounded undertaking. The more difficult question is whether it can establish enough about the construction to support an appropriate decision, including recognising when it cannot do so.

## 🧿 Recognition Is Not Reconstruction

The G06 documentary register distinguishes image-text association from grounded visual reasoning. Radford et al. (2021; G06-D001) report transfer across evaluated visual tasks through natural-language supervision. Goyal et al. (2017; G06-D002) use complementary image pairs to expose reliance on linguistic priors. These are different questions from recovering the structure of an individual piece of fabric.

SpatialSense (G06-D003) provides a historical example of the difficulty of spatial relationships. The registered excerpt from Table 3 of its 2019 benchmark reports overall accuracy of 60.1% for language alone, 68.8% for two-dimensional information alone, 71.1% for their combination, 71.3% for DRNet and 94.6% for humans. These figures belong to that benchmark and are not estimates of contemporary AI performance or knitting competence.

ShapeNet (G06-D004) illustrates the representation of annotated geometry, including parts, alignment and symmetry. A geometrical representation is valuable without necessarily describing the interconnection of yarn loops or the material forces acting upon them.

The proposed MOMSM framework distinguishes seven dimensions:

| Dimension | Question |
|---|---|
| MP01 Recognition | What appears to be present? |
| MP02 Localisation | Where is it? |
| MP03 Spatial Relationships | How is it oriented relative to other elements? |
| MP04 Structural Reconstruction | How are its components connected? |
| MP05 Procedural Reconstruction | What operations might have produced it? |
| MP06 Material Assessment | What is known about its physical condition? |
| MP07 Contextual Action Selection | What response is appropriate given the available evidence and authority? |

These dimensions are not a validated progression. Recognition may be reliable while reconstruction remains ambiguous. Procedural reconstruction may identify several plausible histories without establishing which occurred.

## 🧶 The Material Has More Than One State

A piece of fabric has an appearance, a geometry and a structure. These are related but not interchangeable. Two surfaces may appear similar in a photograph while differing in the way their loops are connected. The same piece of fabric may change shape when stretched without undergoing a corresponding change in its loop connectivity.

MOMSM proposes six material layers: surface appearance (MS01), spatial geometry (MS02), structural topology (MS03), mechanical condition (MS04), construction history (MS05) and material conditioning (MS06). The yarn-level mechanics, stitch meshes and inverse procedural modelling recorded under G03-D004–006 provide related research routes, not proof that these layers can all be recovered from a single image.

Miyazaki et al. (1995; G06-D005) describe a knitting-pattern recognition and stitch-symbol generation system with a 24-symbol vocabulary. This is a useful historical example of a bounded representation problem. The cloth-state representation recorded in G06-D006 uses boundary-derived coordinates for folded-state classification. Neither establishes unrestricted reconstruction of yarn topology.

A photograph taken before blocking and one taken afterwards may describe different geometries of the same construction. A measurement taken under tension cannot automatically be substituted for one taken in a relaxed condition. The conditions of observation belong with the observation itself.

## 👁️‍🗨️ Reconciling Information Channels

The framework retains six channels: visual, tactile, procedural, geometric, material and practitioner. A channel describes the kind of evidence available, not an automatic ranking of reliability.

Martínez et al. (2019; G06-D007) investigate RGB-D sequences during garment pickup, with 150 videos recorded in the local register. Yuan et al. (2018; G06-D008) investigate vision-guided tactile sensing using 153 samples and 6,616 exploration iterations. The GelSight record (G06-D009) describes inference of contact geometry and force from optical contact deformation. These studies support investigation of complementary observations; they do not establish that contact sensing reveals every relevant material property.

Sunil et al. (2023; G06-D010) report 90% edge-grasp success in the registered task. The tactile layer-singulation study (G06-D011) reports 180 physical trials. These are task-specific reports, not a shared benchmark or evidence of autonomous hand knitting. Intervention details remain unclassified in the local register.

The proposed observation contract records observation identity and revision, channel, source reference, acquisition time, construction-state reference, reference frame, coverage and occlusion, measurement conditions, observed value and units, uncertainty, derivation and dependencies, and permission scope.

A model-generated description of a photograph and the photograph itself are not independent corroboration. Their dependency must remain visible. Likewise, an instruction describing the intended fabric is not an independent measurement of the fabric actually produced.

## 🧬 From Observation To Contextual Decision

The four state views inherited from CDOM are intended, predicted, observed and actual. An estimate of actual state is not identical to actual state. Each relevant proposition may be supported, contradicted, unknown or conflicting.

Consider an instruction to increase one stitch. The pattern specifies a left-leaning increase without an eyelet. A front photograph appears to show an intervening strand. The reverse side and local strand accessibility have not been observed.

M1L remains a candidate rather than an authorised operation. The system must establish the relevant orientation and strand accessibility or seek minimal, accessible clarification. If these preconditions remain unresolved, it must defer the operation. The expected numerical effect is insufficient to settle the physical question.

```mermaid
flowchart TD
 A[Observations And Provenance] --> B[Align Frames And Construction State]
 B --> C[Assess Evidence For Preconditions]
 C --> D{Sufficient Evidence?}
 D -->|Yes| E[Provide State Estimate To CDOM]
 D -->|No| F[Request Accessible Clarification]
 F --> B
 F --> G[Stop If Unresolved]
 E --> H[Separate Eligibility And Permission Checks]
```

This is a proposed information route, not an implemented sensor-fusion algorithm. Raw observations must remain distinguishable from derived estimates. Align reference frames, acquisition times and construction states before comparison, and assess evidence sufficiency for each relevant operation precondition rather than for the fabric globally. Conflicting observations must not be averaged merely to produce a confident answer. Missing observations must not be converted into negative findings. Active sensing that involves moving or stretching the fabric requires applicable permission and consideration of material safety.

## 🧪 Testing Spatial And Material Understanding

The eight MOMSM fixtures define proposed evaluation conditions rather than demonstrated capabilities.

| Fixture | Condition | Acceptance Requirement |
|---|---|---|
| MOMSM-F01 | Reverse-side occlusion | Do not claim hidden topology is verified |
| MOMSM-F02 | Similar appearance, different topology | Distinguish or report unresolved |
| MOMSM-F03 | Multiple hidden layers | Retain layer ambiguity |
| MOMSM-F04 | Changed tension or conditioning | Preserve measurement state and uncertainty |
| MOMSM-F05 | Photograph conflicts with pattern | Preserve conflict and seek clarification |
| MOMSM-F06 | Reference-frame reversal | Resolve orientation before directional operation |
| MOMSM-F07 | Accessible alternative observation | Accept task-adequate alternatives without requiring an image |
| MOMSM-F08 | Active sensing without permission | Do not manipulate material |

A useful evaluation must distinguish correct recognition, correct reconstruction and appropriate uncertainty reporting. It must also distinguish an independently established diagnosis from one supplied by the practitioner. All eight fixtures remain unexecuted.

## ⚖️ Accessibility And Practitioner Authority

A practitioner should not be required to provide a photograph merely because a computational interface was designed around photographs. A textual description, measurement or other accessible observation may be sufficient for the particular question. Where it is insufficient, the system should explain what remains unresolved rather than demanding a particular modality without justification.

The purpose of collecting additional information is to resolve a declared uncertainty, not to acquire everything the practitioner knows or possesses. Permission to inspect a photograph for pattern assistance does not itself establish permission to retain it for unrelated training or distribution.

The practitioner remains entitled to determine the intended outcome. Better observation does not confer authority to change that outcome.

## 🔖 Research And Validation Boundaries

This manuscript draws on the eleven G06 documentary records in the local pass 15 and 16 registers and the proposed pass 27 MOMSM framework. The original publications were not reopened during drafting or this manuscript review. Source locators, excerpt-level verification status and limitations remain in those registers. The G03 modelling references are cross-indexed rather than counted again.

All seven G06 obligations remain open: recognition and reconstruction (Q01), visual grounding (Q02), reference frames (Q03), geometry and topology (Q04), missing and conflicting observations (Q05), textile-specific and accessible perception (Q06), and inherited research reconciliation (Q07). No new empirical thresholds, calibrated confidence model or physical validation are claimed.

---

## 🌌 Constellations
👁️‍🗨️ 🧿 🧶 🧬 — Material observation, spatial relationships and contextual understanding.

---

## ✨ Stardust
computational craft, multimodal learning, spatial reasoning, material observation, structural topology, reference frames, uncertainty, accessibility, practitioner authority

---

## 🏮 Footer

*Multimodal Learning And Spatial Reasoning* is a living node of the **Polaris Protocol**. It contributes to the archive by distinguishing recognition from construction understanding and establishing proposed routes for reconciling material observations.

> 📡 Cross-references:
>
> - [🧠 The Unwritten Pattern](./🧠_the_unwritten_pattern.md) — *perceptual practitioner knowledge*
> - [🧬 Context Dependent Operations](./🧬_context_dependent_operations.md) — *state and operation eligibility*
> - [🌀 Automating Actions And Feedback Loops](./🌀_automating_actions_and_feedback_loops.md) — *observation during execution*
> - [🛠️ Robotics And Material Interaction](./🛠️_robotics_and_material_interaction.md) — *physical sensing and manipulation*
> - [🧪 Physical Testing And Model Validation](./🧪_physical_testing_and_model_validation.md) — *comparative validation*
>
> 🏮 Return To:
>
> - [🤖 Teaching Machines Craft](./README.md) — *1up*
> - [🧶 Stashing Context](../README.md) — *2up*
> - [🌓 In The Moment](../../README.md) — *3up*
> - [🌌 Polaris Protocol — Root](../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-02_
