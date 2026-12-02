"""Evidence states, loss matrices, and the value of preserving states.

Information-loss quantity (exact, no model needed): given state prevalence pi(s) and a loss matrix L[action, state],
a schema that reveals partition G of the states lets the decider pick one action per group. The minimum expected loss is
  sum_g min_a sum_{s in g} pi(s) L[a, s].
S0 (nullable) reveals {observed} vs {everything else}; S3 reveals all states. The gap is the downstream cost of collapse.
Loss matrices are declared per domain BEFORE results; sensitivity is reported over a grid, never tuned post hoc.
"""
import numpy as np

STATES = ["observed", "absent", "not_applicable", "ambiguous", "contradictory", "partial"]
ACTIONS = ["accept", "candidates", "request_evidence", "defer", "mark_inapplicable"]

# Declared a priori (financial-disclosure domain). Rows = actions, cols = STATES. Units: arbitrary cost.
LOSS_FIN = np.array([
    #  obs  abs  n/a  amb  con  par
    [0.0, 6.0, 6.0, 5.0, 8.0, 5.0],   # accept: wrong populated value is costly
    [1.0, 4.0, 4.0, 0.5, 1.0, 1.0],   # candidates
    [2.0, 0.5, 3.0, 2.0, 2.0, 0.5],   # request_evidence
    [3.0, 2.0, 2.0, 1.5, 0.5, 2.0],   # defer
    [6.0, 3.0, 0.0, 5.0, 6.0, 5.0],   # mark_inapplicable
])

SCHEMA_PARTITIONS = {
    "S0_nullable": [["observed"], ["absent", "not_applicable", "ambiguous", "contradictory", "partial"]],
    "S3_enum_state": [[s] for s in STATES],
    "S3b_merge_absent_na": [["observed"], ["absent", "not_applicable"], ["ambiguous"], ["contradictory"], ["partial"]],
}


def expected_loss(pi, L, partition):
    ix = {s: i for i, s in enumerate(STATES)}
    tot = 0.0
    for g in partition:
        cols = [ix[s] for s in g]
        tot += min(sum(pi[c] * L[a, c] for c in cols) for a in range(L.shape[0]))
    return tot


def collapse_gap(pi, L=LOSS_FIN):
    base = {k: expected_loss(pi, L, v) for k, v in SCHEMA_PARTITIONS.items()}
    return base, base["S0_nullable"] - base["S3_enum_state"]


def collapse_rate(pi):
    """Share of documents/fields whose non-observed state is mapped to the same output as another non-observed state."""
    return float(sum(pi[1:]))
