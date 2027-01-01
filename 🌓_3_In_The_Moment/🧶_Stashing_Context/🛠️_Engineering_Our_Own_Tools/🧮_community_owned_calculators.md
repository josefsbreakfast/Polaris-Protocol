# 🧮 Community Owned Calculators
**First created:** Unreconciled | **Last updated:** 2027-01-01
*Transparent numerical contracts for practitioner-directed computational craft.*

---

## 🛰️ Orientation

The Digital Charkha requires calculators that can be inspected, corrected and replaced independently of the conversational interface through which a practitioner encounters them. Arithmetic should not become a subscription to somebody else's authority. A practitioner must be able to retain the formula, the inputs and the result, and to reproduce the operation without a language model.

This node specifies proposed numerical contracts. Garment construction theory belongs to Gauge And Garment Geometry; independent structural checking belongs to Deterministic Pattern Validation. Neither a correct calculation nor a confident explanation establishes physical suitability.

## ✨ Key Features

- Explicit units, measurement conditions and rounding policies.
- Reproducible numerical results with versioned provenance.
- Conditional material estimates and visible uncertainty.
- Practitioner-directed selection of construction candidates.
- Community stewardship and independently inspectable reference cases.

---

## 🧿 Transparent Numerical Contracts

EOTIF05 (Calculation Request) retains the inherited fields `operation`, `inputs`, `units` and `rounding_policy`. EOTIF06 (Calculation Result) retains `request_id`, `value`, `units`, `precision`, `engine_version` and `assumptions`. These are proposed minimum contracts, not an implemented API. Request identity, formula version, measurement provenance and explicit rejection reasons are proposed refinements. A rejected operation must not masquerade as a successful result with a zero value.

```mermaid
flowchart TD
 A[Practitioner measurements] --> B[Calculation request]
 B --> C{Inputs valid?}
 C -->|No| D[Reject with reason]
 C -->|Yes| E[Deterministic engine]
 E --> F[Result and assumptions]
 F --> G[Independent constraint checks]
 G -->|Compatible| H[Practitioner review]
 G -->|Incompatible or unresolved| J[Withhold approval]
 H -->|Revise| B
 H -->|Accept| I[Approved proposal]
```

Approval of a proposal is not permission to execute machinery or disclose measurements. The calculator needs only the inputs necessary for the requested operation, not an entire personal project archive. A model may help explain a result, but it must not silently change its inputs or rounding policy.

## 🧿 Units And Gauge

Let a swatch contain $s$ stitches across a measured length $l$ in centimetres. Its nominal stitch density is $d=s/l$ stitches per centimetre. For target circumference $C$, the nominal count is $N=Cd$. Where gauge $g$ is expressed per 10 cm, this becomes $N=Cg/10$. Row density is a separate quantity and must not be inferred from stitch density.

The Craft Yarn Council guidance (EOTS039–041) provides useful conventions, not a substitute for measuring the actual fabric. Record yarn, needle, stitch structure, measurement direction and relevant washing or blocking conditions. A swatch measured under tension may not describe relaxed fabric.

Four inches equals exactly 10.16 cm (EOTS042), not 10 cm. The conventional paired notation in yarn guidance is not an exact unit conversion. Twenty stitches across four inches gives $2500/127$ stitches per 10 cm, approximately 19.685. Twenty stitches across 10 cm gives 20. The reference lengths differ by 1.6% relative to 10 cm. Preserve the original reference length rather than silently normalising the count.

## 🧿 Ease And Nominal Dimensions

For body dimension $B$ and additive ease $a$ in the same length unit, target dimension is $C=B+a$. For fractional ease $e$, it is $C=B(1+e)$. Negative ease reduces the target dimension; positive ease increases it. A percentage must be converted to a fraction before calculation. An 80 cm reference circumference with minus 10% ease gives 72 cm, and at eight stitches per 10 cm gives 57.6 nominal stitches.

Both the reference body dimension and the resulting target must be positive. Additive and percentage ease must be distinguished in the request; do not combine them without an explicit composition rule. Ease is a design decision informed by fabric behaviour, comfort and construction; a percentage is not a guarantee of fit. A finished garment measurement must not be treated as a body measurement and have ease applied twice.

