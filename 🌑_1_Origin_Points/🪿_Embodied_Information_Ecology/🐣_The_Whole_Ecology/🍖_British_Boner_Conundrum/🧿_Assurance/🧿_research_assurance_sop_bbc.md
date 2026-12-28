# 🧿 Research assurance SOP
**First created:** 2026-12-28 | **Last updated:** 2026-12-28  
*Cluster-specific instructions for maintaining the research service history of British Boner Conundrum.*

**Version:** 1.0 | **Scope:** BBC cluster only

---

## 🛰️ Orientation

The assurance folder is the research equivalent of a vehicle service logbook. It records what was investigated, what was checked, what was corrected and what remains outstanding. It enables future readers and researchers to inspect the history of the work rather than rely upon assurances of completeness.

This SOP applies only to `🍖_British_Boner_Conundrum/` and its descendants. It supplements the existing Polaris Protocol Integrity SOP, House Style, Visual Palette and Survivor Voice Fidelity rules. It does not establish a mandatory assurance regime elsewhere in Polaris.

Assurance is a record of checks actually performed, not a certificate of truth, legal compliance or independent peer review.

## ✨ Activation And Scope

The assurance trail already exists through BBC-XIV (evidence authentication), BBC-XV (gap check and corrective integration) and BBC-XVI (repository consolidation). Do not restart it or discard earlier records.

The project lead may invoke any of the following instructions:

| Instruction | Required action |
|---|---|
| Update BBC assurance. | Record the current research or revision pass and update affected registers. |
| Run BBC assurance on this node. | Inspect the named node and its affected dependencies only. |
| Run a BBC assurance gap check. | Compare available task definitions, evidence and manuscripts; identify omissions and propose corrections. |
| Run final BBC assurance. | Perform the three assurance stages for the specified release and package the results. |

Read this SOP and the latest available assurance records before acting. If a required file cannot be opened, identify it as a blocker; do not reconstruct its contents from memory or assume a previous check succeeded.

## 🧿 Proportionate Maintenance

- Minor spelling, layout or typographical edits: ordinary Protocol Integrity checks suffice. No new full assurance bundle is required.
- New research, material claims, changed figures or substantive revisions: update affected evidence and task records, record the change and check affected links.
- Major restructuring, legal or financial conclusions, new causal claims, or a public release: run the relevant claim-level checks and dependency review; perform the full three-stage assurance cycle when requested or necessary for the release.
- Do not silently expand a bounded pass into a whole-repository investigation. State its scope and any exclusions.

## 🔖 Evidence And Research Registers

Maintain the existing register architecture rather than create competing sources of truth. Preserve original identifiers and historical versions. New identifiers must not collide with existing ones. Candidate aliases may be recorded, but merge sources only after checking identity, edition, date and relevant provisions. Multiple references to one document are not independent corroboration.

For each material claim record: claim ID or stable manuscript location; exact proposition; source ID, title, publisher, date, URL and page/paragraph/provision; date accessed; scope and limitations; authentication status; reviewer type; and any required follow-up. For quantitative claims retain units, denominators, periods, calculation and whether values are nominal, real, forecast or outturn.

| Authentication status | Meaning |
|---|---|
| A0 | Original source or record unrecovered. |
| A1 | Source identity established; relevant passage not inspected. |
| A2 | Relevant material retrieved and inspected. |
| A3 | Specific claim checked against the source passage. |
| A4 | Claim, scope, date, numerical basis and relevant conflicts reconciled. |

An inherited status must be labelled inherited until independently checked in the current pass. A citation, search snippet or file hash alone is not claim authentication. Record failed access and conflicting evidence. Distinguish self-review, AI-assisted review and independent human review; never claim the latter without evidence.

Track task progress separately using the existing statuses NOT_STARTED, PARTIALLY_ADDRESSED, INITIAL_PASS_COMPLETE, VERIFICATION_OUTSTANDING, SUBSTANTIVELY_COMPLETE, MANUSCRIPT_INTEGRATED and CLOSED. Close a task only when its actual definition is available, its criteria are satisfied, evidence is adequate and integration is confirmed. Retain a separate unresolved obligation with owner (if assigned), priority, dependency and next action. P1 denotes essential work before a dependent conclusion; P2 material work to resolve or qualify; P3 supplementary work.

## ⚖️ BBC-Specific Evidential Boundaries

The ten programmes are SI (Semantic Integrity), CP (Constitutional Position), IS (Information Sovereignty), EH (Empire and History), IA (Institutional Anatomy), FA (Financial Architecture), II (Institutional Independence), NV (National Capital), CS (Cultural Sovereignty) and PF (Public Finance). Maintain cross-programme references and shared case IDs; do not duplicate case dossiers or count overlapping findings as independent evidence.

