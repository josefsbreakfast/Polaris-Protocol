# ♿ Accessible Computational Craft
**First created:** Unreconciled | **Last updated:** 2027-01-01  
*Practitioner-directed computational craft through equivalent representations, adaptive interaction and recoverable construction.*

---

## 🛰️ Orientation

The person making the textile is not an inconvenient peripheral attached to the software. The tool exists to support the practitioner, including when the practitioner cannot use the interface or construction technique its designer assumed would be universal.

Accessibility belongs inside the Digital Charkha architecture from inception. It concerns the meaning of instructions, the means of interacting with them and the physical work they describe. A person may need a different representation on different days, or at different stages of the same project. They should not have to disclose a diagnosis to change the presentation.

This node specifies proposed requirements, not an implemented or certified accessible product. It inherits observation and correction from Engineering Our Own Feedback Loops, local state from Local First Craft Software, scoped validation from Deterministic Pattern Validation and revision-bound proposals from Personalised Pattern Adaptation. Accessibility is cross-cutting rather than a new prerequisite cycle in the build graph.

## ✨ Key Features

- Preserve construction meaning across alternative representations.
- Support different input methods and adjustable information density.
- Separate saved logical progress from confirmed physical progress.
- Assess adaptive techniques without assuming physical equivalence.
- Keep accessibility preferences under practitioner control.

## 🧿 Equivalent Representations

A chart is not simply a picture of a pattern. It encodes relationships between operations, direction, repeat boundaries and construction context. The Craft Yarn Council's symbol guidance (EOTS090) distinguishes right-side and wrong-side meanings and recognises pattern-specific keys. A conversion therefore needs the applicable legend and context, not just an image recogniser.

The proposed EOTIF11 Accessible Representation interface retains its four inherited fields:

| Field | Responsibility |
|---|---|
| `target_revision` | Identify the exact source revision |
| `representation_type` | Identify the alternative format |
| `semantic_mapping` | Map represented content to canonical operations and constraints |
| `navigation_order` | Establish meaningful traversal |

Supplementary proposed metadata includes representation version, applicable legend, construction side, direction, source spans and unresolved mappings. An unsupported symbol or ambiguous repeat must remain visible as an unresolved finding. Bind the mapping to the exact source revision and applicable legend; a changed legend or revision requires reassessment. A fluent verbal description is not evidence that the transformation is correct.

### Synthetic Case EOT11-X01

Consider a single row whose symbols explicitly mean knit (K) and purl (P) in this example, stored visually from left to right as `P P K P K K`. The declared traversal is right to left. The canonical operation sequence is `K K P K P P`, equivalent to the written instruction `K2, P1, K1, P2`. A sequential presentation can expose each of the six operations individually.

Both traversal directions contain three knit and three purl operations. The counts alone cannot distinguish the correct sequence from the reversed sequence. This deliberately simple example has no shaping, repeats or side-dependent symbols; it cannot establish general chart conversion correctness. Eight synthetic reference assertions were recorded in Pass 46, not implementation tests.

Community practice already offers valuable precedents. The Accessible Patterns Index (EOTS091–092) describes alternative formats and accessibility guidance; the volunteer written-chart collection (EOTS093) documents transcription work. These are evidence of existing practices, not independent validation of every listed pattern. The designer account EOTS094 identifies limitations in how screen readers interpret abbreviations and multi-size instructions. A text file is not automatically a usable nonvisual representation.

## 🛠️ Motor Accessibility

The interface should permit the practitioner to reach instructions, findings, settings and approval controls without relying on dragging, precise pointer movements or sustained gestures. Keyboard interaction is a baseline proposal, not a substitute for evaluating switch access, voice control or other input methods. Controls need meaningful names, predictable focus and a way to leave a component without becoming trapped.

### Synthetic Case EOT11-X02

