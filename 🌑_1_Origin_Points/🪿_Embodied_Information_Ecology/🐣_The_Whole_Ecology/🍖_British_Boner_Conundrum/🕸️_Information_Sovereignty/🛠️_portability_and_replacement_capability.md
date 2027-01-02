# 🛠️ Portability And Replacement Capability
**First created:** 2027-01-01 | **Last updated:** 2027-01-01
*Preserving the practical capacity to replace information infrastructure without surrendering institutional function, contextual integrity or legitimate authority.*

---

## 🛰️ Orientation

An institution may own its information, possess a contractual entitlement to export it and still lack the practical means to operate without its incumbent supplier. The distinction matters for the BBC because broadcasting, production, archives and administrative services are continuing functions rather than discrete purchases of storage or computing capacity.

Information sovereignty does not require every component to be manufactured or operated internally. It requires meaningful choices about how legitimate functions are sustained. A replacement capability may be exercised through retained engineering, another supplier, shared infrastructure or a combination of these. The relevant question is whether the institution can actually exercise the choice within its operational, financial and legal constraints.

This node develops pass 18 of the Information Sovereignty programme, with the archival replacement and contractual exit requirements from passes 12 and 14. It is a provisional development manuscript, not an assessment of verified contemporary BBC configurations.

## ✨ Key Features

- Distinguishes exportability, portability, interoperability and functional substitution.
- Preserves eight interoperability and eight archival replacement assessment domains.
- Connects technical substitution with contractual rights, administrative authority and retained knowledge.
- Proposes a bounded validation exercise with explicit acceptance criteria and residual dependencies.
- Separates comparative standards guidance from evidence of institutional implementation.

## 🧿 From Export To Replacement

Exportability describes whether material can be removed from a system. Portability describes whether it can be moved into another environment with sufficient fidelity for its intended purpose. Interoperability concerns the ability of systems to exchange and use information or perform compatible operations. Replacement capability concerns whether an alternative arrangement can sustain the required institutional function.

These properties overlap but are not interchangeable. An exported catalogue may retain every row while losing the relationships required to identify a recording. A compatible interface may accept requests while producing different results. A workload may start successfully in another environment while depending upon an identity service that cannot be independently recovered. A technically successful migration may still exceed the interruption tolerated by the public service.

The unit of assessment should therefore be a defined institutional function and its dependency boundary, not merely a file, application or supplier invoice.

## 🧬 Six Layers Of Substitution

| Layer | Question For Assessment |
|---|---|
| Information | Can content, configuration and necessary state be recovered? |
| Semantics | Do identifiers, relationships, provenance and contextual meaning survive? |
| Interfaces | Can dependent components exchange information and perform compatible operations? |
| Execution | Can the required processing be deployed, operated and maintained? |
| Authority | Can legitimate identities, permissions and recovery powers be reconstructed? |
| Institutional Function | Can authorised users perform the required work within agreed constraints? |

The layers are complementary rather than a universal maturity scale. A successful execution test cannot compensate for missing authority; a successful export cannot compensate for a lost rights relationship. Observability crosses the layers because an institution must be able to detect, diagnose and correct failures after substitution.

```mermaid
flowchart TD
    A[Information] --> B[Semantics]
    B --> C[Interfaces]
    C --> D[Execution]
    D --> E[Authority]
    E --> F[Institutional Function]
    G[Independent Observability] -.-> C
    G -.-> D
    G -.-> F
```

This is a constructed assessment model, not a BBC deployment diagram.

## 🕸️ Coupling And Component Boundaries

A tightly coupled service can provide substantial benefits: consistent administration, integrated security, reduced operational overhead and rapid access to managed capabilities. Those benefits should be recorded rather than treated as evidence of wrongdoing. The corresponding question is which dependencies must move together if the service is replaced.

A component-oriented architecture may permit individual replacement of storage, processing, catalogue or delivery services. But a documented interface is only a starting point. Differences in error handling, consistency, access controls, event ordering and operational limits can make nominally compatible implementations behave differently. The replacement boundary must include these behaviours where they matter to the function.

An illustrative media workflow might separate object storage, catalogue, processing and publication. Replacing storage alone would require testing object retrieval, metadata references, authorised access and downstream processing. If the catalogue still resolves only incumbent-specific identifiers, the replacement is incomplete. If the replacement retains the incumbent identity service, that dependency must be recorded rather than hidden behind a successful storage test.

Abstraction is useful where it reduces the cost of change. It can also impose maintenance costs, restrict access to valuable platform features and introduce another component requiring support. The objective is proportionate substitutability, not abstraction for its own sake.

