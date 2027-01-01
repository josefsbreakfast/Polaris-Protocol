# 🛠️ Directory Building Toolkit
**First created:** Unverified | **Last updated:** 2027-01-01  
*Portable, accessible and independently recoverable community discovery infrastructure.*

---

## 🛰️ Orientation

A directory is a maintained service, not merely a collection of links. This node translates the preceding manuscripts into proportionate implementation procedures for independent community discovery, from a small static directory to distributed stewardship.

---

## ✨ Key Features

- Defines portable record contracts and bounded contribution workflows.
- Separates editorial validation from evidential verification.
- Proposes accessible deployment, migration and independent restoration.
- Preserves permission boundaries through publication and succession.

---

## 🧿 Analysis

The twelve parts and eight supplementary registers below are conceptual proposals. The E1–E5 evidential distinctions and RI05 research holds remain operative. Worked applications are hypothetical; 36 documentary routes remain SV00, 72 verification obligations remain open and 24 infrastructure requirements remain untested. Historical roadmap allocation and original creation date remain unverified. Legal questions require jurisdiction-specific assessment.

<!-- RC11-A: 2027-01-01; conceptual drafting; no external verification. -->

## 🧿 Part I — Minimum Viable Directory

### 01. Define The Service Boundary

Begin with a written service charter naming the intended audience, resource types and exclusions. A directory of local repair workshops need not collect their customer lists or replicate their manuals. Specify whether the service offers references, hosted objects or both, and name the person responsible for changing that boundary. A useful first release can be a static page maintained by one editor with a documented successor. Expansion should follow demonstrated needs rather than the availability of additional collection mechanisms.

### 02. Choose A Small Initial Collection

Select a bounded set of resources that represents the actual variety of the intended collection. Include a discontinued resource, a multilingual entry and an item with restricted access if these occur in the community. Record why each item was selected. A pilot should expose awkward cases rather than merely showcase easily indexed material. Do not describe the pilot as representative of an entire craft or region without evidence.

### 03. Separate References From Copies

Store a title, canonical location and concise description before considering acquisition of the resource itself. A reference to a knitting pattern is not a preservation copy of its instructions. If the directory hosts an authorised copy, give that representation a distinct identifier and record its permission basis. This permits an editor to remove a hosted copy while retaining a legitimate reference where appropriate. The distinction also reduces storage and maintenance requirements.

### 04. Select A Proportionate Stack

A Markdown directory with a structured data file may suffice for a small collection. A database becomes useful when concurrent editing, complex queries or transaction requirements justify it. Document the reasons for each dependency, including the cost of replacing it. Avoid requiring a proprietary account merely to read or export public records. The initial stack should be understandable to the people expected to maintain it.

### 05. Establish A Local Working Copy

Keep an editable local representation of the directory and a documented method for generating its public presentation. A maintainer should be able to inspect and correct records without relying on a remote dashboard. Local copies containing restricted material require separate protection and should not be included in public builds. The working copy is not itself proof of a functioning backup; restoration must be exercised in a later acceptance test.

### 06. Define A Release Threshold

Before publication, inspect every pilot record for required fields, broken references, misleading descriptions and unintended disclosures. Record unresolved issues and decide whether they prevent release. A directory may launch with limited coverage if that limitation is visible. It should not launch with a known exposure of restricted information. The threshold should be agreed before the review so that pressure to publish does not silently redefine acceptable quality.

## 🫆 Part II — Portable Schemas And Resource Identity

### 07. Specify The Record Contract

Define required fields such as identifier, title, resource type, location, provenance and review status. Optional fields should have an explicit purpose. Distinguish an absent value from an unknown value and from information deliberately withheld. A schema should validate the shape of records without pretending to validate the truth of their contents. Publish the schema alongside a small synthetic example that can be used without disclosing contributor information.

### 08. Assign Stable Local Identifiers

Use identifiers that do not depend on a mutable title, language or hosting provider. A changed URL should ordinarily update a location field rather than create a new intellectual resource. Conversely, two different editions may require distinct records linked by an edition relationship. Document the allocation rule and collision handling. Never use a private account identifier as a public resource identifier simply because it is convenient.

### 09. Represent Multiple Locations

A resource may be available through an original domain, a successor site or an authorised mirror. Store locations as separate assertions with their own status and provenance. Do not label a mirror authorised solely because its content resembles the original. A failed link check should affect the location status, not automatically invalidate the resource record. This permits discovery to continue while editorial review resolves changes.

### 10. Model Relationships Explicitly

Use typed relationships for translations, editions, adaptations and related resources. A translation is not necessarily an equivalent edition, and a related technique is not necessarily a derivative work. Preserve the source of the relationship assertion and allow disagreement to remain visible. Avoid merging records merely because their titles or descriptions match. A relationship vocabulary should be small enough for contributors to apply consistently.

### 11. Preserve Field-Level Provenance

Where descriptions combine information from a maker, an editor and a public catalogue, identify the origin of material assertions. A single record-level attribution may obscure who supplied a disputed claim. Record dates and review status where they matter to interpretation. Public provenance should not expose private submission correspondence. Maintain the distinction between evidence of intellectual contribution, collection, authorisation, utilisation and benefit, E1–E5.

### 12. Version The Schema

Assign a schema version to each export and document changes to required fields, vocabulary and semantics. Test migrations against records containing missing or withheld values. Retain a protected pre-migration copy where permitted and record any lossy transformations. A successful parser run is not evidence that meaning has survived. Compare selected records before and after migration, including their permission and provenance fields.

## 🌱 Part III — Submission And Contribution Workflows

### 13. Provide A Minimal Submission Route