A practitioner navigates a pattern using a keyboard and an alternative input method. They must be able to inspect an unresolved validation finding, return to the relevant operation and decline a proposed adaptation. Reaching an approval control must not itself approve the proposal. Changing presentation or input method must not activate a pending approval or advance construction progress. The test should distinguish focus movement, selection and commitment, including when the interface is interrupted.

Physical and digital effort should be considered together. A person holding needles may have only one hand available to operate a device. An interface that demands frequent precise interaction can interrupt construction even if every control is technically reachable. Adjustable interaction frequency and explicit progress confirmation are proposed alternatives; neither should silently infer that a stitch has been completed.

## 🧠 Cognitive Accessibility

The W3C cognitive accessibility guidance (EOTS089) supports contextual orientation, memory assistance, manageable instruction groups and user involvement. It is supplementary guidance rather than a normative WCAG success criterion.

The practitioner should be able to choose between a complete pattern, a row-level view and a smaller instruction group. The current operation should remain identifiable in relation to the whole construction. Reducing visual density must not remove a prerequisite, warning or repeat boundary. A warning can be presented in a different form, but not discarded because it is inconvenient to the layout. Preserve its relationship to the affected operation and expose it before that operation is undertaken.

### Synthetic Case EOT11-X03

A practitioner requests smaller groups of instructions. The six-operation example can be displayed as groups of two or as individual operations. Flattening the groups must preserve the canonical sequence. In a real pattern, the same transformation must preserve dependencies, repeat scope and any conditions governing the next operation. A group boundary is a presentation choice, not a new construction boundary.

An interface should support review of previous steps without changing completion state. It should explain errors in terms of the relevant instruction and offer a route back to it. It should not require the practitioner to remember an error code while navigating several screens.

## 🧿 Sensory Accessibility

Presentation should support adjustable text, meaningful contrast and non-colour distinctions. Audio may be useful, but it is not a universal replacement for text or a chart. A spoken representation needs meaningful ordering, explicit quantities and the ability to repeat or pause instructions. The practitioner should be able to select the representation without being forced into another inaccessible modality.

### Synthetic Case EOT11-X04

A chart distinguishes two operations using colour. When colour is unavailable, each operation must remain distinguishable through a symbol or text identifier with an applicable key. The alternative must preserve the construction distinction, not merely describe the original colours. Where the meaning cannot be recovered, the conversion remains inconclusive.

WCAG 2.2 (EOTS088) provides a preliminary digital assessment framework:

| Criteria | Proposed application |
|---|---|
| 1.1.1 | Nontext alternatives |
| 1.3.1–1.3.2 | Relationships and meaningful sequence |
| 1.4.1 | Non-colour distinctions |
| 1.4.3–1.4.4 | Contrast and adjustable text |
| 2.1.1–2.1.2 | Keyboard access and escape |
| 2.4.3 | Meaningful focus order |
| 2.5.7–2.5.8 | Alternatives to dragging and target sizes |
| 4.1.3 | Accessible status messages |

The retrieved material was excerpt-based. Criterion levels, exceptions and applicability require detailed review before any conformance claim. These criteria do not certify textile construction or the accessibility of physical equipment.

## 🌀 Interruption And Recovery

A saved row number is not necessarily a record of the textile's physical state. A practitioner may be interrupted after beginning an operation, before confirming it or after making a correction that has not yet been recorded.

The proposed recovery record should identify the pattern revision, operation identifier, logical position, last confirmed physical observation and any unresolved discrepancy. These are proposed supplementary fields, not changes to the inherited interface contract. Retention must respect the permissions established in Local First Craft Software.

```mermaid
flowchart TD
    A[Canonical pattern revision] --> B[Equivalent representation]
    B --> C[Practitioner navigation]
    C --> D[Confirmed progress]
    D --> E[Authorised logical checkpoint]
    E --> F[Resume and inspect physical state]
    F --> G{State reconciled?}
    G -->|Yes| C
    G -->|No or uncertain| H[Review discrepancy]
    H --> F
```

