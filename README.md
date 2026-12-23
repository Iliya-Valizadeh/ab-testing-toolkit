# A/B testing toolkit

Small, tested functions for reading A/B tests correctly, with simulations that show what
goes wrong when you read them the wrong way.

## In plain words

An A/B test shows two groups of users two versions of something and asks which version
did better. It is easy to fool yourself. You can stop the test the first time it looks
good, test twenty metrics and report the one that moved, or run it with too few users to
see a real change. This project turns each of those mistakes into a short simulation so you
can see the size of the damage, and gives you the functions to avoid it.

The mistakes are shown on simulated data. The toolkit is then used on one real experiment, a
retailer's email test on 64,000 customers.

## Try it

```bash
pip install numpy scipy pytest
PYTHONPATH=src python -m pytest -q      # 8 tests, about 15 seconds
PYTHONPATH=src python -m abtoolkit      # rewrites reports/results.md
```

## What the simulations show

Four simulations (power, peeking, CUPED, many metrics) give the nine numbers below. Seeds are fixed, so rerunning gives the same numbers ([reports/results.md](reports/results.md)).

| Question | Result |
|---|---|
| Users needed per arm to detect a 10% relative lift on a 5% conversion rate | 31,231 |
| Share of simulated tests that detect that lift at that size | 80.3% |
| False positive rate when you check 14 times and stop at the first p below 0.05, with no real effect | 22.1% |
| False positive rate when you test once at the end | 4.7% |
| Confidence interval width with CUPED, against without, at correlation 0.6 | 0.188 against 0.235 |
| Power on a small effect with CUPED, against without | 43% against 28% |
| Metrics called significant, out of 20 with no real effect, with no correction | 1.04 |
| Same, with Holm correction | 0.059 |
| Same, with Benjamini-Hochberg correction | 0.068 |

In short: checking daily inflates false positives from about 5% to about 22%. CUPED, which
uses each user's behaviour before the test, narrows the interval by about a fifth. Testing
many metrics without correcting finds a false winner about once per test.

## A real experiment, read end to end

[cases/email_test.md](cases/email_test.md) applies the toolkit to a public randomized test on 64,000 customers: men's email, women's email or no email. The men's email raises visits by 7.7 points against no email (interval 7.0 to 8.3). For customers who only bought women's items it still raises visits by 7.1 points (6.1 to 8.0). CUPED, which helps a lot in the simulations above, cut the spend interval by only 0.02% on this data, because 99.1% of customers spent nothing and past spend barely predicts current spend. The readout says so.

## What is in it

- `stats.py`: sample size, two proportion p-value, CUPED, difference with interval, Holm and
  Benjamini-Hochberg.
- `sim.py`: the four simulations behind the table above.
- `tests/`: a known textbook value for each function, plus checks that peeking inflates errors.

## What's weak

- Outside the email test, the data is simulated, so the sizes of those effects depend on the
  settings I chose.
- Peeking is shown with a plain p-value rule. Sequential methods that allow safe peeking
  are not built here.
- Only conversion rates and means are covered. Ratio metrics and clustered users are not.
