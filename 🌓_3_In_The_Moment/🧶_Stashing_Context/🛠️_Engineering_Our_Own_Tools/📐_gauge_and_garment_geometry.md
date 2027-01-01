# 📐 Gauge And Garment Geometry
**First created:** Unreconciled | **Last updated:** 2027-01-01  
*Representing textile dimensions, connectivity and construction constraints without confusing a mathematical model with a finished garment.*

---

## 🛰️ Orientation

The Digital Charkha needs a representation of what the practitioner is making, not merely a calculator that can count the stitches. A garment is a connected structure whose construction depends upon the availability, orientation and arrangement of material. Two objects with identical nominal dimensions may have quite different boundaries, joins and construction histories.

This node develops the proposed structural representation inherited from DCH07. It receives numerical results from Community Owned Calculators and supplies a structural model to Deterministic Pattern Validation, Textile Simulation and Personalised Pattern Adaptation. The original DCH07 register row remains incompletely recovered; this specification does not claim to reproduce it.

## ✨ Key Features

- Separate directional gauge, dimensions, connectivity and material state.
- Represent joins and operation dependencies explicitly.
- Preserve integer constraints and report infeasibility without silent rounding.
- Keep nominal geometry distinct from measured and simulated geometry.
- Retain practitioner approval independently of mathematical compatibility.

---

## 🧮 Gauge As A Spatial Relationship

For stitch density g_s stitches per 10 cm and row density g_r rows per 10 cm, a rectangular target of width W and height H in centimetres gives nominal counts:

$$N_s = Wg_s/10,\qquad N_r = Hg_r/10.$$

Target dimensions and directional gauge must be positive and finite, with compatible units. These relationships assume representative directional gauge and a rectangular construction aligned with those axes. They do not describe a universal spatial metric for every stitch. Short rows, cables, lace and changes of direction may require local representations rather than a single global density. A count is not a measurement of the resulting fabric.

A proposed gauge record should retain the raw counts and measured spans, units, stitch pattern, construction direction, material, needle and measurement state. Where observations are repeated, retain their spread and conditions rather than replacing them with an unexplained average. An absent row gauge cannot be inferred from stitch gauge. The numerical contract in EOTIF05 remains responsible for unit conversion and rounding policy.

## 🧬 Textile Topology

The stitch meshes research of Yuksel and colleagues (EOTS047–048) offers a precedent for separating a garment surface from stitch connectivity and yarn-level geometry. The reported connectivity changes associated with increases and decreases are relevant to our proposed model, but virtual garment modelling is not proof of hand-knitting feasibility.

A structural representation should identify the relationships between stitches or groups of stitches, the available boundaries, and the operations which alter them. A flat rectangular panel has a perimeter. Identifying two opposite edges of an ideal rectangle in matching directions produces an orientable cylindrical band with two boundary components; reversing the identification produces a nonorientable Möbius band with one boundary component (EOTS049–050). These are ideal surfaces, not yarn-level models or cast-on instructions. A twisted cast-on should not be assumed to realise a particular topology without examining the actual construction.

Connectivity is not a synonym for geometric proximity. Two edges may lie next to one another without being joined. Conversely, an identified boundary can be represented as a connection even when a drawing separates the edges for legibility. The model should retain the identification map, orientation convention and boundary labels. It should not infer them from a picture alone.

## 🧿 Garment Geometry

A garment may contain panels, tubes, openings, seams and transitions between different construction directions. Proposed dimensions should specify what is being measured: circumference, laid-flat width, length along a seam, or another named path. A tube circumference is not its laid-flat width. Twice the laid-flat width is a nominal circumference only for a simple tube flattened without folds, overlap or stretching; the measurement convention must be recorded. Seam allowances and edge treatment must be separately specified where relevant; they are not implied by the gauge equation.

EOTIF04 remains the owned Structural Model interface:

| Field | Proposed interpretation |
|---|---|
| `model_id` | Identifies the structural model and its referenced revision |
| `construction_type` | Declares the construction family and applicable conventions |
| `operations` | Records proposed operations and their targets |
| `dependencies` | Records prerequisites and connectivity relationships, distinguished by type |
| `constraints` | Records permissible counts, orientation, capacity and other conditions |

The five inherited fields are unchanged. Typed boundaries, units, revision references and operation identifiers are proposed refinements, not an adopted interchange schema. A model should preserve the provenance of its numerical inputs and the conditions under which they apply. Unknown essential constraints should block a compatibility claim rather than disappear during export.