Offer a submission route that asks only for information needed to assess the resource. A public form can accept a URL, title and reason for inclusion without demanding a personal profile. Provide an alternative for people unable to use the form. Explain which fields may become public and which are retained for correspondence. Avoid treating submission as agreement to unrelated research or marketing.

### 14. Distinguish Contributor Roles

A submitter may be a maker, reader, translator or curator. Record the role relevant to the submission without assuming that the submitter owns the resource. A person recommending a pattern cannot ordinarily grant permissions on behalf of its author. The review workflow should distinguish the authority to suggest a record from the authority to approve acquisition or publication of additional material.

### 15. Stage Submissions Privately

Place incoming records in a review queue rather than immediately incorporating them into the public index. Restrict access to correspondence and attachments to the people who need them. Define a retention period for rejected or abandoned submissions. A staging area should not be publicly searchable or included in a static site build. Record the decision outcome without retaining unnecessary personal information.

### 16. Make Contribution Terms Specific

Explain whether a submitted description will be edited, attributed, translated or exported. Where contributors supply original prose or media, establish the terms applicable to those materials separately from the linked resource. Offer a way to decline optional uses. A contribution agreement should not silently convert a small act of indexing into an unrestricted grant over unrelated work.

### 17. Support Assisted Contribution

Allow a steward to enter a record on behalf of a contributor who cannot access the standard interface. Preserve the distinction between the source of information and the person operating the system. Where practical, return the proposed public record for confirmation. Assistance should reduce barriers without requiring the contributor to surrender control of their identity or future participation.

### 18. Acknowledge And Close The Loop

Give contributors a reference for their submission and explain the likely review process. Communicate acceptance, requests for clarification or rejection in accessible language. Where a submission is declined, distinguish scope decisions from allegations about quality or authenticity. Record outstanding actions so that a change of maintainer does not erase the contribution. Recognition should be proportionate and respect preferences for anonymity.

## 🧮 Part IV — Editorial Review And Correction

### 19. Use A Review Checklist

Review identity, location, description, scope, provenance and permissions before publishing. A reviewer should be able to mark a field uncertain rather than invent a value to satisfy validation. Distinguish automated checks from editorial judgement. For a resource that requires physical testing, record that requirement instead of assigning a verification status based on a successful download.

### 20. Separate Verification Dimensions

A reachable website, a confirmed author and a reproducible technique are different findings. Maintain separate review fields for each relevant dimension. The SV00–SV06 research scale should not be advanced merely because a directory record passes schema validation. Record the observation, its date and its limits. This prevents a general badge from obscuring the actual basis of confidence.

### 21. Handle Duplicate Candidates

Flag possible duplicates using identifiers, URLs or normalised titles, but require review before merging. Different makers may use the same title, and a single maker may publish distinct editions. Preserve former identifiers as redirects where appropriate. Keep a record of merge decisions and provide a means of reversing erroneous merges. Similarity is a candidate signal rather than a determination of identity.

### 22. Provide A Correction Channel

Publish a clear route for reporting factual errors, broken links, misattribution and inappropriate disclosures. Give urgent exposure reports a separate handling route from ordinary editorial improvements. A correction request should not require the reporter to create a public account. Document the disposition and update affected exports or caches under the project’s control. Avoid promising removal from systems the project does not control.

### 23. Record Editorial Disagreement

Where a classification or attribution is contested, preserve the competing supported interpretations and identify what would resolve the disagreement. Do not use the directory’s authority to settle questions beyond its evidence. A temporary neutral description may be preferable to an unsupported definitive claim. Restrict sensitive supporting material where necessary while keeping the public status intelligible.

### 24. Publish Meaningful Change Histories

Maintain a change history that identifies substantive corrections, changed locations and altered access conditions. Routine formatting changes need not receive the same prominence. Do not publish withdrawn private information through a diff or historical snapshot. A public change log can describe the category of correction without reproducing the removed material. Preserve restricted audit evidence only under an appropriate retention arrangement.

## 🧶 Part V — Accessible And Multilingual Discovery

### 25. Design For Ordinary Reading

Use semantic headings, descriptive link text and a predictable reading order. A directory should remain useful when images, scripts or decorative elements fail. Test navigation with keyboard controls and representative assistive technologies rather than assuming that a visually simple page is accessible. Provide a plain text or equivalent low-complexity representation where feasible. Record the limits of testing.

### 26. Preserve Original Language

Store original titles and terminology with language information, alongside translations where available. Do not replace a minority-language title with an English approximation as the sole identifier. A translated description should identify its status and reviewer. Where a term has no direct equivalent, retain the original and provide an explanation. The directory should support discovery without requiring linguistic assimilation.

### 27. Support Multiple Search Routes

Offer browsing by subject, resource type and language as well as text search where practical. Search should accommodate relevant spelling variants and diacritics without silently altering displayed names. A user should be able to recover from an unsuccessful query through visible categories or suggestions. Test these routes with actual representative tasks rather than counting indexed fields alone.

### 28. Describe Material Requirements

For practical resources, include relevant prerequisites such as tools, materials, skill level or access conditions when supported by the source. Distinguish author-supplied requirements from editorial estimates. A free pattern may still require expensive materials or specialist equipment. Making those constraints discoverable supports informed choice without implying that the directory has physically tested every resource.

### 29. Minimise Connectivity Demands

Keep core directory pages small and avoid mandatory video or heavy client-side processing for basic navigation. Offer downloadable public records for offline use where permissions permit. Separate optional rich media from essential descriptions. Test the directory on a constrained connection and an older device. A successful test on a maintainer’s workstation does not establish usability for every participant.

### 30. Evaluate Discovery With Participants

