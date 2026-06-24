# ccrp

Common components shared between the [VDB](https://github.com/your-org/VDB) and [PCO](https://github.com/your-org/PCO) Django applications.

## Purpose

This package provides stable, reusable code that both apps depend on. It is extracted from PCO once its domain stabilises (Phase 2 of the architecture plan) and then back-ported into VDB.

## Intended contents

- Shared abstract Django models and mixins
- Shared utility helpers
- District geometry helpers (Phase 5)

## Install (from GitHub, pinned to a release tag)

```bash
pip install git+https://github.com/your-org/ccrp.git@v0.1.0
```

## Local development install (editable)

```bash
pip install -e path/to/ccrp
```

## Status

Initial scaffold — no stable code extracted yet.
