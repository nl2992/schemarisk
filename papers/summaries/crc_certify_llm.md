# When Can Conformal Risk Control Certify LLM Outputs? (Kotte, arXiv:2606.29054v2, 7 Sep 2026) -- analytical summary

Source: papers/extracted/crc_certify_llm.txt. **Read depth: main text Sec 1-6 read in full; Appendices E (Lemma E.1), J-M, N (Prop N.1 statement) read or skimmed; proofs in Appendices E.3-E.5, O, P, Q and Tables H.1-H.3, I.1, R.x NOT read.** Claims that rest on those are cited as stated in the main text.
Venue status: arXiv preprint (cs.LG), single independent author; no peer-reviewed venue stated (UNVERIFIED if published). Code "on publication" (Sec 6 / Limitations), so NOT yet reproducible from this text.
Role: comparator B7 in docs/comparators.md ("CRC-for-structured-generation").

## What it claims (self-described as "a synthesis of known distribution-free tools with new sharpenings and a constructive dual, not a new conformal primitive", Abstract)
1. Abstention floor (Prop. 3, Sec 2.2): if base risk mu = E[R] exceeds target alpha, any valid selective predictor with E[R | emit] <= alpha must abstain with probability >= (mu - alpha)/(M - alpha), M = ess sup R; attained by a two-point law with a perfect score. Proof is total expectation (Sec 2.2 proof sketch); authors admit "the algebra is elementary" (Sec 1) and that known-distribution achievability is classical (Chow 1970, El-Yaniv and Wiener 2010, Franc et al. 2023) (Sec 2.2, App. N).
2. Bound hierarchy Hoeffding ⊆ empirical Bernstein ⊆ e-CRC (betting) (Prop. 2): first inclusion is finite-sample only under a variance condition; second is asymptotic and empirical, "no deterministic finite-sample claim" (Sec 2.1). Reversal frontier alpha*(n, delta) and Pareto necessity (Prop. 7, proofs in App. O, not read).
3. Negative shift result: static CRC and ACI violate the target on 14/16 cross-dataset transfers; a full-feedback anytime-valid monitor (SAVeR-FF) certifies 0/16 violations (Sec 3.5-3.6); emit-only obstruction (Prop. 8, App. Q.3, not read). Authors disclaim novelty for the monitor (A-RCPS, Conformal Selective Acting, anytime-valid CRC; Sec 3.6).

## Formal setup relevant to SchemaRisk
- Guarantee target (Sec 2): lambda* with E[R_task | s(X) >= lambda*] <= alpha w.p. >= 1 - delta over i.i.d. calibration data, R in [0,1]. This is a RISK CONDITIONAL ON ACCEPTANCE (emitted-risk), a ratio estimand. It is not unconditional document risk P(accepted and wrong), and it is not per-field. Charter separates the three estimands; this paper only covers the conditional one.
- Procedure: grid of 200 thresholds, candidates with n_lambda >= 20, descending fixed-sequence scan with early stop, each test at level delta, family-wise error argued via LTT-style fixed sequence (Lemma E.1, App. E.2). Validity holds conditional on calibration scores, no monotonicity needed. The paper notes an earlier pipeline version without this rule (Provenance note, App. E.2) -- i.e. the original results used an invalid scan; headline numbers are from the corrected one.
- Assumptions: i.i.d./exchangeable calibration and test; bounded loss; fixed score map (Prop. 6). All voided by shift (Sec 6 Limitations).
- Losses (Sec 2): R_NER = 1 - entity-F1, R_JSON = 1 - field-F1, R_QA = 1 - EM, R_CLS = 1 - correct. All are per-example scalar losses; abstention is per whole output.

## Experiments (Sec 3.1, Table M.1)
Six open-weight models (Qwen2.5 3B/7B/14B/72B-AWQ, Gemma-3 4B, Ministral 8B); 8 datasets: CoNLL-2003 (3,453), Few-NERD (2,000), WNUT-17 (1,287), TriviaQA (1,000), NQ Open (3,610), MMLU-STEM (400), MMLU-Humanities (400), JSON-Extract (600, template-based, source not named in main text). 60/40 calibration/test split, delta = 0.1, seeds 42-46, 716 configurations (3 bounds x model x dataset x score x alpha). Six scores: TM, NLL, SC, SE, EA, FC (Sec 3.1).
Headline numbers:
- Heuristic abstention violates user risk targets on 7.5-12.5% of settings (Abstract; Table H.4: entropy 12.5%, TM/SC 7.5%, CRC 0.0%). Note Table H.4 "reports only formally certified configurations" for CRC, so the 0% is conditional on certification (survivorship).
- Certified configs at strict targets: Hoeffding 51 (7.1%), Bernstein 72 (10.1%), e-CRC 80 (11.2%) of 716 (Table 2); 0 violations among certified at seed 42; pooled over 5 seeds 1/261, 1/361, 1/409 (Sec 3.4, Table J.1, App. J).
- Base risks mu: CoNLL 0.356, NQ 0.804, JSON 0.033 (Table 1); floor at alpha = 0.10 is 28.4% (CoNLL), 78.2% (NQ), 0% (JSON). Remark 5: 72B CoNLL mu = 0.24 => >= 15.6% abstention; 3B mu = 0.42 => >= 35.6%.
- Self-Consistency best score on 7/8 datasets; AUROC up to 0.82 on QA (Table 3); Token Margin 0.818 on JSON.
- Cross-dataset: 14/16 violations for static CRC and all gamma in [0.001, 0.1] (Sec 3.5).

## Limitations / weaknesses (analyst view)
- Single author, preprint, code unreleased, and the main structured-extraction dataset (JSON-Extract, n = 600) is template-based; the near-ceiling certification (mu = 0.033) "may partly reflect template regularity" (App. L). Thus the evidence for structured extraction is thin: the claim "structured generation" rests mostly on NER/QA/CLS.
- It treats extraction as whole-output accept/abstain with a continuous loss; no field-level abstention, no null/absence/inapplicability semantics, no notion of "unsupported by document", no candidate or evidence-request actions.
- Conditional-on-emit risk with n_lambda >= 20 per candidate; the certified rate collapses (1.3% for high-variance configurations, Table 2).
- Elementary floor; authors say so. The positive use for SchemaRisk is as a feasibility test: if base document risk is above alpha, any distribution-free method must abstain at least (mu - alpha)/(1 - alpha) of documents. SchemaRisk's document-level LTT should report this floor and the realised abstention vs floor.

## Relation to SchemaRisk (what B7 does and does not cover)
Overlap: selective acceptance for structured LLM outputs with distribution-free, finite-sample risk control via LTT-style fixed-sequence scan (Lemma E.1) -- this is the "selective extraction + conformal calibration per se" the dossier marks as not claimable.
Difference: SchemaRisk's guarantee is on P(any accepted field unsupported) per document (unconditional document risk; fields not independent), with a multi-action decision layer and utility under a loss matrix. B7 as published is a single scalar-loss, conditional-risk, accept/abstain design; it is a design pattern, not a ready baseline (no code). Adapted implementation only; label as such under the parity rule.
