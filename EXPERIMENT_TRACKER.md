# Experiment tracker
| id | description | type | status | artifact |
|---|---|---|---|---|
| S0 | SchemaRisk collapse-gap and LTT simulation (CPU, assumed prevalences). | synthetic/CPU smoke | done | artifacts/tables/ |
| P1 | Pilot (real model outputs) | pilot | NOT STARTED | n/a |

Smoke result: Pure calculation, **no data**: with the pre-declared financial loss matrix and ASSUMED state prevalences, ordinary nullable schema (S0) costs 0.42/0.85/1.15 vs 0.12/0.25/0.33 for enumerated states (S3) in the mostly-observed/balanced/hard scenarios (relative gap about 0.71, range 0.51-0.84 under +/-50% loss perturbations). This is largely determined by the matrix I wrote, so it demonstrates the machinery, not the phenomenon. The loss matrix must be agreed before any real result. LTT simulation: document-risk violation rate within delta.
