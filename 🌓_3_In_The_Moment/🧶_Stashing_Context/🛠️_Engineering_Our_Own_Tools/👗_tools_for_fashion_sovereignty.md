# 👗 Tools For Fashion Sovereignty
**First created:** Unreconciled | **Last updated:** 2027-01-01  
*Practitioner-directed tools for independent garment design, alteration, repair and bodily autonomy.*

---

## 🛰️ Orientation

The garment is supposed to serve the body. The body is not a manufacturing defect. A person should be able to change the length of a sleeve, repair a worn elbow or make a garment that accommodates their movements without having to justify their body to a sizing system.

Fashion sovereignty concerns the capacity to make, maintain and modify clothing on one's own terms. It does not require everyone to become a tailor, nor does it make purchasing ready-made clothing a failure of independence. It concerns the availability of meaningful choices, including access to independent makers and repair services.

This node applies the proposed Digital Charkha architecture to garment autonomy. It consumes the adaptation, calculation, geometry, validation and retention capabilities developed elsewhere in this cluster. It does not introduce another computational engine or claim that any of these capabilities have been implemented.

## ✨ Key Features

- Treat fit and expression as practitioner decisions rather than population defaults.
- Support repair and alteration using local garment measurements where sufficient.
- Preserve inspectable construction proposals and explicit approval before irreversible work.
- Distinguish physical ownership from permissions concerning pattern documents and designs.
- Retain knowledge selectively, without making a persistent body profile the price of participation.

## 🧿 Bodily Autonomy

A sizing chart is a reference, not an instruction to the wearer. Ease, silhouette, symmetry, coverage and the distribution of weight may all be matters of preference. Some garments must accommodate changes in mobility, seated posture, sensitivity to seams or fluctuating dimensions. The tool should ask which requirements matter for this construction rather than infer a diagnosis or demand an explanation for a preference.

A requirement may be mandatory, negotiable or undecided. A practitioner might insist on an opening that can be operated with one hand but leave its decorative treatment open. Another might prefer unequal sleeve lengths. Neither request is an error merely because it differs from a standard pattern. Where requirements conflict, the system should explain the conflict and offer alternatives without silently relaxing a mandatory condition.

The Craft Yarn Council's sizing and schematic guidance (EOTS082–083) provides a documentary precedent for comparing garment dimensions and selecting ease. It does not establish a universal model of fit. The practitioner retains the final decision about what feels and functions appropriately.

## 🛠️ Independent Design

Parametric construction can make relationships between measurements, design choices and pattern pieces explicit. FreeSewing documents browser-based drafting, configurable design options and pattern retention arrangements (EOTS079–081). These are useful sewing precedents, not evidence that every garment can be generated or that a generated pattern will fit.

The proposed workflow starts with the intended garment, identifies necessary dimensions, and constructs a dependency-aware proposal. A change to an armhole may affect a sleeve, its joining method and material requirements. A change to a closure may affect the opening, overlap and reinforcement. The system must distinguish a calculated dimension from a verified construction instruction.

[Personalised Pattern Adaptation](./🧶_personalised_pattern_adaptation.md) owns the transformation mechanism. [Deterministic Pattern Validation](./🧪_deterministic_pattern_validation.md) owns scoped checking. Fashion sovereignty concerns how those capabilities are made available without transferring authority over design decisions to the software.

## 🧶 Repair And Maintenance

Repair begins with the existing article, not necessarily its original pattern. A useful record might contain the location and dimensions of damage, material observations, nearby seams, previous repairs and the intended use of the garment. A photograph may be useful but should not be mandatory where a description suffices. A practitioner should be able to record uncertainty about fibre composition or structural condition.

The iFixit patching guide (EOTS078) provides a documented example of local damage measurement and seam-aware patch preparation. Its method-specific allowance is not a general engineering rule. A patch may need to accommodate stretch, direction of load, fraying or existing reinforcement. A rectangular calculation cannot determine whether a particular repair will withstand wear.

