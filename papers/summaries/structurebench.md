# StructureBench (Xiong et al., IJCAI-26, pp. 2400-2408) -- analytical summary

Source: papers/extracted/structurebench.txt (manifest status FULLTEXT_DOWNLOADED). **Read depth: read in full** (main text, all tables, references). Appendix (github.com/Str-Ben/StructureBench/blob/main/appendix.md) and supplementary efficiency/scaling results are NOT read (UNVERIFIED claims that depend on them are flagged).
Venue status: IJCAI-26 proceedings, paper 0267 (peer-reviewed, accepted).

## What it is
A benchmark of constrained decoding for structured generation with on-device models (0.5B-8B). Not an extraction-semantics paper: the extraction content is two datasets (JSONSchemaBench, Cheque) out of 13 (Table 2).

## Task / estimand (Sec 3.4-3.5)
Two orthogonal axes per sample: structural validity (parses/validates against JSON Schema, EBNF or regex) and task correctness (checker per output type, Table 3; for JSON the checker is `jsonschema`, i.e. schema validation). Semantic error SemErr is defined only on structurally valid outputs (Sec 3.5). Decomposition metrics comparing prompt-only (p) with constrained (c):
- SFR = mean 1[SynErr_p and not SynErr_c] (Eq. 1)
- SBR = mean 1[SemErr_p and not SemErr_c] (Eq. 2)
- cSBR = P(semantic gain | structural fix) (Eq. 3)
- SR = 1 - SynErr; SE = (1 - SemErr - SynErr)/SR (Eq. 4)
- CIR: constraint-induced repetition, a degenerate-but-valid mode (Sec 3.5, 4.3).
No theorem, no assumptions, no statistical inference (no CIs or significance tests are reported in the main text).

## Experimental design
- Models: 11 on-device (Table 1): MiniCPM-o-2.6 and -V-2.6 (2.8B/8B), MiniCPM4-0.5B, Qwen3-VL-2B/8B, Qwen3-0.6B/8B, Qwen2.5-Coder-0.5B, Llama-3.2-1B, openPangu-Embedded-1B, DeepSeek-Coder-1.3B.
- Datasets: 13 (Table 2): BFCL, Hermes-FC, JSONSchemaBench, Cheque (image), Ape210k, LaTeX-OCR, HumanEval, Text2SQL, SMILES, AMR-3, Planetarium (+ Big-Math-RL, FOLIO appear in Fig. 2 only).
- Decoders: Outlines, XGrammar, Guidance vs prompt-only; same hyperparameters; fallback/retry disabled; compile failures counted as generation failures (Sec 3.4).
- No sampling-seed count, no CIs, no decoding temperature stated in main text.

## Headline numbers (all in Table 4, Qwen3-0.6B + XGrammar only, Sec 4.1)
| Pattern | cSFR | cSBR | CIR |
|---|---|---|---|
| Schema-aligned (JSON, LaTeX) | 94.8% | 70.5% | 0.05% |
| Meaning-bound (AMR, PDDL, SQL) | 16.0% | 1.5% | 7.2% |
| Format-limited (SMILES, Formula) | 34.0% | 33.3% | 1.2% |
| Exception (Python) | 0.6% | 0.0% | 97.6% |
Table 5 (Planetarium, loose vs moderate grammar): accuracy is 0.0-0.8% in every cell; structural validity ranges 0.2%-99.2% (Qwen3-8B XGrammar loose 99.2 SV, 0.2 ACC). Table 6: HumanEval MiniCPM4-0.5B+XGrammar SFR 0.3871, cSBR 0.0, CIR 0.9833. Constraint tightening lowers CIR with accuracy largely unchanged (Sec 4.3, Table 5).

## Findings that matter for SchemaRisk
1. Valid-but-wrong is measured, but only as "semantic error given valid" via a task checker. For extraction (JSONSchemaBench) the "semantics" checker is schema validation, which is nearly identical to the structural check, so extraction fidelity against a document is NOT measured (inference from Table 3; the appendix may differ -- UNVERIFIED).
2. Constrained decoding enforces syntax but does not reliably improve semantics (abstract; Sec 4.1 Takeaway 1). This supports the "valid-but-wrong JSON" premise but is established, not new.
3. Hard constraints can harm: CIR up to 97.6% (Table 4, Python) -- relevant to any SchemaRisk decoding choice: constraining a nullable/state-tagged schema could change behaviour; this is the citable caution for the constrained-decoding comparator.
4. Nothing on null, absent, not-applicable or abstention. Schemas are treated as closed output formats; there is no notion of "the document does not support a value".

## Limitations / weaknesses (analyst view)
- Small models only (0.5-8B) and no real extraction-with-evidence task; semantic correctness for JSON = schema compliance in effect.
- Table 4 reports one model (Qwen3-0.6B) + one decoder; generalization asserted but numbers in appendix.
- Terminology inconsistency: CIR defined as "Constraint-Induced Repetition" (Sec 3.5) but expanded "Constraint-Induced Regression" in Sec 4.4; "cSFR" in Table 4 vs "SFRcond" in text.
- No uncertainty quantification, no risk control, no abstention.

## Relation to comparators.md
B5 "StructureBench strong baseline": StructureBench is a benchmark and a set of metrics, not a method; there is no "strong baseline" to reproduce beyond constrained decoding with the three engines. The practical B5 is therefore "XGrammar/Outlines/Guidance constrained JSON", an adapted implementation, not a reproduction of a StructureBench method. Flag this in the protocol.
