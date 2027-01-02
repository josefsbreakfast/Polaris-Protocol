# 🗝️ Control Of The Information Estate
**First created:** 2027-01-01 | **Last updated:** 2027-01-01
*Administrative authority, identity infrastructure and accountable control as foundations of institutional information sovereignty.*

---

## 🛰️ Orientation

An institution can own its information without possessing the practical means to administer it. Ownership, custody, contractual entitlement and operational authority describe different relationships. The distinction becomes particularly important when the systems through which an institution exercises its authority are themselves supplied by external organisations.

For a public broadcaster, the question is not whether every technical component must be operated internally. It is whether legitimate institutional decisions can be implemented, inspected, corrected and sustained without dependence on an irreplaceable discretionary intermediary. This is a question of capability, not a presumption of misconduct by suppliers.

The information estate includes production systems, archives, catalogues, distribution services, enterprise applications and the administrative infrastructure through which these resources are governed. Identity services, recovery mechanisms and audit records are part of that estate even when they contain little of the cultural material that gives it public value.

## ✨ Key Features

- Distinction between legal authority and effective administrative capability.
- Identity, delegation, machine credentials and emergency access as critical dependencies.
- Cryptographic governance and independently accessible evidence.
- Operation-specific permissions and protection against institutional enclosure.
- Ten retained administrative assurance requirements and proposed recovery exercises.

## 🧿 Analysis

### 01 — The Administrative Control Plane

The control plane is the collection of mechanisms through which resources are configured, permissions assigned, services changed and recovery initiated. A functioning application does not necessarily demonstrate that its control plane is independently recoverable. Equally, use of a supplier-operated control plane does not establish that the customer has lost legitimate authority.

The inherited NCSC guidance (IS-E61–63) identifies secure user management, authentication, interfaces, service administration and customer audit information as distinct security concerns. These are candidate source routes, not evidence of BBC configuration or compliance. The three records belong to one guidance family and must not be counted as three independent corroborations.

```mermaid
flowchart TD
 A[Legitimate Institutional Governance] --> B[Identity And Authentication]
 B --> C[Permissions And Delegation]
 C --> D[Cryptographic Governance]
 D --> E[Information Estate]
 E --> F[Audit And Independent Assurance]
 F --> A
```

This constructed model represents analytical layers, not a mandatory implementation sequence. Cryptographic controls, for example, may operate across several layers simultaneously. The feedback route represents the capacity to inspect and correct governance decisions.

### 02 — Account Ownership And Delegated Authority

Account ownership should be examined at the level at which consequential decisions can be made. A billing relationship is not necessarily equivalent to control of an administrative account. An organisation may contract for a service while relying on a managed service provider to perform routine administration. Such an arrangement can be appropriate where delegation is explicit, accountable, reversible and supported by viable recovery arrangements.

The institutional enquiry must distinguish the contracting entity, account holder, authorised administrator, service operator and party responsible for emergency recovery. The same organisation may occupy several roles; the assessment must not assume that it does.

Supplier guidance on AWS root authority (IS-E64) supplies a comparative route for examining account recovery and the separation of routine administration from exceptional authority. It does not establish the BBC's account topology, root credential custody or recovery arrangements.

### 03 — Identity As Institutional Infrastructure

Identity infrastructure establishes the relationship between an actor and the operations that actor may perform. It is therefore both a security mechanism and an operational dependency. Staff departure, role changes, contractor transitions and service replacement require an institution to maintain an accurate and enforceable account of authority.

Federation can simplify administration and improve consistency. It can also introduce dependencies between services that appear otherwise independent. Two applications hosted separately may still rely on the same identity provider. The relevant failure domain must therefore be assessed by function rather than by supplier count alone.

Machine identities require equivalent attention. Automated production, encoding, archival ingestion and catalogue services may depend on credentials that are not associated with an individual employee. Their ownership, renewal, revocation and recovery should be documented alongside human access arrangements. This is a proposed assessment requirement, not a description of BBC deployment.

