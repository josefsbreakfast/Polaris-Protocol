# Polaris Governance Toolkit

Version: 0.1.0-rc.1 • 2027-01-01 • Inactive Release Candidate

This directory stages the reviewed local release candidate as source files only. It is not production installation, CI, rule enforcement, publication approval or editing authority. The intended repository-relative location is `.polaris/` at the root of `josefsbreakfast/Polaris-Protocol`. Use a separate review branch after checking current repository paths and existing workflows. Do not overwrite an existing directory without reconciliation.

## Contents

- Local single-node observation CLI: `polaris_audit.py`.
- Local prototype Python APIs, 12 fixture suites, schemas and disabled design registries.
- Five exact governance source snapshots retained as fixtures and provenance; these are the pinned development inputs, not live replacements for the Admin Kit.
- Pinned observed dependency versions; these are not a production security-reviewed lockfile.
- `verification-holds.yaml`: all 88 checkpoint hold statements and their original reconciliation, extracted without changing the statements.
- `INSTALL_MANIFEST.json`: exact repository-relative file paths and SHA-256 digests (excluding the manifest itself).

## Safety Boundaries

Do not run code, install dependencies, enable GitHub Actions or turn on automated changes merely because these files are present. Review code, dependency security and licences, platform compatibility, action commit pins, trusted branch controls and hosted execution before activation. No workflow, pilot runner, actual manuscript, private audit report or cumulative development archive is included here. Keep those private. No automatic publishing, remote corrections or live exception authority. G01–G07 are approved for design only. The previously partial Admin Kit coverage hold was superseded by a nine-document audit; all remaining verification holds continue.

The local CLI can report observations from a single exact Git blob; it does not certify compliance. Profiles and lifecycle values require review; contextual and ethical questions require human authorial decisions. The patch and approval modules generate proposals or check consistency; they do not authenticate approvals or write to the repository. The recovery module maintains a local SQLite queue only. Audit and fixture outputs must be kept private and separate from the repository.

## Packaging Verification

All 40 carried forward source files match the master release manifest exactly. Every Python source parses and JSON/YAML files parse. 8 fixture suites passed a limited packaging smoke check on Python 3.13.5 with available libraries; 4 were not rerun because the required regex library was unavailable. This does not supersede the original verified local fixture results or close any deployment hold. Detailed packaging check is recorded in the install manifest.

## Maintenance

Keep the full verified recovery archive offline and retain the pre-install commit. Review Admin Kit amendments separately; do not substitute these snapshots for live governance files. If the live source changes, reconcile it against the pinned evidence first, and do not silently change registry applicability or enable rules. When changing the toolkit, preserve prior versions, record changes, rerun affected fixtures and produce a new manifest. Do not commit private reports or test outputs.
