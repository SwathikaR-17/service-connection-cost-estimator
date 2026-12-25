# US_1219 — Schema & Seeded Synthetic Data (Illustrative)

- **Tasks:** `TA_1220` (Design schema & migrations), `TA_1221` (Seeded generator)
- **Data notice:** Synthetic records (`SYN-CONS-*`) and illustrative placeholder rules only; no real personal data or official tariffs.
- **Files added:**
  - `backend/src/main/resources/db/migration/V1__create_illustrative_schema.sql`
  - `docs/schema-diagram.md`
  - `scripts/seed_synthetic_data.py`
  - `docs/schema-and-seed-us-1219.md`
- **Determinism:** Fixed seed `20261225` produces identical output across runs.
