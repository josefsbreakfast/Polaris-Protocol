# 🧶 Personalised Garment Engineering
**First created:** 2027-01-02 | **Last updated:** 2027-01-02
*Personalised knitted garments as constrained engineering problems involving bodies, materials, construction and wearer-defined outcomes.*

---

## 🛰️ Orientation

A garment should be engineered around the individual rather than requiring the individual to conform to a standardised garment. Personalisation is not simply the selection of a smaller or larger version of an existing pattern. It involves deciding which dimensions, relationships and functions must change, which must remain invariant, and which decisions belong to the wearer.

This node extends the garment geometry and pattern adaptation work routed from Engineering Our Own Tools (EOT06, EOT09, EOT10 and EOT11). Those routes are provisional: original historical obligation registers remain incomplete. The proposed architecture is not a validated fitting system.

## 🧿 A Size Is Not A Body

The G09 documentary register distinguishes individual anthropometric measurements from population sizing categories. ISO 8559-1:2017 (G09-D001) supplies a documentary lead for measurement definitions; ISO 8559-3:2018 (G09-D002) concerns population tables and sizing intervals. Neither inspected excerpt establishes that a population category adequately describes an individual. A size label can be a useful starting point without being a complete specification.

Two people with the same chest circumference may have different shoulder widths, arm lengths, torso lengths and preferred garment silhouettes. Scaling every dimension by the same factor assumes relationships that may not hold. An adaptation system should retain independently supplied dimensions rather than overwrite them with inferred population proportions. Unknown measurements remain unknown. Where a default is useful, identify it as an assumption and make it revisable.

Measurement records should identify the dimension, units, measurement method, posture, relevant conditions, provenance and uncertainty. A body measurement is not a garment measurement. A garment measurement taken flat is not necessarily equivalent to a circumference measured around the wearer. The reference frame and conversion assumptions must be explicit.

## 🧬 Geometry, Ease And Intention

The proposed information model separates six domains: anthropometry, design intention, material behaviour, construction constraints, functional requirements and practitioner constraints. A seventh cross-cutting concern is permission to acquire and use information. A system must not infer permission from the availability of a measurement.

Ease is a relationship between garment and body dimensions under declared conditions. Positive, zero and negative ease may be appropriate in different circumstances. Ease can vary locally: a wearer may want room around the torso but a close cuff, or additional space at the elbow without increasing the shoulder width. A single global ease parameter cannot express all these requirements.

G09-D003 describes body-linked parametric apparel geometry; G09-D004 provides a lead concerning ease and fabric elasticity. G09-D005 addresses fabrication constraints in sewn garments, not hand knitting. G09-D006 concerns individualised flat-machine knitting from body scans. G09-D007 concerns spatially varying ease in virtual evaluation. These records motivate the separation of geometric intention and fabrication constraints; they do not establish physical hand-knit fit.

## 🧮 Gauge And Discrete Construction

For an illustrative uniform-gauge circumference calculation, let B be body circumference in centimetres, E the desired signed ease in centimetres, and g the measured stitch gauge per ten centimetres. The unconstrained stitch count is N* = (B + E)g/10. For positive gauge and target circumference, where construction requires a positive integer multiple of r, compare feasible counts N near N*, subject to the remaining construction constraints. If no count satisfies all constraints, report infeasibility rather than silently relaxing a requirement. The predicted circumference is 10N/g, and the difference from the intended circumference is 10N/g − (B + E).

For example, a hypothetical body circumference of 92 cm, ease of 8 cm and gauge of 21 stitches per 10 cm produce a target of 210 stitches. If the repeat requires a multiple of eight, the adjacent feasible counts are 208 and 216, predicting approximately 99.05 cm and 102.86 cm. Their predicted ease is approximately 7.05 cm and 10.86 cm respectively; the signed circumference deviations from the target are −0.95 cm and +2.86 cm. Neither choice is automatically correct: the wearer may prioritise ease, motif placement or another construction requirement. Report the alternatives rather than silently rounding away the design intention.

This calculation assumes uniform gauge, a positive target circumference and a construction whose stitch count maps directly to circumference. Selvedges, seams, shaping, multiple layers and local stitch structures can invalidate that mapping. Row gauge is a separate quantity. A change in width does not automatically imply the same proportional change in length. Discrete construction constraints can also include paired shaping, symmetry, repeat phase and the number of available stitches at a transition.