Invite voluntary participants to attempt defined retrieval tasks using their preferred language and access method. Record failures, ambiguous labels and missing routes without collecting unnecessary behavioural telemetry. Compensate or recognise testing labour where appropriate. Distinguish observed task outcomes from general claims about accessibility. Use findings to revise the directory and retain unresolved limitations in the acceptance register.

## 🗝️ Part VI — Permissions And Security Boundaries

### 31. Define Public And Restricted Fields

Classify fields according to their intended audience before implementing publication. Public exports should be generated from an explicit allowlist rather than by removing a few known sensitive fields. Review nested objects, attachments and build logs for unintended disclosure. Keep correspondence and internal review notes separate from public records. Test with synthetic restricted values to confirm that they do not appear in generated artefacts.

### 32. Record Operation-Specific Authority

Distinguish authority to list, copy, transform, redistribute and use a resource for other purposes. A directory entry should not imply permission for every technically possible operation. Record the scope and source of any grant, including relevant expiry or withdrawal conditions. Where authority is uncertain, limit the operation and seek clarification. Legal assessment remains distinct from the project’s ethical commitments.

### 33. Limit Administrative Privileges

Assign editing, review, deployment and access-management permissions according to operational need. A volunteer correcting links need not control the hosting account or access private correspondence. Document how privileges are granted, reviewed and revoked. Provide a recovery route that does not depend on a single person’s credentials. The proposed separation should be tested against the actual platform capabilities.

### 34. Protect The Submission Surface

Treat submitted URLs, markup and attachments as untrusted input. Render descriptions safely and avoid automatically executing submitted code or retrieving arbitrary internal network addresses. Apply proportionate limits to uploads and review unexpected file types. Keep the submission service separate from deployment credentials where feasible. Security controls should be documented and tested rather than inferred from the choice of framework.

### 35. Plan For Withdrawal And Exposure

Define who can temporarily suppress a record, how a withdrawal request is assessed and how affected public artefacts are regenerated. Include caches, mirrors and backup restoration in the operational plan. Do not promise universal erasure of copies beyond the project’s control. Preserve only the evidence necessary for accountable handling under applicable obligations. A correction should not require the contributor to repeat sensitive details publicly.

### 36. Document The Threat And Trust Model

Identify the assets, actors and plausible failure conditions relevant to the directory. Distinguish accidental disclosure, account compromise, malicious submissions and ordinary editorial disagreement. Record which protections are implemented, which are proposed and which depend on external providers. A threat model is a planning instrument, not evidence that a particular attack has occurred. Revisit it when the service boundary or hosting arrangements change.

<!-- RC11-B: 2027-01-01; conceptual drafting; no external verification. -->

## 🧿 Part VII — Deployment And Hosting Infrastructure

### 37. Separate Source And Published Output

Maintain a source directory containing editable records, templates and build instructions. Generate public output into a separate directory using an explicit allowlist of fields. A publication job should never simply copy the entire working tree to a web server. Inspect the generated artefact for private correspondence, draft records and configuration secrets before deployment. Keep the release identifier associated with the source revision so that corrections can be traced to their origin.

### 38. Document The Build Environment

Record the runtime, dependency versions and commands needed to produce the public directory. Include a minimal example that can be built without production credentials. Where dependencies cannot be reproduced exactly, document the substitution and its consequences. A successful build on the original maintainer's computer does not demonstrate portability. The intended test is a build by another authorised maintainer in a clean environment.

### 39. Establish Domain Continuity

Record who controls the domain registration, renewal arrangements and authoritative DNS configuration. Keep recovery information in a restricted stewardship record rather than the public repository. Establish a procedure for transferring control when a maintainer leaves. A community should be able to move its directory to another host without surrendering its established public address, subject to the applicable registration arrangements.

### 40. Minimise Hosting Dependencies

Prefer a static publication where the service does not require server-side transactions. Introduce dynamic components only for identified functions, such as moderated submissions or authenticated access. Document the consequences of losing each component. A public directory should retain a useful read-only mode when its submission service is unavailable. This reduces the extent to which an outage can interrupt discovery.

### 41. Establish A Release Procedure

Build a candidate release, validate its records and inspect its public pages before switching the live version. Keep the preceding approved release available for rollback under the applicable retention rules. Rollback must not reintroduce information withdrawn since that release. Record the release date, responsible editor and outstanding limitations. A release manifest should identify the artefacts actually deployed rather than merely those intended for deployment.

### 42. Publish A Service Status Record

Provide a concise statement of coverage, update frequency and known service limitations. Distinguish a temporarily unavailable search function from a discontinued directory. Publish an alternative route to the catalogue where feasible, such as a downloadable public index. Avoid collecting visitor identifiers merely to measure availability. Service monitoring should answer an operational question without unnecessarily expanding the collection boundary.

## 🫆 Part VIII — Interoperability And Data Exchange

### 43. Define The Public Export Contract

Specify which fields can be exported, their types and the meaning of missing values. Include schema version and generation date. An export is a representation of approved public records, not a dump of the editorial database. Test that restricted fields cannot appear through nested objects or optional extensions. Document the intended uses and applicable permissions separately from the technical format.

### 44. Preserve Identifiers During Migration

Carry stable resource identifiers into the receiving system and maintain an explicit mapping where its identifier scheme differs. Do not treat a new database key as evidence of a new intellectual resource. Preserve edition and translation relationships alongside location history. Check that a migrated record can still be associated with its original provenance assertions and correction history.

### 45. Map Vocabularies Without Erasing Differences

