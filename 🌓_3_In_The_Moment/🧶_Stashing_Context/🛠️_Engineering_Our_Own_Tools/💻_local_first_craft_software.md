# 💻 Local First Craft Software
**First created:** unreconciled | **Last updated:** 2027-01-01
*Practitioner-controlled project records, offline operation, synchronisation, selective disclosure and independent restoration.*

---

## 🛰️ Orientation

A practitioner should not need permission from a remote server to resume knitting. The Digital Charkha requires an architecture in which the ordinary work of making, recording and correcting remains available locally. Collaboration should extend those capabilities, not make them conditional upon connectivity.

Local-first is an architectural direction rather than a synonym for private, secure or permanently available. A local copy can still be unreadable, dependent upon proprietary services or exposed through an unlocked device. The question is whether the practitioner can meaningfully exercise control over the project throughout its lifecycle.

Ink & Switch's 2019 local-first research identifies seven ideals and explores replicated data structures as a possible foundation (EOTS031). It does not establish that the proposed craft system has achieved them.

## ✨ Key Features

- Locally available project records and explicit revision ancestry.
- Optional synchronisation with inspectable semantic conflicts.
- Separate permissions for content, metadata and relationships.
- Retention and restoration policies that respect applicable deletion decisions.
- Portable exports with verified dependencies and independently usable recovery instructions.

## 🧿 Project State

A project is more than a pattern file. It may contain observations, measurements, material descriptions, calculation inputs, construction decisions and their provenance. A record of a stitch count without its gauge and construction assumptions may be perfectly intact and practically useless.

EOTIF01, Project State, retains the proposed minimum fields:

| Field | Purpose |
|---|---|
| `project_id` | Persistent project identity |
| `revision` | Identifies the recorded state |
| `parent_revision` | Identifies revision ancestry |
| `records` | Associated project information |

A proposed extension would represent multiple parents when reconciling divergent revisions. This is not a replacement for the inherited contract: its migration and compatibility requirements remain to be specified. Git's merge-base documentation illustrates why ancestry cannot always be reduced to a single common ancestor (EOTS033). Git itself is not prescribed as the project database.

Observations should refer to their conditions and relevant revisions. The practitioner must be able to distinguish an amended measurement from a measurement of a different swatch. Relationship-specific provenance matters because the same observation may be appropriate for one construction and inappropriate for another.

## 🛠️ Offline Operation

The proposed baseline includes opening an existing project, recording observations, using locally available deterministic tools and saving corrections without a network connection. Required schemas, calculation versions and permitted material references must be available locally for the relevant operation. Missing dependencies must be reported rather than fabricated.

A remote specialist component may be useful, but its absence should disable only the operation that actually requires it. An offline indicator should explain what remains possible. A network outage should not turn a previously available project into a blank screen.

Acceptance requires a cold start, offline edit, application restart and subsequent reconnection trace. These are proposed requirements under EOTG19, not demonstrated functionality.

## 🌀 Synchronisation

Replication can establish agreement about stored values without establishing which value is appropriate for construction. Automerge's documented conflict inspection illustrates the distinction between a deterministically selected property value and retained competing values (EOTS032). Its behaviour must be verified against a pinned version before adoption.

```mermaid
flowchart TD
    R[Common revision] --> A[Offline observation A]
    R --> B[Offline observation B]
    A --> C[Reconcile records]
    B --> C
    C --> D{Semantic conflict?}
    D -->|Yes| E[Retain alternatives and flag dependent approvals]
    E --> F[Practitioner reviews conditions]
    D -->|No| G[Proposed reconciled state]
    F --> I{Resolved for intended use?}
    I -->|Yes| G
    I -->|No| E
    G --> H[Explicit approval where required]
```

A proposed conflict policy must distinguish independent additions, incompatible edits and observations made under different conditions. It must not automatically average competing gauge values or silently choose the most recent device timestamp. A deterministic merge is useful for transporting information; it is not an authority on material behaviour.

Where unresolved differences affect a calculation, the calculation may be shown as conditional but must not be represented as approved construction guidance. Historical approvals remain records of their original context, not automatic permissions for a new revision. An unresolved conflict may be retained indefinitely; resolution of replication state must not force construction approval.

## 🗝️ Selective Disclosure

A local project can be shared without exposing every relationship within it. A public pattern, a private measurement and a link between that measurement and a named practitioner have different disclosure implications. Metadata is information, not a harmless residue of information.

