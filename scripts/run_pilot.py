"""CPU smoke: downstream cost of evidence-state collapse over a grid of state prevalences and loss-matrix perturbations.
No model inference. Prevalences are ASSUMED scenarios, not measured; replace with annotated counts once documents exist."""
import pathlib
import sys

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from schemarisk.methods.decision import LOSS_FIN, STATES, collapse_gap  # noqa: E402

rng = np.random.default_rng(0)
scen = {"mostly_observed": [.70, .12, .06, .05, .03, .04], "balanced": [.40, .20, .10, .10, .10, .10], "hard": [.25, .15, .10, .20, .15, .15]}
rows = []
for name, pi in scen.items():
    for rep in range(200):  # +/-50% multiplicative loss perturbation = sensitivity to the loss matrix
        L = LOSS_FIN * rng.uniform(0.5, 1.5, LOSS_FIN.shape) if rep else LOSS_FIN
        base, gap = collapse_gap(np.array(pi), L)
        rows.append([name, rep, base["S0_nullable"], base["S3_enum_state"], gap, gap / base["S0_nullable"]])
d = pd.DataFrame(rows, columns=["scenario", "rep", "loss_S0", "loss_S3", "gap", "rel_gap"])
(ROOT / "artifacts/tables").mkdir(parents=True, exist_ok=True)
d.to_csv(ROOT / "artifacts/tables/collapse_gap_smoke.csv", index=False)
print(d.groupby("scenario")[["loss_S0", "loss_S3", "rel_gap"]].describe().loc[:, [("rel_gap", "min"), ("rel_gap", "mean"), ("rel_gap", "max")]].round(3).to_string())
print("declared-loss-matrix gap:", d[d.rep == 0].set_index("scenario")[["loss_S0", "loss_S3", "gap", "rel_gap"]].round(3).to_string())
