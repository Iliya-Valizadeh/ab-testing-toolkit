# Readout: which email should we send?

A real randomized test on 64,000 past customers ([Hillstrom, 2008](https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html)). A third got a men's merchandise email, a third a women's email, a third nothing. Over the next two weeks we see who visited, who bought and what they spent. Code: [email_test.py](email_test.py). Numbers: [reports/email_test.json](../reports/email_test.json).

## Recommendation

Send the men's email. It did better than the women's email on visits, orders and spend. It also did better for customers who only bought women's items last year.

## What each email did, against no email

| Email | Metric | No email | Email | Change (95% interval) |
|---|---|---|---|---|
| Men's | Visited | 10.6% | 18.3% | +7.7 points (7.0 to 8.3) |
| Men's | Bought | 0.57% | 1.25% | +0.68 points (0.50 to 0.86) |
| Men's | Spend per customer | $0.65 | $1.42 | +$0.77 ($0.49 to $1.05) |
| Women's | Visited | 10.6% | 15.1% | +4.5 points (3.9 to 5.2) |
| Women's | Bought | 0.57% | 0.88% | +0.31 points (0.15 to 0.47) |
| Women's | Spend per customer | $0.65 | $1.08 | +$0.42 ($0.17 to $0.68) |

All six effects survive a Holm correction for testing six things at once.

## Men's against women's, head to head

The men's email gets 3.1 more visits per 100 customers (2.4 to 3.8) and $0.35 more spend per customer ($0.03 to $0.66). The spend gap is the weakest result here (p = 0.03), so I would trust the visit gap more.

## Per 100,000 emails

The men's email brings about 7,700 extra visits, 680 extra orders and $77,000 extra spend ($49,000 to $105,000). The women's email brings about $42,000 ($17,000 to $68,000).

## A surprise worth saying out loud

I expected the men's email to fail for customers who only buy women's items. It did not. For those 28,734 customers it still raised visits by 7.1 points (6.1 to 8.0). The email seems to work as a reminder to visit, more than as a product match.

## What did not work

CUPED, a standard way to tighten experiment intervals using each customer's past behaviour, cut the spend interval width by only 0.02%. The reason is in the data: 99.1% of customers spent nothing in the test window, and past-year spend barely predicts current spend (correlation 0.015). CUPED helps only when the past predicts the present.

## Limits

- Two weeks of outcomes only. Unsubscribes and long-run fatigue are not in the data.
- Spend is very skewed, so the spend intervals lean on a normal approximation over 21,000 customers per arm.
- The women's-only split was planned before I looked, but it is still one split. Other splits were not tested.