For a rectangular damaged region of width w and length l, with a proposed uniform margin m on each side, nominal patch dimensions are:

$$W=w+2m,\qquad L=l+2m,\qquad A=WL.$$

Dimensions must be positive and finite, and the margin nonnegative and finite. All quantities must use compatible units. The result describes a nominal rectangle, not a cutting instruction or a verified seam allowance. A zero margin is arithmetically admissible but does not establish attachment feasibility. The calculation does not include additional folding, overlap or finishing allowances unless explicitly modelled. If the region crosses a seam or cannot be adequately represented by a rectangle, the model's applicability must be reconsidered.

Maintenance records should support observation after wear and washing, with corrections retained only as authorised. The point is to learn whether a repair worked, not to establish a permanent surveillance record of the person wearing it.

## ♻️ Alteration And Reuse

A garment can be a source of material, a reference for dimensions or an object to be altered. These are different workflows. A reference garment can provide useful dimensions without being dismantled. Recovering fabric from a worn garment requires assessment of usable regions and existing damage. Altering a seam requires knowledge of its construction and available allowance.

A nominal reduction of four centimetres in circumference does not specify how much to remove from any individual seam. The distribution depends on the construction, the desired shape and the available material. Both circumferences must be positive, finite and measured on comparable reference paths under comparable conditions; a signed difference alone does not establish feasible alteration. The tool should identify missing dependencies rather than invent a symmetrical alteration where symmetry has not been requested.

Material estimates should distinguish usable area from gross area, and preserve uncertainty about defects and orientation. [Community Owned Calculators](./🧮_community_owned_calculators.md) supplies transparent arithmetic; [Gauge And Garment Geometry](./📐_gauge_and_garment_geometry.md) supplies structural constraints. Neither replaces inspection of the actual article.

## 🧿 Measurement Sovereignty

A repair to a pocket does not ordinarily require the wearer's waist measurement. A desired finished garment dimension may be sufficient for a design calculation. Where body measurements are genuinely needed, the system should explain the purpose of each field and distinguish required from optional information.

ICO data minimisation guidance (EOTS086) supports purpose-specific necessity; the inherited excerpt is marked as under review. W3C input guidance (EOTS087) supports clear labels and instructions. These sources inform proposed design requirements, not a finding of legal compliance or accessibility conformance.

Permission to use a measurement for a calculation is not permission to retain it, synchronise it, publish it or reuse it for another purpose. The local project record should distinguish garment dimensions from body measurements, and support omission of unnecessary fields. A refusal to supply optional data should not prevent a task that can be completed without it. If genuinely necessary information is unavailable, explain the limitation and offer a narrower task rather than infer missing body measurements. Export and restoration must respect current retention and disclosure permissions.

## ⚖️ Ownership And Permissions

The physical article, the pattern document, the underlying construction method and the finished design are distinct objects of analysis. Owning a garment does not automatically confer copyright in its instructions. Conversely, a restriction concerning copying a pattern document should not be presented as proof that every underlying technique is protected.

The UK Intellectual Property Office's notice on knitting and sewing patterns (EOTS084) distinguishes protected expression from underlying ideas and methods, while recognising possible rights in finished articles. Section 51 of the Copyright, Designs and Patents Act 1988 (EOTS085) provides a qualified exception concerning making articles from design documents or models, with exclusions concerning artistic works and typefaces and a definition of design that excludes surface decoration. This is a bounded statutory example, not a general permission to reproduce any pattern, sell any garment or distribute any derivative instructions.

A proposed permission record should distinguish jurisdiction, source document, licence terms, intended action and unresolved questions. Personal alteration, copying instructions, sharing a modified pattern and commercial manufacture must not be treated as interchangeable activities. Where rights are unclear, the software should flag the uncertainty rather than manufacture legal clearance. Individual terms, other rights and relevant case law remain to be examined. A recorded licence is evidence of stated terms, not an automated determination of their validity, applicability or enforceability.

## 🌀 Practitioner Workflows

