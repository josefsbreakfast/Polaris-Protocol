# 🧶 Personalised Pattern Adaptation
**First created:** Unreconciled | **Last updated:** 2027-01-01  
*Practitioner-directed transformation of textile patterns through explicit constraints, retained dependencies and revocable approval.*

---

## 🛰️ Orientation

The pattern should adapt to the person. The person should not be obliged to adapt to the pattern. The Digital Charkha should make it easier to change a sleeve, accommodate a different yarn or construct a garment that works with the way somebody actually moves. It should not require a practitioner to surrender a complete bodily profile in exchange for a different stitch count.

This node owns pattern transformation, not authority over preferences. It draws on [Community Owned Calculators](./🧮_community_owned_calculators.md), [Gauge And Garment Geometry](./📐_gauge_and_garment_geometry.md), [Deterministic Pattern Validation](./🧪_deterministic_pattern_validation.md), [Textile Simulation](./🧬_textile_simulation.md) and [Local First Craft Software](./💻_local_first_craft_software.md). The resulting architecture is a proposal, not an implemented adaptation engine.

## ✨ Key Features

- Preserve the original pattern and make changes inspectable.
- Distinguish hard constraints, preferences and optional defaults.
- Reassess transitive dependencies when an input changes.
- Minimise measurement collection and retain local processing options.
- Require revision-bound approval and independent checking before committing changes.

---

## 🧿 Practitioner Preferences

A hard constraint is a requirement that must be satisfied for the proposed construction. A preference describes a desirable outcome which may be traded against another preference only with the practitioner's agreement. A default is an optional starting value, not an inferred preference. Changing a hard constraint or preference priority requires explicit review; a missing preference must not be interpreted as agreement. These distinctions must be explicit and revisable. A person may require a particular opening to accommodate a mobility aid while preferring, rather than requiring, a particular decorative repeat.

The proposed input record associates each requirement with its source, units, priority, scope and permission to retain it. Unknown values remain unknown. The system must not infer a person's anatomy from a size label or turn an aesthetic convention into a mandatory constraint. Accessible labels, units and explanations of required and optional inputs draw on EOTS077; that documentary precedent does not establish accessibility compliance.

## 🗝️ Measurement Sovereignty

A target garment dimension is not necessarily a body measurement. A practitioner may measure a favourite jumper instead of themselves, or supply a desired circumference directly. EOTS071–072 distinguish body sizing, ease and garment schematics; EOTS076 provides a purpose-dependent minimisation precedent. The proposed system should explain why each field is needed, permit omission where the task remains possible and offer a local route for sensitive measurements. It must not treat refusal to disclose an unrelated measurement as a reason to deny a calculation.

A field-purpose inventory should separate transient inputs, retained project measurements and exportable data. Derived values can themselves reveal personal information; removing a name does not necessarily make a record anonymous. Permission to calculate is not permission to retain, synchronise or publish. FreeSewing (EOTS069–070) provides a comparative sewing precedent for configurable patterns and measurement input, not evidence of general knitting adaptation or an independent privacy audit.

## 🕸️ Dependency-Aware Transformation

Represent the pattern as a versioned set of instructions with declared dependencies. A changed gauge may invalidate a cast-on count, which may invalidate motif distribution, shaping placement and joining instructions. A change to one component may affect another component that shares an interface, such as a sleeve and armhole. A dependency traversal should identify the transitive affected set, record why each item was included and distinguish recalculated values from instructions awaiting human interpretation.

The transformation must preserve unmodified source instructions and identify unsupported operations rather than silently rewriting them. A graph with cyclic dependencies requires explicit treatment: a coupled constraint system is not necessarily invalid, but a strict-before execution cycle cannot be treated as a valid ordering. Reassessment must include previously issued validation reports and material estimates. No claim of complete dependency coverage is justified where the original pattern cannot be parsed or its dependencies are unknown. Unknown dependencies must remain unresolved, and a change to the dependency graph itself requires reassessment of both old and new affected sets.

```mermaid
flowchart TD
    A[Base pattern revision] --> C[Dependency traversal]
    B[Practitioner requirements] --> C
    C --> D[Constraint assessment]
    D --> E[Candidate changes]
    D --> F[Conflict or unresolved scope]
    E --> G[Independent validation]
    G --> H[Practitioner review]
    F --> H
    H --> I[Commit-time checks]
    I --> J[New revision if authorised]
```

The diagram describes proposed data flow. A conflict or unresolved scope is presented for review, not automatically committed as a validated pattern. The original remains available subject to retention permissions.

## 🧮 Constraint Resolution

For a positive finite nominal circumference C in centimetres and positive finite gauge g in stitches per ten centimetres, the raw stitch count is Cg/10. A repeat of positive integer size r with a declared nonnegative integer offset o requires a positive integer count N satisfying N = o + qr for a nonnegative integer q. Other construction constraints may further restrict N. The nearest repeat-compatible counts are candidates, not a decision. Exclude zero and negative counts and candidates below the offset; a lower candidate may not exist. A zero-repeat candidate is permissible only where the construction explicitly permits it. Their nominal dimensions and deviations should be displayed before selection.

