"""Core statistics for A/B tests. Everything here is plain numpy and scipy."""

from __future__ import annotations

import numpy as np
from scipy import stats


def sample_size_per_arm(p_base: float, rel_lift: float, alpha: float = 0.05, power: float = 0.8) -> int:
    """Users needed in each arm to detect a relative lift in a conversion rate (two sided z test)."""
    p2 = p_base * (1 + rel_lift)
    z_a, z_b = stats.norm.ppf(1 - alpha / 2), stats.norm.ppf(power)
    var = p_base * (1 - p_base) + p2 * (1 - p2)
    return int(np.ceil((z_a + z_b) ** 2 * var / (p2 - p_base) ** 2))


def two_proportion_p(x1: int, n1: int, x2: int, n2: int) -> float:
    """Two sided p-value for a difference in conversion rates (pooled z test)."""
    p = (x1 + x2) / (n1 + n2)
    se = np.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    return float(2 * stats.norm.sf(abs((x2 / n2 - x1 / n1) / se))) if se > 0 else 1.0


def cuped_adjust(y: np.ndarray, x_pre: np.ndarray) -> np.ndarray:
    """CUPED: remove the part of the metric explained by the same user's pre-experiment value.

    Mean of the result equals the mean of y, so the treatment effect is not biased.
    Variance shrinks by about the squared correlation between y and x_pre.
    """
    theta = np.cov(y, x_pre, ddof=1)[0, 1] / np.var(x_pre, ddof=1)
    return y - theta * (x_pre - x_pre.mean())


def diff_ci(a: np.ndarray, b: np.ndarray, level: float = 0.95) -> tuple[float, float, float]:
    """Difference in means (b minus a) with a normal confidence interval."""
    d = b.mean() - a.mean()
    se = np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    z = stats.norm.ppf(1 - (1 - level) / 2)
    return float(d), float(d - z * se), float(d + z * se)


def holm(p: np.ndarray, alpha: float = 0.05) -> np.ndarray:
    """Holm-Bonferroni: boolean array of rejected hypotheses, controls the chance of any false positive."""
    order = np.argsort(p)
    reject = np.zeros(len(p), dtype=bool)
    for rank, i in enumerate(order):
        if p[i] <= alpha / (len(p) - rank):
            reject[i] = True
        else:
            break
    return reject


def benjamini_hochberg(p: np.ndarray, q: float = 0.05) -> np.ndarray:
    """Benjamini-Hochberg: boolean array of rejections, controls the share of false discoveries."""
    m = len(p)
    order = np.argsort(p)
    passed = p[order] <= q * (np.arange(1, m + 1) / m)
    reject = np.zeros(m, dtype=bool)
    if passed.any():
        reject[order[: np.max(np.nonzero(passed)[0]) + 1]] = True
    return reject
