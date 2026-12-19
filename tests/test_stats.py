import numpy as np

from abtoolkit.sim import peeking_false_positive_rate
from abtoolkit.stats import benjamini_hochberg, cuped_adjust, holm, sample_size_per_arm, two_proportion_p


def test_sample_size_matches_textbook_range():
    assert 30_000 < sample_size_per_arm(0.05, 0.10) < 33_000


def test_equal_groups_give_p_of_one():
    assert two_proportion_p(50, 1000, 50, 1000) == 1.0


def test_holm_known_example():
    p = np.array([0.01, 0.04, 0.03, 0.005])
    assert holm(p).tolist() == [True, False, False, True]


def test_benjamini_hochberg_known_example():
    p = np.array([0.001, 0.008, 0.039, 0.041, 0.042, 0.06, 0.074, 0.205, 0.212, 0.216])
    assert benjamini_hochberg(p).sum() == 2


def test_cuped_keeps_the_mean_and_cuts_the_variance():
    rng = np.random.default_rng(0)
    pre = rng.normal(10, 3, 5000)
    y = 10 + 0.7 * (pre - 10) + rng.normal(0, 2, 5000)
    adj = cuped_adjust(y, pre)
    assert abs(adj.mean() - y.mean()) < 1e-9
    assert adj.var() < 0.7 * y.var()


def test_peeking_inflates_false_positives():
    peek, once = peeking_false_positive_rate(sims=300)
    assert peek > 0.12 and once < 0.10
