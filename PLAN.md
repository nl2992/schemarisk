# SchemaRisk (Paper 11): plan
## Gates
1. Phase 0: summarise mandatory papers; fill comparison_matrix.csv; independent novelty review.
2. Data: download and validate; hash-pin; freeze splits by independent unit.
3. Phase 1: hardware/throughput benchmark; pilot (150 documents x 4 evidence-state variants x 3 schemas x 2 model families = 3,600 generations; short documents only.).
4. Go/no-go per docs/decision_log.md.

## Done so far
SchemaRisk collapse-gap and LTT simulation (CPU, assumed prevalences). Tests: tests/statistics/test_schemarisk.py (3 tests: gap properties, distinct best actions, document-level LTT validity).

## Next
Paper summaries -> data download/validation -> baseline reproduction -> pilot.

## Phase 0 status 2026-12-02
Ontology incremental; annotator kappa and a real-document value-of-information gap come first. See NOVELTY_DOSSIER.md. No LLM inference has been run.

Calibration: 'ontology incremental' means the state labels need empirical support, not that the idea is dead. Test: annotator agreement per state and a real-document value-of-information gap before any model run; merge states if they do not separate.