## 🧿 Integer Constraints And Rounding

Stitches are discrete. For a positive integer repeat $m$, neighbouring multiples of nominal count $N$ are $m\lfloor N/m\rfloor$ and $m\lceil N/m\rceil$. Remove duplicates and nonpositive candidates. These expressions identify neighbouring multiples only; additional constraints can exclude both or require a wider search.

At 75 cm and nine stitches per 10 cm, the nominal result is 67.5. With a repeat of four, 64 and 68 are candidates. Their nominal circumferences are approximately 71.11 and 75.56 cm respectively. Neither is automatically approved. A repeat with an offset, seam allowance or multiple simultaneous constraints requires an explicitly different contract. A tie requires a declared policy or a practitioner decision.

The engine should distinguish exact internal representation from displayed precision. Rational arithmetic and decimal arithmetic are comparative precedents (EOTS043–044); neither has been selected as a mandatory dependency. Converting a binary floating-point approximation into a fraction does not recover the intended decimal measurement. Parse declared decimal inputs deliberately and document rounding at each boundary.

## 🧿 Material Estimates And Uncertainty

For swatch mass $w$ and area $a$, the estimated mass of equivalent fabric of area $A$ is $M=Aw/a$. A synthetic 100 cm² swatch weighing 12 g gives a conditional estimate of 240 g for 2,000 cm². A separately selected 10% allowance gives 264 g. The allowance is not a statistical confidence interval.

Swatch area, target area and swatch mass must be positive and finite, with compatible units. An additional material allowance must be finite and nonnegative. The estimate assumes equivalent yarn, stitch structure and measurement conditions. Seams, tails, waste, sampling, finishing and changes in fabric density may alter actual consumption. Distinct fabric regions should be estimated separately where their densities differ. Conversion from mass to length requires a compatible yarn length-per-mass value; purchasing whole balls requires a further explicit rounding operation. A precise decimal result cannot repair an unrepresentative swatch.

## 🧿 Shaping Arithmetic And Boundaries

Let starting and target counts be positive integers $S$ and $T$. The net change is $\Delta=T-S$. If $k$ is a positive integer counting permitted shaping events, divide $|\Delta|$ by $k$ to obtain quotient $q$ and remainder $r$. A candidate allocation assigns $q+1$ changes to $r$ events and $q$ changes to the remaining events, with the sign determining increases or decreases. For example, a reduction from 68 to 60 over three permitted events gives magnitudes 3, 3 and 2 in some order. This is arithmetic, not a knitting schedule. For a uniform nonnegative integer capacity $b$, the balanced allocation satisfies the numerical capacity bound exactly when $|\Delta|\le kb$. Unequal capacities require a separate allocation rule. Event capacity, symmetry, stitch pattern and intermediate counts must be checked; if only paired decreases are allowed this allocation is unsuitable. With zero permitted events, only zero net change is feasible. The ordering and placement of events remain construction decisions.

## 🧿 Community Ownership And Maintenance

Open-source licensing permits inspection and modification under the applicable terms, but community ownership also requires meaningful governance. The Apache Software Foundation governance and PMC documentation (EOTS045–046) provides a comparative example of delegated responsibilities and release decisions, not proof of practitioner ownership or a prescribed governance model.

Publish formula specifications, versioned reference cases, dependency and licence inventories, correction procedures and release notes. A change to a formula or rounding policy must be identifiable in retained project records. Independent implementations should be able to reproduce the declared results without sharing the same underlying numerical engine. Practitioner representation, accessible documentation, maintenance funding and succession require explicit arrangements. The community should be able to contest a calculation without first having to become the maintainer of the entire application.

## 🧿 Evidence And Acceptance

Pass 22 recorded nine exact rational reference assertions. They are inherited arithmetic checks, not execution of EOTF06 or EOTF07.

| Reference case | Expected result |
|---|---|
| 75*8/10 | 60 |
| 75*9/10 | 135/2 |
| 80*(1-0.1) | 72 |
| 72*8/10 | 288/5 |
| 2000*12/100 | 240 |
| 4*2.54 | 254/25 |
| 20 stitches per 4 inches expressed per 10 cm | 2500/127 |
| 64/4 | 16 |
| 68/4 | 17 |

