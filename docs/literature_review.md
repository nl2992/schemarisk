# Literature review (Phase 0)

Status: Phase 0 literature pass done on 2026-12-02. The seven mandatory papers were read from the extracted text (per-paper depth is stated in `papers/summaries/*.md` and `papers/comparison_matrix.csv`). The web search is a single-session sweep, not a systematic review. Items marked UNVERIFIED rest on a search snippet or an abstract page only. Nothing here establishes that no prior work exists; every "not found" means "not found in this sweep".

Classification vocabulary follows NOVELTY_DOSSIER.md: Established / Incremental / Potentially novel / Directly contradicted / Unverified.

## 1. Landscape

Five strands touch SchemaRisk. None combines them.

1. **Structured-output validity and decoding.** JSONSchemaBench (Geng et al., arXiv:2501.10868, 2025; ~10K real schemas, six decoding frameworks) and StructureBench (IJCAI-26) measure syntax and schema compliance. StructureBench reports that constrained decoding fixes syntax but does not reliably help semantics (Table 4: cSBR 70.5% on schema-aligned tasks, 1.5% on meaning-bound tasks, Python CIR 97.6%). XGrammar (Dong et al., arXiv:2411.15100, MLSys 2025) is an engine paper about speed (up to 100x per-token latency reduction claimed in the abstract), not accuracy. Tam et al., "Let Me Speak Freely?" (arXiv:2408.02442, EMNLP 2024 Industry) found format restrictions can reduce reasoning accuracy. Outlines is Apache-2.0 (license page found via search); Guidance is MIT only per a third-party page (UNVERIFIED against the repo).
2. **Extraction benchmarks with a null notion.** Ferguson et al. ExtractBench (arXiv:2602.12247) has present / null / MISSING. Thomas and Vince (EMNLP 2026 Industry) have a four-outcome scheme (correct, missing, hallucinated, correctly absent). Zhang et al. ExtractBench (arXiv:2607.29677, a different benchmark with the same name) requires null for unanswered fields and adds box-level grounding. Murin (arXiv:2606.05970) uses yes / no / not_documented and finds most disagreement sits on "absence versus silence".
3. **Valid-but-wrong.** Validity-Fidelity Gap (Findings IJCNLP-AACL 2026), ExtractBench (valid 90% but pass 12.5% on sports, Table 5), StructureBench. This is established and the dossier is right not to claim it.
4. **Abstention and unanswerability outside extraction.** SQuAD 2.0 (Rajpurkar, Jia, Liang, ACL 2018, arXiv:1806.03822; 53,775 unanswerable questions) and FewRel 2.0 NOTA (Gao et al., EMNLP-IJCNLP 2019, arXiv:1910.07124) formalise "the input does not support any answer". Know Your Limits (arXiv:2407.18418) surveys LLM abstention. None targets nested multi-field schemas or distinguishes why an answer is missing.
5. **Distribution-free risk control.** CRC (ICLR 2024), LTT (Annals of Applied Statistics 2025, per a secondary listing; DOI 10.1214/24-AOAS1998 UNVERIFIED on publisher page), and applications to LLM extraction: Kotte (arXiv:2606.29054) for structured generation and Shrestha and Kim (arXiv:2603.00924) for entity-level FDR control in medical extraction.

## 2. Closest competitors and precise differences

