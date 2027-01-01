# 🛠️ Computational DIY
**First created:** Unreconciled | **Last updated:** 2027-01-01  
*Developing the Digital Charkha as a practitioner-directed architecture for assembling, inspecting and retaining computational craft capabilities.*

---

## 🛰️ Orientation

Computational DIY is not a demand that every knitter become a software engineer. It is a proposition about who gets to decide what the software does, what information it requires, and whether the resulting work remains usable when a supplier changes its terms or disappears.

A practitioner already brings a considerable computational repertoire to a textile project: counting, measuring, comparing, translating between representations, correcting errors and anticipating the consequences of a change. Some of that work can be delegated to machines. The judgement about which work to delegate, and what constitutes a satisfactory result, need not travel with it.

The Digital Charkha is the name given here to a proposed assembly of specialist computational tools, retained project records and accessible controls. The charkha is an analogy for productive agency, not a claim of direct historical descent or an attempt to collapse the political history of spinning into software design. That history requires its own documentary treatment.

## ✨ Key Features

- Supported deterministic operations are intended to remain available independently of an optional language model.
- Access to information, permission to calculate and authority to change a project are distinct.
- Specialist components exchange declared, versioned representations.
- Validation is independent of the fluency of an explanation.
- Observations, corrections and project history remain available to the practitioner.
- Accessibility, portability and maintenance are architectural requirements rather than subsequent embellishments.

## 🧿 Historical Antecedents And Analogy

The contemporary generative AI industry did not invent computational craft. The inherited research register contains documentary leads from earlier practitioner networks, publishing arrangements and knitting-machine modifications. Their significance is not that they anticipated every feature proposed here, but that they show different ways of organising the relationship between a practitioner and a computational resource.

Anne Louise Gockel's archived Textiles FAQ postings from November 1993 and April 1994 describe textile software distribution, offline reading, bulletin boards and practitioner computing groups. The Seattle Textile Computer Users Group and its *Fiberbits* newsletter appear in the latter account. These records establish that such facilities were reported contemporaneously; they do not independently establish the reliability of each service. The newsletter itself remains uninspected. [EOTS001–003]

Knitty's archived 2002 submission guidelines describe a publishing arrangement in which contributors retained copyright and granted publication permission, with unpaid submissions under the terms then documented. Access, authorship, remuneration and distribution rights were already separable questions. Historical terms should not be mistaken for current terms or proof of compliance. [EOTS004]

The AYAB project records at the 2013 and 2014 Chaos Communication Congress describe alternative control arrangements for particular knitting machines. The 2013 account identifies an Arduino-based controller and serial interface for the Brother KH-910. A 2016 FOSSASIA development announcement proposes exchangeable garment representations and coordination of operations requiring human intervention. The announcement documents intentions, not proof that every proposed feature was delivered. [EOTS005–008]

The 2019 local-first software essay supplies a further design precedent: collaboration need not entail compulsory dependence on a central service for access to one's own work. Semantic Versioning supplies a convention for communicating changes to declared interfaces. Neither establishes the behaviour of the Digital Charkha, which remains a proposal. [EOTS009–010]

These are separate historical and architectural precedents, not a demonstrated chain of influence. The original *Fiberbits* material, KnitDesign, KnitNet, Ravelry founding documentation and Craftster archive remain research leads.

## 🧿 The Digital Charkha Architecture

The architecture is organised around seven proposed principles: retained practitioner authority; task-specific permission; replaceable deterministic engines; independent validation and abstention; optional model assistance; accessible equivalent representations; and versioned observation and export.

```mermaid
flowchart TD
 P[Practitioner] <--> A[Accessible controls]
 A <--> C[Task coordination]
 A <--> M[Optional model adapter]
 M --> C
 C <--> B[Context and permission boundary]
 B <--> E[Specialist engines]
 B <--> S[Versioned project state]
 E --> V[Independent validation]
 V --> B
```

The arrows represent conceptual exchanges, not an executable dependency graph. Every exchange crossing the permission boundary must be checked, including validation requests and results. Specialist engines and validators must not bypass the coordinator’s authorisation checks. The model adapter has no direct route to persistent state or external disclosure. A deterministic coordinator must remain available without it.

The specialist engines include numerical calculation, geometric representation, validation, simulation and pattern adaptation. Their outputs have different meanings. A numerical result is not a structural proof; a structural proof is not a measurement of material behaviour. A simulation is a conditional prediction, not a fitting appointment.