```mermaid
flowchart TD
    A[Directional gauge and target dimensions] --> B[Nominal geometry]
    C[Boundary and construction choices] --> D[Structural model]
    B --> D
    D --> E[Integer and dependency constraints]
    E --> F{Compatible under stated constraints?}
    F -->|No or unresolved| G[Report conflict or missing information]
    F -->|Yes| H[Candidate for independent validation]
    H --> V{Independent validation outcome}
    V -->|Rejected or unresolved| G
    V -->|Compatible| I{Practitioner approval}
    I -->|Declined or deferred| G
    I -->|Approved| J[Physical observation when constructed]
    J --> K[Revised measurement record]
    K --> A
```

The feedback path creates a new observation or revision; it does not erase the prior model. Passing the structural gate is not an instruction to commence construction.

## 🧮 Integer Construction Constraints

A nominal count may be fractional while a stitch count must be integral. For a repeat of positive integer length m and a nonnegative integer allowance a for additional stitches, a candidate N must satisfy N >= a and

$$N \equiv a \pmod m.$$

Equivalently N = a + km for a nonnegative integer k. A particular pattern may require at least one repeat or further limits on k. For 62 stitches, two additional edge stitches and a repeat of four, the remaining 60 stitches form fifteen repeats. This says nothing about where the edge stitches belong or whether their operations are compatible with the pattern.

Multiple constraints must be evaluated together. A count divisible by four cannot also be odd. Returning the nearest integer would conceal the incompatibility rather than resolve it. Where several candidates remain possible, the model should expose them with their nominal dimensional deviations and the constraints each satisfies. An incomplete constraint set is not evidence that no constraints exist.

## 🌀 Shaping And Dependency

A shaping operation has a numerical effect and a structural location. The net stitch change is the sum of the signed changes, but a correct sum does not establish that the operations can be performed. Each operation requires suitable available stitches, the appropriate orientation and any prerequisite operations. The model must distinguish a dependency graph from a graph of textile connectivity; the former expresses precedence while the latter may contain cycles, as in circular construction. A finite trace of strict operation prerequisites must be acyclic; repeated operations should be represented as distinct instances or explicitly expanded before checking precedence.

For the synthetic change from 68 to 60 stitches, three events each permitting up to three decreases can distribute eight decreases as 3, 3 and 2. If each event instead permits only an even number of decreases (including zero), the effective capacity per event is two, and the total capacity is six. The target is infeasible under those constraints. The practitioner may choose to revise the number of events or the construction constraints, but the calculator must not do so silently.

A proposed operation trace should identify the state before and after each event, consumed and produced stitch references where applicable, the permitted location, and the constraints evaluated. It should distinguish unavailable information from a demonstrated contradiction. The structural model may describe a candidate order; independent validation must check that its prerequisites can actually be met. Neither the trace nor the arithmetic establishes symmetry, drape or fit without additional evidence.

## 🧶 Blocking And Material Variation

The Knitting & Crochet Guild guidance (EOTS051) distinguishes off-needle, blocked and relaxed measurements. Interweave (EOTS052) identifies needle, technique and repeat effects on swatch representativeness; Churchmouse (EOTS053) discusses directional gauge and central measurement. These are practitioner guidance, not a controlled material dataset.

A proposed observation record should identify the state of the sample, measurement direction, elapsed time where relevant, and any applied tension or treatment. Paired observations before and after blocking may support a sample-specific dimensional ratio. They do not justify a universal correction factor for a yarn, stitch pattern or garment. A model should retain the original observation and its uncertainty when a later measurement supersedes it for a particular calculation.

The distinction matters particularly when a numerical adaptation is made before the material has settled. A revised gauge may invalidate dependent dimensional estimates without invalidating every other observation. The system should identify affected proposals and return them for review rather than treating a change of measurement as consent to change the garment.

## 🧪 Worked Construction Examples

| Case | Synthetic inputs | Expected result and boundary |
|---|---|---|
| EOT06-X01 | 75 cm circumference; 8 stitches/10 cm; repeat four | 60 nominal stitches; 60 compatible with repeat, 61 incompatible; no fit claim |
| EOT06-X02 | 30 cm width; 20 cm height; 20 stitches and 30 rows/10 cm | 60 stitches and 60 rows nominally; no seam allowance implied |
| EOT06-X03 | Divisible by four and odd | No integer solution |
| EOT06-X04 | 68 to 60 stitches; three events; capacity three | 3, 3, 2 numerically possible; paired-only capacity six, target infeasible |
| EOT06-X05 | Flat strip, untwisted closed strip, reversed identification | Different boundary relationships; no physical knitting validation |

The first two cases demonstrate why the axis and measurement path belong to the model. The third and fourth demonstrate why a rejection can be a correct computational result. The fifth demonstrates why geometry without connectivity is insufficient. None of these examples constitutes a garment pattern. A beautiful diagram is not an exemption from checking whether the stitches exist.

## 🔬 Evidence And Acceptance

