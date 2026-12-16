# How much does excluding sovereign defaults change the recession picture?

Jae Hoon Lee · [Fiscal Rules When Sovereign Debt Is Risky but Convenient](https://jaehoonlee-econ.github.io/files/JaeHoonLee_JMP.pdf)

In the simulated economy without a fiscal rule, private consumption falls by **2.28 percentage points of output** between eight quarters before a recession trough and the trough itself. Restricting the calculation to episodes in which the government continues to repay its debt increases that decline to **3.14 points**. The restriction drops 438 of 1,125 episodes. Under a debt ceiling it drops just 11 of 1,594.

This difference illustrates how selecting episodes based on future outcomes can change a comparison. The calculation measures a change in the consumption share. A decline in the share alone cannot tell us how far consumption fell in levels.

| Fiscal rule | Episodes excluded | Change across all episodes | Change with continued repayment |
|---|---:|---:|---:|
| No rule | 38.93% | −2.28 pp | −3.14 pp |
| Debt brake | 0.69% | −1.00 pp | −1.00 pp |
| Credit-spread brake | 12.44% | −4.88 pp | −5.36 pp |
| Market-spread brake | 15.72% | −4.89 pp | −5.39 pp |

## Run the example

Download and extract the files into one directory. From that directory, use Python 3.10 or later.

```sh
python -m pip install matplotlib==3.10.8
python -m unittest -v
python recessions.py
```

The script creates `comparison.csv` and `consumption.png`. The tests cover the weighted mean calculation, archived event counts and changes, missing quarters, duplicate records and inconsistent sample sizes.

## What the code measures

Each of the 200 rows in `events.csv` contains a policy, sample, quarter relative to the income trough, episode count and mean private consumption as a percentage of current output. The 25 quarters run from −8 to +16. The restricted sample excludes any episode with a default from quarter 0 through +16, including both endpoints.

The code checks the full set of keys and counts, then calculates the change from −8 to 0 separately for each sample. It recovers the average change among excluded episodes from the two group means. If N episodes have mean change A, and K of those episodes have mean change R, the remaining episodes have mean change `(N*A - K*R)/(N - K)`. The final column of the output reports the restricted change minus the full change.

## Scope

The inputs are aggregate simulated outcomes from the archived November 2026 recession exercise underlying Figure 5. The original simulation required one full quarter of exclusion after a new default before market reentry could occur. This sample preserves that timing so the exercise can be reproduced against the archive. The spread rules use saved numerical policies. The script analyzes these fixed outputs without solving for an equilibrium or ranking policies by welfare.

Eligibility varies across policies. Differences between the two samples within a policy describe selection on subsequent repayment. They do not identify the causal effect of default.