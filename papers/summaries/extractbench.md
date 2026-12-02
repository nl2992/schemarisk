# ExtractBench (Ferguson et al., arXiv:2602.12247v2, 13 Feb 2026) -- analytical summary

Source: papers/extracted/extractbench.txt. **Read depth: read in full** (abstract, Sec 1-5, appendix A, Tables 1-12; Tables 13-14 at the end of the appendix skimmed/not read in detail).
Venue status: arXiv preprint, cs.LG, v2. No peer-reviewed venue stated in the text (UNVERIFIED whether published elsewhere).

## Task / estimand
PDF-to-JSON structured extraction under a JSON Schema; gold = human-annotated JSON (Sec 2.3). Metrics: (a) Valid JSON = fraction parseable and schema-conforming; (b) field-level Pass Rate where each field uses a metric declared in the schema's `evaluation_config` (Sec 3.2, Table 4) and invalid outputs contribute 0 passed fields but stay in the denominator (Sec 4). No theorem, no formal assumptions, no calibration.

## Null / absence semantics (Sec 3.3) -- the part closest to SchemaRisk
Three value states in the evaluator: present, null (explicit empty), MISSING (field absent from output). Error categories derived from (gold, predicted) state pair: gold has value and pred MISSING = omission; gold null and pred has value = hallucination (Sec 3.3, also Sec 3.1 four error modes: structural, omission, hallucination, accuracy). "All metrics implement a policy-aware interface that resolves the (gold, predicted) state combination before comparing values" (Sec 3.3).
What it does NOT do: it does not give the model a way to say why a field is empty; "null" in gold is a single state (Sec 3.3), so absent vs not-applicable vs ambiguous are not separated. No evidence spans. No decision loss. The "policy-aware" interface is described but its policy options are not enumerated in the text (UNVERIFIED beyond the repo).
Introduction (Sec 1, Gap 2) states existing frameworks "draw no distinction between a missing field and an explicit null" -- this is the paper's own positioning against the distinction, i.e. prior art for "missing vs null" at the evaluation level.

## Dataset (Sec 2, Tables 1-3)
35 PDFs, 5 schemas, 2,076 pages, 12,867 evaluatable gold values (Table 2); domains SEC 10-K/Q (7 docs, 369 keys), credit agreements (10, 13 keys), research papers (6, 16), resumes (7, 31; synthetic), sports results (5, 12). Annotation 67.9 hours, three annotators, NO inter-annotator agreement reported (App. A limitations). Licence MIT for code and data release (Sec 3.5 / Sec 5). English, US-centric.

## Models / decoding / judge (Sec 4)
Six frontier models (Gemini 3 Pro/Flash, GPT-5/5.2, Claude Sonnet/Opus 4.5), native multimodal PDF API, zero-shot, default API parameters. Judge: Gemini 2.5 Flash, pass threshold 0.7; Levenshtein threshold 0.8 for fuzzy. No repeats/seeds reported, no CIs. LLM-as-judge for free-text and array matching is a measurement-noise risk (inference).

## Headline numbers
- Aggregate valid JSON 107/210 = 51%; aggregate pass rate 844/18,516 = 4.6% (Sec 4.1, Table 5). Best model Gemini 3 Flash 6.9% (213/3086), validity 25/35.
- SEC 10-K/Q: 0 valid for all models, 369-field schema = 84% of all field evaluations (15,498/18,516) (Sec 4.1, Table 9).
- Excluding 10-K/Q pass rate 28.0% (Sec 4.1); accuracy among valid outputs 72.9% (65.0-80.4%) but "biased sample" (Sec 4.1, Table 5).
- Valid != correct: sports 90% valid (27/30) but 12.5% pass (45/360) (Sec 4.1, Table 5).
- Failure modes of 103 invalid outputs: empty 41, trailing comma 31, PDF page limit 20, truncated 9, context 2 (Table 7).
- Structured-output (constrained decoding) APIs made things worse: validity 51% -> 37% (77/210), best pass rate 6.9% -> 5.5% (Sec 4.3, Table 8); resume schema rejected outright by all providers (0/42); GPT-5 credit pass 86.9% -> 70.0%. Authors' explanation (grammar complexity; no room for graceful degradation, Sec 4.3) is speculative ("may contribute").
- Dominant predictors: schema breadth and total output volume, not nesting depth or doc length (Sec 4.2, Table 6).

## Limitations noticed
Tiny N (35 docs; fully confounded model x domain x provider API limits, e.g. Claude 100-page limit zeroes credit agreements), no IAA, LLM judge, single prompt, and many results are provider-limitation artefacts rather than extraction quality. Text refers to "Tables 9-13" per-domain tables; Table 14 content not read.

## Relevance to SchemaRisk
- Strongest published evidence in this set that valid JSON is far from correct JSON (Sec 4.1) -- established; do not claim.
- Closest to the null-semantics claim: explicit present/null/MISSING taxonomy with different downstream risk framing (Sec 3.3). SchemaRisk's novelty must be the finer evidence states (observed/absent/N-A/ambiguous/contradictory/partial), annotation, and decision-cost, not "distinguishing null from missing".
- Constrained-decoding comparison (Sec 4.3) is directly relevant for B-series baselines: provider-side constrained decoding can reduce both validity and accuracy on large schemas; SchemaRisk should keep decoding as an explicit factor.
- Possible reusable asset: MIT-licensed evaluator and gold; not usable as an uncertainty-state dataset because gold has a single null.