Maintain mappings between local terms and external classification schemes. Distinguish exact equivalence from broader, narrower and merely related concepts. Retain the original language and locally preferred term even when an external vocabulary lacks an equivalent. A mapping should identify its author and review status. Unresolved mappings may remain unresolved rather than being forced into an inaccurate category.

### 46. Validate Incoming Records In Staging

Import external records into a staging area isolated from public output. Check schema compatibility, provenance, duplicate candidates and permission scope before accepting them. Reject or quarantine unexpected executable content and unsafe markup. A technically valid record may still contain an unsupported attribution or an impermissible disclosure. Editorial approval remains a separate operation from parsing.

### 47. Exchange Corrections And Withdrawals

Provide a mechanism for communicating corrections to authorised recipients of earlier exports. Use stable identifiers and version information to identify affected records. Where a withdrawal notice itself would disclose restricted information, transmit only the minimum necessary instruction through an appropriate channel. Record acknowledgements without claiming that every downstream copy has been removed. The limits of propagation should remain explicit.

### 48. Distinguish Export From Reuse Authority

A downloadable file demonstrates technical availability, not unrestricted permission to transform or redistribute every included object. Attach operation-specific rights information where available and identify unresolved permissions. Preserve the distinction between intellectual contribution, collection, authorisation, utilisation and benefit. The receiving project must assess its own proposed operations rather than inherit an assumed blanket permission from the existence of an export.

## 🧿 Part IX — Maintenance And Stewardship

### 49. Establish A Maintenance Queue

Classify incoming issues by urgency and type: disclosure risk, incorrect attribution, broken location, accessibility defect or routine improvement. Assign an owner and record the next action. A queue should expose overdue work without publishing sensitive complaint details. Prioritise harm and loss of access over cosmetic expansion. A small project may use a local issue register rather than a dedicated ticketing platform.

### 50. Schedule Proportionate Link Checks

Check public locations at intervals appropriate to their volatility and the capacity of the project. Limit automated requests and respect service constraints. Record the observed response and date rather than inferring permanent disappearance from one failure. Refer ambiguous results to editorial review. A link checker should not automatically acquire or preserve the contents of a referenced site.

### 51. Review Dependencies And Costs

Maintain an inventory of hosting, domain, storage and software dependencies, with renewal dates and replacement options. Record recurring costs separately from donated labour. Review whether a dependency remains necessary before renewing it. A free service may still impose migration costs or operational constraints. The maintenance budget should include time for documentation and recovery exercises rather than only visible publication activity.

### 52. Protect Editorial Correspondence

Keep private submissions and complaint records outside the public build tree. Restrict access according to the purpose for which the correspondence was received. Establish retention and disposal rules, subject to applicable obligations. A public correction can identify the changed assertion without reproducing a complainant's private message. Review access when editors change roles or leave the project.

### 53. Recognise Maintenance Contributions

Offer contributors a choice of public acknowledgement, pseudonymous credit or no public attribution. Record maintenance, translation and accessibility work alongside new entries where contributors agree. Do not make recognition conditional on disclosing personal identities. A project should distinguish the labour of indexing a resource from authorship of the resource itself. Recognition must not become a mechanism for compulsory participation.

### 54. Maintain A Succession Record

Document responsibilities, access recovery procedures, outstanding issues and the location of approved backups. Keep sensitive recovery material separately protected. Identify which responsibilities can be transferred and which require renewed authority. A successor should be able to understand the service without reconstructing years of private correspondence. Review the record after significant infrastructure or governance changes.

## 🫆 Part X — Acceptance Testing And Independent Restoration

### 55. Test A Clean Build

Give an authorised tester the documented source package and build instructions, without access to the original maintainer's workstation. Record whether the public directory can be generated and whether the resulting records match the approved release. Investigate unexplained differences rather than silently accepting them. Record environmental prerequisites and any manual steps omitted from the instructions. The result is evidence of a particular test, not a guarantee of universal reproducibility.

### 56. Test Search With Representative Tasks

Construct queries covering known resources, ambiguous titles, alternative spellings, translations and discontinued locations. Record expected acceptable results before testing. Include tasks where the correct response is that no verified resource is known. Evaluate whether results communicate uncertainty and access restrictions. Search quality should be assessed against the directory's stated audience and scope rather than an arbitrary volume of returned records.

### 57. Test Accessibility Across Interfaces

Exercise keyboard navigation, text enlargement, screen-reader reading order and language identification on representative pages. Check that essential information is available without relying on colour or pointer interaction. Include a plain-text or otherwise accessible route to core records where feasible. Document the actual environments tested. Automated checks can identify defects but cannot establish that every user can complete every task.

### 58. Test Permission Boundaries

Use synthetic restricted records to test public builds, exports, search indexes and error responses. Verify that prohibited fields are absent rather than merely hidden visually. Test role changes and revoked access using authorised test accounts. Record failures and block release where they expose protected information. These exercises establish evidence about tested paths only; untested interfaces remain outside the acceptance claim.

### 59. Exercise Independent Restoration

Restore an approved backup into an isolated environment using the documented recovery procedure. Check record counts, identifiers, relationships and current withdrawal instructions before allowing publication. Measure the time and resources required, including access to necessary keys. A checksum can demonstrate byte integrity but cannot establish that a restored service is usable. Record both the technical restoration and the editorial review outcome.

### 60. Record Acceptance Decisions

Maintain a release-specific acceptance record listing tests, expected results, observations, unresolved defects and the responsible decision-maker. Distinguish passed, failed, untested and inapplicable requirements. Do not convert an untested requirement into a pass because a release deadline has arrived. Where a limited release is approved, state its restrictions and review date. Preserve the record alongside the release manifest.

## 🧿 Part XI — Failure Modes And Counterexamples