The CP-SAT documentation (EOTS073) distinguishes feasible, optimal, infeasible, invalid and unknown outcomes. This is a useful precedent for separating demonstrated incompatibility from incomplete search. A feasible result satisfies the encoded constraints; an optimal result additionally satisfies the declared optimisation criterion within the solver's reported guarantees. Neither establishes that the encoded model represents every relevant textile requirement. Invalid input, timeout and unsupported operations must not be disguised as infeasibility. No solver is selected here.

Where several candidates satisfy the hard constraints, show the trade-offs and the preference priorities used to compare them. Do not silently relax a requirement or claim that an arbitrary weighting represents the practitioner. Where no candidate is established, explain the conflict or uncertainty and allow revision, deferral or rejection.

## 🧬 Material And Fit Considerations

Nominal dimensions follow from gauge arithmetic under stated conditions. Realised dimensions depend on the material, construction, blocking, loading and use. Ease is a relationship between garment and body dimensions, not a universal percentage. If a practitioner supplies a target garment circumference directly, no additional ease adjustment should be applied unless requested. Directional gauge and row gauge must be treated separately.

Simulation may help investigate a candidate where measured parameters and model applicability support the question. It is optional and cannot certify fit. The system should retain physical observations separately from predictions and distinguish measured dimensions from estimated ones. A swatch or intermediate fitting can inform a subsequent revision; it does not retrospectively validate every other instruction. A person may prefer a different fit from the one recommended by a sizing guide. That is a design decision, not a calculation error.

## 🌀 Revision And Approval

The inherited EOTIF09 Adaptation Proposal contract remains unchanged:

| Field | Responsibility |
|---|---|
| `base_revision` | Identify the immutable original revision |
| `changes` | Inspectable proposed modifications |
| `affected_dependencies` | Instructions and results requiring reassessment |
| `approval_state` | Practitioner decision, including decline or deferral |

Proposed supplementary metadata includes the proposal identifier, immutable input references, rule and engine versions, unresolved constraints, validation report references and permission scope. These are design refinements, not amendments to the inherited minimum contract. RFC 6902 (EOTS074) supplies a precedent for sequential changes and test preconditions; Git revert (EOTS075) supplies a precedent for corrective revisions. Neither supplies textile semantics or consent.

Approval must bind to the exact proposal and base revision. At commit time, check current revision, exact proposal content, applicable validation scope and unwithdrawn permission as part of the same atomic transition. Approval cannot convert an unresolved validation finding into a pass; an exploratory draft must remain labelled as such. A stale proposal must be reassessed rather than silently rebased. The commit should be atomic or leave the original state unchanged; an interrupted operation must not leave a partially applied pattern presented as complete. Declining a proposal leaves the base unchanged. Restoration creates a traceable revision from authorised retained content, accounting for intervening edits and conflicts. Show the restoration change set and require fresh approval before overwriting any intervening authorised edits; if required content has been deleted, report that restoration is unavailable. Retention or deletion restrictions must not be bypassed in the name of rollback. Restoring a file cannot undo cutting fabric.

## 📐 Worked Adaptation Cases

All six cases are synthetic; none is a physical fitting or an executed implementation fixture.

| Case | Inputs | Expected response |
|---|---|---|
| EOT09-X01 | 75 cm; gauge 8 to 9 stitches per 10 cm; repeat 4 | Recalculate and flag dependencies |
| EOT09-X02 | Count divisible by four and odd | Explain incompatibility |
| EOT09-X03 | Length 20 to 24 cm; 30 rows per 10 cm | Reassess shaping and motif placement |
| EOT09-X04 | Base r0; current r1 or permission withdrawn | Reject stale or unauthorised commit |
| EOT09-X05 | Garment dimensions supplied; body measurements withheld | Proceed where sufficient; abstain on unsupported fit claims |
| EOT09-X06 | Approved digital change followed by rollback request | Restore authorised base content through a traceable revision |

For X01 the original nominal count is 60. The revised raw count is 67.5. With zero offset, the adjacent repeat-compatible candidates are 64 and 68, giving nominal circumferences 640/9 cm (71.11 cm) and 680/9 cm (75.56 cm). Their deviations from the target are approximately −3.89 cm and +0.56 cm. Neither is automatically approved. Cast-on, repeat distribution, shaping, joining and earlier validation results require reassessment.

For X02 every multiple of four is even, so the two hard constraints cannot both hold. For X03 the nominal row count changes from 60 to 72. This does not determine where to place twelve additional rows; motif boundaries and shaping events must be assessed separately. The nine arithmetic assertions retained in Pass 38 support these limited calculations, not the operation of an adaptation engine.

## 🔬 Evidence And Acceptance

