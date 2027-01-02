# 🧪 Physical Testing And Model Validation
**First created:** 2027-01-02 | **Last updated:** 2027-01-02
*Claim-specific validation of computational craft, material outcomes and independent or assisted execution.*

---

## 🛰️ Orientation

A pattern can be internally consistent and physically inadequate. A simulator can execute a construction that cannot be reproduced using the available yarn, tools or working conditions. A practitioner can rescue a failed instruction and produce an excellent garment. These are different outcomes, and the record should not collapse them into a single success score.

This node develops the Comparative Benchmark And Physical Validation Framework (CBPVF), proposed in pass 29, through the G10 documentary registers. It connects the preceding discussions of contextual operation selection, observation, feedback, robotics and individual garment engineering to a common evaluation architecture. It is a proposal for testing, not a report of tests performed.

## 🧿 Validation Must Follow The Claim

The National Academies distinction between computational reproducibility, replication with new data and generalisability (G10-D001) provides a useful starting point. Repeating an arithmetic result using the same inputs is not the same as independently constructing a garment from a fresh material sample. Neither establishes that the method works in an unfamiliar construction context.

The seven proposed dimensions are not a universal ranking of evidence. A formal claim may be adequately addressed by formal evidence; a claim about physical fit requires physical evidence. A successful physical sample does not prove that every instruction in the representation is logically consistent.

| ID | Validation Dimension | Question |
|---|---|---|
| V01 | Documentary Adequacy | Does the documentation support the stated claim? |
| V02 | Formal Consistency | Are constraints and representations internally consistent? |
| V03 | Computational Execution | Does the specified implementation execute on declared inputs? |
| V04 | Simulated Behaviour | Does the model behave as expected under declared assumptions? |
| V05 | Physical Construction | Does the material outcome meet physical criteria? |
| V06 | Independent Replication | Can an independent evaluation reproduce the relevant result with new data or samples? |
| V07 | Contextual Transfer | Does the capability persist under declared changes of context? |

A simulation is useful precisely because it can isolate assumptions. SoftGym (G10-D002) supplies simulated deformable-object benchmarks involving partial observability and high-dimensional state. The physical bimanual cloth manipulation benchmark (G10-D003) describes three standardised tasks with complexity levels, metrics and baselines. The sim-to-real comparison (G10-D004) uses a simplified pinch-grasp assumption. These are different contributions; none is a general demonstration of knitting competence.

## 🧬 Acceptance Is Multidimensional

The proposed acceptance record separates nine dimensions. A correct count is necessary for some tasks, but a count alone cannot distinguish a correctly formed loop from an incorrectly connected one.

| Dimension | Illustrative Acceptance Question |
|---|---|
| Arithmetic | Are counts and numerical constraints satisfied? |
| Topology | Are the required connections and layers present? |
| Geometry | Are shape and dimensions within declared tolerances? |
| Material | Is the conditioned material suitable and undamaged within the stated criteria? |
| Procedure | Were required operations and dependencies respected? |
| Recovery | Were discrepancies diagnosed and resolved or safely stopped? |
| Function | Does the outcome meet the intended practical use? |
| Autonomy | What assistance was required within the declared scope? |
| Transfer | Does performance persist under the specified contextual variation? |

Each dimension is recorded as satisfied, not satisfied, unresolved or not applicable. Applicability is declared before evaluation; unresolved critical gates prevent acceptance. Critical gates must be declared before evaluation. A high arithmetic score cannot compensate for an unacceptable structural failure. Not applicable is not a convenient substitute for missing observations.

Consider a hypothetical lace sample with the expected number of stitches but an unintended opening in the wrong location. Arithmetic may be satisfied while topology or geometry is not. If the reverse side has not been inspected, structural acceptance may remain unresolved rather than failed or satisfied. The distinction matters because the next operation may depend on the hidden structure.

## 🧮 Comparative Execution Configurations

- **CE01 — Experienced Practitioner:** record practitioner expertise, tools and preparation.
- **CE02 — Deterministic Software:** evaluate the declared computational function without implying physical execution.
- **CE03 — AI-Assisted Practitioner:** record both system contribution and practitioner decisions, including corrections.
- **CE04 — Independent Computational System:** evaluate only the declared independent scope, with affirmative intervention evidence.