### 04 — Emergency Authority And Recovery

Emergency access should be distinguished from unrestricted routine privilege. A recovery arrangement must remain usable under the conditions for which it is designed while retaining appropriate authorisation, monitoring and review.

Microsoft emergency access guidance (IS-E65) supplies a comparative example of administrator redundancy and reduced dependence on ordinary federation arrangements. Its relevance is architectural; deployment within the BBC has not been established.

A credible recovery exercise would establish whether authorised institutional personnel can restore administrative functions when ordinary access arrangements are unavailable. It should be conducted in an approved test environment with documented safeguards and without disrupting production or exposing live credentials. The exercise must distinguish successful authentication from restoration of the authority required to perform legitimate institutional functions.

### 05 — Cryptographic Governance

Encryption can protect confidentiality and integrity, but the existence of encryption does not settle who can authorise decryption, restore access or govern key lifecycles. The relevant questions concern legitimate authority, custody, dependencies, recovery and evidence of implementation.

An institution may appropriately use supplier-managed cryptographic services. The assessment should establish what control is retained, which responsibilities are delegated and what happens when a service or contractual relationship changes. Independent key custody is not a universal requirement for every workload; the appropriate arrangement depends on sensitivity, operational requirements, applicable law and recovery needs.

A loss of access to cryptographic material may render intact objects unusable. This connects administrative control directly with archival preservation and contextual reconstruction. No such loss has been established within the BBC estate.

### 06 — Evidential Sovereignty

The ability to inspect administrative events is distinct from the ability to perform them. Audit information can support accountability, incident investigation, correction and independent assurance. Its practical value depends on coverage, accessibility, retention, interpretability and protection against inappropriate alteration.

IS-E63 provides a candidate route to NCSC guidance on customer audit information and alerting. It does not establish the availability or completeness of any particular BBC audit record.

The assessment must distinguish the existence of logs from the ability of authorised personnel to obtain and interpret them. Independent assurance does not require unrestricted publication of sensitive security records. Appropriate access controls and contextual disclosure remain necessary.

### 07 — Sovereignty Without Enclosure

The inherited Context Sovereignty framework distinguishes discovery, access, disclosure, retention, processing and onward use. Administrative permission is not itself a legal entitlement to exercise every technically available operation. Institutional ownership of infrastructure does not extinguish the rights of contributors, employees or audiences.

Conversely, legitimate privacy protections need not diminish institutional sovereignty. They can define the boundaries within which legitimate authority is exercised. Constitutional independence and contributor sovereignty should be treated as complementary requirements rather than competing claims to unrestricted control.

The GOV04–05, SEM04–06 and CTX02–05 integration routes supply thematic connections to jurisdiction, delegated authority, audit, contextual access and continuing obligations. They are not additional evidence of implementation.

### 08 — Administrative Failure Scenarios

The following are constructed scenarios for assessment design, not observed BBC incidents.

| Scenario | Question For Assurance | Proposed Evidence |
|---|---|---|
| Account administration becomes unavailable | Can legitimate authority be restored? | Approved recovery exercise |
| Ordinary identity federation is interrupted | Can essential administrative functions continue? | Controlled continuity test |
| Delegated operator changes | Can authority be transferred and former access revoked? | Transition and revocation records |
| Machine credentials expire | Can essential automated functions be restored? | Credential lifecycle and recovery test |
| Cryptographic access is interrupted | Can authorised information use resume? | Controlled restoration evidence |
| Audit access becomes unavailable | Can relevant events still be independently examined? | Audit export and retention validation |

The scenarios are deliberately separated from claims of deliberate interference. An architectural dependency may be identified without establishing that it has failed, been exploited or caused material harm.

### 09 — Administrative Assurance Register

