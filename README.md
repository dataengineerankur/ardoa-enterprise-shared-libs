# Repo C — Shared Libraries (Enterprise Data Contracts)

This repository represents a **shared library** used by both:
- Repo A (Airflow orchestration) — for schema/contract checks at boundaries
- Repo B (Spark jobs) — for strict schema validation and helper utilities

## What this repo does
- Defines versioned schemas (`v1`, `v2`) for common datasets.
- Provides validation utilities used at producer/consumer boundaries.
- Provides small helpers (date parsing, key normalization, contract compatibility checks).

## Dependencies
- Used by Repo A and Repo B via packaging (editable install) or by mounting on PYTHONPATH in containers.

## Folder structure
- `src/enterprise_shared/`
  - `schemas.py` — schema models (versioned)
  - `validation.py` — contract checks and validation helpers
- `tests/` — unit tests for contract behavior

## Intentional failure scenarios (for ARDOA black-box testing)
This repo is where we simulate **blast-radius** issues:
- **Breaking contract change**: a function signature or field name changes unexpectedly.
- **Stricter validation**: a validation function becomes too strict and starts rejecting legit data.

These changes are meant to mimic real enterprise regressions (library version bumps).


