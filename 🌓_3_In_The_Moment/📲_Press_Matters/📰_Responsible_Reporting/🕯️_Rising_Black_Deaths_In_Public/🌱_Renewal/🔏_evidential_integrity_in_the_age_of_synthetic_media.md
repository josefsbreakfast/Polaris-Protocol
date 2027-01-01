# 🔏 Evidential Integrity In The Age Of Synthetic Media
**First created:** 2027-01-01 | **Last updated:** 2027-01-01
*Preserving authentic evidence, examining disputed material and maintaining independent accountability in a changing information environment.*

---

## 🛰️ Orientation

The existence of synthetic media changes the conditions under which evidence is examined. It does not abolish the possibility of establishing facts. An institution cannot reasonably treat every unfamiliar recording as genuine, but neither can it treat the existence of generative technology as sufficient grounds to dismiss a recording it would rather not examine.

This node develops the evidential integrity component of Renewal, particularly original requirement 11.12. It complements Emerging Criminal And Technological Risks and inherits the Liberation research on uncertainty, participation and secondary harm. It does not establish a technological explanation for any individual death in the Justice cohort.

## ✨ Key Features

- Distinguish authenticity, accuracy, provenance and evidential weight.
- Preserve original material and document transformations.
- Examine both false acceptance and false rejection.
- Maintain accessible routes to independent examination and challenge.
- Separate lawful preservation from public disclosure.

## 🧿 What Integrity Can Establish

A file can be authentic and misleading. A genuine photograph may be incorrectly captioned; an accurate transcript may omit the preceding conversation; an unchanged document may contain an error introduced when it was created. The question is not simply whether a file is real, but what proposition it can reliably support.

| Property | Question | Limitation |
|---|---|---|
| Bit-level integrity | Has the recorded byte sequence changed? | Does not establish truth at creation |
| Authenticity | Is the material what it purports to be? | Does not establish accuracy of every assertion |
| Provenance | What is known about origin and history? | Records may be incomplete |
| Completeness | Is relevant surrounding material available? | A genuine excerpt can omit context |
| Accuracy | Does the content correspond to the relevant facts? | Requires contextual examination |
| Reliability | How dependable is the process producing the information? | Depends on conditions and validation |
| Relevance | Does it bear on the proposition examined? | Does not independently establish admissibility |
| Admissibility | Can it be received under applicable evidential rules? | Jurisdiction and purpose matter |
| Weight | How strongly does it support a conclusion? | Requires assessment alongside other evidence |

These properties should be recorded separately. A finding about one must not silently become a finding about another.

## 🧬 Synthetic Media And The Liar's Dividend

NIST's 2024 report on synthetic content examines approaches including detection, watermarking and provenance. Each addresses a different part of the problem. Detection tools may be sensitive to compression, editing, unfamiliar generators and differences between laboratory and operational conditions. Their outputs require interpretation against the conditions in which they were validated.

The liar's dividend, discussed by Chesney and Citron, describes the opportunity to discredit genuine material by invoking the possibility of fabrication. This is a complementary risk to the acceptance of fabricated material.

| Examination outcome | Consequence requiring attention |
|---|---|
| Fabricated material accepted | Incorrect attribution or findings |
| Authentic material rejected | Relevant evidence excluded without adequate basis |
| Authentic material misinterpreted | Incorrect conclusions despite genuine provenance |
| Inconclusive material treated as decisive | Unwarranted certainty or premature closure |

An inconclusive technical result is a legitimate result. It is not an invitation to choose whichever explanation is most convenient.

## 🔏 Preservation And Documented Transformations

The SWGDE acquisition guidance provides a professional reference for digital evidence collection. The proposed institutional requirement is to preserve relevant original material under lawful authority, record the acquisition circumstances and distinguish original records from working derivatives. Where original material is unavailable, the available copy and the limitations of its provenance should be recorded rather than silently represented as an original.

A cryptographic hash can support comparison of byte sequences. A matching digest provides strong evidence of unchanged bytes relative to a recorded reference digest, assuming appropriate algorithms and trustworthy recording procedures. It does not establish who created the material, whether the original representation was accurate or whether the acquisition was lawful.