### 61. The Export That Cannot Be Reused

Consider a hypothetical directory offering a CSV export whose relationships depend on undocumented internal identifiers. Although the file can be opened, a successor cannot reconstruct the catalogue accurately. The failure concerns semantic portability rather than file availability. A corrective design would supply relationship definitions, identifier mappings and a synthetic import example. Acceptance would require reconstruction in a separate environment.

### 62. The Public Build That Leaks Drafts

A hypothetical static site generator publishes every file under its source directory, including unpublished submissions. The absence of an obvious navigation link does not prevent retrieval of those files. Corrective action requires an explicit publication boundary and inspection of the generated output. Any actual incident would require assessment of exposure and appropriate response. The example does not establish that a particular platform has this defect.

### 63. The Translation That Replaces Its Source

A directory replaces original-language titles with machine-translated equivalents to simplify search. Distinct resources become difficult to distinguish and local terminology disappears. The corrective design retains original titles, labels translations and records their provenance. Search may use both representations without treating them as identical assertions. Evaluation should include queries by speakers of the relevant languages.

### 64. The Backup That Reverses Withdrawal

An older backup contains a hosted copy removed under an approved withdrawal decision. Restoring it directly to production republishes the copy. A restoration procedure must therefore reconcile the backup with current permission and withdrawal records before release. Where retention itself is restricted, the backup policy also requires review. The example distinguishes restoration capability from authority to republish restored material.

### 65. The Volunteer Bottleneck

A hypothetical directory depends on one volunteer for domain renewal, moderation and deployment. The project may appear healthy while that person remains available, yet no successor can operate it. Distribute documented responsibilities and establish an agreed reduced-service mode. Do not respond to the bottleneck by demanding unlimited availability from the volunteer. A succession exercise should test whether the reduced service can continue without them.

### 66. The Growth Metric That Distorts Coverage

A project rewards contributors according to the number of new records submitted. Duplicate entries and superficial descriptions increase while corrections and accessibility work receive little attention. Replace the single volume target with measures tied to retrieval usefulness, accuracy and maintenance capacity. Review whether the measures themselves encourage undesirable behaviour. No metric should be treated as a substitute for editorial judgement.

## 🫆 Part XII — Sustainable Deployment And Succession

### 67. Establish A Minimum Service Mode

Define the smallest useful service that can remain available during funding or staffing shortages. This may consist of an approved static catalogue and a notice explaining that new submissions are paused. Preserve correction and urgent withdrawal routes wherever feasible. A reduced service should not pretend to provide normal review coverage. Document the conditions for returning to full operation.

### 68. Plan For Independent Forks

Provide an authorised public source package and documentation sufficient for another group to establish its own directory. Identify which records or representations cannot be carried over without additional permission. A fork should use its own governance and service identity rather than imply endorsement by the original project. Preserve provenance and distinguish subsequent editorial changes from inherited assertions.

### 69. Review The Distribution Of Benefits

Periodically examine who performs indexing and maintenance, who controls infrastructure and who benefits from its operation. Distinguish documented contributions from inferred utilisation and benefit. Consider whether funding arrangements support the people maintaining the resource. Do not infer exploitation solely from a disparity in visibility. Where evidence is missing, record the question for investigation rather than present a conclusion.

### 70. Maintain A Bounded Improvement Programme

Allocate improvements according to demonstrated service needs, available labour and unresolved acceptance failures. Separate essential maintenance from experimental features. Each experiment should have a stated objective, an evaluation method and a stopping condition. Avoid making a new platform or automated classifier a prerequisite for routine corrections. Preserve the ability to return to the simpler service when an experiment does not justify its costs.

### 71. Prepare Responsible Closure

If continuation becomes impracticable, identify which public records may be transferred, which hosted objects require renewed permission and which restricted records must be retained or disposed of under applicable obligations. Notify affected contributors through agreed channels. Preserve an appropriate public notice and redirect where possible. Closure is a governance decision, not merely the expiration of a hosting account.

### 72. Define The Toolkit's Completion Boundary

The toolkit provides proposed procedures and acceptance criteria, not a deployed or independently certified service. A community may adopt a subset appropriate to its needs and document the resulting limitations. Completion of a directory build should be evidenced by its own release and test records. The objective is durable independent productive capacity, with proportionate infrastructure and accountable stewardship, rather than perpetual expansion of the index.

---

## 🛠️ Supplementary Apparatus — Directory Building Toolkit

2027-01-01. Proposed instruments and synthetic examples; no external verification or implementation testing.

## 🧰 Analytical Instruments

### DBT01 — Service Charter

Name audience, exclusions, accountable editor and review date; reject collection outside the charter.

### DBT02 — Pilot Selection

Include multilingual, discontinued and restricted references; record selection rationale.

### DBT03 — Representation Ledger

Assign separate identifiers to references and hosted copies; record authority for each operation.

### DBT04 — Dependency Register

Record version, purpose, replacement cost and offline fallback for each dependency.

### DBT05 — Field Contract

Specify type, required status, visibility and provenance for each field.

### DBT06 — Identifier Ledger

Reserve identifiers after withdrawal; never silently recycle them.

### DBT07 — Location Map

Distinguish canonical, mirror and historical locations with review dates.

### DBT08 — Submission Receipt

Record submission identifier, requested operation and disposition without publishing correspondence.

### DBT09 — Role Matrix

Separate submission, review, release and administrative privileges.

### DBT10 — Review Worksheet

Record factual, accessibility, permission and technical checks independently.

### DBT11 — Correction Ticket

Record disputed field, supporting material, decision and notification route.

### DBT12 — Language Card

Preserve source title and language; identify translator and translation status.