## ⚖️ Standards And Demonstrated Interoperability

The inherited government Open Standards Principles and Technology Code of Practice guidance (IS-E66–67) provide comparative routes for examining open interfaces, formats and supplier choice. They belong to a related policy family; their applicability to particular BBC procurement decisions is not established.

Open source and open standards address different questions. Source availability may support inspection and modification, while a standard may permit independently implemented compatible systems. Neither alone establishes a maintained alternative, adequate expertise or a feasible transition.

The UK Open RAN principles (IS-E68) offer a cross-sector analogy: disaggregation, standards compliance, demonstrated interoperability and implementation neutrality. Telecommunications equipment is not equivalent to an archival or enterprise platform. The transferable principle is that conformance claims should be accompanied by evidence that independently supplied components work together under relevant conditions.

OpenTelemetry documentation (IS-E69) provides a comparative route for vendor-neutral telemetry instrumentation and export. Portable instrumentation does not guarantee equivalent dashboards, historical retention, alerting rules or incident response. No BBC adoption of OpenTelemetry is established here.

## 📋 Interoperability Assurance Register

| Identifier | Domain | Evidence Required |
|---|---|---|
| INT01 | Format Interoperability | Versioned formats, representative imports and exception records |
| INT02 | Semantic Interoperability | Preserved identifiers, mappings and contextual relationships |
| INT03 | Interface Compatibility | Behavioural contract tests, including relevant error conditions |
| INT04 | Execution Portability | Independently deployed workloads and reproducible configuration |
| INT05 | State Portability | Reconciled persistent state, configuration and transition boundaries |
| INT06 | Authority Portability | Legitimate identities, permissions, key access and recovery arrangements |
| INT07 | Observability Portability | Accessible telemetry, diagnostic continuity and operational alerts |
| INT08 | Functional Substitution | Authorised end-to-end workflows meeting defined acceptance criteria |

All eight requirements remain open. The evidence descriptions develop the inherited domains; they do not create new register identifiers or certify implementation.

## 💎 Archival Replacement And Contextual Integrity

The archival replacement register REP01–08 remains applicable: storage substitution, content export, catalogue reconstruction, rights continuity, application reconstruction, technical knowledge, financial feasibility and operational validation.

The supplier-reported archival abstraction layer in IS-E07 is a relevant starting point, not proof of independently demonstrated replacement. Comparative specifications OCFL (IS-E44), BagIt (IS-E45) and E-ARK AIP (IS-E46) address different aspects of layout, packaging and preservation. None is established as a BBC deployment. Packaging integrity does not independently establish semantic correctness or lawful reuse.

A representative archive test should include linked records, differing rights conditions, multiple formats and known exceptions. An institution should retain a reconciliation record showing which objects and relationships were recovered, which were transformed and which remain unresolved. Authorised discovery and use must be assessed separately from physical retrieval.

## 💰 The Economics And Authority Of Exit

Contractual exit requirements EXIT01–10 address termination, data ownership and access, intellectual property, administrative control, transition assistance, subcontractors, documentation, financial exposure, workforce continuity and operational continuity.

An export entitlement is of limited practical value if the institution cannot obtain the necessary documentation, operate the destination or maintain the service during transition. Conversely, the existence of migration costs does not establish that a contract is unfair or that the original procurement was unsound. Costs must be compared with benefits and alternatives across the service lifecycle.

A whole-life replacement assessment should distinguish recurring destination costs, extraction and transfer, redevelopment, validation, parallel operation, knowledge transfer and residual obligations. These are categories for measurement, not a BBC cost estimate. Any contractual waiver of transfer charges should be evaluated against its actual conditions; it does not remove the remaining categories.

The retained capability to specify, evaluate and correct a service is itself an institutional resource. Administrative authority must remain bounded by legitimate purposes and contributor rights. Replacement must not become a pretext for unrestricted disclosure or onward use.

## 🧪 Proposed Six-Stage Validation Exercise

| Stage | Activity | Proposed Acceptance Evidence |
|---|---|---|
| 1 | Establish Baseline | Agreed function, dependency inventory, representative workload and tolerances |
| 2 | Export And Reconcile | Expected content, state and relationships accounted for; exceptions retained |
| 3 | Deploy Alternative | Reproducible destination configuration and documented interface behaviour |
| 4 | Restore Authority | Authorised access, delegation, revocation and emergency recovery demonstrated |
| 5 | Validate Function | Representative end-to-end workflows, diagnostics and correction tested |
| 6 | Assess Residual Dependencies | Measured duration, cost, remaining incumbent services and unresolved exceptions |

