# 💎 Archival Cloud Migration
**First created:** 2026-12-28 | **Last updated:** 2027-01-01
*Archival custody, contextual preservation and independent reconstruction of the BBC information estate.*

---

## 🛰️ Orientation

The archive is not simply a storage bill. It is accumulated cultural and productive capital, maintained through technical expertise, editorial judgement, contributor relationships and successive generations of preservation work. Moving its contents may be an entirely sensible response to ageing infrastructure. The question is whether the institution retains the practical means of exercising stewardship after the move.

This provisional development draft inherits IS-CASE01 and DEP06, passes 09–12 and the integration work of passes 21–26. The original manuscript blob is recorded but its bytes have not been recovered for comparison. No claim of actual archival loss, unlawful transfer or institutional impairment is made.

## ✨ Key Features

- Separate migration completion from preservation assurance and independent restoration.
- Examine physical, administrative and contractual failure domains.
- Preserve catalogue relationships, provenance, rights and technical knowledge alongside content.
- Assess whole-life costs and replacement capability without inventing contract prices.

## 🧿 The Reported Migration

AWS reports that migration began in November 2022 after approximately twelve months of preparation, moving 25 PB in ten months with a peak of 120 TB per day, using dedicated connectivity and retiring one legacy tape repository (IS-E07). The supplier describes an abstraction layer between media asset management and cloud storage, and use of S3 Glacier Instant Retrieval and Intelligent-Tiering. This is a supplier account, not an independent inventory or restoration audit.

The migration partner describes two legacy tape systems in England and Scotland, ageing infrastructure and almost 30 PB of unique content in preparation (IS-E31). A 2021 account by the BBC Archives Head of Technology describes LTO masters and copies in multiple locations (IS-E32). These historical accounts provide context, not a current inventory of independently recoverable copies.

| Reported Volume | Context | Candidate |
|---|---|---|
| Over 15 PB | Historical single-copy television collection, 2013 | IS-E34 |
| Over 23 PB | Archive reporting, October 2022 | IS-E35 |
| 25 PB | Supplier-reported migration | IS-E07 |
| Almost 30 PB | Migration partner preparation estimate | IS-E31 |

Dates, scope, uniqueness, measurement conventions and collection boundaries must be reconciled before comparison. Subtraction of these figures does not establish missing material. Retirement of one repository does not establish destruction of all independent copies.

## 🧬 Preservation Beyond Durability

Provider durability design describes expected resistance to object loss under specified conditions. Availability describes access to a service. Neither establishes that a particular institution can recover a complete, usable collection following loss of administrative authority, a contractual dispute or failure of its catalogue. IS-E36–37 describe provider design and replication options; their deployment in the BBC estate remains unverified.

Professional preservation guidance (IS-E38–40) provides routes to assessing independent copies, correlated risk and fixity. A checksum can establish agreement with a known reference, but cannot establish that every required object was included, that the reference was trustworthy or that the relationships between objects survived.

| Arrangement | Potential Protection | Remaining Question |
|---|---|---|
| Multiple availability zones | Local infrastructure failure | Shared account and provider dependencies |
| Separate accounts or regions | Some administrative or regional failures | Shared identity, keys and contractual dependencies |
| Independent provider copy | Some provider-wide failures | Common credentials, catalogue and operational expertise |
| Offline copy | Some online compromise scenarios | Media condition, currency, restoration and access |

These are conditional architectural comparisons, not a map of actual BBC arrangements. Independent copies must be assessed against the failure domains they are intended to survive.

## 🗝️ Archival Assurance Register

- **ARC01:** Copy completeness. Establish actual arrangements and evidence of effectiveness.
- **ARC02:** Physical separation. Establish actual arrangements and evidence of effectiveness.
- **ARC03:** Administrative separation. Establish actual arrangements and evidence of effectiveness.
- **ARC04:** Provider independence. Establish actual arrangements and evidence of effectiveness.
- **ARC05:** Key recovery. Establish actual arrangements and evidence of effectiveness.
- **ARC06:** Fixity and manifests. Establish actual arrangements and evidence of effectiveness.
- **ARC07:** Metadata and format interpretability. Establish actual arrangements and evidence of effectiveness.
- **ARC08:** Tested restoration. Establish actual arrangements and evidence of effectiveness.
- **ARC09:** Contractual access and exit. Establish actual arrangements and evidence of effectiveness.

## 📊 Transfer Capacity And Whole-Life Economics

Using decimal units, 25 PB is 25,000 TB. Sustaining the reported peak of 120 TB/day would require approximately 208.33 days (209 whole days). Assuming 300 days for the reported ten-month period gives an illustrative average of 83.33 TB/day. The peak payload corresponds to approximately 11.11 Gbit/s. These calculations describe arithmetic implications of reported figures, not measured export capability.

