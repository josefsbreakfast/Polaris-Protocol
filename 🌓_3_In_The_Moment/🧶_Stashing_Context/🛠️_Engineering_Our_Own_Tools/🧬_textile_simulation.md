# 🧬 Textile Simulation
**First created:** Unreconciled | **Last updated:** 2027-01-01  
*Practitioner-directed modelling of textile behaviour, with measured material properties, explicit uncertainty and independent physical validation.*

---

## 🛰️ Orientation

The Digital Charkha should help us investigate what a textile might do before committing scarce yarn, time and physical effort to construction. It should not pretend that the investigation has already happened simply because a computer can produce a beautiful picture of a jumper.

[Gauge And Garment Geometry](./📐_gauge_and_garment_geometry.md) establishes the structural representation. [Deterministic Pattern Validation](./🧪_deterministic_pattern_validation.md) checks declared rules and constraints. Neither establishes the mechanical response of a particular fabric. This node owns material modelling, not certification of physical fit. Its outputs may inform adaptation, garment decisions and accessible representations, without displacing the practitioner’s authority.

## ✨ Key Features

- Distinguish illustrative geometry from predictions supported by measured parameters.
- Retain material identity, measurement conditions, model assumptions and uncertainty.
- Separate numerical verification, calibration and independent physical validation.
- Expose nonconvergence, missing inputs and limits of applicability.
- Preserve the ability to work without simulation or compulsory disclosure of bodily measurements.

---

## 🧿 Levels Of Representation

A surface model describes a textile at the scale of the garment. A stitch model represents connectivity between loops. A yarn model resolves yarn paths and may represent bending and contact. A fibre model considers finer constituent structures. These are different modelling choices, not a ranking of guaranteed accuracy. The appropriate representation depends on the question being asked and the evidence available to answer it.

The inherited structural model EOTIF04 supplies construction type, operations, dependencies and constraints. It does not supply a constitutive law. A loop represented correctly in a structural graph need not have a realistic shape under load. Conversely, a surface approximation may be useful for a particular macroscopic question without resolving every loop.

The Kaldor research family (EOTS061–062) supplies a precedent for flexible yarn paths, contact tracking and approximate friction. The retained excerpts describe qualitative comparisons, not a transferable quantitative validation result. No dedicated fibre-scale comparison was recovered in the bounded research pass.

## 🌡️ Material Profiles

EOTIF03 is the proposed Material Profile contract. The original fields remain intact:

| Field | Responsibility |
|---|---|
| `material_id` | Identify the material being characterised |
| `measurement_conditions` | Record sample preparation, orientation, loading and environment |
| `units` | Declare units for each observation |
| `observations` | Retain measured properties and provenance |
| `uncertainty` | Describe measurement limitations |

A proposed extension is to bind each profile to an immutable revision, retaining sample identifiers, measurement methods and calibration provenance. Unknown properties remain unknown. Distinguish measured, fitted, assumed and missing values; record the units, direction and conditions of each. An assumed value must not be relabelled as a measurement. A commercial yarn name, nominal fibre composition or gauge measurement cannot substitute for a complete mechanical profile.

The Wang research family (EOTS063–065) provides a comparative precedent for fitting nonlinear directional stretching and bending parameters to controlled measurements. Its tables are specific to the samples and model used. Reusing them for an unrelated knitted fabric would require a separate applicability assessment. The measurement protocol itself may need adaptation for knits.

## 🧬 Mechanical Behaviour

A textile may respond differently along courses and wales. Stretching, bending, contact and friction may interact; loading and unloading need not follow the same path. Blocking, relaxation and sample history can change the measured response. These are proposed considerations for model selection, not claims that every textile exhibits every behaviour to the same degree.

EOT08-X01 considers two fabrics with identical stitch topology and nominal gauge but different material profiles. The system must not infer identical drape or deformation. EOT08-X02 considers a geometry for which measured mechanical parameters are absent. An illustrative representation may remain useful, but a calibrated prediction must be withheld.

A model must identify the quantities it predicts. Displacement, force, curvature and contact are not interchangeable. An estimate of deformation under a specified load does not establish comfort, durability or suitability for a particular body.

## 🧮 Computational Methods

A numerical model requires a declared representation, equations, boundary conditions and a computational method. Discretisation replaces a continuous description with a finite approximation where applicable. Mesh resolution, time step, tolerances and contact treatment may affect the result. Their relevance depends on the selected solver; none has yet been selected here. A small residual or a stopping criterion alone does not establish discretisation accuracy; compare appropriate refinements and record the quantity being assessed.

NASA-STD-7009B and the supporting handbook excerpts (EOTS066–068) offer cross-domain precedents for assessing numerical error, convergence and empirical agreement. They are not textile-specific tolerances, and this node makes no NASA compliance claim.

