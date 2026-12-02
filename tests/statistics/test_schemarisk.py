import numpy as np

from schemarisk.methods.decision import LOSS_FIN, STATES, collapse_gap
from schemarisk.statistics.ltt_doc import doc_losses, ltt_threshold


def test_collapse_gap_nonnegative_and_zero_when_only_observed():
    pi = np.array([0.4, 0.2, 0.1, 0.1, 0.1, 0.1])
    base, gap = collapse_gap(pi)
    assert gap > 0 and base["S3_enum_state"] <= base["S3b_merge_absent_na"] <= base["S0_nullable"]
    _, gap0 = collapse_gap(np.array([1.0, 0, 0, 0, 0, 0]))
    assert abs(gap0) < 1e-12


def test_distinct_states_have_distinct_best_actions():
    best = {s: int(np.argmin(LOSS_FIN[:, i])) for i, s in enumerate(STATES)}
    assert len(set(best.values())) >= 4  # states genuinely call for different actions under the declared loss


def _sim(n_docs, rng, fields=5):
    doc = np.repeat(np.arange(n_docs), fields)
    conf = rng.random(n_docs * fields)
    shared = np.repeat(rng.random(n_docs) < 0.3, fields)               # dependence within document
    unsupported = (rng.random(n_docs * fields) < np.where(shared, 0.5, 0.05) * (1.2 - conf))
    return conf, unsupported, doc


def test_ltt_document_risk_controlled_whp():
    rng = np.random.default_rng(0); alpha, delta, viol = 0.3, 0.1, 0
    for _ in range(200):
        c, u, d = _sim(300, rng); t = ltt_threshold(c, u, d, alpha, delta)
        c2, u2, d2 = _sim(5000, rng)
        viol += doc_losses(c2, u2, d2, t).mean() > alpha
    assert viol / 200 <= delta + 0.05