| Record field | Proposed purpose |
|---|---|
| Persistent identifier | Connect material to its examination history |
| Source and acquisition authority | Establish provenance and lawful scope |
| Acquisition date and time basis | Preserve temporal context and uncertainty |
| Original or derivative status | Avoid conflating different representations |
| Hash and algorithm where applicable | Support integrity comparison |
| Custody and access history | Document handling and responsibility |
| Transformation record | Explain conversion, redaction or extraction |
| Examination method and version | Enable competent review |
| Retention and disclosure restrictions | Protect affected people and lawful interests |

A transcript, screenshot, redacted copy and original recording may all have legitimate uses. Their relationships should remain traceable. Preservation does not require every derivative to be publicly accessible.

## 🕸️ Provenance And Authentication

The C2PA specification provides a framework for associating signed provenance assertions with digital assets. Verification can establish properties of the signed manifest and its relationship to an asset under the relevant trust arrangements. It cannot establish the truth of every assertion made by a signer or the factual accuracy of the depicted event.

Absence of a credential is not proof of fabrication. Older equipment, ordinary editing workflows, platform transformations and unsupported formats can all affect the availability of provenance information. A system that excludes unsigned material by default risks excluding legitimate testimony from people without access to credential-enabled equipment.

The US Federal Rules of Evidence distinguish authentication under Rule 901 from specified categories of self-authentication under Rule 902. These rules provide a legal reference, not a universal technical test. Authentication does not independently resolve hearsay, relevance, reliability or weight. Current rule text, amendments and jurisdiction-specific applications require further legal examination.

## 🧿 Institutional Records Are Evidence Too

Evidential integrity is not exclusively a requirement imposed on members of the public. Institutional records, classifications, correspondence, referral histories and automated decisions may themselves require examination.

NIST SP 800-53 provides a catalogue of security and privacy controls, including audit and accountability, access control and system integrity. It offers a reference for designing examinable systems, not proof that any particular institution has implemented those controls effectively.

A proposed institutional audit record should distinguish the original entry, subsequent amendments, the authority responsible, the reason for change and the effect on consequential decisions. Legitimate correction should be possible without erasing the fact that a correction occurred. Access to audit material must remain proportionate and subject to appropriate legal and privacy safeguards.

Missing records may arise from retention policies, technical failure, incomplete collection or other causes. Their absence warrants appropriate examination where material, but does not independently establish deliberate interference.

## 🛡️ Testimony, Accessibility And Independent Challenge

LIB-R07 distinguishes the legal positions of complainants, witnesses, victims and other participants. LIB-R08 distinguishes attributed allegations, official determinations, unresolved questions and corrected propositions. Both distinctions should survive technical examination.

A person should be able to submit relevant material without first obtaining specialist forensic expertise. Institutions should explain what was examined, what could not be established and how a finding may be challenged. Accessible written explanations and appropriate independent assistance should be available where required.

Technical examination should not become a proxy assessment of a person's character or mental health. Conversely, the sincerity of testimony does not independently establish the accuracy of every interpretation. Corroboration, alternative explanations and uncertainty remain necessary.

## 🧿 Proposed Examination Lifecycle

```mermaid
flowchart TD
 A[Identify relevant material and lawful purpose] --> B[Acquire and document provenance]
 B --> C[Preserve originals and controlled derivatives]
 C --> D[Competent technical examination]
 D --> E[Contextualisation and corroboration]
 E --> F[Reasoned interpretation and limitations]
 F --> G[Independent review and accessible challenge]
 G --> H[Correction or continuing unresolved status]
```

Each stage requires an identifiable responsible authority. Examination should use methods appropriate to the material and record limitations, including unavailable originals, uncertain timestamps, incomplete context and unvalidated detection tools. Independent review should be sufficiently separate from the original decision to examine its reasoning meaningfully.

The lifecycle is a proposed design, not a certified forensic procedure. It should not authorise unrestricted access to personal devices, accounts or unrelated information. The Berkeley Protocol, inherited through LIB-R08, provides an additional reference for ethical open-source collection, verification and preservation. Its professional guidance is not automatically binding domestic law.

## ⚖️ Disputed Evidence And Continuing Assurance