| ID | Assessment Domain | Required Assurance |
|---|---|---|
| ADM01 | Account Ownership | Document accountable ownership and recovery authority. |
| ADM02 | Identity Lifecycle | Verify provisioning, role changes and revocation. |
| ADM03 | Privileged Access | Verify proportionate privileged roles and review. |
| ADM04 | Delegated Authority | Establish scope, accountability and reversibility of delegation. |
| ADM05 | Federation | Map shared identity dependencies and continuity arrangements. |
| ADM06 | Machine Identities | Document machine credential ownership, renewal and revocation. |
| ADM07 | Emergency Access | Validate authorised emergency access under controlled conditions. |
| ADM08 | Cryptographic Governance | Establish key authority, lifecycle and recoverability. |
| ADM09 | Audit Visibility | Verify audit coverage, access, retention and interpretability. |
| ADM10 | Recovery Validation | Demonstrate restoration of legitimate administrative functions. |

All ten requirements remain open. The proposed evidence is not evidence already obtained.

### 10 — Evidence Routes And Outstanding Obligations

- **IS-E61** — [Principles 9–13 secure user management, authentication, interfaces, administration and audit](https://www.ncsc.gov.uk/collection/cloud/the-cloud-security-principles). Inherited candidate; underlying source authentication outstanding.
- **IS-E62** — [Provider privileged administration safeguards; related NCSC guidance](https://www.ncsc.gov.uk/collection/cloud/the-cloud-security-principles/principle-12-secure-service-administration). Inherited candidate; underlying source authentication outstanding.
- **IS-E63** — [Customer audit information, availability, format and retention; related NCSC guidance](https://www.ncsc.gov.uk/collection/cloud/the-cloud-security-principles/principle-13-audit-information-and-alerting-for-customers). Inherited candidate; underlying source authentication outstanding.
- **IS-E64** — [Root authority, recovery mechanisms and temporary credentials; supplier guidance](https://docs.aws.amazon.com/IAM/latest/UserGuide/root-user-best-practices.html). Inherited candidate; underlying source authentication outstanding.
- **IS-E65** — [Emergency administrator redundancy and federation independence; comparative guidance, BBC deployment not established](https://learn.microsoft.com/en-us/Entra/identity/role-based-access-control/security-emergency-access). Inherited candidate; underlying source authentication outstanding.

The original research used retrieved search excerpts rather than complete documentation review. No BBC account inventory, identity topology, privileged role allocation, key custody configuration, audit configuration or administrative recovery test has been obtained. No actual unauthorised access, interference or institutional impairment is established. All preceding research holds remain in force.

The next stage of assurance requires appropriately authorised documentary inspection and controlled validation. Public source research alone cannot certify operational control. The absence of public configuration details is not evidence that safeguards are absent.

---

## 🌌 Constellations
🗝️ 🕸️ ⚖️ 🧬 🧿 — legitimate authority, contextual integrity and independently assessable administrative capability.

---

## ✨ Stardust
information sovereignty, institutional governance, administrative control, identity infrastructure, delegated authority, cryptographic governance, audit visibility, emergency access, recovery validation

---

## 🏮 Footer

*Control Of The Information Estate* is a living node of the **Polaris Protocol**. It develops the administrative assurance architecture for legitimate institutional control and recovery.

> 📡 Cross-references:
>
> - [🕸️ Information Sovereignty](./🕸️_information_sovereignty.md) — *conceptual foundation*
> - [⚖️ Cloud Competition And Data Jurisdiction](./⚖️_cloud_competition_and_data_jurisdiction.md) — *legal and contractual authority*
> - [💎 Archival Cloud Migration](./💎_archival_cloud_migration.md) — *preservation and restoration*
> - [🧬 Semantic And Metadata Infrastructure](./🧬_semantic_and_metadata_infrastructure.md) — *contextual authority*
> - [🪫 Strategic Continuity](./🪫_strategic_continuity.md) — *administrative recovery*
> - [📋 Outstanding Information Sovereignty Research](./📋_outstanding_information_sovereignty_research.md) — *retained obligations*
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
