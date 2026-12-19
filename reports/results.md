# Simulation results

All data is simulated. Seeds are fixed, so rerunning gives the same numbers.

- Sample size: detecting a 10% relative lift on a 5% conversion rate needs 31,231 users per arm. Simulated power at that size: 80.3% (target 80%).
- Peeking: with no real effect, checking 14 times and stopping at the first p below 0.05 gives a 22.1% false positive rate. Testing once at the end gives 4.7%.
- CUPED at correlation 0.6: interval width 0.235 without, 0.188 with (ratio 0.80). Power 28% without, 43% with.
- 20 metrics and no real effect: 1.04 metrics called significant on average with no correction, 0.059 with Holm, 0.068 with Benjamini-Hochberg.
