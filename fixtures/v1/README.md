# Version 1 fixtures

`valid.json` and `invalid-payloads.json` exercise every schema in `packages/contracts/schemas/v1`.
Both directions are required: a valid case that stops validating, and an invalid case that starts
validating, are equally failures.

Run:

```
python tools/check_contracts.py
```

Current coverage, 22 cases: 11 accepted, 11 rejected. The rejections are the ones that matter —
a float in a money field, division by zero, a missing rounding mode, a probability of 1_000_001,
an unknown extra field, a forecast with no dataset version, an intent that is not `PENDING`, an
`ALLOW` carrying a refusal reason, a `REFUSE` without one, and a status record carrying `decision`.

`serialization.json`, `precision.json`, `rounding.json` and `numerical.json` land with the Rust
adapter, and must be verified against rust-core and the independent Python reference before any
parity is claimed.
