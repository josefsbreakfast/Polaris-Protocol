# 🧪 Deterministic Pattern Validation
**First created:** Unreconciled | **Last updated:** 2027-01-01  
*Independent, inspectable verification of computational craft instructions, with explicit limits and practitioner authority.*

---

## 🛰️ Orientation

A pattern can look entirely convincing on a screen and still ask the practitioner to knit stitches that do not exist. The Digital Charkha must not confuse the production of instructions with the verification of instructions. The person holding the needles should not have to serve as the unpaid regression suite for every confident sentence a machine produces.

This node develops the validation and abstention layer routed from DCH09 and CRVR83. The inherited register recovery remains incomplete. It receives numerical contracts from Community Owned Calculators and structural representations from Gauge And Garment Geometry. Its responsibility is to establish whether stated rules are satisfied, not to choose the garment, impose an aesthetic or authorise construction. Its reports inform feedback, adaptation and accessible representations.

## ✨ Key Features

- Declare the supported language, operations, rules and scope before checking.
- Check intermediate states and operation dependencies as well as final quantities.
- Preserve individual findings, including uncertainty and unsupported instructions.
- Bind every report to the inputs and rules actually checked.
- Keep validation independent of generation and practitioner approval.

---

## 🧿 Validation Scope And Rule Provenance

A deterministic check should return the same substantive findings for the same normalised inputs, rule versions and declared execution conditions, including any resource limits that affect completion. Determinism is a property of the procedure, not a guarantee that its rules are correct. A consistently wrong rule remains wrong. The scope of a report must therefore be explicit enough for another practitioner or implementation to reproduce the check and challenge its assumptions.

The proposed rule catalogue should distinguish arithmetic identities, operation semantics, construction constraints and practitioner-selected requirements. A repeat constraint supplied by a particular pattern is not a universal law of knitting. A recommendation about fit is not automatically a structural invariant. Each rule should identify its origin, applicability, required inputs, version and expected result. Unknown applicability must remain visible rather than being converted into a successful check. A rule may be excluded only with a recorded reason establishing that it is not applicable; a missing input or interrupted check is not such a reason.

A generator may propose instructions and explain its reasoning. It must not be the sole authority certifying those instructions. Independence here means that the expected result is derived from a separately inspectable rule or reference, not simply another invocation of the same generative procedure. No particular software architecture or programming language is selected by this proposal.

## 🧬 Parsing And Ambiguity

The GNU Bison records EOTS054–055 provide comparative precedents for ambiguity and counterexamples. A parser can resolve a conflict consistently while choosing a meaning that the author did not intend. These records do not supply a grammar for hand knitting.

A proposed pattern representation should retain original text alongside its interpreted operations and source spans. Abbreviations need a declared vocabulary; nested repeats need explicit boundaries; size alternatives need an identified selection. An instruction to repeat a sequence until a measurement is reached may require a physical observation rather than a predetermined number of iterations. The parser should not quietly replace that condition with an invented row count.

Malformed syntax under an agreed grammar may establish a syntax failure. An unfamiliar notation outside that grammar is instead a scope problem. Ambiguous repeat boundaries, missing counts and unknown operation effects require clarification or abstention. A proposed interpretation may be presented for review, but it must not silently become the authoritative pattern. The original instruction remains available for comparison.

## 🧮 Arithmetic And Operation Invariants

For a supported sequence with known integer effects, the live stitch count after operation j is

$$N_j=N_0+\sum_{i=1}^{j}\Delta_i.$$

Here the initial count is a nonnegative integer and each effect is defined by the applicable operation semantics. A single increase contributes one and a single decrease subtracts one under the synthetic examples used here. Other operations may have different effects. Cast-on, bind-off, held stitches and transfers require explicit accounting boundaries; the formula is not a claim that live stitch count is conserved across every operation.

Checking only the final value loses information about the path. For an abstract starting count of one, changes of +2 then -2 produce states 1, 3, 1. Reversing the order produces 1, -1, 1. The latter violates the nonnegative intermediate count invariant even though the final arithmetic agrees. The former satisfies that invariant only; it is not proof that an actual knitting technique can perform the stated increases.

An operation also requires available input stitches, suitable positions and any necessary structural relationships. A nonnegative count cannot establish those conditions. The Knitout specification and Knitwork transfer guidance (EOTS056–057) provide machine-knitting examples of explicit operation semantics and alignment preconditions. They are comparative precedents, not universal rules for hand knitting.

A proposed operation record should distinguish consumed inputs, produced outputs, retained or transferred loops, and the relevant preconditions. Unknown effects should propagate uncertainty to dependent counts; independently established violations should still be reported. The validator must not invent a missing effect to make the sums balance.

## 🕸️ Structural And Dependency Checks

