# Contracts

Language-neutral, versioned schemas. Shape and units only — no formulas, no trading policy.

Start with `SPEC.md`, which carries the rules: integer micro-USD, probability in ppm, explicit
rounding, `additionalProperties: false`, estimator and dataset mandatory for production forecasts,
and `v1` as additive-only.

`schemas/v1/` holds eight schemas. `execution.schema.json` mirrors the live-v1 ledger intent and
status records and is the only one that must move when that system moves.

Validate against `fixtures/v1` before trusting any change:

```
python tools/check_contracts.py
```

`src/types.ts` and `src/validation.ts` are still to be generated from the schemas; until they
exist the schemas are the source of truth and are exercised only through the fixtures.

Not built yet. Nothing here runs.