| Hypothetical Link | Transfer Days At 70% Utilisation |
|---:|---:|
| 1 Gbit/s | 3,307 |
| 10 Gbit/s | 331 |
| 20 Gbit/s | 166 |
| 40 Gbit/s | 83 |
| 100 Gbit/s | 34 |

The model divides 25 PB of decimal payload by effective link throughput and rounds up to whole days. It excludes preparation, retrieval queues, provisioning, reconciliation, retries and validation. Parallel transfers and staged recovery may alter the critical path. The actual outbound throughput and destination capacity remain unknown.

IS-E41–43 distinguish storage, retrieval, request, transfer and management charges, storage class access latency and conditional exit transfer waivers. A waiver of eligible internet transfer charges is not a waiver of all migration costs. A hypothetical charge in dollars at rate r per decimal GB for fraction f of the collection is 25,000,000 × r × f; actual billing units and terms must be reconciled. No BBC contract price or monetary loss is estimated.

Whole-life assessment should include recurring services, transition expenditure, retained expertise, independent recovery capacity, exit liabilities and residual asset value. Lower recurring costs can coexist with higher future switching costs; equally, replacement of obsolete infrastructure can reduce risk and preserve capital. Neither outcome is established here.

## 🛠️ Replacement And Contextual Reconstruction

The reported abstraction layer is a useful architectural lead. An abstraction can reduce coupling without guaranteeing that an alternative backend is available, compatible or operationally affordable. Application-independent layouts, transfer packaging and archival information packages (IS-E44–46) offer candidate approaches to reconstruction. Their use by the BBC is not established. BagIt integrity checks are not protection against deliberate alteration by an actor able to replace both payload and manifests.

```mermaid
flowchart TD
 A[Representative Collection] --> B[Export Content And Metadata]
 B --> C[Reconcile Manifests And Relationships]
 C --> D[Reconstruct In Independent Environment]
 D --> E[Validate Authorised Institutional Workflows]
 E --> F[Measure Recovery And Record Residual Dependencies]
```

The proposed exercise should select representative formats, catalogue relationships, rights conditions and storage classes; document baseline counts and trusted manifests; export and reconcile content; reconstruct in a separately controlled environment; validate authorised search, interpretation and reuse; and record elapsed time, costs, errors and residual dependencies. Sensitive material should be handled under appropriate authorisation. A representative exercise cannot certify the entire estate without a justified sampling and completeness strategy. No exercise has been performed.

- **REP01:** Storage substitution. Record acceptance criteria and observed results separately.
- **REP02:** Content export. Record acceptance criteria and observed results separately.
- **REP03:** Catalogue reconstruction. Record acceptance criteria and observed results separately.
- **REP04:** Rights continuity. Record acceptance criteria and observed results separately.
- **REP05:** Application reconstruction. Record acceptance criteria and observed results separately.
- **REP06:** Technical knowledge. Record acceptance criteria and observed results separately.
- **REP07:** Financial feasibility. Record acceptance criteria and observed results separately.
- **REP08:** Operational validation. Record acceptance criteria and observed results separately.

## 🏛️ Cultural And Constitutional Stewardship

A recording is not the entirety of its inheritance. Production documentation, contributor attribution, linguistic metadata, editorial history and rights information can be necessary to interpret and legitimately reuse it. The five-layer semantic preservation framework from pass 24 distinguishes bit, structural, referential and contextual integrity from authorised usability. Preserving the first does not prove the remaining four.

Institutional authority must coexist with contributor rights and legitimate confidentiality. Preservation is not publication; discovery is not unrestricted access; access is not permission for every subsequent computational or commercial operation. The Context Sovereignty integration supplies these distinctions without establishing the actual terms of BBC arrangements.

The constitutional question is whether legitimate institutional decisions remain practically exercisable. The capital question is whether the migration sustains or diminishes future options. The cultural question is whether communities and future generations can encounter and understand appropriately accessible material. These questions require evidence rather than inference from a provider's nationality or a change in storage medium.

## 📚 Evidence Routes

The following routes reproduce candidate descriptions from the cumulative checkpoint, not freshly authenticated source findings. Supplier accounts, professional guidance, technical specifications and reporting have different evidential functions.