```mermaid
flowchart TD
 A[Design alteration or repair] --> B[Practitioner requirements]
 B --> C[Necessary measurements only]
 C --> D[Inspectable construction proposal]
 D --> E[Scoped validation and physical assessment]
 E --> F{Ready for practitioner review?}
 F -->|No| G[Explain uncertainty or conflict]
 G --> B
 F -->|Yes| H{Explicit approval?}
 H -->|Decline or defer| I[Retain only if authorised]
 H -->|Approve| J[Practitioner-directed intervention]
 J --> K[Observe and correct]
 K --> B
```

The proposal should identify affected instructions, assumptions, unresolved findings and irreversible operations. Approval must refer to the exact proposal and relevant revision; changed conditions require renewed assessment. Recheck permission, proposal identity and applicable validation findings immediately before any authorised digital commitment. Physical readiness must be assessed separately. A digital restoration cannot undo a cut in fabric. The proposed system must not automatically issue cutting commands merely because a numerical check passed.

Instructions should be available in meaningful text as well as diagrams where appropriate. Colour alone should not convey the distinction between a cut line and a fold line. Interruption recovery should identify the last confirmed physical step, not assume that displaying an instruction means it has been completed. If the physical state is uncertain, inspect the garment before resuming; do not automatically replay an irreversible operation. Detailed accessibility requirements are allocated to the following node.

### 🧪 Synthetic Cases

**EOT10-X01 — Repair a 4 cm by 3 cm worn area with a proposed 1 cm margin on each side.** Nominal rectangular patch 6 by 5 cm, 30 square cm; verify fabric and attachment suitability physically; no body data required.

**EOT10-X02 — Existing garment has 100 cm circumference; target 96 cm.** Nominal reduction 4 cm; do not prescribe seam distribution without construction evidence.

**EOT10-X03 — Practitioner requests nonstandard fit or asymmetric design.** Retain explicit preferences; do not normalise to population sizing defaults.

**EOT10-X04 — Repair requires only damaged area dimensions; body measurements withheld.** Accept sufficient local dimensions; no compulsory body profile, upload or retention.

**EOT10-X05 — Owned garment and separately licensed pattern.** Distinguish physical ownership from rights in instructions; abstain on unsupported jurisdiction-specific legal claims.

**EOT10-X06 — Proposed alteration requires irreversible cutting.** Present affected dependencies and uncertainty; require explicit approval; digital rollback cannot reverse cutting.

These are proposed acceptance cases, not observations of completed repairs. The seven inherited reference arithmetic checks concern patch dimensions and area, additional area, circumference reduction and fractional margins. They do not establish repair durability or individual fit.

## 🧬 Evidence And Acceptance

- **EOTR028 (EXP)** — Assess repair and independent design workflows. Closure gate: Document practitioner cases and limits. SV00/open.
- **EOTR029 (GOV)** — Distinguish pattern permissions from garment ownership. Closure gate: Jurisdiction-specific legal sources and scope. SV00/open.
- **EOTR030 (DESIGN)** — Specify autonomy-preserving measurement handling. Closure gate: Optional fields and local retention criteria. SV00/open.

EOTF11 — Measurement Minimisation remains specified but unexecuted. A synthetic local repair must accept sufficient local dimensions without requiring optional body data. No new interface ownership is assigned to this node.

| Residual gap | Closure gate |
|---|---|
| EOTG55 — Repair effectiveness | Document consented repair cases, fabric compatibility, attachment and wear outcomes |
| EOTG56 — Independent design and alteration | Document asymmetric and nonstandard fit cases with physical checks and seam dependencies |
| EOTG57 — Rights and permissions | Review applicable UK statute, case law, design rights and actual licence terms; separately scope other jurisdictions |
| EOTG58 — Measurement minimisation | Test local repair without body profile, optional fields, retention and export permissions |
| EOTG59 — Accessible instructions | Evaluate alternative representations and practitioner usability including interruption recovery |
| EOTG60 — Irreversible intervention approval | Test revision-bound explicit approval and physical limitations; no automatic cutting |