EOTIF04 supplies the structural model, including construction type, operations, dependencies and constraints. The validator should check the declared relationships rather than infer connectivity merely from proximity or a drawing. A cyclic textile structure may be legitimate; a cycle in mandatory, strict-before prerequisites is a different problem. Iterative construction must be represented through explicit iteration semantics rather than mistaken for a strict-before cycle.

For a repeat of length m with offset a, the candidate count N must satisfy N >= a and (N-a) mod m = 0, with positive integer m and nonnegative integer a. A compatible count does not establish correct repeat placement or orientation. Those require additional structural checks.

For three shaping events with capacity three and paired decreases only, each event permits zero or two decreases. The maximum total is six. A reduction from 68 to 60 requires eight and is therefore infeasible under these stated constraints. The unrestricted numerical allocation 3, 3, 2 cannot satisfy the paired requirement. The validator should report the conflict, not silently change the shaping schedule or round the garment into compliance.

## ⚖️ Pass, Fail And Inconclusive

The proposed EOTIF07 Validation Report retains its five inherited fields.

| Field | Meaning |
|---|---|
| `target_revision` | Exact target revision checked |
| `rule_version` | Applicable version of the validation rules |
| `outcome` | Pass, fail or inconclusive |
| `findings` | Individual findings and supporting information |
| `unsupported_operations` | Operations outside supported scope |

SHACL (EOTS058) provides a comparative precedent for structured findings and report provenance. Its conformance field is Boolean; the following triad is a proposed Polaris policy, not a requirement of SHACL.

| Condition | Outcome |
|---|---|
| At least one proven applicable violation | Fail; preserve unresolved findings |
| No proven violation, but required checks unresolved or scope empty | Inconclusive |
| Nonempty required applicable scope fully supported and satisfied | Pass within declared scope |

A finding should identify the relevant rule, input location, expected condition, observed result and any unresolved dependencies. An unsupported operation is not itself proof of a construction error. A proven independent violation is not erased by uncertainty elsewhere. A finding dependent on an unresolved interpretation is not a proven violation unless it holds across all admissible interpretations. Timeout, cancellation and resource exhaustion must be recorded as incomplete checks, not successful checks. A pass on arithmetic alone must not be presented as a pass on the whole pattern.

```mermaid
flowchart TD
    A[Pattern and target revision] --> B[Parser and scope assessment]
    B --> C[Arithmetic and operation checks]
    B --> D[Structure and dependency checks]
    C --> E[Collect findings]
    D --> E
    E --> F{Proven applicable violation?}
    F -->|Yes| G[Fail]
    F -->|No| H{Required scope resolved and nonempty?}
    H -->|No| I[Inconclusive]
    H -->|Yes| J[Pass within scope]
    G --> K[Practitioner review]
    I --> K
    J --> K
```

The diagram describes proposed report logic, not an implemented validator. Findings must remain available in accessible text, not solely through colours or a diagram.

## 🗝️ Revision Binding And Practitioner Authority

A report is evidence about a particular target, not a transferable certificate. The proposed revision binding should cover the pattern, selected size, numerical inputs, structural model and rule version. A change to any relevant component requires an applicability check and, where necessary, revalidation. Revision identifiers must resolve to immutable content or a verified content manifest; a mutable label alone is insufficient. Recheck applicability and approval at the point of committing a correction. The historical report remains intact. Stale is an applicability condition rather than a fourth validation outcome.

A proposed correction must identify the finding it addresses and the revision it would change. It should be reviewable before application. A practitioner may decline a suggestion, defer work or supply a missing observation. Approval must refer to the actual candidate revision and must not be inherited automatically by a subsequent edit. Validation does not authorise machine commands, physical construction or disclosure of project records.

The feedback loop retains observations and corrections without treating a digital replay as a reversal of physical work. Local-first retention and disclosure policies remain applicable to reports and their source material. A useful diagnostic need not transmit an entire private pattern or body measurement record to an external service.

## 🧪 Regression Fixtures And Counterexamples

The inherited synthetic cases establish the intended scope of the initial regression set.

| Case | Input | Expected finding |
|---|---|---|
| EOT07-X01 | 60 + 4 - 2; declared 62 | Pass count invariant only |
| EOT07-X02 | Same operations; declared 63 | Fail count invariant |
| EOT07-X03 | Unsupported operation with unknown effect | Inconclusive unless independent violation proven |
| EOT07-X04 | Ambiguous repeat scope or missing count | Inconclusive; seek clarification |
| EOT07-X05 | 68 to 60; three events, capacity three, paired only | Fail stated structural constraint |
| EOT07-X06 | Report for r0 applied to r1 | Not applicable; revalidate |

The QuickCheck and ETSI records EOTS059–060 support consideration of generated tests and reduced counterexamples. Fixed regression cases should preserve previously identified failures; generated cases should explore boundary conditions and combinations not anticipated by the author. Expected results should come from independent reference calculations or specifications. Record seeds, generator and runtime versions, rule versions, input fixtures and any reduced failing examples so that a failure can be reproduced. Testing is not proof of universal correctness.