| Work | What it already does | What SchemaRisk would add (claim to test, not assume) |
|---|---|---|
| ExtractBench, Ferguson (Sec 3.3) | Present/null/MISSING; omission vs hallucination | Gold null is one state. SchemaRisk would split why a field is empty and price the split. Established: null-vs-missing is already in the evaluator. |
| 1,114 Documents (Sec 4, Table 4-5, App. D) | Four outcome types; over-abstention measured; correct absence credited; cites Codd applicable/inapplicable and says it is NOT that | Epistemic state of the source, not outcome type of the extractor; ambiguous fields were dropped from scoring there. Their present-fields-only accuracy differs by 0.3pp corpus-wide, so the "null inflates accuracy" story is small in aggregate (up to 7.3pp per category). |
| Zhang ExtractBench (2607.29677) | Null rule, value F1, word/page grounding | Evidence provenance is already benchmarked. SchemaRisk must not claim evidence spans as novel; only the states and cost framing remain. |
| Murin (2606.05970) | Three-way label, kappa on absence-vs-silence | Direct warning that the absent/not-documented line is unstable even for a three-state set. |
| Kotte (2606.29054), comparator B7 | LTT-style fixed-sequence certification, abstention floor (mu-alpha)/(1-alpha), conditional-on-emit risk, whole-output abstain | SchemaRisk targets unconditional document risk P(any accepted field unsupported), multi-action layer, loss-matrix utility. Single author, preprint, code unreleased, JSON dataset is template-based (App. L); not reproducible today. |
| Shrestha and Kim (2603.00924) | Per-category entity-level FDR thresholds on extraction, 9-13% rejection (abstract) | Entity unit, expectation guarantee, no document level. Closest published "selective extraction with risk control"; cite and differentiate. |
| Validity-Fidelity Gap | Validity metrics blind to fidelity | Different failure (format drift). Useful as a scorer-artefact warning. |
| StructureBench | Decoder effects | No absence semantics. |
| DocuBench (DocuPipe) | See section 3 | Scoring treats one-sided blank as a miss; useless for absence semantics. |

Overall read of the competitor set: the evaluation-level distinction "no value present" vs "wrong value" is established by four papers. The finer states (inapplicable, ambiguous, contradictory, partial) as annotated gold labels with measured downstream cost were not found in this sweep, with the caveat that most of the 2026 papers were read at abstract level only.

## 3. Missed-prior-work report (web sweep)

Each entry: title, authors, venue/year, URL, overlap, status.

