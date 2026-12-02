# Novelty dossier (SchemaRisk (Paper 11))
**Provisional, self-assessed, not independently reviewed.**

Valid-but-wrong JSON, selective extraction and CRC are established (do not claim). Closest: StructureBench, ExtractBench, 1,114-Documents, Validity-Fidelity Gap, CRC-certify-LLM (all fetched, unsummarised). Candidate: six-state evidence ontology with measured downstream cost; states may merge if annotators cannot separate them (absent vs not-applicable is the likely failure). Status: *Incremental to potentially novel*.

Classification vocabulary: Established / Incremental / Potentially novel / Directly contradicted / Unverified. Nothing here is yet classified as Potentially novel with evidence; do not claim absence of prior work from the failure of an initial search.

## Phase 0 literature outcome (2026-12-02; reader-reported; see docs/literature_review.md and papers/summaries/)
- Null semantics are already in print: ExtractBench (Ferguson et al.) has present / null / MISSING (Sec. 3.3); the 1,114-Documents paper has four outcomes and cites Codd's applicable/inapplicable distinction (Sec. 4); a different 2026 'ExtractBench' (arXiv 2607.29677, abstract and HTML only) requires null for unanswered fields; Murin (arXiv 2606.05970) finds most disagreement is 'absence versus silence'. Entity-level selective extraction with FDR control exists (Shrestha and Kim, arXiv 2603.00924; tables unchecked).
- B7 (CRC for structured generation, arXiv 2606.29054) is a single-author preprint with no released code and a template-based JSON dataset; its guarantee is risk conditional on acceptance, while ours is unconditional document risk.
- LTT (1-delta, data-independent test order, no monotonicity needed) and CRC (expectation, monotone loss) differ; the document-level indicator keeps a fixed denominator, so the binomial test is clean.
- Constrained decoding: ExtractBench structured-output mode lowered validity 51% -> 37% (Table 8); StructureBench: constrained decoding fixes syntax, not semantics (Table 4). No independent accuracy study of XGrammar, Outlines or Guidance found.
- DocuBench = DocuPipe/DocuBench (GitHub and HF), no paper (CITATION.cff); 72 documents (README) vs 50 (HF card); code MIT, labels/schemas CC BY 4.0, source documents keep original licences (unaudited); one-sided blank fields score as a miss, so it is unsuitable for absence semantics. Nothing downloaded.
- **Verdict (reader):** the six-state ontology is incremental; the decision-cost framing is potentially novel only as an empirical measurement (the value-of-information calculation is textbook, and my 71% 'collapse gap' came from my own assumed matrix).
- Risks: (1) states may merge (absent vs not-applicable; ambiguous vs partial); (2) combined prior art across ExtractBench, Shrestha and Kim, Kotte and Murin; (3) a nullable field plus abstention prompt plus confidence threshold may recover most utility.
- Minimal experiment: two-annotator kappa per state, a no-model value-of-information gap over real documents, one cached model pass, pre-registered kill criteria.