EOTR016 (MATH), EOTR017 (MAT) and EOTR018 (MATH) remain SV00/open. The ten reference assertions recorded in Pass 26 are inherited mathematical checks, not software acceptance results. EOTF06 and EOTF07 remain specified but unexecuted. EOTF07 requires acceptance of 60 stitches under a multiple-of-four constraint, rejection of 61 and no silent rounding. Further proposed cases include inconsistent offsets and impossible shaping dependencies (demonstrated incompatibility), and missing essential gauge conditions (unresolved applicability, not a demonstrated contradiction).

The following closure gates are retained from the research register:

| Gap | Outstanding closure gate |
|---|---|
| EOTG31 — Structural topology | Explicit connectivity and boundary models with counterexamples across flat, circular and twisted construction |
| EOTG32 — Directional gauge and blocking | Measured paired pre/post-block and relaxed samples with conditions and uncertainty |
| EOTG33 — Repeat offsets and integer feasibility | Reference constraints including offsets, conflicting congruences and no-solution outcomes |
| EOTG34 — Shaping placement and dependencies | Operation-level traces including paired decreases, precedence and stitch availability |
| EOTG35 — Nominal versus realised geometry | Compare predicted and measured dimensions under specified conditions; no universal correction |
| EOTG36 — Structural model interchange and validation | Versioned EOTIF04 representation and independent EOTF07 execution with rejection cases |

No measured textile dataset, solver or representation format has been selected. The independent modular arithmetic examples are derivations, not claims from an external constraint-solving source. The five inherited recovery holds remain open. Physical validation and independent implementation are separate requirements; a mathematical representation is a tool for asking better questions of the fabric, not an authority over the person making it.

## 📙 Documentary Register

The seven records below were inherited from Pass 26 and inspected there as retrieved excerpts. They have not been freshly authenticated. EOTS047 and EOTS048 belong to the same research family.

| ID | Documentary record | Contribution | Limitation |
|---|---|---|---|
| EOTS047 | [Stitch Meshes project, Yuksel et al. (2012)](https://www.cs.cornell.edu/projects/stitchmeshes/) | Separates garment surface, stitch mesh and yarn relaxation | Virtual garment modelling; not hand-knitting feasibility |
| EOTS048 | [Stitch Meshes paper, section 4](https://www.cemyuksel.com/research/stitchmeshes/stitchmeshes.pdf#page=3) | Connectivity changes for increases and decreases | Same research family as EOTS047; excerpt only |
| EOTS049 | [Oxford geometry of surfaces lecture notes](https://people.maths.ox.ac.uk/hitchin/files/LectureNotes/geometry_of_surfaces2013.pdf#page=14) | Reversed edge identification for Möbius band | Ideal surface, not a knitting method |
| EOTS050 | [MathWorld Möbius Strip](https://mathworld.wolfram.com/MoebiusStrip.html) | Nonorientability and boundary | Mathematical abstraction, not textile mechanics |
| EOTS051 | [Knitting & Crochet Guild tension square](https://kcguild.org.uk/sharing/learning/learn-hand-knitting/hand-knit-tension-square/) | Off-needle, blocked and relaxed gauge | Practitioner guidance; no controlled dataset |
| EOTS052 | [Interweave 40 Favorite Tips (2011)](https://www.interweave.com/wp-content/uploads/0711_KDTV-40Tips-700_7.11.pdf#page=3) | Needle, technique and repeat effects on swatch representativeness | Practitioner guidance; no universal correction |
| EOTS053 | [Churchmouse Swatching for Success](https://www.churchmouseyarns.com/blogs/journal/swatching-for-success-1) | Raw directional gauge and central measurement | Commercial practitioner guidance; no quantitative uncertainty model |

## 🌌 Constellations
🧶 🧬 🧮 🧿 — Embodied mathematics, textile connectivity and practitioner-directed construction.

---

## ✨ Stardust
garment geometry, directional gauge, textile topology, stitch connectivity, shaping constraints, blocking, möbius band, digital charkha

---

## 🏮 Footer

*Gauge And Garment Geometry* is a living node of the **Polaris Protocol**. It develops proposed structural representations and acceptance requirements for computational craft.

> 📡 Cross-references:
>
> - [Community Owned Calculators](./🧮_community_owned_calculators.md) — *numerical contracts*
> - [Engineering Our Own Feedback Loops](./🌀_engineering_our_own_feedback_loops.md) — *observation and correction*
> - [Deterministic Pattern Validation](./🧪_deterministic_pattern_validation.md) — *independent structural checks*
> - [Textile Simulation](./🧬_textile_simulation.md) — *material behaviour*
>
> 🏮 Return To:
>
> - [Engineering Our Own Tools](./README.md) — *1up*
> - [Stashing Context](../README.md) — *2up*
> - [In The Moment](../../README.md) — *3up*
> - [Polaris Protocol — Root](../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