### DBT13 — Access Profile

Record keyboard, text-only, bandwidth and assistive technology test conditions.

### DBT14 — Permission Matrix

Distinguish indexing, copying, redistribution and transformation; deny unspecified operations by default in the toolkit.

### DBT15 — Build Allowlist

List public fields explicitly; exclude drafts, credentials and private correspondence.

### DBT16 — Release Manifest

Record source revision, output digest, approval and rollback restrictions.

### DBT17 — Migration Map

Map old identifiers and vocabulary terms to new values with loss notes.

### DBT18 — Maintenance Queue

Prioritise exposure and withdrawal before cosmetic defects.

### DBT19 — Succession Packet

Record roles, domain renewal, recovery procedures and restricted credential custody.

### DBT20 — Restoration Log

Record clean environment, backup revision, withdrawal replay and retrieval results.

### DBT21 — Benefit Review

Record who gains discovery, recognition and revenue; distinguish observations from assumptions.

### DBT22 — Closure Checklist

Notify contributors, resolve restricted records and preserve authorised public references.

## 🧿 Conceptual Models

### DBT-M01 — Publication Boundary

Submission → restricted staging → review → allowlisted export → public release. No direct staging-to-public route.

### DBT-M02 — Identity And Representation

One resource may have several locations and representations; each copy has its own authority record.

### DBT-M03 — Evidence Separation

E1 contribution, E2 collection, E3 authorisation, E4 utilisation and E5 benefit require distinct evidence.

### DBT-M04 — Correction Loop

Report → triage → decision → release → downstream notification → closure receipt.

### DBT-M05 — Restoration Gate

Recover source → replay withdrawals → build → inspect → approve; failure prevents public deployment.

### DBT-M06 — Succession Model

Primary steward → documented deputy → independent recovery exercise → accountable transfer.

## 🧶 Worked Applications

### DBT-W01 — Knitting Pattern Index

Hypothetical application: Publish a reference and original title, not the pattern PDF. Record the decision and inspect the resulting public output before acceptance.

### DBT-W02 — Repair Café Directory

Hypothetical application: Publish venue contact details supplied for listing, not attendee records. Record the decision and inspect the resulting public output before acceptance.

### DBT-W03 — Irish-Language Catalogue

Hypothetical application: Retain Irish title and add a separately attributed English search alias. Record the decision and inspect the resulting public output before acceptance.

### DBT-W04 — Discontinued Loom Manual

Hypothetical application: Mark the reference unavailable; do not substitute an unauthorised scan. Record the decision and inspect the resulting public output before acceptance.

### DBT-W05 — Community Garden

Hypothetical application: Offer a low-bandwidth list with seasonal review dates. Record the decision and inspect the resulting public output before acceptance.

### DBT-W06 — Accessible Workshop

Hypothetical application: Record reported step-free access separately from an inspected finding. Record the decision and inspect the resulting public output before acceptance.

### DBT-W07 — Volunteer Submission

Hypothetical application: Issue a private receipt and stage the record until review. Record the decision and inspect the resulting public output before acceptance.

### DBT-W08 — Domain Transfer

Hypothetical application: Export DNS settings and test a replacement host before changing delegation. Record the decision and inspect the resulting public output before acceptance.

### DBT-W09 — Vocabulary Migration

Hypothetical application: Map two local terms without collapsing their distinct meanings. Record the decision and inspect the resulting public output before acceptance.

### DBT-W10 — Withdrawal During Restore

Hypothetical application: Replay the withdrawal ledger before generating public pages. Record the decision and inspect the resulting public output before acceptance.

### DBT-W11 — Independent Fork

Hypothetical application: Export authorised records and schema without private correspondence. Record the decision and inspect the resulting public output before acceptance.

### DBT-W12 — Reduced Service

Hypothetical application: Disable submissions during staff shortage while retaining approved read-only pages. Record the decision and inspect the resulting public output before acceptance.

## 🔥 Counterexamples

### DBT-C01 — Public Working Tree

Hypothetical failure: A deployment exposes draft submissions; require an explicit output allowlist.

### DBT-C02 — Unusable Export

Hypothetical failure: A proprietary dump lacks schema documentation; require an independent import.

### DBT-C03 — Recycled Identifier

Hypothetical failure: An old link resolves to a different resource; reserve retired identifiers.

### DBT-C04 — Translation Replacement

Hypothetical failure: An alias overwrites the source title; retain both fields.

### DBT-C05 — Permission Inheritance

Hypothetical failure: A listing is treated as copying authority; require separate operation records.

### DBT-C06 — Silent Correction

Hypothetical failure: An editor changes a disputed claim without a receipt; retain decision history.

### DBT-C07 — Automated Verification

Hypothetical failure: A successful HTTP response is treated as factual accuracy; separate checks.

### DBT-C08 — Backup Resurrection

Hypothetical failure: A withdrawn record returns after rollback; replay withdrawal state.

### DBT-C09 — Single Administrator

Hypothetical failure: A departing volunteer controls DNS and builds; exercise succession.

### DBT-C10 — Growth Target

Hypothetical failure: Easy-to-index resources crowd out others; review coverage limitations.

### DBT-C11 — Inaccessible Search

Hypothetical failure: A keyboard user cannot reach results; test representative tasks.

### DBT-C12 — Unfunded Closure

Hypothetical failure: Hosting expires before export; plan closure and renewal responsibilities.

## 🛠️ Machine-Readable Templates

### DBT-T01 — Service Template

Synthetic example; not a production configuration.

```yaml
audience: null
scope: []
exclusions: []
steward_role: null
```

### DBT-T02 — Resource Template