- **DocuBench.** DocuPipe/DocuBench. Public benchmark by DocuPipe; no paper, cite the repository (README, CITATION.cff). Repo https://github.com/DocuPipe/DocuBench, data https://huggingface.co/datasets/DocuPipe/DocuBench, leaderboard on HF Spaces. Size DISCREPANCY: README says 72 documents, HF dataset card says 50. License: code MIT; labels and schemas CC BY 4.0; source documents keep original licenses (listed in SOURCES.md / sources.json, not read). Scoring: macro field accuracy, order-independent arrays; blank both sides skipped, one-sided blank counts as a miss. Overlap: schema-guided extraction with nulls, no absence taxonomy. Do not confuse with DocBench (arXiv:2407.10701, document reading QA). Status: identity and license confirmed from README and card; document count UNVERIFIED which is current; per-document licenses NOT checked.
- **Zhang et al., ExtractBench: A Benchmark for Schema-Guided Enterprise Document Extraction.** B. Zhang, A. Lyjak, E. Stewart, Z. Li, S. Suo. arXiv:2607.29677 (v2, Aug 2026), preprint. https://arxiv.org/abs/2607.29677. 370 docs, 4,869 pages. Null for unanswered fields, correct null credited, grounding with boxes. Overlap: null semantics plus evidence provenance. Dataset license not confirmed (only the arXiv page license CC BY 4.0 seen). Read: abstract and first ~100k characters of HTML only. Naming collision with Ferguson et al.; any SchemaRisk text must cite both unambiguously.
- **ExtractBench Pro.** Zhang, Xu, Lyjak, Stewart, Suo. arXiv:2611.33791 (Nov 2026). https://arxiv.org/abs/2611.33791. Perfect-document rate (best <61%). Overlap: document-level correctness. Absence semantics UNVERIFIED. Abstract only.
- **Shrestha and Kim, Conformal Prediction for Risk-Controlled Medical Entity Extraction Across Clinical Domains.** arXiv:2603.00924 (v2 Mar 2026), preprint. https://arxiv.org/abs/2603.00924. Overlap: selective extraction with finite-sample-style FDR control; thresholds from 0.06 to 0.99 across categories (abstract). Differences: entity unit, expectation bound, no LTT. Details from a summariser on the HTML; tables not independently checked.
- **Murin, Measuring the sensitivity of LLM-based structured extraction to prompt, model, and schema choices in clinical discharge summaries.** arXiv:2606.05970 (Jun 2026). https://arxiv.org/abs/2606.05970. yes/no/not_documented; absence-vs-silence is where disagreement lives. Abstract only. Highest-relevance evidence for the merge risk.
- **sebis at CRF Filling 2026.** Sommer, Till, Matthes. CL4Health @ LREC 2026, arXiv:2606.13082. Two-stage presence-then-value pipeline that handles negated/uncertain/unknown states; macro-F1 0.55. Overlap: presence gating. Abstract only.
- **VAREX.** Barzelay et al. (IBM), arXiv:2603.15118, CVPR 2026 workshop supplemental found. 1,777 synthetic documents; below 4B parameters format compliance is the bottleneck. Overlap: extraction benchmark, synthetic ground truth; no absence taxonomy found. Abstract-level only.
- **LLMStructBench.** Tenckhoff, Koddenbrock, Rodner, arXiv:2602.14743 (Feb 2026), preprint. Structured data extraction and JSON validity over 22 models, five prompting strategies. Overlap: valid-but-semantically-wrong. Abstract only.
- **JSONSchemaBench** (Geng et al., arXiv:2501.10868, ICML 2025 listing seen). Overlap: decoding-framework comparison on ~10K schemas; no extraction fidelity. Code github.com/guidance-ai/jsonschemabench.
- **XGrammar** (Dong et al., arXiv:2411.15100, v3 May 2025; MLSys 2025 per StructureBench reference list). Engine paper; accuracy impact not its focus.
- **Outlines** (Willard and Louf, arXiv:2307.09702; repo dottxt-ai/outlines, Apache-2.0). **Guidance** (guidance-ai/guidance; license MIT per third-party source, UNVERIFIED). Official papers for these two are not independent accuracy studies.
- **Unanswerable QA / NOTA.** SQuAD 2.0 (arXiv:1806.03822, ACL 2018); Do We Know What We Don't Know? (Sulem, Hay, Roth, Findings EMNLP 2021, aclanthology 2021.findings-emnlp.385); FewRel 2.0 (EMNLP-IJCNLP 2019). Overlap: the "input does not support an answer" label. One class, not several kinds of non-answer.
- **Conflicting evidence.** ConfRAG (ACL 2026, aclanthology 2026.acl-long.11), DataRecycle (arXiv:2611.29206), ConflictBank, MISBENCH: contradictory sources in QA/RAG or web-evidence extraction. Overlap with the "contradictory" state. Snippets only (UNVERIFIED depth).
- **Abstention in structured outputs (practitioner).** MVRU/llm-abstention-evals (GitHub) separates "schema can express abstention" from "model uses it"; blog posts note constrained decoding can suppress refusals. Not peer reviewed; important for design: a nullable-only schema may make abstention unemittable.
- **Selective abstraction.** "When Should LLMs Be Less Specific?" arXiv:2602.11908 (NeurIPS 2026 poster listing). Free-text claim-level; analogous action set (reduce specificity vs drop). Snippet only.
- **Conformal/selective LLM line** already cited by Kotte: Quach et al. 2024, Mohri and Hashimoto 2024, Abbasi-Yadkori et al. 2024, Xu et al. A-RCPS 2024. Not individually read.

Searches that returned nothing relevant (not evidence of absence): "not applicable" as a defined separate label in LLM extraction (Murin and the CRF-filling paper are the nearest); document-level LTT for extraction; a nine-way or six-way absence ontology with decision-loss measurement.

## 4. Honest view: is the contribution incremental?