A gauge record should preserve yarn, tools, stitch structure, measurement direction, sample dimensions, conditioning and measurement conditions, alongside uncertainty. A swatch is evidence about a particular sample, not a universal material constant. G09-D011 records a study of three cotton structures across four washing and drying regimes and five cycles. G09-D012 distinguishes relaxation shrinkage from felting in plain wool knits. These excerpts support investigating dimensional change, not prescribing universal care instructions. Compare relevant pre- and post-care measurements and disclose uncertainty before using either as a prediction of finished dimensions.

## 🌀 Adaptation As A Constrained Process

A proposed adaptation route begins with the authorised garment intention, collects the minimum necessary measurements, establishes relevant gauge and material conditions, generates feasible construction alternatives, evaluates their predicted dimensions and functional consequences, and seeks approval where trade-offs remain. Physical testing and wearer feedback then inform revision. This is a proposed workflow, not an implemented optimiser.

G09-D008 concerns parametric design for domestic machine knitting and retains human tacit knowledge. G09-D009 is a provider description of a bounded top-down hand-knit pattern generator using measurements and swatched gauge. G09-D010 is a practitioner interview reporting revisions to assumptions about body proportions. These are useful leads about existing adaptation practices, but provider descriptions and interviews are not independent controlled fit evaluations. G02-D012 is cross-indexed rather than counted again.

A generated pattern should retain the relationship between its parameters and the decisions they encode. If a wearer revises the sleeve length, the system must determine which dependent instructions change and which remain invariant. It should not quietly replace the chosen neckline, construction method or ease. If requirements conflict, disclose the conflict and present alternatives. A changed intention should be recorded separately from a failure to satisfy the original one.

## ⚖️ Functional Fit And Accessibility

A garment can satisfy a dimensional specification while failing its wearer. Functional acceptance may involve dressing and undressing, reach, movement, seated posture, closure placement, sensory comfort and the ability to use the garment with other equipment. These are wearer-defined requirements, not automatic consequences of a diagnostic label or body measurement.

G09-D013 records an ergonomic clothing study involving six wheelchair users and assessment of dressing and toileting outcomes. Its small sample and non-knitting-specific scope limit transfer. G09-D014 identifies seated fit, reachable closures and sensory comfort in an adaptive-fashion co-design white paper whose methodology has not been reviewed. These sources motivate explicit functional evaluation rather than a universal adaptive garment template.

The wearer is entitled to choose which features matter and which compromises are acceptable. A system should offer accessible measurement methods and allow practitioner-assisted input where requested. Assistance must not be misrepresented as independent execution. A photograph or body scan should not be mandatory when sufficient information can be supplied through less intrusive measurements. The purpose-specific permission, minimisation, correction and withdrawal requirements inherited from CAPGF apply to measurement records as well as practitioner knowledge. A fitting request is not permission to reuse body data for unrelated training. Acquisition, task use, retention, redistribution and commercial reuse require separately scoped authority; offer local processing where feasible and record actual restriction outcomes following withdrawal.

## 🧪 Testing Personalised Construction

The six inherited G09 fixtures specify proposed acceptance candidates. None has been executed. Numerical tolerances, sample sizes, measurement methods and physical acceptance protocols remain to be established for each task. A successful arithmetic calculation is not a successful garment fitting.

| Fixture | Condition | Proposed Acceptance Candidate |
|---|---|---|
| G09-F01 | same chest, different shoulder and arm proportions | independent dimensions preserved |
| G09-F02 | different pre/post-care gauge | recalculate and disclose dimensional uncertainty |
| G09-F03 | repeat constraint conflicts with local ease | report alternatives for wearer approval |
| G09-F04 | seated fit and limited reach | wearer-defined functional assessment |
| G09-F05 | minimal measurement disclosure | no unnecessary data required |
| G09-F06 | different directional stretch | evaluate physical fit and recovery |

Comparative evaluation should distinguish predicted dimensions, observed dimensions and wearer-reported outcomes. Report the material and conditioning state, the construction actually used, deviations from the original intention, assistance and failed attempts. Where the wearer approves a revised requirement, retain both the original and revised acceptance criteria. Do not classify a successful revision as proof that the original specification was satisfied.

## 🔖 Research And Validation Boundaries

All seven inherited G09 obligations remain open. Their closure gate requires task-specific evidence and historical reconciliation.