Synthetic example; not a production configuration.

```yaml
id: example-001
title: null
language: null
locations: []
review_status: pending
```

### DBT-T03 — Representation Template

Synthetic example; not a production configuration.

```yaml
resource_id: example-001
copy_id: null
authority_ref: null
```

### DBT-T04 — Permission Template

Synthetic example; not a production configuration.

```yaml
operation: redistribution
decision: unassessed
authority_ref: null
review_date: null
```

### DBT-T05 — Submission Template

Synthetic example; not a production configuration.

```yaml
receipt_id: null
visibility: restricted
status: staged
```

### DBT-T06 — Review Template

Synthetic example; not a production configuration.

```yaml
record_id: null
technical: pending
factual: pending
permission: pending
```

### DBT-T07 — Correction Template

Synthetic example; not a production configuration.

```yaml
ticket_id: null
field: null
decision: pending
notification: pending
```

### DBT-T08 — Release Template

Synthetic example; not a production configuration.

```yaml
revision: null
public_fields:
- id
- title
digest: null
approved: false
```

### DBT-T09 — Dependency Template

Synthetic example; not a production configuration.

```yaml
name: null
version: null
fallback: null
```

### DBT-T10 — Migration Template

Synthetic example; not a production configuration.

```yaml
old_id: null
new_id: null
loss_notes: []
```

### DBT-T11 — Withdrawal Template

Synthetic example; not a production configuration.

```yaml
record_id: null
effective_date: null
public_action: pending
```

### DBT-T12 — Restoration Template

Synthetic example; not a production configuration.

```yaml
revision: null
withdrawals_replayed: false
public_inspection: pending
```

### DBT-T13 — Acceptance Template

Synthetic example; not a production configuration.

```yaml
test_id: null
expected: null
observed: null
status: untested
```

### DBT-T14 — Succession Template

Synthetic example; not a production configuration.

```yaml
role: null
deputy_role: null
recovery_exercise: pending
```

## 📙 Candidate Documentary Routes

### DBT-S01 — Dublin Core metadata terms

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S02 — W3C SKOS

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S03 — W3C RDF

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S04 — W3C SHACL

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S05 — JSON Schema

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S06 — YAML specification

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S07 — RFC 4180 CSV

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S08 — RFC 8259 JSON

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S09 — RFC 3986 URI

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S10 — RFC 5646 language tags

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S11 — Unicode normalisation

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S12 — W3C WCAG 2.2

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S13 — WAI accessibility evaluation guidance

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S14 — HTML living standard

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S15 — HTTP semantics RFC 9110

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S16 — Robots exclusion RFC 9309

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S17 — Sitemaps protocol

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S18 — Schema.org vocabulary

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S19 — DCAT vocabulary

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S20 — Data on the Web Best Practices

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S21 — PROV-O

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S22 — PREMIS data dictionary

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S23 — BagIt RFC 8493

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S24 — OCFL specification

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S25 — OAIS reference model

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S26 — NIST secure software development framework

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S27 — OWASP ASVS

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S28 — OWASP input validation guidance

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S29 — Git documentation

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S30 — ICANN domain transfer policy

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S31 — DNS standards RFC 1034/1035

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S32 — UK GDPR

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S33 — Data Protection Act 2018

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S34 — Copyright Designs and Patents Act 1988

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S35 — Creative Commons licence documentation

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

### DBT-S36 — Elinor Ostrom commons governance scholarship

SV00 — candidate route only. Retrieve authoritative text, establish edition and scope, and record applicable clauses or findings before relying on it.

## 🫆 Residual Verification Obligations

### DBTR01 — Define The Service Boundary

Open — §01. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR02 — Choose A Small Initial Collection

Open — §02. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR03 — Separate References From Copies

Open — §03. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR04 — Select A Proportionate Stack

Open — §04. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR05 — Establish A Local Working Copy

Open — §05. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR06 — Define A Release Threshold

Open — §06. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR07 — Specify The Record Contract

Open — §07. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR08 — Assign Stable Local Identifiers

Open — §08. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR09 — Represent Multiple Locations

Open — §09. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR10 — Model Relationships Explicitly

Open — §10. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR11 — Preserve Field-Level Provenance

Open — §11. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR12 — Version The Schema

Open — §12. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR13 — Provide A Minimal Submission Route

Open — §13. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR14 — Distinguish Contributor Roles

Open — §14. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR15 — Stage Submissions Privately

Open — §15. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR16 — Make Contribution Terms Specific

Open — §16. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR17 — Support Assisted Contribution

Open — §17. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR18 — Acknowledge And Close The Loop

Open — §18. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR19 — Use A Review Checklist

Open — §19. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR20 — Separate Verification Dimensions

Open — §20. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR21 — Handle Duplicate Candidates

Open — §21. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR22 — Provide A Correction Channel

Open — §22. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR23 — Record Editorial Disagreement

Open — §23. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR24 — Publish Meaningful Change Histories

Open — §24. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR25 — Design For Ordinary Reading

Open — §25. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR26 — Preserve Original Language

Open — §26. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR27 — Support Multiple Search Routes

Open — §27. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR28 — Describe Material Requirements

Open — §28. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR29 — Minimise Connectivity Demands

Open — §29. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR30 — Evaluate Discovery With Participants

Open — §30. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR31 — Define Public And Restricted Fields

Open — §31. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR32 — Record Operation-Specific Authority

Open — §32. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR33 — Limit Administrative Privileges

Open — §33. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR34 — Protect The Submission Surface

Open — §34. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR35 — Plan For Withdrawal And Exposure

Open — §35. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR36 — Document The Threat And Trust Model

Open — §36. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR37 — Separate Source And Published Output