## 📚 Documentary Register

The ten records below are inherited from Pass 42. Inspection was excerpt-based; repeated source families do not constitute independent corroboration.

- **EOTS078** — [iFixit — How do I patch a garment?](https://www.ifixit.com/Guide/How%2Bdo%2BI%2Bpatch%2Ba%2Bgarment-/74532). Local damage, seam-aware patch shape and method-specific allowance. Limitation: Instructional example, not comparative durability study.
- **EOTS079** — [FreeSewing — About](https://freesewing.eu/docs/about/). Browser drafting and optional saving. Limitation: Provider description; not independent privacy audit.
- **EOTS080** — [FreeSewing — Design Options](https://freesewing.eu/docs/designs/library/options/). Configurable ease and sleeve geometry. Limitation: Design-specific limits; not universal fit validation.
- **EOTS081** — [FreeSewing — Your Sewing Patterns](https://freesewing.eu/docs/about/site/patterns/). Saved settings and local export for archival reproducibility. Limitation: Provider description; no retention audit.
- **EOTS082** — [Craft Yarn Council — Schematics](https://www.craftyarncouncil.com/standards/schematics). Compare existing garment dimensions. Limitation: Guidance not repair efficacy evidence.
- **EOTS083** — [Craft Yarn Council — Body Sizing](https://www.craftyarncouncil.com/standards/body-sizing). Ease and length guidelines allow individual variation. Limitation: Not universal fit or accessibility guarantee.
- **EOTS084** — [UK IPO — Copyright notice: knitting and sewing patterns](https://www.gov.uk/government/publications/copyright-notice-knitting-and-sewing-patterns/copyright-notice-knitting-and-sewing-patterns). Distinguishes expression, methods and possible finished article rights. Limitation: UK guidance, not binding judgment or individual licence review.
- **EOTS085** — [CDPA 1988 — Section 51](https://www.legislation.gov.uk/ukpga/1988/48/section/51). Qualified design document exception; artistic work/typeface exclusions; surface decoration outside definition. Limitation: UK statutory excerpt; other rights, contracts and case law not resolved.
- **EOTS086** — [ICO — Data minimisation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/data-minimisation/?reqp=1). Purpose-specific adequacy and necessity. Limitation: Guidance under review; no compliance finding.
- **EOTS087** — [W3C — Understanding SC 3.3.2](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions). Clear input instructions. Limitation: Single digital criterion; no physical repair accessibility assessment.

No independent repair durability study, practitioner accessibility evaluation or individual pattern licence assessment has been completed. All five inherited recovery holds remain open. The original creation date remains unreconciled. No prototype or physical validation is claimed.

---

## 🌌 Constellations
🧶 ✂️ ♻️ 🛠️ — From retained craft knowledge to independent garment construction and repair.

---

## ✨ Stardust
fashion sovereignty, garment repair, bodily autonomy, independent design, alteration, measurement sovereignty, pattern licensing, digital charkha

---

## 🏮 Footer

*Tools For Fashion Sovereignty* is a living node of the **Polaris Protocol**. It develops practitioner-controlled computational support for making, maintaining and modifying clothing.

> 📡 Cross-references:
>
> - [Personalised Pattern Adaptation](./🧶_personalised_pattern_adaptation.md) — *traceable transformation*
> - [Community Owned Calculators](./🧮_community_owned_calculators.md) — *transparent arithmetic*
> - [Gauge And Garment Geometry](./📐_gauge_and_garment_geometry.md) — *construction constraints*
> - [Deterministic Pattern Validation](./🧪_deterministic_pattern_validation.md) — *scoped checking*
> - [Local First Craft Software](./💻_local_first_craft_software.md) — *retention and revision control*
>
> 🏮 Return To:
>
> - [Engineering Our Own Tools](./README.md) — *1up*
> - [Stashing Context](../README.md) — *2up*
> - [In The Moment](../../README.md) — *3up*
> - [🌌 Polaris Protocol — Root](../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