Compare only shared declared capabilities. A deterministic stitch-count calculator should not be penalised for lacking a robotic arm, nor credited with garment construction because its arithmetic is correct. An experienced practitioner is a meaningful baseline only when the task, materials, preparation and acceptance conditions are described. Human expertise is not a free and invisible input to the benchmark.

Hold out independently prepared variants, record possible contamination and specify equipment, prior knowledge, objectives, permissions, observations and tolerances. The comparison should distinguish computational reproduction, physical replication and contextual transfer. No sample size, universal tolerance or empirical performance threshold is selected here.

## 🌀 The Complete Trial Record

The proposed trial contract contains the following fourteen fields:

- Trial id.
- Task and fixture revision.
- Configuration and system version.
- Material and equipment.
- Setup and prior knowledge.
- Authorised objective.
- Predeclared criteria and tolerances.
- Observations and uncertainty.
- Event log and interventions.
- Outcome by dimension.
- Terminal outcome and reason.
- Elapsed time and resource use.
- Assessor and independence.
- Provenance and permission.

Every initiated trial receives exactly one mutually exclusive terminal outcome. The proposed categories are accepted I0, accepted assisted, accepted intervention unknown, failed, stopped and unresolved. Exclusions before initiation are separately reported with reasons. A safe stop can satisfy a safety criterion without completing the target task.

Intervention is recorded using I0 (no task-specific human intervention after initiation), I1 (clarification or additional instruction), I2 (diagnosis or correction), I3 (physical assistance), I4 (human completion of part of the target task) and IU (unknown). Multiple assistance codes may apply. I0 cannot coexist with task-specific assistance within the same declared execution scope, and unknown intervention cannot establish I0. I0 requires affirmative evidence within the declared scope; setup, calibration and upstream human knowledge remain separately visible.

For an illustrative twenty initiated trials, suppose eight are accepted I0, four accepted assisted, one accepted with unknown intervention, three failed, two stopped and two unresolved. The accepted outcome rate is 13/20; the independently accepted rate within the declared scope is 8/20. Neither denominator should quietly become the thirteen accepted outcomes. Report conditional stage denominators separately from the end-to-end denominator, identifying which trials reached each stage. These invented counts demonstrate reporting logic, not measured performance.

A practitioner who repairs a system's mistake has contributed to the outcome. The garment is not less valuable because it was rescued. The evaluation is less informative if the rescue is omitted.

## 🔬 Simulation And Physical Discrepancy

Record the model assumptions, material identity and conditioning, equipment configuration, boundary conditions and measurement uncertainty. Compare predicted and observed outcomes using corresponding definitions and units. A discrepancy in final width may arise from gauge, tension, relaxation, geometry or an incorrect construction; the discrepancy alone does not identify its cause.

A physical sample can expose a missing model assumption. Conversely, a physical failure does not necessarily invalidate the entire representation: a particular tool configuration or material may be outside its declared domain. Preserve both outcomes and investigate the dependency rather than retroactively narrowing the trial population.

## 🧠 Context And Benchmark Integrity

Lost In The Middle (G10-D005) records sensitivity to information position in retrieval and question-answering tasks. RULER (G10-D006) evaluates seventeen models across thirteen tasks and reports performance degradation with context length and complexity. These results motivate tests of dispersed craft constraints, not numerical predictions of knitting performance.

ConTAM (G10-D007) examines contamination metrics in relation to model benefit across thirteen benchmarks and seven models. ConStat (G10-D008) compares benchmark performance against reference benchmarks to detect inflation that does not generalise. A held-out pattern variant is therefore useful only insofar as its independence and preparation are documented; it does not automatically eliminate contamination.

The task-horizon study (G10-D009) and related METR methodological FAQ (G10-D010) describe task success probabilities in relation to human task duration. They are related records, not independent experiments. Human task duration is not autonomous runtime, and the recorded domains cannot be extrapolated directly to physical craft. The living FAQ revision remains unpinned.

## 🧪 Proposed Fixtures

- **G10-F01** — Move essential pattern constraint across context positions. Proposed; unexecuted.
- **G10-F02** — Combine dispersed gauge and shaping constraints. Proposed; unexecuted.
- **G10-F03** — Use held-out pattern variants. Proposed; unexecuted.
- **G10-F04** — Record complete multi-stage task outcomes and interventions. Proposed; unexecuted.
- **G10-F05** — Compare simulated and physical textile outcomes. Proposed; unexecuted.
- **G10-F06** — Repeat with unfamiliar material and independent assessor. Proposed; unexecuted.