EOTR025 (MATH), EOTR026 (SOFT) and EOTR027 (EXP) remain SV00/open. EOTF10 — Adaptation rollback — requires changing gauge to invalidate dependent counts, preserving the base until approval and restoring base content through an authorised revision. It remains specified but unexecuted. The following closure gates are retained without evidential promotion:

| Gap | Closure gate |
|---|---|
| EOTG49 — Dependency-aware transformation | Versioned dependency graph and worked changes including transitive invalidation |
| EOTG50 — Constraint feasibility and preferences | Independent feasible/infeasible/unknown cases and explicit preference priorities |
| EOTG51 — Fit and material applicability | Consented physical observations or labelled synthetic cases with limitations |
| EOTG52 — Revision-bound commit and rollback | Stale, revoked, conflicting and restoration tests with immutable base |
| EOTG53 — Measurement minimisation | Field-purpose inventory and withheld-data acceptance tests |
| EOTG54 — Accessible preference approval | Accessible input and review tests with explicit decline and defer paths |

Acceptance must distinguish mathematical reference checks from implementation tests and physical observations. The tool should support accessible textual review of changes, not rely on colour or a graphical schematic alone. No direct historical register identifier was assigned to EOT09 in Pass 02; earlier obligations are inherited through upstream components. The five inherited recovery holds remain open.

## 📚 Documentary Register

The nine records below are inherited from Pass 38. Inspection was excerpt-based; related records are not independent corroborations.

- **EOTS069** — [FreeSewing — About](https://freesewing.eu/docs/about/). Parametric made-to-measure sewing and optional saving. Limitation: Sewing precedent; not arbitrary knitting transformation.
- **EOTS070** — [FreeSewing — Pattern Measurements](https://freesewing.eu/docs/editor/views/measurements/). Multiple measurement input routes including manual editing. Limitation: No independent privacy or accessibility audit.
- **EOTS071** — [Craft Yarn Council — Body Sizing](https://www.craftyarncouncil.com/standards/body-sizing). Body versus garment dimensions and ease guidelines. Limitation: Guidelines not individual fit guarantee; inherited source family.
- **EOTS072** — [Craft Yarn Council — Schematics](https://www.craftyarncouncil.com/standards/schematics). Compare garment dimensions and modify shape. Limitation: No automated dependency algorithm.
- **EOTS073** — [Google OR-Tools — CP-SAT Solver](https://developers.google.com/optimization/cp/cp_solver). Integer constraints and distinct solver statuses. Limitation: No solver selected; model validity and physical applicability separate.
- **EOTS074** — [RFC 6902 — JSON Patch](https://www.rfc-editor.org/rfc/rfc6902.html). Sequential changes and test preconditions. Limitation: Does not itself provide permission or textile semantics.
- **EOTS075** — [Git — git-revert](https://git-scm.com/docs/git-revert). Revision-preserving corrective changes. Limitation: Revert may conflict; no physical reversal or deletion guarantee.
- **EOTS076** — [ICO — Module 6 supporting notes, p6](https://ico.org.uk/media2/fwrbyoqa/module-6-principles-part-2.pdf#page=6). Purpose-dependent data minimisation. Limitation: 2022 guidance excerpt; no current legal compliance assessment.
- **EOTS077** — [W3C — Understanding SC 3.3.2](https://www.w3.org/WAI/WCAG21/Understanding/labels-or-instructions). Clear input labels and required/optional distinction. Limitation: Single criterion does not establish accessibility compliance.

No constraint solver, sizing dataset or adaptation engine has been selected. No physical validation or fresh source authentication has been performed. The original creation date remains unreconciled.

---

## 🌌 Constellations
🧶 🧮 🧬 🛠️ — From retained craft knowledge to practitioner-directed adaptation.

---

## ✨ Stardust
pattern adaptation, garment geometry, measurement sovereignty, constraint resolution, ease, revision control, textile construction, digital charkha

---

## 🏮 Footer

*Personalised Pattern Adaptation* is a living node of the **Polaris Protocol**. It develops traceable pattern transformation while retaining practitioner authority over measurements, preferences and construction decisions.

> 📡 Cross-references:
>
> - [Community Owned Calculators](./🧮_community_owned_calculators.md) — *transparent numerical transformations*
> - [Gauge And Garment Geometry](./📐_gauge_and_garment_geometry.md) — *construction constraints*
> - [Deterministic Pattern Validation](./🧪_deterministic_pattern_validation.md) — *independent checking*
> - [Textile Simulation](./🧬_textile_simulation.md) — *bounded material predictions*
> - [Local First Craft Software](./💻_local_first_craft_software.md) — *revision and retention control*
>
> 🏮 Return To:
>
> - [Engineering Our Own Tools](./README.md) — *1up*
> - [Stashing Context](../README.md) — *2up*
> - [In The Moment](../../README.md) — *3up*
> - [🌌 Polaris Protocol — Root](../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
