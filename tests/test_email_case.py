import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

pytest.importorskip("pandas")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cases"))
import email_test


def _fake(n=6000, seed=0):
    rng = np.random.default_rng(seed)
    seg = rng.choice(list(email_test.ARMS.values()), n)
    lift = np.where(seg == "Mens E-Mail", 0.10, np.where(seg == "Womens E-Mail", 0.05, 0.0))
    visit = (rng.random(n) < 0.10 + lift).astype(int)
    conv = visit * (rng.random(n) < 0.1)
    spend = conv * rng.gamma(2, 50, n)
    womens = rng.integers(0, 2, n)
    return pd.DataFrame({"segment": seg, "visit": visit, "conversion": conv, "spend": spend,
                         "history": rng.gamma(2, 100, n), "womens": womens, "mens": 1 - womens})


def test_readout_finds_a_planted_lift():
    r = email_test.readout(_fake())
    assert r["effects"]["mens_visit"]["ci_low"] > 0.05
    assert r["effects"]["mens_visit"]["holm_significant"]
    assert r["mens_vs_womens"]["visit"]["diff"] > 0
    assert sum(r["n"].values()) == 6000


def test_no_lift_means_no_holm_win():
    df = _fake().assign(segment=lambda d: d.segment)
    rng = np.random.default_rng(5)
    df["visit"] = (rng.random(len(df)) < 0.1).astype(int)
    r = email_test.readout(df)
    assert not r["effects"]["mens_visit"]["holm_significant"]