Reject missing or nonfinite required inputs, incompatible dimensions, nonpositive gauge or target length, and nonpositive or noninteger repeat constraints. Reject impossible shaping capacity rather than returning an apparently usable schedule. Preserve the reason and the original request. Test exact multiples, ties, near-boundary values and incompatible simultaneous constraints independently. Physical applicability requires separate measurement and construction evidence.

EOTR013–015 remain SV00/open. EOTF06 and downstream EOTF07 remain specified, not executed. The partial inherited DCH06 description concerns deterministic tools; original register rows remain incomplete.

| Gap | Outstanding closure gate |
|---|---|
| EOTG25 — Gauge and ease applicability | Conditioned swatch and measurement protocol; distinguish additive and percentage ease |
| EOTG26 — Material estimation uncertainty | Compare equivalent swatches and actual consumption including waste and finishing |
| EOTG27 — Exact arithmetic and unit boundaries | Independent implementation tests including 4 in versus 10 cm and nonfinite inputs |
| EOTG28 — Integer and shaping constraints | Test positive counts, ties, incompatible repeats and allowed shaping locations |
| EOTG29 — Governance and licensing | Document practitioner representation, release review, licence compatibility and succession |
| EOTG30 — Independent reproducibility | Versioned formula specifications, fixtures and independent engine comparison |

## 🧿 Documentary Register

The eight records below were inherited from Pass 22, which inspected retrieved excerpts. They have not been freshly authenticated. Related source families do not constitute independent corroboration.

| ID | Documentary record | Contribution | Limitation |
|---|---|---|---|
| EOTS039 | [Craft Yarn Council — Reading Instructions & Other Basics](https://www.craftyarncouncil.com/node/81) | Gauge counts and swatching | General guidance, not physical validation |
| EOTS040 | [Craft Yarn Council — Standard Yarn Weight System](https://craftyarncouncil.com/standards/yarn-weight-system) | Indicative gauge ranges; 4 inches / 10 cm convention | Ranges are guidelines; paired units are not exact equivalents |
| EOTS041 | [Craft Yarn Council — Standard Body Measurements/Sizing](https://www.craftyarncouncil.com/standards/body-sizing) | Distinguishes body dimensions and positive/negative ease | Sizing recommendations not universal; percentage formula independently derived |
| EOTS042 | [NIST Handbook 133 Appendix E (2023)](https://www.nist.gov/document/2023-nist-handbook-133-appendix-e-pdf#page=24) | Exact inch to centimetre conversion | Conversion does not establish measurement accuracy |
| EOTS043 | [Python fractions documentation](https://docs.python.org/3/library/fractions.html) | Rational arithmetic; decimal strings versus binary float inputs | Comparative API; version not pinned or selected |
| EOTS044 | [Python decimal documentation](https://docs.python.org/3/library/decimal.html) | Precision contexts, rounding, nonfinite values and traps | Decimal division may round; not implementation selection |
| EOTS045 | [Apache Software Foundation governance primer](https://www.apache.org/foundation/governance/) | Delegated project governance and release responsibility | Foundation model not necessarily practitioner ownership |
| EOTS046 | [Apache Software Foundation PMC guide](https://www.apache.org/dev/pmc) | Release votes and maintainer responsibilities | Same source family as governance primer; not independent corroboration |

## 🌌 Constellations
🛠️ 🧶 🧿 ✨ — Deterministic arithmetic, embodied measurement and retained practitioner authority.

---

## ✨ Stardust
community calculators, gauge conversion, garment ease, integer constraints, yarn estimation, numerical precision, craft governance, digital charkha

---

## 🏮 Footer

*Community Owned Calculators* is a living node of the **Polaris Protocol**. It specifies transparent numerical contracts and proposed verification requirements for computational craft.

> 📡 Cross-references:
>
> - [Computational DIY](./🛠️_computational_diy.md) — *shared architecture*
> - [Open Source Craft Infrastructure](./🐧_open_source_craft_infrastructure.md) — *licensing and maintenance*
> - [Gauge And Garment Geometry](./📐_gauge_and_garment_geometry.md) — *construction constraints*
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