- Distinguish lexical collision, digital presence, disambiguation failure, operational interference, material consequences, causal attribution and deliberate exploitation. These are separate propositions, not an inevitable sequence. The synthetic SI classifier is a constructed demonstration, not a platform audit. Do not attribute BBC funding or institutional decline to the acronym collision without evidence. Hypothetical adversarial examples are not actor attribution.
- Distinguish current Charter and Agreement provisions, statutory law, commencement, regulatory requirements, consultation proposals and analytical recommendations. Verify legal jurisdiction and effective dates.
- Reconcile BBC Group, public-service and commercial accounting perimeters; avoid double-counting income, transfers, assets and public value. Distinguish annual flows from capital stocks, forecasts from realised outcomes and alternative valuation methodologies from confidence intervals.
- Assess capability loss, replacement and supplier dependence separately from ownership, unlawful conduct or practical irreversibility. Preserve minority-language and regional distinctions; do not extrapolate one partnership to all communities.
- Retain the original safeguarding workstream, survivor voice and intentional humour. Separate testimony, documented evidence, inference and hypothesis. Review sensitive material for necessity, privacy, dignity and legal risk; do not publish private identifiers, explicit source material or unredacted personal records merely to demonstrate transparency. Seek the project lead's decision on material redaction or substantive changes to testimony.

## 🛠️ Three-Stage Assurance Cycle

### Stage I — Evidence Authentication (BBC-XIV Model)

1. Identify material claims added or changed and retrieve their actual sources.
2. Verify source identity, passages, dates, definitions and calculations; record the authentication level and reviewer type.
3. Identify duplicate sources, discrepancies, inaccessible evidence and limitations. Preserve legacy IDs and distinguish independent corroboration from aliases.
4. Produce or update the claim ledger, source register and discrepancy register. Do not promote unsupported claims.

### Stage II — Gap Check And Corrective Integration (BBC-XV Model)

1. Compare actual task definitions, previous drafts, registers and current manuscripts. Preserve missing definitions as missing; distinguish thematic coverage from task completion.
2. Identify omissions, contradictions, unsupported conclusions, lost context and numerical errors. Check relevant safeguarding, legal and survivor-voice boundaries.
3. Prepare targeted corrective copies with original filenames and intended destination paths. Record old/new wording or a precise change description, reason, source and affected dependencies.
4. Preserve originals; distinguish proposed, prepared, applied-to-staging and confirmed-live corrections. Recheck affected claims and links. Do not claim a correction has been applied to the live repository without confirmation.

### Stage III — Repository Consolidation (BBC-XVI Model)

1. Assemble the latest approved versions and applicable corrective overlays; preserve historical assurance snapshots separately from active navigation.
2. Verify actual folder names, filename case, metadata, required Polaris sections, palette, relative links and index routes. Report internal missing targets separately from unverified external repository paths.
3. Generate an inventory and SHA-256 manifest for the packaged files (exclude the manifest itself and document exclusions). Hashes establish byte identity, not factual accuracy or authorship.
4. Test archive integrity and verify the exact delivered file paths. If requested for manual upload, provide a flat overlay ZIP using `EMOJI_Title_Case_Folder_original_filename.md`, with a destination map and unchanged original content unless explicitly corrected.
5. Issue a release integrity report stating what was checked, corrected, inherited, excluded and remains unresolved. Preserve the outstanding obligations and do not equate packaging completion with evidential closure.

## 🧬 Existing Logbook And Handover

Use the current assurance materials as the baseline: the BBC-XIV authentication ledger, source extract and inventory; BBC-XV structural/link audits, changelog, corrective overlay and residual registers; BBC-XVI candidate aliases, active link audit, manifest and final integrity report. Keep historical copies as snapshots, not competing active versions. Update the active records or append a dated delta referencing the earlier record.

The December 2026 handover reported eight substantive and three assurance passes delivered, but 120 original task definitions and CP-E001–044 unrecovered. Full external authentication, external repository paths, palette, legal and survivor-voice review were not exhaustively completed. Treat these as inherited limitations until resolved against actual records; do not reset or silently close them.

Every substantial pass should leave a short dated log entry containing scope, inputs and versions, checks performed, reviewer type, results, changes, blockers, decisions made without explicit guidance, outstanding obligations and next action. Report these to the project lead in the final response, not solely in a progress message.

For public release, provide a reader-safe assurance record and retain sensitive supporting material separately where necessary. A recipient should be able to distinguish what was checked from what remains uncertain without needing access to private conversations. The project lead retains approval of publication and substantive changes.

## 🌌 Constellations
🧿 🛰️ 🧬 🔖 — Evidence provenance, institutional continuity and accountable research maintenance.

## ✨ Stardust
BBC, British Boner Conundrum, research assurance, evidence authentication, service logbook, corrective overlay, provenance, semantic integrity, institutional continuity, repository audit

## 🏮 Footer

*Research assurance SOP* is a living node of the **Polaris Protocol**. It maintains the research service history of this designated cluster without imposing additional assurance administration across Polaris.

> 🏮 Return To:
>
> - [British Boner Conundrum](../🍖_british_boner_conundrum.md) — *parent synthesis*
> - [Cluster navigation](../README.md) — *parent index*
> - [Evidence and obligations](../🔖_evidence_and_obligations.md) — *research handover*
> - [Final integrity](../🧿_final_integrity.md) — *release baseline*

*Survivor authorship is sovereign. Containment is never neutral.*

_Last updated: 2026-12-28_