### Synthetic Case EOT11-X05

A practitioner is interrupted partway through a physical operation. The system restores the saved logical position and marks physical progress uncertain. It presents the relevant instruction and last confirmed observation without issuing an automatic construction command. The practitioner reconciles the textile with the record before continuing. If reconciliation is unavailable, retain the uncertain state and offer review or deferral rather than guessing a completion position. A changed pattern revision requires an applicability check rather than automatic reuse of the old position.

Status changes should be available through accessible announcements without forcing focus away from the current task. Distinguish routine progress from urgent findings and avoid repeated announcements that obscure the instruction itself. A restored checkpoint should not replay an earlier approval, disclosure or physical intervention. The purpose of recovery is to reduce the burden of reconstructing context, not to pretend the textile is a reversible digital object.

## 🧶 Adaptive Construction

REMAP's individual knitting-aid reports (EOTS095–096) provide examples of physical adaptations, including needle support and iterative adjustment following practical testing. They do not establish general safety, suitability or equivalence for all practitioners.

The proposed system should distinguish a presentation change from a technique change. Enlarging a chart need not alter construction. Substituting a method of forming or transferring stitches may change orientation, tension, structure or equipment requirements. Such a substitution belongs in a traceable adaptation proposal, with scoped validation and physical assessment where necessary.

### Synthetic Case EOT11-X06

A practitioner requests an alternative technique without disclosing a disability. The system asks for relevant construction constraints, not a medical explanation. It identifies supported alternatives and unresolved consequences. If it cannot establish equivalence, it explains the uncertainty and leaves the original instructions intact. Any material change requires practitioner review; optional preferences are retained only with permission.

## 🔐 Privacy And Preferences

A person should be able to request larger text, reduced interaction frequency or a different construction technique without establishing a persistent diagnostic profile. The relevant question is what the tool needs to do, not why the practitioner needs it.

Preference settings may themselves reveal sensitive information. Proposed defaults therefore separate temporary session preferences from retained project or device preferences. Permission to use a setting does not automatically authorise synchronisation, analytics, publication or model training. Changing or withdrawing a retained preference must not silently change the underlying construction or restore a deleted preference from backup. Export and restoration must respect the inherited disclosure and retention boundaries. Privacy requirements are inherited from earlier nodes; no fresh privacy source inspection was conducted in Pass 46.

## 🧪 Evidence And Acceptance

The inherited EOTF12 fixture specifies equivalent text and chart operations, keyboard-based resumption at a saved step and practitioner evaluation. It remains unexecuted. Standards mapping, semantic comparison, assistive technology task traces and consenting practitioner evaluation are separate evidential activities. A successful arithmetic or sequence assertion cannot replace any of them.

| Obligation | Closure gate | Status |
|---|---|---|
| EOTR031 — Evaluate equivalent text, chart and nonvisual representations | Standard mapping and task-based evaluation | SV00/open |
| EOTR032 — Assess motor, cognitive and sensory access barriers | Diverse task scenarios and consenting user evaluation | SV00/open |
| EOTR033 — Test interruption recovery and accessible state changes | Keyboard and assistive technology traces | SV00/open |

### Residual Research Gaps

| ID | Closure Gate | Status |
|---|---|---|
| EOTG61 — Semantic equivalence | Compare independently authored text and chart operations including side, direction, repeats, warnings and unsupported symbols | Open |
| EOTG62 — Nonvisual navigation | Evaluate screen-reader and keyboard task traces including chart alternatives and status announcements | Open |
| EOTG63 — Motor and sensory access | Evaluate diverse input methods, focus, contrast, target sizes and non-colour cues with consenting practitioners | Open |
| EOTG64 — Cognitive accessibility | Evaluate adjustable grouping, memory support and error recovery without lost prerequisites | Open |
| EOTG65 — Interruption recovery | Test revision-bound logical checkpoints and uncertain physical state; no automatic replay | Open |
| EOTG66 — Adaptive techniques and preference privacy | Evaluate physical alternatives, structural consequences, optional retention and absence of compulsory diagnostic fields | Open |