A disputed record should retain its source, the proposition it is offered to support, the grounds of dispute and the examination status. A correction should identify what has changed without unnecessarily republishing private information. Public reporting and restricted evidential retention require separate decisions.

| Status | Meaning |
|---|---|
| Received | Material acknowledged, not yet examined |
| Preserved | Relevant material retained under defined conditions |
| Examined | Method and findings documented |
| Supported | Specified proposition supported within stated limits |
| Contested | Material disagreement remains |
| Inconclusive | Available examination cannot resolve the question |
| Corrected or superseded | Subsequent evidence changes the recorded finding |

These proposed statuses are not judicial determinations. They should feed REN-15 independent review and REN-18 performance assurance without turning unresolved records into automatic findings of wrongdoing. A useful system measures whether evidence can be examined and challenged, not whether every examination produces a preferred answer.

## 🔬 Evidence Boundaries And Outstanding Research

External references below are inherited from W02's preliminary research register; their full texts and current versions have not been freshly audited. LIB-R07 and LIB-R08 were directly inspected in the Liberation archive.

- NIST, [Reducing Risks Posed by Synthetic Content, AI 100-4](https://doi.org/10.6028/NIST.AI.100-4), 2024.
- C2PA, [Version 2.4 Explainer](https://spec.c2pa.org/specifications/specifications/2.4/explainer/Explainer.html).
- SWGDE, [Best Practices for Computer Forensic Acquisitions, 18-F-002-2.0](https://www.swgde.org/documents/published-complete-listing/18-f-002-2-0/); exact title and version to be checked against the original.
- SWGDE cloud evidence guidance, 23-F-004; current version outstanding.
- US Courts, [Federal Rules of Evidence](https://www.uscourts.gov/forms-rules/current-rules-practice-procedure/federal-rules-evidence).
- NIST, [SP 800-53 Revision 5](https://doi.org/10.6028/NIST.SP.800-53r5).
- Chesney and Citron (2019), *Deep Fakes: A Looming Challenge for Privacy, Democracy, and National Security*; exact source link outstanding.

| Objective | Drafting disposition |
|---|---|
| TR-R09 | Preservation standards; preliminary support |
| TR-R10 | Authentication and admissibility; legal reconciliation outstanding |
| TR-R11 | Hashes, signatures and provenance; preliminary support |
| TR-R12 | Detection limitations; benchmark extraction outstanding |
| TR-R13 | C2PA; preliminary support |
| TR-R14 | Institutional records; detailed control mapping outstanding |
| TR-R15 | Accessible independent challenge; validation outstanding |
| TR-R16 | Integrated assurance; proposed architecture |

TR-P01–P13 remain preserved across W02. No case-specific forensic conclusion or specialist certification is made.

---

## 🌌 Constellations
🧬 🧿 🛡️ 🕯️ — Evidential integrity, independent examination and protective accountability.

---

## ✨ Stardust
synthetic media, digital evidence, provenance, authentication, chain of custody, cryptographic hashes, C2PA, liar's dividend, independent review, evidential uncertainty

---

## 🏮 Footer

*Evidential Integrity In The Age Of Synthetic Media* is a living node of the **Polaris Protocol**. It contributes a preliminary evidential assurance architecture to Renewal.

> 📡 Cross-references:
>
> - [Emerging Criminal And Technological Risks](./🧬_emerging_criminal_and_technological_risks.md) — *companion risk architecture*
> - [Complainants, Witnesses And Retaliation](../../⛓️‍💥_Liberation/🛡️_complainants_witnesses_and_retaliation.md) — *protective participation*
> - [Public Participation And The Right To Question](../../⛓️‍💥_Liberation/🗣️_public_participation_and_the_right_to_question.md) — *accessible challenge*
>
> 🏮 Return To:
>
> - [Emerging Criminal And Technological Risks](./README.md) — *1up; scheduled*
> - [Renewal](../README.md) — *2up; scheduled*
> - [Rising Black Deaths In Public](../../README.md) — *3up*
> - [Responsible Reporting](../../../README.md) — *4up*
> - [Press Matters](../../../../README.md) — *5up*
> - [In The Moment](../../../../../README.md) — *6up*
> - [🌌 Polaris Protocol — Root](../../../../../../README.md) — *root*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2027-01-01_