The inherited DCH06, DCH07, DCH09 and DCH10 descriptions refer respectively to deterministic tools, structural representation, validation and corrections. These partial register descriptions are retained without reconstructing the remaining original rows. The conceptual maturity designation remains DC0–DC1.

## 🧿 Authority And Context Boundaries

A request to calculate a stitch count should not require a complete wardrobe inventory, a personal profile or the contents of an unrelated project. The calculator needs the quantities and units relevant to its operation. A separate component may need a structural representation; neither acquires permission to publish it.

| Operation | Proposed Authority | Default Boundary |
|---|---|---|
| Read | Access specified records | No unrelated records |
| Calculate | Execute declared operation | No project mutation |
| Propose | Produce a candidate change | No automatic acceptance |
| Approve | Practitioner or explicitly delegated authority | Bound to exact revision and proposal |
| Commit | Apply approved change | Reject stale revision; retain history |
| Disclose | Transfer specified information to specified recipient | Deny unless explicitly permitted |

EOTIF02, the Context Envelope, is the interface owned by this node. Its proposed minimum fields are purpose, permitted fields, recipient and expiry. A concrete implementation must also bind the permission to the relevant operation and project revision, authenticate the authority granting it, and enforce revocation where feasible. These additional safeguards are proposed refinements, not an alteration of the shared minimum contract.

An envelope is not a security mechanism merely because it is represented in JSON. Enforcement must occur at the actual read, write and transfer boundaries. Expiry cannot recall information already disclosed; export and disclosure histories must therefore distinguish revocation of future access from deletion of existing copies.

## 🧿 Interfaces And Replaceability

| Interface | Function |
|---|---|
| EOTIF01 | Project state |
| EOTIF02 | Context envelope |
| EOTIF03 | Material profile |
| EOTIF04 | Structural model |
| EOTIF05–06 | Calculation request and result |
| EOTIF07 | Validation report |
| EOTIF08 | Simulation result |
| EOTIF09 | Adaptation proposal |
| EOTIF10 | Observation record |
| EOTIF11 | Accessible representation |
| EOTIF12 | Export manifest |

The detailed contracts belong to the specialist nodes. A replacement engine should declare supported operations, input units, output semantics, interface version and failure behaviour. Semantic Versioning can communicate compatibility intentions, but actual compatibility requires behavioural tests, including malformed inputs and boundary cases. [EOTS010]

Replaceability also depends on licensing, documentation, dependencies and the ability to recover the project without the original component. An open repository alone does not guarantee any of these outcomes. The infrastructure node will address maintenance and licensing; the local-first node will address persistence and restoration.

## 🧿 Worked Craft Example

Suppose a practitioner requests a nominal circumference of 75 cm using a measured gauge of eight stitches per 10 cm. The deterministic calculation is:

$$N = 75\,\mathrm{cm}\times\frac{8\,\mathrm{stitches}}{10\,\mathrm{cm}} = 60\,\mathrm{stitches}.$$

If the specified pattern repeat requires a multiple of four, 60 satisfies that particular constraint. A result of 61 would not. This says nothing about whether the construction requires additional edge stitches, whether the gauge was measured in the appropriate fabric, or whether the finished object will fit.

The model-off path is deliberately ordinary: enter the two quantities and units, select the calculation, receive the nominal result and assumptions, request the structural check, and decide whether to retain the result. A language model may explain the result, but its explanation cannot override the arithmetic or approve a change.

If a different measurement produces a non-integral count, the engine should report the nominal value and compatible alternatives under the declared rounding policy. Choosing between those alternatives is a design decision with consequences for dimensions. The software should not conceal that decision in a conveniently rounded answer.

The reference arithmetic assertions were executed during the preparatory phase and the three stitch-count assertions were independently repeated during manuscript review; the end-to-end model-off workflow has not been implemented or tested.

## 🧿 Failure And Recovery

| Failure | Required Behaviour |
|---|---|
| Model unavailable | Continue supported direct operations; identify unsupported requests |
| Invalid units or inputs | Reject with a usable explanation; preserve project state |
| Incompatible component | Refuse substitution until compatibility is established |
| Stale revision | Require review against current state before commit |
| Unsupported material prediction | Abstain or identify the result as uncalibrated |
| Interrupted task | Restore the last committed state and expose pending work separately |

A correction is an observation with consequences, not an embarrassment to be overwritten. Retaining the original result, the revised measurement and the reason for the change allows later work to distinguish a mistaken calculation from a changed assumption or a material observation. The feedback-loop node develops that relationship in detail.