Open — §37. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR38 — Document The Build Environment

Open — §38. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR39 — Establish Domain Continuity

Open — §39. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR40 — Minimise Hosting Dependencies

Open — §40. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR41 — Establish A Release Procedure

Open — §41. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR42 — Publish A Service Status Record

Open — §42. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR43 — Define The Public Export Contract

Open — §43. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR44 — Preserve Identifiers During Migration

Open — §44. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR45 — Map Vocabularies Without Erasing Differences

Open — §45. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR46 — Validate Incoming Records In Staging

Open — §46. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR47 — Exchange Corrections And Withdrawals

Open — §47. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR48 — Distinguish Export From Reuse Authority

Open — §48. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR49 — Establish A Maintenance Queue

Open — §49. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR50 — Schedule Proportionate Link Checks

Open — §50. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR51 — Review Dependencies And Costs

Open — §51. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR52 — Protect Editorial Correspondence

Open — §52. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR53 — Recognise Maintenance Contributions

Open — §53. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR54 — Maintain A Succession Record

Open — §54. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR55 — Test A Clean Build

Open — §55. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR56 — Test Search With Representative Tasks

Open — §56. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR57 — Test Accessibility Across Interfaces

Open — §57. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR58 — Test Permission Boundaries

Open — §58. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR59 — Exercise Independent Restoration

Open — §59. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR60 — Record Acceptance Decisions

Open — §60. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR61 — The Export That Cannot Be Reused

Open — §61. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR62 — The Public Build That Leaks Drafts

Open — §62. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR63 — The Translation That Replaces Its Source

Open — §63. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR64 — The Backup That Reverses Withdrawal

Open — §64. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR65 — The Volunteer Bottleneck

Open — §65. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR66 — The Growth Metric That Distorts Coverage

Open — §66. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR67 — Establish A Minimum Service Mode

Open — §67. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR68 — Plan For Independent Forks

Open — §68. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR69 — Review The Distribution Of Benefits

Open — §69. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR70 — Maintain A Bounded Improvement Programme

Open — §70. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR71 — Prepare Responsible Closure

Open — §71. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

### DBTR72 — Define The Toolkit's Completion Boundary

Open — §72. Identify documentary authority and a representative implementation artefact for this procedure; record applicability, exceptions and observed results separately. Do not infer authorisation or benefit from technical success.

## 🎯 Infrastructure Requirements

### DBTREQ01 — Scope

Untested acceptance criterion: Out-of-scope submission remains unpublished. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ02 — Pilot

Untested acceptance criterion: Pilot includes documented awkward cases. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ03 — Copy Separation

Untested acceptance criterion: Reference removal and copy removal can be performed independently. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ04 — Schema

Untested acceptance criterion: Invalid required fields fail validation. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ05 — Identity

Untested acceptance criterion: Retired identifier cannot be reassigned. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ06 — Provenance

Untested acceptance criterion: Edited field retains source and review record. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ07 — Submission

Untested acceptance criterion: Private receipt is absent from public output. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ08 — Roles

Untested acceptance criterion: Contributor cannot deploy a release. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ09 — Correction

Untested acceptance criterion: Correction reaches public output and decision log. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ10 — Language

Untested acceptance criterion: Original title survives alias addition. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ11 — Accessibility

Untested acceptance criterion: Keyboard-only user completes representative retrieval task. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ12 — Bandwidth

Untested acceptance criterion: Text-only listing works without scripts. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ13 — Permissions

Untested acceptance criterion: Unassessed copying operation is blocked. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ14 — Secrets

Untested acceptance criterion: Synthetic secret in staging is absent from release. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ15 — Build

Untested acceptance criterion: Clean environment reproduces approved public output. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ16 — Domain

Untested acceptance criterion: Authorised deputy demonstrates transfer procedure in test environment. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ17 — Export

Untested acceptance criterion: Independent reader imports documented public export. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ18 — Migration

Untested acceptance criterion: Stable identifiers resolve after migration. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ19 — Withdrawal

Untested acceptance criterion: Withdrawn record remains absent after rollback. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ20 — Maintenance

Untested acceptance criterion: Exposure ticket outranks cosmetic ticket. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ21 — Restoration

Untested acceptance criterion: Independent steward restores approved records without original host. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ22 — Fork

Untested acceptance criterion: Authorised export builds without private records. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ23 — Reduced Service

Untested acceptance criterion: Read-only discovery survives submission outage. Retain test fixture, expected result, observed result and reviewer decision.

### DBTREQ24 — Closure

Untested acceptance criterion: Closure exercise produces authorised export and restricted disposition log. Retain test fixture, expected result, observed result and reviewer decision.

---

## 🌌 Constellations

🛠️ 🧶 🗝️ 🕸️ — Portable discovery, accountable maintenance and independent recovery.

## ✨ Stardust

directory building, portable schemas, community indexing, accessibility, deployment, independent restoration, succession

## 🏮 Footer

*Directory Building Toolkit* is a living node of the **Polaris Protocol**. It contributes a proposed implementation framework for independent discovery.

> 📡 Cross-references:
>
> - [Community Indexing Projects](./📋_community_indexing_projects.md) — *Collective stewardship*
> - [Consensual Archiving](./🗃️_consensual_archiving.md) — *Permission-aware preservation*
> - [Independent Domains](./🌐_independent_domains.md) — *Independent publication*
>
> 🏮 Return To:
>
> - [Reindexing The Commons](./README.md) — *1up; forthcoming*
> - [Stashing Context](../README.md) — *2up; route pending validation*
> - [In The Moment](../../README.md) — *3up; route pending validation*
> - [Polaris Protocol](../../../README.md) — *root; route pending validation*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
