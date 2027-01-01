# 🐧 Open Source Craft Infrastructure
**First created:** Unreconciled | **Last updated:** 2027-01-01
*Interoperable, maintainable and replaceable computational infrastructure for practitioner-directed craft.*

---

## 🧿 Orientation

Computational DIY requires more than a collection of useful applications. It requires an infrastructure in which the practitioner can retain the work, replace the machinery that supports it and continue making when a particular supplier withdraws. The proposed Digital Charkha therefore treats software as a collection of capabilities rather than a destination to which the practitioner must permanently belong.

Open source is an important part of that proposition, but it is not the whole proposition. A publicly readable repository is not necessarily openly licensed. An openly licensed application may still depend on an inaccessible service. A documented format may still be poorly supported by independent applications. And an application that can theoretically be forked may require resources that no individual practitioner possesses.

### 🛠️ Key Features

| Property | Question |
|---|---|
| Source availability | Can the implementation be inspected? |
| Open-source licensing | Are use, modification and redistribution permitted under an open-source licence? |
| Interoperability | Can independent applications exchange meaningful records? |
| Replaceability | Can a component be substituted without unacceptable losses? |
| Maintainability | Can the infrastructure survive changes in stewardship? |
| Sovereignty | Can the practitioner retain meaningful authority over their work? |

These are distinct properties. A licence is not a maintenance team, and a download button is not an exit strategy.

## 🧶 Historical Precedents

The earlier Computational DIY node documents networked textile communities in the 1990s and alternative knitting-machine control in the 2010s. These are precedents, not evidence of a continuous lineage culminating in the Digital Charkha.

AYAB (All Yarns Are Beautiful) provides a concrete example of an alternative computer-controlled interface for particular Brother knitting machines. Its software page and release archive document version 1.0.0 and earlier releases; its repository describes maintenance branches [EOTS022–024]. The year of the stable release was not visible in the retrieved excerpt. Neither the installation process nor the effectiveness of its maintenance arrangements has been tested here.

James McCann's 2017 Knitout specification documents a machine-independent representation of low-level knitting instructions [EOTS025–026]. A documented backend targets Kniterate's KCode format [EOTS027]. This illustrates a separation between a representation and the machinery that consumes it. It does not establish universal machine compatibility, nor does a machine instruction format automatically constitute a complete representation of hand-knitting practice.

The significance is architectural: practitioners and developers need not accept a single supplier's combination of design representation, execution machinery and interface as an indivisible object.

## ⚖️ Licensing And Dependencies

Open-source licensing is compatible with commercial activity [EOTS018]. The relevant distinction is not whether money changes hands but what rights and obligations accompany the software. A practitioner may reasonably pay someone to maintain an open tool; a maintainer may reasonably expect to be paid.

| Licence example | Relevant condition | Boundary |
|---|---|---|
| MIT [EOTS019] | Retention of copyright and permission notices | No component assignment established |
| Apache-2.0 [EOTS020] | Express patent provisions and redistribution conditions | Combination-specific review required |
| GPL-3.0 [EOTS021] | Corresponding source and licensing obligations when conveying covered works | Actual dependency relationships require review |

These examples are not a final licence selection or a compatibility determination. The applicable version, distribution arrangement and relationship between components must be examined before redistribution. Software, firmware, documentation, patterns and datasets require separate rights records. Permission to run a calculator is not permission to redistribute the pattern supplied to it.

A proposed component inventory should record the component identifier, version, source location, licence expression, applicable notices, dependencies and unresolved rights questions. Unknown rights must remain unknown rather than being converted into a convenient default. The inventory is a proposed governance requirement, not a completed audit. A licence identifier alone is insufficient where exceptions, alternative licensing terms or component-specific notices apply.

## 🧬 Interoperable Formats

A portable record must carry enough meaning for another application to interpret it. A number without units, a stitch operation without construction context or a measurement without its conditions can survive a file transfer while losing its practical meaning.

The shared Digital Charkha interfaces distinguish calculation requests (EOTIF05), results (EOTIF06) and export manifests (EOTIF12). The first two remain owned by Community Owned Calculators; the third remains owned by Local First Craft Software. This node establishes interoperability expectations without taking ownership of those interfaces.