The proposed design separates local access, synchronisation destinations, shared exports and public indexing. Permission to read one record does not imply permission to disclose its relationships. LCREQ09 is inherited as a requirement for metadata indexing without compulsory full-content ingestion; its original register row remains unrecovered.

OWASP threat-modelling guidance supports mapping data flows and trust boundaries (EOTS034). NIST SP 800-111 distinguishes disk, volume and file encryption (EOTS035). Neither establishes security for an unimplemented craft application.

| Scenario | Proposed control | Residual limitation |
|---|---|---|
| Lost device | Protected storage and independent recovery | An unlocked or compromised device may expose data |
| Unauthorised destination | Explicit destination permissions | Previously transmitted copies may remain |
| Metadata leakage | Relationship-level disclosure review | Traffic and file characteristics may reveal information |
| Compromised replica | Isolate replica and review credentials | Cannot guarantee recovery of disclosed information |

A complete threat model must identify assets, actors, trust boundaries, assumptions and testable controls. No encryption implementation or security guarantee is selected here.

## ♻️ Retention And Deletion

Correction history is useful, but retention must not become compulsory. The observation model described in Engineering Our Own Feedback Loops must coexist with authorised deletion and retention decisions. A system may retain a minimal deletion marker where appropriate without retaining the deleted payload; even that marker requires a justified policy.

Active removal, future access revocation and backup expiry are distinct operations. Revocation can constrain subsequent access through controlled services but cannot guarantee deletion of independent third-party copies. Offline replicas may not receive a deletion instruction until reconnection; restoration must account for that limitation. Rejoining replicas should reconcile applicable deletion and permission state before publishing recovered records. Deletion markers themselves may reveal sensitive relationships and must not be retained indefinitely by default.

The ICO's erasure guidance describes beyond-use treatment of backup information in applicable circumstances (EOTS036). This is a design precedent, not a finding that every private craft project falls within a particular legal regime. Applicable duties and exemptions require separate assessment.

A restoration procedure should reconcile applicable deletion decisions before returning recovered information to active use. If the necessary policy state cannot be established, recovery should disclose that uncertainty and isolate affected records rather than silently republish them. The proposed lifecycle policy must be tested under EOTG22.

## 🧰 Backup And Restoration

Synchronisation is not a substitute for backup: an unwanted change can propagate to multiple replicas. A backup is not a substitute for restoration testing either. The useful question is whether the practitioner can recover a meaningful project in a clean environment.

EOTIF12, Export Manifest, retains its inherited proposed fields:

| Field | Purpose |
|---|---|
| `format_version` | Identifies export format |
| `file_hashes` | Integrity references |
| `dependencies` | Required contextual resources |
| `restore_instructions` | Recovery procedure |

RFC 8493 BagIt provides a documented precedent for manifest completeness and checksum verification (EOTS037). It does not by itself protect against an active attacker replacing both files and manifests. CISA recommends isolated encrypted backups and recovery testing (EOTS038).

Four gates must be considered separately: completeness, integrity against trusted references, authenticity of origin and practical usability. Dependency records should identify required versions and whether redistribution is permitted. A restore procedure must treat embedded instructions as data until their execution is separately authorised; a valid manifest is not an execution permission. Missing resources must be disclosed. A private backup and a shared export require separate authorisation; neither is automatically a complete copy of the other.

Restoration must not reissue historical machine commands, send old notifications or repeat external disclosures. Reconstructing a record of an action is not permission to perform it again.

## 🧮 Worked Craft Example

The synthetic EOTF05 scenario begins with revision r0 and a gauge of eight stitches per ten centimetres. Two devices record observations while offline.

| Revision | Parent | Gauge (sts / 10 cm) | Interpretation |
|---|---|---:|---|
| r0 | — | 8 | Original nominal input |
| rA | r0 | 9 | Device A observation |
| rB | r0 | 8.5 | Device B observation |

For a nominal circumference of 75 cm, these values imply 60, 67.5 and 63.75 stitches respectively before construction constraints or rounding. The differences illustrate why synchronisation cannot settle the craft decision. Measurement conditions are unspecified; none of the observations is established as more accurate.

The proposed reconciliation retains both observations and identifies affected calculations. The practitioner may select an applicable observation or retain both with their conditions. Any resulting proposal must identify the selected revision and be reviewed before it becomes an approved construction instruction.

