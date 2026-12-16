# Consumption during recessions and sovereign default

Figure 5 of my [job market paper](https://jaehoonlee-econ.github.io/files/JaeHoonLee_JMP.pdf) includes recessions in which the government defaults. Here I check how much the results change if I drop those episodes.

Without a fiscal rule, the sample drops from 1,125 recessions to 687. The average decline in private consumption as a share of output goes from 2.28 to 3.14 percentage points. Under the debt brake, only 11 of 1,594 recessions drop out, and the average decline barely changes.

## Change in the consumption share

I measure the change from eight quarters before the income trough to the trough, in percentage points. The last column excludes episodes in which the government defaults at the trough or in the following 16 quarters.

| Fiscal rule | Episodes excluded | All episodes | No default through quarter +16 |
|---|---:|---:|---:|
| No rule | 438 of 1,125 | −2.28 | −3.14 |
| Debt brake | 11 of 1,594 | −1.00 | −1.00 |
| Credit-spread brake | 180 of 1,447 | −4.88 | −5.36 |
| Market-spread brake | 219 of 1,393 | −4.89 | −5.39 |

The two columns differ only in which recessions enter the average. Their difference does not measure the effect of default on consumption.

## Replication

Run the following commands in the directory containing `events.csv` with Python 3.10 or later.

```sh
python -m pip install matplotlib==3.10.8
python recessions.py
python -m unittest -v
```

`recessions.py` writes the results to `comparison.csv` and plots the quarterly paths in `consumption.png`.

`events.csv` contains episode counts and quarterly averages from the simulations used for Figure 5. In these simulations, the government spends at least one full quarter out of the bond market after a default. The script uses the saved averages, so it runs without the model solver.
