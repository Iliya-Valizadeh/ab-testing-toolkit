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
| Customers in the email test | 64,000 | `reports/email_test.json#n` | `python cases/email_test.py` |
| CUPED spend interval width cut | 0.02% | `reports/email_test.json#cuped_spend` | `python cases/email_test.py` |
| Share of customers with zero spend | 99.1% | `reports/email_test.json#share_spending_zero` | `python cases/email_test.py` |
| Correlation of past and current spend | 0.015 | `reports/email_test.json#corr_history_spend` | `python cases/email_test.py` |
| Every number in cases/email_test.md | see file | `reports/email_test.json` | `python cases/email_test.py` |
| Test count | 8 | `tests/` | `PYTHONPATH=src python -m pytest -q` |
| Men's email visit lift against no email | 7.7 points (7.0 to 8.3) | `reports/email_test.json#effects.mens_visit` | `python cases/email_test.py` |
| Same lift for customers who only bought women's items | 7.1 points (6.1 to 8.0) | `reports/email_test.json#mens_email_on_womens_only_buyers` | `python cases/email_test.py` |

"About a fifth" in the README is the CUPED width ratio 0.80 in `reports/results.md`.