Before execution, the institution would need to agree the test boundary, lawful handling of material, acceptance thresholds and rollback arrangements. Representative or synthetic material should be preferred where it can answer the question without unnecessary disclosure. A test should not interrupt a live public service merely to demonstrate independence.

Record failures and inconclusive results alongside successes. A test of one component cannot certify the entire estate. A sample restoration cannot establish collection-wide completeness. A replacement dependent on incumbent support may still be useful, but the dependency must remain visible.

No such exercise has been performed in this programme. No measured BBC replacement time, cost or functional outcome is available.

## 🧿 Evidence Routes And Outstanding Obligations

The following routes are inherited from the cumulative checkpoint. Links are candidate references, not freshly authenticated sources.

- [IS-E44](https://ocfl.io/1.1/spec/) — Application-independent layout, versioning and reconstruction objective.
- [IS-E45](https://www.rfc-editor.org/rfc/rfc8493.html) — Informational BagIt packaging and transfer integrity; not protection against active attacks.
- [IS-E46](https://earkaip.dilcis.eu/pdf/eark-aip.pdf) — Archival information packaging; optional OCFL extension.
- [IS-E50](https://www.gov.uk/guidance/managing-technical-lock-in-in-the-cloud) — Commercial and technical lock-in; balance benefits and portability.
- [IS-E51](https://www.gov.uk/guidance/how-to-assess-a-hosting-business-case) — Retain institutional ownership of cloud accounts and contracts.
- [IS-E52](https://www.gov.uk/government/publications/the-model-services-contract-schedules-england-wales) — Version 2.2A schedules listed; earlier v2.1 Schedule 25 excerpt examined.
- [IS-E53](https://www.nao.org.uk/wp-content/uploads/2021/04/guidance-for-audit-committees-on-cloud-services-2024.pdf) — Planned and emergency exit, costs, timescales, skills and alternatives.
- [IS-E66](https://www.gov.uk/government/publications/open-standards-principles/open-standards-principles) — Open standards support interoperability and supplier choice; wider public sector adoption encouraged, BBC applicability unverified.
- [IS-E67](https://www.gov.uk/guidance/make-use-of-open-standards) — Technology Code of Practice guidance distinguishes open source and standards; identifiers and interfaces; same government policy family.
- [IS-E68](https://www.gov.uk/government/publications/uk-open-ran-principles/open-ran-principles) — Disaggregation, standards compliance, demonstrated interoperability, implementation neutrality; cross-sector analogy only.
- [IS-E69](https://opentelemetry.io/docs/) — Vendor-neutral telemetry instrumentation, collection and export; BBC deployment unverified.

The four pass 18 candidates are retained alongside seven comparative archival and procurement routes. Source bytes, exact versions, applicability and deduplication remain outstanding. The original BBC architecture, contracts, interface specifications, independent implementations and operational test records have not been obtained. All inherited holds remain open; no new evidence candidates or final evidential closures are claimed.

## 🌌 Constellations
🛠️ 🧬 🗝️ 💎 🧿 — functional substitution, contextual reconstruction and accountable authority.

---

## ✨ Stardust
information sovereignty, interoperability, portability, technical substitution, open standards, archival reconstruction, contractual exit, operational validation

---

## 🏮 Footer

*Portability And Replacement Capability* is a living node of the **Polaris Protocol**. It develops the practical assessment of institutional choice and functional reconstruction.

> 📡 Cross-references:
>
> - [Information Sovereignty](./🕸️_information_sovereignty.md) — *conceptual foundation*
> - [Archival Cloud Migration](./💎_archival_cloud_migration.md) — *archival replacement*
> - [Cloud Competition And Data Jurisdiction](./⚖️_cloud_competition_and_data_jurisdiction.md) — *contractual exit*
> - [Control Of The Information Estate](./🗝️_control_of_the_information_estate.md) — *administrative authority*
> - [Semantic And Metadata Infrastructure](./🧬_semantic_and_metadata_infrastructure.md) — *contextual reconstruction*
> - [Outstanding Information Sovereignty Research](./📋_outstanding_information_sovereignty_research.md) — *retained obligations*
>
> 🏮 Return To:
>
> - [Information Sovereignty](./README.md) — *1up*
> - [British Boner Conundrum](../README.md) — *2up*
> - [The Whole Ecology](../../README.md) — *3up*
> - [Embodied Information Ecology](../../../README.md) — *4up*
> - [Origin Points](../../../../README.md) — *5up*
> - [Polaris Protocol](../../../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