## 🧿 Accessibility And Maintenance

The direct path must be usable without conversational interaction. Structured text, keyboard-operable controls, charts and alternative representations should preserve the same underlying instructions and revision identity. Equivalent information does not require identical presentation. Accessibility should be tested through task completion, including recovery after interruption, rather than inferred from a checklist alone.

The practitioner should be able to export records, inspect dependencies and restore work independently of a particular service. Maintenance requires documented formats, version policies, accountable governance and realistic provision for labour. A tool that can be downloaded but cannot be maintained is not automatically a durable capability.

## 🧿 Evidence And Maturity

The architecture remains conceptual. The following obligations are open; no documentary precedent closes an implementation gate.

| Obligation | Required Closure Evidence |
|---|---|
| EOTR001 | Demonstrated supported task completion without model service; documented unsupported tasks |
| EOTR002 | Versioned substitution test, including incompatible replacement and failure handling |
| EOTR003 | Dated historical sources and explicit attribution distinguishing analogy from lineage |

EOTF01 and EOTF02 are specified synthetic acceptance fixtures, not executed end-to-end tests. All six residual research gaps and five inherited recovery holds remain preserved in the administrative registers. The historical denominator has not been changed. The original node contains no creation metadata; the creation date is therefore unreconciled rather than inferred from a modification timestamp.

## 🔬 Documentary Register

- **EOTS001** — [Gockel, Textiles FAQ](https://groups.google.com/g/rec.crafts.textiles/c/7G9dZdc7eCI) (1993-11-19). Reports services; not independent operational test.
- **EOTS002** — [Gockel, Textiles FAQ](https://groups.google.com/g/rec.crafts.textiles/c/L60K-ULmXGw) (1994-04-05). Newsletter itself not inspected.
- **EOTS003** — [Textiles FAQ Part 1 mirror](https://www.faqs.org/faqs/crafts/textiles/faq/part1/) (date not established here). Related FAQ family; not independent corroboration.
- **EOTS004** — [Knitty submission guidelines](https://knitty.com/ISSUEwinter02/subguide.html) (2002). Historical terms only; not evidence of actual compliance.
- **EOTS005** — [AYAB 30C3 wiki](https://events.ccc.de/congress/2013/wiki/Projects%3AAYAB) (2013). Project report; no independent reproduction.
- **EOTS006** — [AYAB 31C3 wiki](https://events.ccc.de/congress/2014/wiki/Projects%3AAYAB) (2014). Hardware-specific project account.
- **EOTS007** — [FOSSASIA AYAB GSoC](https://blog.fossasia.org/introduction-of-the-2016-gsoc-projects-with-ayab/index.html) (2016-05-18). Intent not delivered functionality.
- **EOTS008** — [AYAB project site](https://www.ayab-knitting.com/) (undated). No version-specific test or licence audit.
- **EOTS009** — [Kleppmann et al., Local-first software](https://www.inkandswitch.com/essay/local-first/) (2019-04). Design precedent not EOT implementation.
- **EOTS010** — [Semantic Versioning](https://semver.org/) (version 2.0.0; date not established here). Version labels do not guarantee behavioural compatibility.

---

## 🌌 Constellations
🧶 🛠️ 🧮 🌀 — Practitioner-directed computation, independent validation and retained correction.

---

## ✨ Stardust
computational craft, digital charkha, deterministic tools, local-first software, practitioner authority, modular architecture, context sovereignty, pattern validation

---

## 🏮 Footer

*Computational DIY* is a living node of the **Polaris Protocol**. It contributes an architectural foundation for practitioner-directed computational craft.

> 📡 Cross-references:
>
> - [Engineering Our Own Feedback Loops](./🌀_engineering_our_own_feedback_loops.md) — *observation and correction*
> - [Open Source Craft Infrastructure](./🐧_open_source_craft_infrastructure.md) — *replaceable components*
> - [Local First Craft Software](./💻_local_first_craft_software.md) — *retained project state*
> - [Community Owned Calculators](./🧮_community_owned_calculators.md) — *numerical contracts*
> - [Deterministic Pattern Validation](./🧪_deterministic_pattern_validation.md) — *independent checks*
> - [Accessible Computational Craft](./♿_accessible_computational_craft.md) — *equivalent interaction*
>
> 🏮 Return To:
>
> - [Engineering Our Own Tools](./README.md) — *1up*
> - [Stashing Context](../README.md) — *2up*
> - [In The Moment](../../README.md) — *3up*
> - [Polaris Protocol — Root](../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