**Six-state ontology.** Mostly incremental as an ontology. Missing/present/null distinctions exist in four published evaluators; unanswerable and NOTA labels have a decade of precedent; database nulls (Codd, applicable vs inapplicable) are the textbook version of absent vs not-applicable and 1,114 Documents cites it. What I did not find is a gold-annotated multi-way absence/uncertainty label set with a measured price on downstream decisions. That is a gap in this sweep, not a proof. Two internal threats are more serious than novelty: (a) absent vs not-applicable may be unannotatable (the dossier already says so; Murin's finding on absence-versus-silence and 1,114 Documents' kappa 0.59 on enumerated fields, with shared absences inflating agreement, point the same way); (b) partial and ambiguous may overlap each other. If annotators cannot separate states, the six-state claim reduces to a three-state schema (value, uncertain/candidates, no-support), which is much closer to existing work.

**Decision-cost framing.** The value-of-information calculation (min expected loss over the partition a schema reveals) is textbook Bayesian decision theory and holds for any partition, so the exact statement is a restatement, not a theorem worth a claim. What can be new is the empirical measurement on real extraction data: how large the gap is, and whether it survives realistic loss matrices. Existing benchmarks score accuracy or F1; none in this sweep priced collapse by a loss matrix. Verdict: Incremental, potentially novel only if the measurement is large and robust.

**Calibrated decision layer.** Selective extraction with LTT/CRC is not claimable (Kotte; Shrestha and Kim). The document-level unconditional indicator is a design choice that is well suited to LTT (fixed denominator, binomial test) but the charter correctly claims no new guarantee. The five-action layer (accept / candidates / request evidence / defer / mark inapplicable) is a systems contribution; its value depends on whether the actions beat plain accept/abstain under the same risk budget (B6).

## 5. Three biggest novelty risks

1. **State-merge risk.** Annotators cannot separate absent from not-applicable or ambiguous from partial; the ontology collapses to three states, which the existing four-outcome and three-label schemes nearly cover.
2. **Scooping and framing risk from 2026 work.** Zhang ExtractBench (null + grounding), Shrestha and Kim (selective extraction with risk control), Kotte (CRC for structured generation), Murin (absence vs silence). Reviewers will see "selective + evidence + null" as combined already; the differentiator must be the state-level downstream cost and document-level control, stated narrowly.
3. **Baseline sufficiency risk.** A nullable field plus an abstention instruction (B1) plus a simple confidence threshold (B6) may recover most of the utility. If six-state structure beats a three-state schema by little under the same budgets, the contribution is the measurement that it does not matter.

## 6. Minimal experiment that would settle it

Small, annotation-first, no LLM budget beyond a pilot.

1. Build a gold set: 150-300 real documents (public; for example drawn from the 1,114-Documents Zenodo snapshot, MIT scorer and public sources, after license check) x 5-8 schema fields chosen so each state plausibly occurs. Two independent annotators label the six states plus value and evidence span. Report Cohen's kappa per state and the confusion matrix. Decision rule fixed in advance: merge any pair with kappa < 0.6 or confusion > 30%.
2. Compute the value of preserved states on the gold labels alone (no model): expected loss under null/populated collapse vs six-state vs merged-state partitions, for at least three declared loss matrices (cost of fabricating, of missing, of unnecessary review), paired bootstrap resampled over documents (documents, not fields, are the unit).
3. One model pass (single mid-size model, cached, hard max-calls per the budget rules) comparing B0 JSON, B1 nullable+abstention instruction, and SchemaRisk six-state schema, scored on decision loss and on document risk with document-level LTT at one alpha and delta; check realised abstention against the floor (mu-alpha)/(1-alpha).
4. Kill criteria: ontology claim dies if the post-merge state count is at most three, or if six-state vs three-state expected-loss gap has a bootstrap interval including zero under all loss matrices, or if B1 matches the decision layer within noise at equal budget. Then the paper becomes a measurement paper about null collapse. Label all synthetic data SYNTHETIC; do not tune on test documents.

## 7. Items for the user to decide

- Whether to download the 1,114-Documents snapshot (Zenodo; 35 insurance docs are by reference only) and DocuBench (resolve 50 vs 72) before the annotation pilot; neither was downloaded here.
- Whether to read Zhang ExtractBench and Murin in full; they were read at abstract/page level only.
