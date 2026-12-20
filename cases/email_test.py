"""A real experiment readout: which email should a retailer send?

Data: Kevin Hillstrom's MineThatData E-Mail Analytics Challenge (2008), a public
randomized test on 64,000 customers who bought in the past year. A third got a
men's merchandise email, a third a women's email, a third no email. Over the next
two weeks the data records whether each customer visited the site, bought, and spent.

The readout answers the questions a product or marketing lead would ask:
  1. Did each email change visits, purchases and spend? (with 95% intervals)
  2. Are the wins real once we test 6 effects at once? (Holm correction)
  3. How much tighter are the spend estimates with CUPED, using past-year spend?
  4. Does the men's email work for people who only bought women's items? (one planned split)
  5. What is the lift per 100,000 emails?

Run: python cases/email_test.py   (data: sh cases/get_data.sh)
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from abtoolkit.stats import cuped_adjust, diff_ci, holm, two_proportion_p

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "hillstrom.csv"
OUT = ROOT / "reports" / "email_test.json"
ARMS = {"control": "No E-Mail", "mens": "Mens E-Mail", "womens": "Womens E-Mail"}
METRICS = ["visit", "conversion", "spend"]


def effect(c: pd.Series, t: pd.Series, metric: str) -> dict:
    d, lo, hi = diff_ci(c.to_numpy(float), t.to_numpy(float))
    if metric == "spend":
        from scipy import stats

        p = float(stats.ttest_ind(t, c, equal_var=False).pvalue)
    else:
        p = two_proportion_p(int(c.sum()), len(c), int(t.sum()), len(t))
    return {"control": float(c.mean()), "treated": float(t.mean()), "diff": d, "ci_low": lo, "ci_high": hi,
            "rel_lift": d / c.mean() if c.mean() else float("nan"), "p": p}


def readout(df: pd.DataFrame) -> dict:
    res: dict = {"n": {k: int((df.segment == v).sum()) for k, v in ARMS.items()}, "effects": {}}
    ctrl = df[df.segment == ARMS["control"]]
    for arm in ("mens", "womens"):
        tr = df[df.segment == ARMS[arm]]
        for m in METRICS:
            res["effects"][f"{arm}_{m}"] = effect(ctrl[m], tr[m], m)
    keys = list(res["effects"])
    rej = holm(np.array([res["effects"][k]["p"] for k in keys]))
    for k, r in zip(keys, rej):
        res["effects"][k]["holm_significant"] = bool(r)

    # Head to head: the two emails against each other (not in the Holm family above).
    m_, w_ = df[df.segment == ARMS["mens"]], df[df.segment == ARMS["womens"]]
    res["mens_vs_womens"] = {m: effect(w_[m], m_[m], m) for m in METRICS}
    # How well past-year spend predicts spend in the test window, in the control arm.
    res["corr_history_spend"] = float(np.corrcoef(ctrl.history, ctrl.spend)[0, 1])
    res["share_spending_zero"] = float((df.spend == 0).mean())

    # CUPED on spend: past-year spend ("history") explains part of who spends now.
    res["cuped_spend"] = {}
    for arm in ("mens", "womens"):
        both = df[df.segment.isin([ARMS["control"], ARMS[arm]])]
        adj = cuped_adjust(both.spend.to_numpy(float), both.history.to_numpy(float))
        is_t = (both.segment == ARMS[arm]).to_numpy()
        raw = diff_ci(both.spend[~is_t].to_numpy(float), both.spend[is_t].to_numpy(float))
        cup = diff_ci(adj[~is_t], adj[is_t])
        res["cuped_spend"][arm] = {"raw_width": raw[2] - raw[1], "cuped_width": cup[2] - cup[1],
                                   "width_cut": 1 - (cup[2] - cup[1]) / (raw[2] - raw[1]),
                                   "cuped_diff": cup[0], "cuped_ci": [cup[1], cup[2]]}

    # One planned split: customers who bought only women's items last year.
    w_only = df[(df.womens == 1) & (df.mens == 0)]
    res["mens_email_on_womens_only_buyers"] = effect(
        w_only[w_only.segment == ARMS["control"]].visit, w_only[w_only.segment == ARMS["mens"]].visit, "visit")
    res["mens_email_on_womens_only_buyers"]["n"] = len(w_only)

    per100k = {}
    for arm in ("mens", "womens"):
        e = res["effects"]
        per100k[arm] = {"extra_visits": e[f"{arm}_visit"]["diff"] * 1e5,
                        "extra_orders": e[f"{arm}_conversion"]["diff"] * 1e5,
                        "extra_spend": e[f"{arm}_spend"]["diff"] * 1e5,
                        "extra_spend_ci": [e[f"{arm}_spend"]["ci_low"] * 1e5, e[f"{arm}_spend"]["ci_high"] * 1e5]}
    res["per_100k_emails"] = per100k
    return res


def main() -> None:
    df = pd.read_csv(DATA)
    res = readout(df)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=2, default=float))
    for k, v in res["effects"].items():
        print(f"{k:18s} ctrl {v['control']:.4f} trt {v['treated']:.4f} diff {v['diff']:+.4f} "
              f"({v['ci_low']:+.4f} to {v['ci_high']:+.4f}) p={v['p']:.2g} holm={v['holm_significant']}")
    print(json.dumps({"cuped": res["cuped_spend"], "split": res["mens_email_on_womens_only_buyers"],
                      "per100k": res["per_100k_emails"], "n": res["n"]}, default=float)[:1400])


if __name__ == "__main__":
    main()