## 📚 Documentary Register

- **EOTS088** — [W3C — WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/). Map nontext alternatives, meaningful sequence, colour, keyboard, focus, status messages and input modalities; recommendation dated 2024-12-12. Limitation: Retrieved overview and contents only; criterion details and conformance not assessed.
- **EOTS089** — [W3C — Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/coga-usable/). Context, error recovery, memory support, manageable instructions and user involvement. Limitation: Supplementary guidance, not normative WCAG success criteria.
- **EOTS090** — [Craft Yarn Council — Knit Chart Symbols](https://media.craftyarncouncil.com/standards/knit-chart-symbols). Right/wrong-side operation distinctions and pattern-specific keys. Limitation: Not a complete chart grammar or conversion oracle.
- **EOTS091** — [Accessible Patterns Index — Welcome](https://accessiblepatternsindex.com/). Community index of large print, screen-reader-oriented and alternative formats. Limitation: Index descriptions; individual pattern files not tested.
- **EOTS092** — [Accessible Patterns Index — Accessibility Tips](https://accessiblepatternsindex.com/accessibility-tips/). Written chart alternatives, abbreviation keys and screen-reader user testing. Limitation: Community recommendations, not universal accessibility standard.
- **EOTS093** — [Working out Kinks and Fingering Yarn — Written charts](https://fingeringyarn.com/written-charts/). Volunteer chart transcription for blind and low-vision knitters. Limitation: Community account; translations not independently checked.
- **EOTS094** — [Ysolda — What you get with an Ysolda pattern](https://ysolda.com/blogs/journal/what-you-get-with-an-ysolda-pattern). Multiple formats and acknowledged screen-reader abbreviation limitations. Limitation: Designer report, no independent testing.
- **EOTS095** — [REMAP — Knitting Aid](https://remap.org.uk/solutions/knitting-aid/). Individual adjustable one-handed needle support and reported benefit. Limitation: Individual case report; not general safety or efficacy evidence.
- **EOTS096** — [REMAP — One-handed knitting](https://remap.org.uk/solutions/one-handed-knitting/). Testing revealed additional working-needle support requirement. Limitation: Individual case; no general technique equivalence established.

All nine records derive from excerpt-based inspection. CRVR80 routing to EOT11 and EOT04 is inherited; original register bytes remain unverified. All five inherited recovery holds remain open. No accessibility certification, physical equipment assessment or prototype validation is claimed.

---

## 🌌 Constellations
🧶 🛠️ 🧿 🌀 — From embodied craft knowledge to equivalent representations and recoverable interaction.

---

## ✨ Stardust
accessible craft, semantic equivalence, knitting charts, adaptive construction, cognitive accessibility, interruption recovery, measurement sovereignty, digital charkha

---

## 🏮 Footer

*Accessible Computational Craft* is a living node of the **Polaris Protocol**. It develops practitioner-controlled accessible representations, interaction and construction support.

> 📡 Cross-references:
>
> - [Engineering Our Own Feedback Loops](./🌀_engineering_our_own_feedback_loops.md) — *observation and correction*
> - [Local First Craft Software](./💻_local_first_craft_software.md) — *local state and recovery*
> - [Deterministic Pattern Validation](./🧪_deterministic_pattern_validation.md) — *scoped validation*
> - [Personalised Pattern Adaptation](./🧶_personalised_pattern_adaptation.md) — *revision-bound adaptation*
> - [Tools For Fashion Sovereignty](./👗_tools_for_fashion_sovereignty.md) — *practitioner autonomy*
>
> 🏮 Return To:
>
> - [Engineering Our Own Tools](./README.md) — *1up*
> - [Stashing Context](../README.md) — *2up*
> - [In The Moment](../../README.md) — *3up*
> - [🌌 Polaris Protocol — Root](../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
