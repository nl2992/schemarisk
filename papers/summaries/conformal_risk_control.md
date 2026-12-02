# Conformal Risk Control (Angelopoulos, Bates, Fisch, Lei, Schuster; arXiv:2208.02814v4, 13 Jun 2025, stat.ME) -- guarantee-focused summary

Source: papers/extracted/conformal_risk_control.txt. **Read depth: Sec 1-2 (theory) and Sec 3.1-3.4 numeric examples read; Sec 4 extensions skimmed (4.1-4.3 headings and statements read); Appendix proofs NOT read (proof of Thm 1 in main text read).**
Venue status: this file is arXiv v4. Published version believed ICLR 2024 (also cited as "Angelopoulos et al., 2024" in crc_certify_llm.txt, Sec 1); the extracted text itself does not state a venue, so venue = UNVERIFIED from the file.

## Guarantee
Setting (Sec 1.1): exchangeable non-increasing random functions L_i(lambda) in (-inf, B]. Choose lambda_hat = inf{lambda : n/(n+1) R_hat_n(lambda) + B/(n+1) <= alpha} (Eq. 4; lambda_max if empty). Theorem 1 (Sec 2.1): if L_i non-increasing, right-continuous, L_i(lambda_max) <= alpha, sup L_i <= B a.s., then E[L_{n+1}(lambda_hat)] <= alpha. Proof is a short exchangeability argument over the (n+1)-multiset (Sec 2.1). Theorem 2 (Sec 2.2): with i.i.d., L_i >= 0 and no atoms in the jump function, E[L_{n+1}(lambda_hat)] >= alpha - 2B/(n+1) (tight up to O(1/n)).
Key properties for SchemaRisk:
- The guarantee is in EXPECTATION, marginal over calibration and test draws. It is not a high-probability (1 - delta) statement about the realised calibration set; conformal risk control as stated gives no PAC-style statement (Sec 1.2 contrasts with "risk control in high probability [17-19]", i.e. LTT/RCPS lineage).
- MONOTONICITY IS REQUIRED. Prop. 1 (Sec 2.4): for non-monotone losses there is a loss with E[L(lambda_hat)] >= B - epsilon, i.e. risk control can fail arbitrarily. Corollary 1: monotonise via sup over lambda' >= lambda; the result is only powerful if the loss is near-monotone. A selective-acceptance loss with an "abstain" action is not generally monotone in a single threshold unless constructed so; this is a design check for any SchemaRisk use of plain CRC.
- It is a statement about one scalar loss per example; per-field correlations inside a document are absorbed if the document is the exchangeable unit.
- Extensions: distribution shift via weights/TV bound (Sec 4.1), quantile risk control (Sec 4.2), multiple risks (Sec 4.3, Prop. 5), adversarial and U-risk (Sec 4.4-4.5). Not read in detail.

## Examples (Sec 3; numbers are mean +/- sd over 1000 random splits)
- Tumor segmentation FNR, alpha = 0.1, n = 1000: mean risk 0.0987, sd 0.0114 (Sec 3.1).
- MS COCO multilabel FNR, alpha = 0.1, n = 4000: 0.0996, sd 0.0052 (Sec 3.2).
- Hierarchical ImageNet graph distance (Sec 3.3): alpha = 0.05, mean 0.0499, sd 0.0011.
- Open-domain QA token-F1 on Natural Questions with DPR retriever-reader, alpha = 0.3, n = 2500 calibration / 1110 test: 0.2996, sd 0.0150 (Sec 3.4). Only NLP example; no structured extraction, no abstention.

## What it does not give SchemaRisk
No selective prediction/abstention in the reject-option sense, no high-probability guarantee, no null semantics. It is the marginal-expectation counterpart to LTT's high-probability multiple testing (see learn_then_test.md). SchemaRisk's charter correctly uses LTT for a (1 - delta) statement and states "No new guarantee is claimed".
