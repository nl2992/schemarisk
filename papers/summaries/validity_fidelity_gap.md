# The Validity-Fidelity Gap (Seetha Ram, Vasudevan, Elavazhagan; Findings of IJCNLP-AACL 2026, pp. 2112-2126) -- analytical summary

Source: papers/extracted/validity_fidelity_gap.txt. **Read depth: main text Sec 1-11 read in full; appendices (A-E, Tables 12-20) NOT read** (cited only through main-text references; those numbers are UNVERIFIED by me).
Venue status: Findings of IJCNLP-AACL 2026 (peer-reviewed Findings). Authors are independent researchers. All evidence synthetic; authors "make no claim about real clinical notes" (Abstract).

## Claim and construct
JSON validity and schema validity can be perfect while content fidelity falls ("representation drift"): the model finds the entity but writes it in a different form (nested object instead of plain string). Three validity levels: (1) JSON parses, (2) schema keys/arrays, (3) content-level type fidelity (Sec 3). Structural Drift Score SDS (weighted penalty, Sec 3). DRE(r) = Delta_red(r) - Delta_fill(r) (Sec 6), explicitly a "diagnostic contrast, not a causal estimate".

## Design (Sec 3)
10 synthetic discharge-summary templates (Synthea style, not generator output); the "100-patient" sets cycle those 10 templates, so effective n = 10 documents (Sec 3, Sec 6 caveat). Repetition r in {1,2,5,10,16,32}. Models LLaMA-3.1-8B/70B-Instruct and Qwen2.5-72B via DeepInfra, temperature 0, 3 runs/condition for 8B pilot, 1 run for most others. Free decoding: constrained decoders were NOT tested (Sec 2, Sec 10). Entity match = set exact match after normalisation; non-string elements str()-ed so never match gold, which by construction makes drift appear as paired FN+FP (Sec 3).

## Headline numbers
- 8B micro-F1 0.499 (1x) -> 0.259 (32x), JSON valid 1.00 and SDS 0 throughout (Table 4).
- 2x -> 5x step is 55% of F1 loss (Delta F1 -0.132) (Sec 5).
- All 280 FN-scored medications in the 100-patient run are present as nested objects; none genuine omission (Sec 4, Part 1).
- Free-form probe recall 0.967 vs structured 0.400 at 16x and 0.833 at 1x (Table 3, 30 patients). Note: probe uses the 1x document, so shows accessibility not 16x recovery (Sec 4).
- DRE 8B pilot: +0.190 (5x), +0.204 (10x), +0.195 (16x), +0.001 (32x) (Table 5). Large-N: 0.186 [0.144, 0.230] at 5x (Table 6); template-level bootstrap [0.07, 0.32] at 5x (Sec 6). 70B/72B DRE ~0 and F1 improves 0.463 -> 0.551 (Table 8, Table 9).
- News replication: 10 docs, 1 run; events F1 ~0, DRE +0.062 at 5x (Tables 10-11).
- Zero-GT brace-scan flags 4/30 calls at 1x and 24/30 at 32x (Sec 5, Sec 10).

## Statistical honesty
Authors flag pseudoreplication (patient-level CIs too narrow; effective n 10), filler length matched only by character count, "mention loss" of 48% in the paraphrase control. Most conditions single-run.

## Relevance and non-overlap
- Established: valid-but-wrong structured output is a documented phenomenon (this is exactly "valid-but-wrong JSON", which the dossier says not to claim). Also shows structural monitoring is blind (Sec 10).
- Different failure type: representation (format) drift, not epistemic collapse. Under this paper's metric, an entity absent from the note would just be a gold-less FP; no null semantics, no evidence states, no abstention, no calibration, no downstream utility.
- Useful for SchemaRisk: (i) the "levels of validity" ladder; (ii) a warning that scorer design (str() of objects, exact-match) can create phantom errors; any SchemaRisk metric must verify that "unsupported" is not a representation artefact; (iii) a conceptual argument (not a result) that constrained decoding cannot detect content-level drift (Sec 2, 10); (iv) caution on templated synthetic data and pseudoreplication, which supports document-level risk units.
- Only 10 distinct docs: cite as a case demonstration, not as an effect-size estimate.