JSON Schema documents mechanisms for controlling additional properties [EOTS028]. A schema accepting an unfamiliar property does not ensure that an application will retain it. Conversely, retaining an unfamiliar field does not mean that its meaning has been understood. Required construction semantics that cannot be interpreted must prevent unsupported execution.

A proposed exchange contract should specify units, required fields, version identifiers, extension handling and the consequences of unsupported operations. Version labels communicate intended compatibility; actual compatibility requires testing.

## 🛠️ Replaceable Components

A replacement calculator should consume the declared request contract and produce a result with the expected units, precision and provenance. A replacement validator should identify the revision and rules it examined. A replacement simulator should not quietly exchange one material model for another while presenting its output as equivalent.

```mermaid
flowchart TD
 P[Practitioner] --> C[Digital Charkha coordination]
 C --> I[Versioned interface]
 I --> A[Component A]
 I --> B[Candidate replacement B]
 A --> V[Independent contract checks]
 B --> V
 V --> D{Compatible and authorised?}
 D -->|Yes| R[Retain approved replacement]
 D -->|No| S[Keep existing component or abstain]
```

The diagram is a proposed substitution procedure. EOTF02 requires incompatible interface versions to be rejected and compatible replacements to preserve the declared result contract. It has not been executed. Compatibility checks must also cover the replacement’s declared side effects; an equivalent numerical result does not justify new network access or physical commands. Replacement also requires a decision about permissions: a new component must not inherit access to unrelated project records simply because it occupies the same functional position.

## 🧪 Portable Export

EOTF04 uses a synthetic project record to illustrate the difference between syntactic transfer and semantic preservation.

```json
{
  "format_version": "example-1",
  "gauge_stitches_per_10cm": 8,
  "extension": {"swatch_note": "synthetic"}
}
```

Suppose application B understands the gauge but not the extension. The proposed outcomes are:

| Outcome | Acceptance condition |
|---|---|
| Preserve | Retain the unknown extension without claiming to interpret it |
| Explicit loss | Identify the affected field before the practitioner accepts conversion |
| Abstain | Reject an operation whose required semantics are unsupported |
| Silent loss | Fail the preservation requirement |

Unknown extensions may be preserved as inert data, but must not be executed or granted permissions merely because they survived import. Loss affecting required construction semantics cannot be waived by labelling the conversion successful.

The example format is illustrative, not a published schema. The export manifest must also identify format versions, file hashes, dependencies and restoration instructions. Licence versions must be recorded where applicable. A round trip should compare meaning as well as fields: byte identity may be inappropriate after a legitimate serialisation change, while a matching field count is insufficient to demonstrate semantic equivalence.

The fixture requires no compulsory upload or indexing. It remains specified but unexecuted.

## 🧰 Maintenance And Governance

Infrastructure survives through work. Release management, documentation, security updates, compatibility checks and accessible support all require time. The availability of a repository does not demonstrate that these activities are funded or that succession arrangements exist.

Reproducible Builds provides a documented criterion for reconstructing specified artifacts identically from the same source, environment and instructions [EOTS029]. This is useful for independent verification, but reproducibility alone does not establish security, correctness or sustainable maintenance. No independent build has been performed for this programme.

Proposed stewardship arrangements should include documented build instructions, dependency inventories, release authority, a vulnerability reporting route, migration guidance and succession procedures. Funding and contributor access should be considered alongside technical maintenance. A community should not have to depend upon one exhausted volunteer possessing the only working knowledge of its infrastructure.

## 🕸️ Discovery And Disclosure

Persistent identification can support discovery and version-specific references without requiring every project to become public. DataCite's versioning guidance provides a precedent for distinguishing resources from particular versions [EOTS030]. It does not establish the appropriate disclosure policy for personal craft records.

Inherited requirements LCREQ09, CRVR78 and CRVR81 concern metadata indexing without compulsory full-content ingestion, persistent resource and version identification, and independent indexing with relationship-level disclosure controls. These remain open and are shared with Local First Craft Software.

The proposed architecture should distinguish a public resource identifier from a private project identifier and should permit the practitioner to decide which relationships are published. A public identifier or hash is not automatically harmless: it may permit correlation with another record. Discovery must not become a precondition of local operation.

## 🔬 Evidence And Acceptance