Record the solver and model versions, input revisions, settings, runtime environment, stopping conditions and failure traces. A completed calculation must not be confused with a converged calculation. A converged calculation must not be confused with an accurate physical prediction. Resource limits and cancellation should remain visible rather than silently returning the last available frame as a successful result.

```mermaid
flowchart TD
    S[Structural model] --> G[Applicability assessment]
    M[Measured material profile] --> G
    G -->|Insufficient parameters| I[Illustrative geometry or abstention]
    G -->|Supported inputs| N[Numerical simulation]
    N --> V[Numerical verification]
    V -->|Unresolved| U[Report limitations]
    V -->|Supported| R[Simulation result]
    R --> P[Independent physical comparison]
    P --> A[Practitioner review]
    I --> A
    U --> A
    A --> O[Retained observations and proposed revisions]
```

## 🔬 Calibration And Physical Validation

Calibration estimates parameters using observations. Numerical verification investigates whether the specified model has been solved adequately. Physical validation investigates whether its predictions agree with observations for the intended use. These activities answer different questions.

The proposed Polaris requirement is to predeclare comparison quantities, measurement conditions and acceptable error criteria before evaluating separate physical samples. EOT08-X04 uses the same observations for fitting and evaluation: agreement may describe calibration performance but must not be labelled independent validation. Held-out observations should not leak into parameter selection. If they are subsequently used to improve the model, another independent evaluation is needed for the revised model. Where samples share a yarn batch or preparation history, record that dependence and restrict claims of generalisation accordingly.

A practical experimental record could retain swatch dimensions, construction, yarn batch, conditioning, load direction, applied force, repeated measurements and instrument resolution. This is a proposed record structure, not an established textile testing protocol. The choice of tolerances must be justified by the intended use and measurement uncertainty rather than borrowed from an unrelated engineering domain.

## 🌀 Sensitivity And Uncertainty

EOT08-X03 uses an idealised linear spring, not a textile constitutive model. Under idealised static loading within the linear regime, with finite force and strictly positive finite stiffness, the displacement is $x=F/k$. At 1 N, stiffnesses of 100 N/m and 200 N/m give displacements of 10 mm and 5 mm respectively. Identical applied force therefore need not produce identical deformation.

The six inherited reference checks establish these two displacements, their ratio, zero displacement at zero force, proportional response to doubled force and inverse response to doubled stiffness. They are exact arithmetic checks only. They do not validate a textile solver.

Sensitivity describes how outputs change when inputs vary. Uncertainty concerns the limitations of those inputs, the numerical method and the model itself. A parameter sweep is not automatically a probability distribution. Separate measurement uncertainty, parameter uncertainty, numerical error and model discrepancy; do not assign confidence levels without a justified statistical model. Correlations, plausible ranges and the provenance of any probability assumptions must be stated before interpreting propagated uncertainty statistically.

EOT08-X05 requires explicit reporting of nonconvergence or an unsupported material domain. A result outside the validated range must not acquire the status of a calibrated prediction merely because a numerical value is available.

## 🛠️ Practitioner-Directed Simulation

EOTIF08 is the proposed Simulation Result contract:

| Field | Responsibility |
|---|---|
| `model_version` | Identify the model used |
| `parameters` | Retain numerical inputs and provenance |
| `conditions` | Declare boundary and computational conditions |
| `predictions` | Identify calculated quantities and units |
| `uncertainty` | Describe predictive limitations |
| `applicability` | State supported uses and exclusions |

The proposed result envelope additionally binds the structural and material revisions, solver settings and verification status. EOT08-X06 changes a model or material revision after a result is generated. The historical result remains available subject to retention permissions, but applicability must be reassessed before using it for a new decision. Bind revisions to immutable content or a verified manifest and recheck applicability at the point of committing an adaptation. An unverified or out-of-domain result must not silently become a fit recommendation.

Simulation should be optional. A practitioner may prefer a swatch, an established construction technique or a repairable prototype. They should be able to inspect the assumptions, decline a recommendation, and retain observations without transferring control of their project to a remote service. A visual output should have a textual equivalent describing quantities, conditions and limitations. Bodily measurements should not be collected where a material-only investigation is sufficient.

The tool is there to save us some work, not to manufacture a new obligation to prove ourselves to the tool.

## 🧪 Evidence And Acceptance

EOTF09 remains specified but unexecuted. Missing measured material parameters must prevent calibrated predictions and fit certification. The following obligations remain SV00/open:

- **EOTR022 — Evaluate material model predictive validity:** Compare predictions with independent measurements.
- **EOTR023 — Assess simulation reproducibility and sensitivity:** Versioned parameter sweeps and convergence evidence.
- **EOTR024 — Define simulation limits and uncertainty disclosure:** Explicit applicability and non-certification criteria.

### Residual Research Gates

