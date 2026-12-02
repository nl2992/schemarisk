"""Document-level Learn-then-Test (fixed-sequence, binomial p-values).

Unit of exchangeability = DOCUMENT (fields within a document are dependent and are never treated as independent).
Document loss at threshold t: 1 if ANY accepted field (confidence >= t) is unsupported by the document, else 0.
Target (unconditional document risk): P(any unsupported accepted field) <= alpha, with probability >= 1-delta over
the calibration sample (high-confidence guarantee conditional on the calibration set). This is NOT per-field risk
and NOT risk conditional on acceptance; those need their own estimands.
Thresholds are tested from most conservative (highest t) downward; the first failure stops the sequence (valid FWER control).
"""
import numpy as np
from scipy.stats import binom


def doc_losses(conf, unsupported, doc_ids, t):
    """conf, unsupported: per-field arrays; returns per-document 0/1 loss at threshold t."""
    _, inv = np.unique(doc_ids, return_inverse=True)
    bad = ((conf >= t) & unsupported).astype(int)
    return (np.bincount(inv, weights=bad, minlength=inv.max() + 1) > 0).astype(float)


def ltt_threshold(conf, unsupported, doc_ids, alpha, delta, grid=None):
    grid = np.unique(np.r_[conf, 1.0 + 1e-9]) if grid is None else np.sort(grid)
    n = len(np.unique(doc_ids)); chosen = 1.0 + 1e-9
    for t in grid[::-1]:
        k = int(doc_losses(conf, unsupported, doc_ids, t).sum())
        p = binom.cdf(k, n, alpha)       # H0: risk > alpha ; small p => reject
        if p <= delta:
            chosen = t
        else:
            break
    return chosen
