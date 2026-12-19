"""Simulations that show what goes wrong when tests are read the wrong way. All data is simulated."""

from __future__ import annotations

import numpy as np

from .stats import benjamini_hochberg, cuped_adjust, diff_ci, holm, sample_size_per_arm, two_proportion_p


def power_by_simulation(p_base: float, rel_lift: float, n: int, sims: int = 2000, seed: int = 0) -> float:
    """Share of simulated tests that detect a true lift at the 5% level."""
    rng = np.random.default_rng(seed)
    hits = 0
    for _ in range(sims):
        x1, x2 = rng.binomial(n, p_base), rng.binomial(n, p_base * (1 + rel_lift))
        hits += two_proportion_p(x1, n, x2, n) < 0.05
    return hits / sims


def peeking_false_positive_rate(
    looks: int = 14, n_per_look: int = 500, p: float = 0.05, sims: int = 2000, seed: int = 1
) -> tuple[float, float]:
    """Both arms have the same true rate. Return the false positive rate if you stop at the first
    p below 0.05 over `looks` daily checks, and if you test only once at the end."""
    rng = np.random.default_rng(seed)
    peek = once = 0
    for _ in range(sims):
        a, b = rng.binomial(1, p, (looks, n_per_look)), rng.binomial(1, p, (looks, n_per_look))
        pvals = [
            two_proportion_p(a[: k + 1].sum(), (k + 1) * n_per_look, b[: k + 1].sum(), (k + 1) * n_per_look)
            for k in range(looks)
        ]
        peek += min(pvals) < 0.05
        once += pvals[-1] < 0.05
    return peek / sims, once / sims


def cuped_gain(n: int = 5000, rho: float = 0.6, lift: float = 0.03, sims: int = 500, seed: int = 2) -> dict[str, float]:
    """Compare interval width and power with and without CUPED when a pre-period metric correlates with the outcome."""
    rng = np.random.default_rng(seed)
    w_raw = w_cup = p_raw = p_cup = 0.0
    for _ in range(sims):
        pre = rng.normal(10, 3, 2 * n)
        y = 10 + rho * (pre - 10) + rng.normal(0, 3 * np.sqrt(1 - rho**2), 2 * n)
        y[n:] += lift * 3  # true effect in the treatment half, in standard deviations of the metric
        adj = cuped_adjust(y, pre)
        for arrays, which in (((y[:n], y[n:]), "raw"), ((adj[:n], adj[n:]), "cup")):
            d, lo, hi = diff_ci(*arrays)
            if which == "raw":
                w_raw += hi - lo
                p_raw += lo > 0
            else:
                w_cup += hi - lo
                p_cup += lo > 0
    return {"width_raw": w_raw / sims, "width_cuped": w_cup / sims, "power_raw": p_raw / sims, "power_cuped": p_cup / sims}


def many_metrics(m: int = 20, sims: int = 2000, seed: int = 3) -> dict[str, float]:
    """No metric has a real effect. Average count of metrics called significant under each rule."""
    rng = np.random.default_rng(seed)
    raw = h = bh = 0
    for _ in range(sims):
        p = rng.uniform(size=m)  # under no effect, p-values are uniform
        raw += (p < 0.05).sum()
        h += holm(p).sum()
        bh += benjamini_hochberg(p).sum()
    return {"uncorrected": raw / sims, "holm": h / sims, "benjamini_hochberg": bh / sims}


def report() -> str:
    n = sample_size_per_arm(0.05, 0.10)
    peek, once = peeking_false_positive_rate()
    c = cuped_gain()
    mm = many_metrics()
    return "\n".join(
        [
            "# Simulation results",
            "",
            "All data is simulated. Seeds are fixed, so rerunning gives the same numbers.",
            "",
            f"- Sample size: detecting a 10% relative lift on a 5% conversion rate needs {n:,} users per arm. "
            f"Simulated power at that size: {power_by_simulation(0.05, 0.10, n):.1%} (target 80%).",
            f"- Peeking: with no real effect, checking 14 times and stopping at the first p below 0.05 gives a "
            f"{peek:.1%} false positive rate. Testing once at the end gives {once:.1%}.",
            f"- CUPED at correlation 0.6: interval width {c['width_raw']:.3f} without, {c['width_cuped']:.3f} with "
            f"(ratio {c['width_cuped'] / c['width_raw']:.2f}). Power {c['power_raw']:.0%} without, {c['power_cuped']:.0%} with.",
            f"- 20 metrics and no real effect: {mm['uncorrected']:.2f} metrics called significant on average with no "
            f"correction, {mm['holm']:.3f} with Holm, {mm['benjamini_hochberg']:.3f} with Benjamini-Hochberg.",
            "",
        ]
    )


if __name__ == "__main__":
    text = report()
    print(text)