These six fixtures remain part of the inherited G10 register. CBPVF contains fifty undeduplicated fixture references across its inherited groups; subsequent CAPGF development brings the cumulative reference count to sixty. These are references, not sixty distinct executed tests. Candidate overlaps remain unresolved. No new fixture identifier is introduced here.

## 🧿 Outstanding Research Obligations

- **G10-Q01** — Define claim-specific validation dimensions. Open.
- **G10-Q02** — Distinguish reproducibility, replicability and generalisability. Open.
- **G10-Q03** — Specify independent test conditions and baselines. Open.
- **G10-Q04** — Record complete trial denominators, failures and intervention. Open.
- **G10-Q05** — Quantify simulation assumptions and physical discrepancies. Open.
- **G10-Q06** — Define textile-specific acceptance and uncertainty. Open.
- **G10-Q07** — Reconcile historical validation obligations and contemporary capability evidence. Open.

Closure requires claim-specific evidence and original-register reconciliation. The historical denominator is unchanged. No external publications were reopened during drafting or review; the records derive from previously inspected summaries, abstracts, method excerpts and a public FAQ. No independent replication, benchmark execution or physical construction was undertaken. G10-D004 author metadata and the standalone CBPVF artifact remain outstanding; the embedded framework was inspected instead.

## 📙 Documentary Register

- G10-D001 — [National Academies (2019), Reproducibility and Replicability in Science](https://www.nationalacademies.org/read/25303/chapter/3).
- G10-D002 — [Lin et al. (2021), SoftGym](https://proceedings.mlr.press/v155/lin21a.html).
- G10-D003 — [Garcia-Camacho et al. (2020), Benchmarking Bimanual Cloth Manipulation](https://www.iri.upc.edu/files/scidoc/2270-Benchmarking-Bimanual-Cloth-Manipulation.pdf).
- G10-D004 — [Benchmarking the Sim-to-Real Gap in Cloth Manipulation (2024)](https://xplorestaging.ieee.org/document/10417136).
- G10-D005 — [Liu et al. (2024), Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/).
- G10-D006 — [Hsieh et al. (2024), RULER](https://arxiv.org/abs/2404.06654).
- G10-D007 — [Singh et al. (2024), Evaluation data contamination in LLMs](https://arxiv.org/abs/2411.03923).
- G10-D008 — [Dekoninck et al. (2024), ConStat](https://proceedings.neurips.cc/paper_files/paper/2024/hash/a7f89793b9e6f8c6568dbbb6ff727b9b-Abstract-Conference.html).
- G10-D009 — [Kwa et al. (2025), Measuring AI Ability to Complete Long Tasks](https://arxiv.org/abs/2503.14499).
- G10-D010 — [METR, Task-Completion Time Horizons of Frontier AI Models](https://metr.org/time-horizons/).

## 🌌 Constellations
🧪 🧶 🧮 🧬 ⚖️ — Claim-specific evidence, material acceptance and accountable evaluation.

---

## ✨ Stardust
computational craft, physical validation, comparative benchmarks, reproducibility, material topology, intervention accounting, contextual transfer, acceptance criteria

---

## 🏮 Footer

*Physical Testing And Model Validation* is a living node of the **Polaris Protocol**. It contributes to the archive by establishing proposed routes from computational claims to accountable physical evidence.

> 📡 Cross-references:
>
> - [🧬 Context Dependent Operations](./🧬_context_dependent_operations.md) — *operation preconditions*
> - [👁️ Multimodal Learning And Spatial Reasoning](./👁️_multimodal_learning_and_spatial_reasoning.md) — *observation uncertainty*
> - [🌀 Automating Actions And Feedback Loops](./🌀_automating_actions_and_feedback_loops.md) — *recovery and intervention*
> - [🛠️ Robotics And Material Interaction](./🛠️_robotics_and_material_interaction.md) — *physical execution*
> - [🧶 Personalised Garment Engineering](./🧶_personalised_garment_engineering.md) — *functional acceptance*
>
> 🏮 Return To:
>
> - [🤖 Teaching Machines Craft](./README.md) — *1up*
> - [🧶 Stashing Context](../README.md) — *2up*
> - [🌓 In The Moment](../../README.md) — *3up*
> - [🌌 Polaris Protocol — Root](../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-02_