The nine reference assertions recorded in Pass 30 cover correct and incorrect counts, paired capacity and infeasibility, valid and invalid repeats, offsets, operation order and revision mismatch. They are inherited reference checks, not evidence that a parser or validator exists. EOTF06, EOTF07 and EOTF08 remain specified but unexecuted against an implementation.

## 🔬 Evidence And Acceptance

The three local obligations remain SV00/open: EOTR019 requires positive, negative and inconclusive regression cases; EOTR020 requires formal scope and counterexamples for conservation and structural invariants; EOTR021 requires malformed and ambiguous pattern fixtures. The six residual closure gates are retained below. They are not additional completed evidence or a reconciled inherited denominator.

| Gap | Closure gate |
|---|---|
| EOTG37 | Versioned grammar with malformed, ambiguous and unsupported input fixtures |
| EOTG38 | Explicit preconditions and effects with operation-order counterexamples |
| EOTG39 | Connectivity, repeat and dependency checks with independent oracles |
| EOTG40 | Pass/fail/inconclusive truth table including mixed findings and empty required scope |
| EOTG41 | Reject stale report applicability after input, rule or model revision changes |
| EOTG42 | Execute fixed and generated fixtures with independent expected results and recorded seeds |

No formal grammar, parser, solver or testing framework has been selected. No prototype or physical textile validation has been performed. Original register rows remain incomplete; external source authentication, denominator reconciliation and duplicate inventory verification remain outstanding. A successful reference calculation cannot close those holds.

## 📙 Documentary Register

The following records are inherited from Pass 30, where they were recorded as retrieved excerpts. They have not been freshly authenticated. Related source families are not independent corroborations.

| ID | Documentary record | Contribution | Limitation |
|---|---|---|---|
| EOTS054 | [GNU Bison manual, reduce/reduce conflicts](https://www.gnu.org/software/bison/manual/bison.pdf#page=127) | Multiple parses can produce different actions despite deterministic conflict resolution | Parser-generator precedent; no hand-knitting grammar |
| EOTS055 | [GNU Bison manual, counterexamples](https://www.gnu.org/software//bison/manual/bison.pdf#page=152) | Counterexamples expose ambiguity or insufficient parser information | Same source family as EOTS054 |
| EOTS056 | [Knitout specification](https://textiles-lab.github.io/knitout/knitout) | Explicit operation effects and machine interpretation | Machine knitting; inherited source family |
| EOTS057 | [Knitwork transfer](https://knit.work/transfer/) | Transfer requires aligned opposite-bed needles | Machine-specific operation; not hand-knitting rule |
| EOTS058 | [W3C SHACL](https://www.w3.org/TR/shacl/) | Structured findings and provenance in validation report | Boolean conformance; not Polaris triad |
| EOTS059 | [Hughes, Specification Based Testing with QuickCheck (2011)](https://www.cs.utexas.edu/~hunt/FMCAD/fmcad11/papers/inv8.pdf#page=1) | Generated property tests and shrinking counterexamples | Testing is not proof; no textile implementation |
| EOTS060 | [ETSI UCAAT 2023, Arts, Automatic Test Case Generation](https://docbox.etsi.org/Workshop/2023/11_UCAAT/KEYNOTES/00_Thomas_Arts_Automatic%20Test%20Case%20Generation%20from%20Software%20Specifications.pdf#page=4) | Specification-derived test generation | Presentation excerpt; related QuickCheck family |

## 🌌 Constellations
🧪 🧮 🧶 🧿 — Independent verification, structural integrity and practitioner-directed correction.

---

## ✨ Stardust
computational craft, pattern validation, deterministic checking, stitch accounting, parser ambiguity, structural invariants, regression testing, revision binding, digital charkha

---

## 🏮 Footer

*Deterministic Pattern Validation* is a living node of the **Polaris Protocol**. It develops proposed independent verification and abstention requirements for practitioner-directed computational craft.

> 📡 Cross-references:
>
> - [Community Owned Calculators](./🧮_community_owned_calculators.md) — *numerical contracts*
> - [Gauge And Garment Geometry](./📐_gauge_and_garment_geometry.md) — *structural representation*
> - [Engineering Our Own Feedback Loops](./🌀_engineering_our_own_feedback_loops.md) — *correction and retained observations*
> - [Personalised Pattern Adaptation](./🧶_personalised_pattern_adaptation.md) — *revision-aware proposals*
>
> 🏮 Return To:
>
> - [Engineering Our Own Tools](./README.md) — *1up*
> - [Stashing Context](../README.md) — *2up*
> - [In The Moment](../../README.md) — *3up*
> - [Polaris Protocol — Root](../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
