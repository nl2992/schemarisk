# Charter
How much decision-relevant information is lost when structured extraction collapses distinct epistemic states into one null/populated field, and do uncertainty-preserving schemas improve downstream decision utility under controlled extraction risk?

## Estimands
Downstream expected decision loss under a declared loss matrix; unconditional document risk, per-field risk and risk conditional on acceptance are distinct and reported separately.

## Theory / formal statements
(1) Value of preserved states is exact: min expected loss over the partition a schema reveals (src/schemarisk/methods/decision.py). (2) Document-level Learn-then-Test (src/schemarisk/statistics/ltt_doc.py): fixed-sequence binomial tests on the per-document indicator "any accepted field unsupported", giving P(doc risk <= alpha) >= 1-delta over the calibration sample. Fields within a document are never treated as independent. No new guarantee is claimed.
