# ccrp

Common components shared between the VDB and PCO Django applications.

## Platform Status (Single Source of Truth)

This repository is the central status and rollout tracker for shared platform work.

### PCO Status

- People manager project for CCRP, planned to deploy at `ccrp-pco.org`.
- Basic Django framework scaffolded.

Current PCO structure:

- `PCO/` Django project package
- `people/` MVP app for people, districts, and attendance
- `templates/people/` base and starter UI templates
- `manage.py` Django management entrypoint
- `requirements.txt` pinned dependencies
- `Procfile` and `start.sh` Railway deployment entrypoints

Current PCO MVP domain skeleton:

- `Person` model
- `District` model with `geometry_json` placeholder field
- `Attendance` model

### ccrp Status

- Shared abstract schema implemented for `Person`, `Address`, and `PhoneNumber` in `src/ccrp/models.py`.
- VDB and PCO dependency files are pinned to this repository commit.
- VDB now inherits shared `Person/Address/PhoneNumber` bases.
- PCO `Person` now inherits the shared `PersonBase` with app-level `project=PCO` default semantics.

## Purpose

This package provides stable, reusable code that both apps depend on. The extraction path is:

1. Stabilize domain code in PCO first.
2. Extract stable components into ccrp.
3. Back-port VDB to use ccrp.

## Intended Shared Contents

- Canonical `Person`, `Address`, and `PhoneNumber` schema
- Shared abstract Django models and mixins
- Shared utility helpers
- District geometry helpers (deferred mapping UI)

## Rollout Approach

1. Freeze contract first:
- Finalize the shared `Person/Address/PhoneNumber` contract and constraints.

2. Extract with minimal change:
- Move stable core models and validation into ccrp without behavior changes.

3. Keep app-specific boundaries:
- Keep VDB-specific event/role workflow in VDB.
- Keep PCO-specific district/attendance/email workflow in PCO.

4. Version and pin:
- Release `ccrp` (for example `v0.1.0`) and pin both apps to explicit versions.

5. Enforce migration order:
- Apply shared-schema migrations in a controlled order before app migrations that depend on them.

6. Add compatibility checks:
- Run VDB and PCO CI against the pinned ccrp version and planned upgrade version.

## Install (from GitHub, pinned to a release tag)

```bash
pip install git+https://github.com/mstupak/ccrp.git@v0.1.0
```

## Local Development Install (editable)

```bash
pip install -e path/to/ccrp
```

## Immediate Next Steps

1. Add tests for shared model constraints and validation.
2. Run migration rehearsal on both apps (`migrate` + smoke checks) before commit/release tagging.
3. Cut and pin an explicit `ccrp` release tag (replace commit-hash pinning).