- **IS-E07:** [Source candidate](https://aws.amazon.com/solutions/case-studies/bbc-s3-case-study/) — November 2022 start after about 12 months planning; 25 PB in 10 months, peak 120 TB/day; one legacy tape repository retired; S3 Glacier Instant Retrieval and Intelligent-Tiering; Direct Connect; abstraction layer reported.
- **IS-E31:** [Source candidate](https://cloudfirst.io/docs/cloudfirst_case_study_bbc.pdf#page=1) — Migration partner describes two legacy tape systems in England and Scotland, almost 30 PB unique content and planned 12-month migration; supplier evidence.
- **IS-E32:** [Source candidate](https://www.dpconline.org/blog/data-tapes-and-boilerplates) — BBC Archives Head of Technology, 28 April 2021, describes LTO masters and copies in multiple locations; historical baseline.
- **IS-E33:** [Source candidate](https://downloads.bbc.co.uk/rd/pubs/whp/whp-pdf-files/WHP241.pdf) — BBC R&D documents Ingex and MXF ingestion.
- **IS-E34:** [Source candidate](https://downloads.bbc.co.uk/rd/pubs/whp/whp-pdf-files/WHP275.pdf) — 2013 BBC R&D paper reports over 15 PB single-copy historical television collection.
- **IS-E35:** [Source candidate](https://www.theguardian.com/media/2022/oct/08/inside-bbc-archive-100-years) — October 2022 reporting describes more than 23 PB digital archive; distinct scope.
- **IS-E36:** [Source candidate](https://docs.aws.amazon.com/en_en/AmazonS3/latest/userguide/DataDurability.html) — Provider design redundancy across zones; optional controls not BBC configuration.
- **IS-E37:** [Source candidate](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html) — Cross-account and cross-region replication options; deployment unverified.
- **IS-E38:** [Source candidate](https://www.dpconline.org/handbook//organisational-activities/storage) — Independent copies, diverse storage and correlated risk guidance.
- **IS-E39:** [Source candidate](https://www.dpconline.org/handbook/technical-solutions-and-tools/fixity-and-checksums) — Fixity monitoring and repair; not proof of completeness.
- **IS-E40:** [Source candidate](https://www.ndsa.org/publications/levels-of-digital-preservation/) — Version 2.1 released March 2026; matrix not inspected; guidance not BBC certification.
- **IS-E41:** [Source candidate](https://aws.amazon.com/s3/pricing/) — Separate storage, retrieval, request, transfer and management charges; binary billing units; no BBC contract prices.
- **IS-E42:** [Source candidate](https://docs.aws.amazon.com/us_en/AmazonS3/latest/userguide/glacier-storage-classes.html) — Storage class access latency differs from collection recovery; actual BBC tier configuration unknown.
- **IS-E43:** [Source candidate](https://aws.amazon.com/s3/faqs/) — Eligible exit internet transfer waiver subject to review; not blanket waiver of retrieval or other costs.
- **IS-E44:** [Source candidate](https://ocfl.io/1.1/spec/) — Application-independent layout, versioning and reconstruction objective.
- **IS-E45:** [Source candidate](https://www.rfc-editor.org/rfc/rfc8493.html) — Informational BagIt packaging and transfer integrity; not protection against active attacks.
- **IS-E46:** [Source candidate](https://earkaip.dilcis.eu/pdf/eark-aip.pdf) — Archival information packaging; optional OCFL extension.

## 🧿 Outstanding Obligations

Recover original source bytes and manuscript baseline; reconcile collection volumes and source families; establish current copy inventory, custody, administrative and key recovery arrangements, manifest completeness, catalogue and rights continuity, actual contractual exit terms, tier mix, costs and tested restoration. Authenticate the cited specifications and their applicability. Preserve IS-CASE01, DEP06, ARC01–09 and REP01–08 without certifying closure. All inherited holds remain in force.

---

## 🌌 Constellations
💎 🧬 🗝️ 🛠️ 🧿 — cultural inheritance, contextual integrity and independent reconstruction.

---

## ✨ Stardust
information sovereignty, cultural inheritance, digital preservation, archival custody, cloud migration, fixity, contextual metadata, restoration, replacement capability

---

## 🏮 Footer

*Archival Cloud Migration* is a living node of the **Polaris Protocol**. It develops the assessment of archival stewardship and recoverable institutional capability.

> 📡 Cross-references:
>
> - [🕸️ Information Sovereignty](./🕸️_information_sovereignty.md) — *parent argument*
> - [🛰️ Distribution And Enterprise Infrastructure](./🛰️_distribution_and_enterprise_infrastructure.md) — *infrastructure dependencies*
> - [🧬 Semantic And Metadata Infrastructure](./🧬_semantic_and_metadata_infrastructure.md) — *contextual preservation treatment*
> - [🛠️ Portability And Replacement Capability](./🛠️_portability_and_replacement_capability.md) — *replacement assessment*
> - [📚 Information Sovereignty Evidence Register](./📚_information_sovereignty_evidence_register.md) — *candidate evidence*
>
> 🏮 Return To:
>
> - [Information Sovereignty](./README.md) — *1up*
> - [British Boner Conundrum](../README.md) — *2up*
> - [The Whole Ecology](../../README.md) — *3up*
> - [Embodied Information Ecology](../../../README.md) — *4up*
> - [Origin Points](../../../../README.md) — *5up*
> - [🌌 Polaris Protocol](../../../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