The documentary register supports comparative licensing discussion and specific technical precedents. It does not establish that the proposed infrastructure exists as an integrated system. EOTR007–009 remain SV00/open. EOTF02 and EOTF04 remain specified but unexecuted. No licence compatibility audit, backend conversion, independent build or round-trip test has been performed.

| Gap | Outstanding requirement |
|---|---|
| EOTG13 | Component-specific licence and dependency compatibility inventory |
| EOTG14 | Dated AYAB release and component licence verification |
| EOTG15 | Knitout backend compatibility and semantic loss tests |
| EOTG16 | EOTF02 and EOTF04 substitution and round-trip execution |
| EOTG17 | Maintenance funding, succession and independent build verification |
| EOTG18 | Persistent identifiers and relationship-level selective disclosure review |

## 🧿 Documentary Register

All records below were inherited from Pass 14 and inspected there as retrieved excerpts. Related project records are not independent corroborations.

| ID | Documentary record | Contribution | Limitation |
|---|---|---|---|
| EOTS018 | [OSI FAQ](https://opensource.org/faq) | Open source permits commercial use | Guidance, not component licence |
| EOTS019 | [MIT licence](https://opensource.org/license/mit?trk=article-ssr-frontend-pulse_little-text-block) | Notice retention | No component assignment |
| EOTS020 | [Apache 2.0](https://apache.org/licenses/LICENSE-2.0) | Patent grant and redistribution conditions | Combination-specific review needed |
| EOTS021 | [GPL 3.0](https://opensource.org/license/GPL-3.0) | Conditions on conveying covered works | No dependency graph reviewed |
| EOTS022 | [AYAB software](https://www.ayab-knitting.com/ayab-software/) | Version 1.0.0 and older releases | No installation test |
| EOTS023 | [AYAB releases](https://github.com/AllYarnsAreBeautiful/ayab-desktop/releases) | Stable 1.0.0 release and firmware update | Year not visible in excerpt |
| EOTS024 | [AYAB repository](https://github.com/AllYarnsAreBeautiful/ayab-desktop) | Documented maintenance branches | Maintenance outcomes unverified |
| EOTS025 | [McCann 2017 Knitout](https://publications.ri.cmu.edu/the-knitout-k-file-format) | Dated machine-independent instruction format | Not universal machine compatibility |
| EOTS026 | [Knitout specification](https://textiles-lab.github.io/knitout/knitout.html) | UTF-8 line-oriented instructions | No conformance test |
| EOTS027 | [Knitout Kniterate backend](https://textiles-lab.github.io/knitout-backend-kniterate/) | Documented conversion to KCode | Conversion not executed |
| EOTS028 | [JSON Schema objects](https://json-schema.org/understanding-json-schema/reference/object) | Additional property validation policy | Validation does not ensure preservation |
| EOTS029 | [Reproducible Builds definition](https://reproducible-builds.org/docs/definition/) | Identical artifact reconstruction criteria | No build performed |
| EOTS030 | [DataCite versioning](https://support.datacite.org/docs/versioning) | Resource and version identifiers | Disclosure policy not established |

## 🌌 Constellations
🛠️ 🧶 🕸️ ♻️ — Replaceable infrastructure, retained knowledge and sustainable practitioner control.

---

## ✨ Stardust
open source, craft infrastructure, interoperability, licensing, portable formats, maintenance, selective disclosure, digital charkha

---

## 🏮 Footer

*Open Source Craft Infrastructure* is a living node of the **Polaris Protocol**. It establishes proposed interoperability and maintenance requirements for practitioner-directed computational craft.

> 📡 Cross-references:
>
> - [Computational DIY](./🛠️_computational_diy.md) — *shared architecture and operational authority*
> - [Engineering Our Own Feedback Loops](./🌀_engineering_our_own_feedback_loops.md) — *retained observations and correction*
> - [Local First Craft Software](./💻_local_first_craft_software.md) — *portable records and restoration*
> - [Community Owned Calculators](./🧮_community_owned_calculators.md) — *replaceable calculation contracts*
> - [Deterministic Pattern Validation](./🧪_deterministic_pattern_validation.md) — *independent checking*
>
> 🏮 Return To:
>
> - [Engineering Our Own Tools](./README.md) — *1up*
> - [Stashing Context](../README.md) — *2up*
> - [In The Moment](../../README.md) — *3up*
> - [Polaris Protocol — Root](../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
