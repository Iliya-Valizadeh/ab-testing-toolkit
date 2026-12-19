# Where every number comes from

Every number in the README comes from one command. All data is simulated with fixed seeds.

Reproduce with `PYTHONPATH=src python -m abtoolkit`. It rewrites `reports/results.md`. Rerun on Dec 19 2026 gave the same file byte for byte.

| README claim | Value | Source | Command |
|---|---|---|---|
| Users per arm for a 10% relative lift on a 5% rate | 31,231 | `reports/results.md` line 5 | `python -m abtoolkit` |
| Simulated power at that size | 80.3% | `reports/results.md` line 5 | `python -m abtoolkit` |
| False positive rate, 14 looks, stop at first p below 0.05 | 22.1% | `reports/results.md` line 6 | `python -m abtoolkit` |
| False positive rate, one test at the end | 4.7% | `reports/results.md` line 6 | `python -m abtoolkit` |
| Interval width with CUPED against without | 0.188 against 0.235 | `reports/results.md` line 7 | `python -m abtoolkit` |
| Power with CUPED against without | 43% against 28% | `reports/results.md` line 7 | `python -m abtoolkit` |
| False winners out of 20 metrics, no correction | 1.04 | `reports/results.md` line 8 | `python -m abtoolkit` |
| Same with Holm | 0.059 | `reports/results.md` line 8 | `python -m abtoolkit` |
| Same with Benjamini-Hochberg | 0.068 | `reports/results.md` line 8 | `python -m abtoolkit` |
| Test count | 6 | `tests/test_stats.py` | `PYTHONPATH=src python -m pytest -q` |

"About a fifth" in the README is the CUPED width ratio 0.80 in `reports/results.md`.