- **EOTG43 — Representation and model applicability:** Compare surface, stitch and yarn models against declared construction and use cases.
- **EOTG44 — Material measurement and calibration:** Repeatable directional loading, bending and contact measurements with units, conditions and uncertainty.
- **EOTG45 — Independent physical validation:** Predeclare error criteria and compare with separate held-out physical samples.
- **EOTG46 — Numerical convergence and reproducibility:** Versioned solver, mesh/time-step sweeps, tolerances, runtime and failure traces.
- **EOTG47 — Sensitivity and uncertainty:** Parameter sweeps and uncertainty propagation with stated correlations and model limitations.
- **EOTG48 — Applicability and non-certification:** Test missing parameters, nonconvergence, extrapolation and stale revisions against EOTF09.

### Documentary Register

The following eight records represent three related research families. Inspection is excerpt-based; original source authentication, quantitative reproduction and dataset reuse remain outstanding. The records support comparative engineering requirements, not implementation claims.

- **EOTS061** — [Kaldor, James and Marschner (2008), Simulating Knitted Cloth at the Yarn Level](https://www.cs.cornell.edu/~srm/publications/SG08-knit.html). Flexible spline yarn model, approximate friction and qualitative sample comparisons. Limitation: Abstract only; qualitative comparisons are not quantitative independent validation.
- **EOTS062** — [Kaldor, Simulating Yarn-Based Cloth, Cornell thesis](https://ecommons.cornell.edu/entities/publication/c6af0767-ec3a-4014-915e-e1c647453c1b). Contact tracking and constrained yarn dynamics. Limitation: Abstract only; related research family; performance not reproduced.
- **EOTS063** — [Wang, O’Brien and Ramamoorthi (2011), Data-driven elastic models for cloth](https://escholarship.org/uc/item/48s0h25n). Measured nonlinear directional stretching and bending; ten cloth materials. Limitation: Abstract only; not a universal knitted material model.
- **EOTS064** — [Wang et al., supplemental material parameters](https://graphics.berkeley.edu/papers/Wang-DDE-2011-08/material_parameters.pdf#page=1). Direction-dependent fitted parameter tables. Limitation: Excerpt; parameters specific to model and samples; no dataset reuse verified.
- **EOTS065** — [Wang et al., measurement method](https://graphics.berkeley.edu/papers/Wang-DDE-2011-08/Wang-DDE-2011-08.pdf#page=5). Controlled loading, sample orientations and boundary conditions. Limitation: Excerpt; woven-oriented protocol requires adaptation for knits.
- **EOTS066** — [NASA-STD-7009B (2024), solution verification](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf#page=67). Numerical error, discretisation and iterative tolerances. Limitation: Cross-domain precedent; no Polaris compliance claim.
- **EOTS067** — [NASA-HDBK-7009A, empirical validation](https://standards.nasa.gov/sites/default/files/standards/NASA/A/0/nasa-hdbk-7009a.pdf#page=66). Intended use, predefined agreement criteria and uncertainty. Limitation: Handbook excerpt; older revision family; independent holdout is proposed Polaris requirement.
- **EOTS068** — [NASA-HDBK-7009A, solution verification](https://standards.nasa.gov/sites/default/files/standards/NASA/A/0/nasa-hdbk-7009a.pdf#page=65). Convergence does not establish empirical accuracy. Limitation: Same handbook family; no textile-specific tolerance.

The five inherited recovery holds remain open. No prototype, physical dataset, solver or constitutive model has been selected. The original creation date remains unreconciled. No direct inherited register identifier has been attributed to EOT08; DCH07 is an indirect dependency through EOT06.

---

## 🌌 Constellations
🧬 🧶 🧮 🔬 🛠️ — From embodied observation to bounded computational prediction.

---

## ✨ Stardust
textile simulation, yarn mechanics, material profiles, directional elasticity, numerical verification, calibration, physical validation, uncertainty, digital charkha

---

## 🏮 Footer

*Textile Simulation* is a living node of the **Polaris Protocol**. It develops the material modelling layer of practitioner-directed computational craft while retaining explicit limits on predictive authority.

> 📡 Cross-references:
>
> - [Gauge And Garment Geometry](./📐_gauge_and_garment_geometry.md) — *structural representation and directional gauge*
> - [Deterministic Pattern Validation](./🧪_deterministic_pattern_validation.md) — *independent rule checking*
> - [Engineering Our Own Feedback Loops](./🌀_engineering_our_own_feedback_loops.md) — *retained observations and correction*
> - [Local First Craft Software](./💻_local_first_craft_software.md) — *practitioner-controlled records*
>
> 🏮 Return To:
>
> - [Engineering Our Own Tools](./README.md) — *1up*
> - [Stashing Context](../README.md) — *2up*
> - [In The Moment](../../README.md) — *3up*
> - [🌌 Polaris Protocol — Root](../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