A synthetic restoration test would export authorised project records and dependencies, verify the manifest against trusted references, restore into a clean environment and compare the reconstructed state. A missing dependency, mismatched hash or disallowed field must be reported. A shared export must exclude unauthorised measurements and relationships. A restored history must not trigger external actions.

The three nominal counts have been independently checked using exact rational arithmetic. These are expected outcomes, not an executed test or evidence of garment fit.

## 🔬 Evidence And Acceptance

EOTR010–012 remain SV00/open. EOTF04 and EOTF05 remain specified but unexecuted. The inherited CRVR78–82 requirements concern persistent identification, relationship provenance, accessible conditional metadata, relationship disclosure and compound restoration. Their overlap with local obligations remains unreconciled.

| Gap | Outstanding requirement | Closure gate |
|---|---|---|
| EOTG19 | Offline operation without compulsory account or network | Cold start, edit, restart and reconnect traces |
| EOTG20 | Concurrent semantic conflicts and revision ancestry | Preserve competing observations, flag dependent approvals and record resolution |
| EOTG21 | Device and relationship metadata threat model | Map trust boundaries and test denied disclosures |
| EOTG22 | Revocation, deletion and backup resurrection | Test controlled replicas and restoration against applicable deletion decisions |
| EOTG23 | Manifest authenticity and compound dependency closure | Reject missing dependencies and untrusted or mismatched manifests |
| EOTG24 | Clean environment recovery and side-effect suppression | Restore independently without reissuing external commands |

## 🧿 Documentary Register

The following eight records are inherited from Pass 18, where retrieved excerpts were inspected. They have not been freshly authenticated. EOTS031 belongs to the previously recorded EOTS009 source family.

| ID | Documentary record | Contribution | Limitation |
|---|---|---|---|
| EOTS031 | [Ink & Switch local-first software (2019)](https://www.inkandswitch.com/local-first/) | Seven ideals; CRDT prototypes and history retention challenges | Inherited EOTS009 source family; not independent corroboration; prototypes not craft validation |
| EOTS032 | [Automerge conflicts](https://automerge.org/docs/reference/documents/conflicts/) | Deterministic default selection and inspectable competing values | No library execution or version pinning |
| EOTS033 | [Git merge-base](https://git-scm.com/docs/git-merge-base) | Common ancestry can have multiple best bases | Text versioning analogy only |
| EOTS034 | [OWASP threat modeling](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html) | Data flows and trust boundaries | No project-specific threat model completed |
| EOTS035 | [NIST SP 800-111 (2007)](https://csrc.nist.gov/pubs/sp/800/111/final) | Disk, volume and file encryption distinctions | Foundational guidance; not current product assurance |
| EOTS036 | [ICO right to erasure](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/individual-rights/right-to-erasure/?q=withdraw+consent) | Applicable erasure requests and backup beyond-use handling | Applicability and exemptions require separate analysis |
| EOTS037 | [RFC 8493 BagIt (2018)](https://www.rfc-editor.org/info/rfc8493/) | Manifest completeness and checksum verification; not active attack protection | No packaging conformance or authenticity test |
| EOTS038 | [CISA StopRansomware Guide](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf#page=5) | Offline encrypted backups and recovery testing | No recovery performed |

## 🌌 Constellations
🛠️ 🧶 🌀 🗝️ — Local operation, retained context and practitioner-directed recovery.

---

## ✨ Stardust
local first software, craft infrastructure, offline operation, synchronisation, revision ancestry, selective disclosure, backup restoration, digital charkha

---

## 🏮 Footer

*Local First Craft Software* is a living node of the **Polaris Protocol**. It specifies proposed persistence, synchronisation and restoration requirements for practitioner-directed computational craft.

> 📡 Cross-references:
>
> - [Computational DIY](./🛠️_computational_diy.md) — *shared architecture*
> - [Engineering Our Own Feedback Loops](./🌀_engineering_our_own_feedback_loops.md) — *observations and corrections*
> - [Open Source Craft Infrastructure](./🐧_open_source_craft_infrastructure.md) — *interoperability and portable formats*
> - [Accessible Computational Craft](./♿_accessible_computational_craft.md) — *accessible records and recovery*
>
> 🏮 Return To:
>
> - [Engineering Our Own Tools](./README.md) — *1up*
> - [Stashing Context](../README.md) — *2up*
> - [In The Moment](../../README.md) — *3up*
> - [Polaris Protocol — Root](../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