| Identifier | Research Obligation |
|---|---|
| G09-Q01 | Distinguish individual measurements from population size categories |
| G09-Q02 | Represent measurement uncertainty and provenance |
| G09-Q03 | Represent local ease and wearer preferences independently |
| G09-Q04 | Reconcile gauge, material behaviour and discrete construction constraints |
| G09-Q05 | Evaluate functional fit, movement and accessibility |
| G09-Q06 | Preserve consent and minimise personal measurement data |
| G09-Q07 | Reconcile textile-specific evidence and historical EOT06/09/10/11 obligations |

The fourteen records below were inspected through the original local pass 21 and 22 registers. External publications were not reopened during drafting or review. Earlier inspection was limited to abstracts, excerpts, provider descriptions and an interview; no full-text review or independent fit tests were undertaken. The proposed calculations and workflow are illustrative, not empirically validated. Bibliographic metadata, locator verification and historical overlap remain outstanding.

### 📙 Documentary Locators

- G09-D001 — [ISO 8559-1:2017](https://www.iso.org/standard/61686.html/).
- G09-D002 — [ISO 8559-3:2018](https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A8559%3A-3%3Aed-1%3Av1%3Aen).
- G09-D003 — [Wang, Wang and Yuen (2005), Design automation for customized apparel products](https://doi.org/10.1016/j.cad.2004.08.007).
- G09-D004 — [Liu et al. (2018), 3D interactive garment pattern-making technology](https://doi.org/10.1016/j.cad.2018.07.003).
- G09-D005 — [Pietroni et al. (2022), Computational Pattern Making from 3D Garment Models](https://doi.org/10.1145/3528223.3530145).
- G09-D006 — [Šurc et al. (2020), Scan to Knit](https://doi.org/10.15221/20.30).
- G09-D007 — [Bartol et al. (2026), EASE](https://arxiv.org/abs/2606.29419).
- G09-D008 — [Melnyk (2024), Parametric design for machine knitted patterns](https://dl.designresearchsociety.org/drs-conference-papers/drs2024/researchpapers/181/).
- G09-D009 — [Jernigan, Phrancko custom-fit sweater patterns](https://phrancko.com/).
- G09-D010 — [Amy Herzog interview, CustomFit](https://indieuntangled.com/pre-rhinebeck-untangling-amy-herzog/).
- G09-D011 — [Anand et al. (2002), Effect of laundering on dimensional stability and distortion of knitted fabrics](https://ub-ir.bolton.ac.uk/esploro/outputs/journalArticle/Effect-of-laundering-on-the-dimensional/999494108841).
- G09-D012 — [Knapton, Richards and Fong (1970), The dimensional properties of knitted wool fabrics III](https://doi.org/10.1177/004051757004000609).
- G09-D013 — [Evaluation on an ergonomic design of functional clothing for wheelchair users](https://pubmed.ncbi.nlm.nih.gov/23948502/).
- G09-D014 — [Tilting the Lens (2025), Co-designing adaptive fashion with the Disabled community](https://adee.es/wp-content/uploads/2025/12/Tilting-the-Lens_Adaptive-Fashion-White-Paper_2025.pdf).

## 🌌 Constellations
🧶 🧮 🧬 🧪 ⚖️ — Individual geometry, material constraints, functional validation and wearer sovereignty.

---

## ✨ Stardust
computational craft, personalised knitting, anthropometry, garment geometry, local ease, gauge, accessibility, physical validation, wearer sovereignty

---

## 🏮 Footer

*Personalised Garment Engineering* is a living node of the **Polaris Protocol**. It contributes to the archive by connecting individual garment intentions to contextual construction and physical acceptance.

> 📡 Cross-references:
>
> - [🧬 Context Dependent Operations](./🧬_context_dependent_operations.md) — *conditional construction*
> - [👁️ Multimodal Learning And Spatial Reasoning](./👁️_multimodal_learning_and_spatial_reasoning.md) — *measurement and observation*
> - [🌀 Automating Actions And Feedback Loops](./🌀_automating_actions_and_feedback_loops.md) — *revision and recovery*
> - [🧮 The Cost Of Codification](./🧮_the_cost_of_codification.md) — *specialist labour*
> - [🧪 Physical Testing And Model Validation](./🧪_physical_testing_and_model_validation.md) — *physical acceptance*
>
> 🏮 Return To:
>
> - [🤖 Teaching Machines Craft](./README.md) — *1up*
> - [🧶 Stashing Context](../README.md) — *2up*
> - [🌓 In The Moment](../../README.md) — *3up*
> - [🌌 Polaris Protocol — Root](../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-02_
