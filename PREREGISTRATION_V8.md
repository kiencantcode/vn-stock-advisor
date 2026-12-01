# V8 plan: medium-term strategies that must beat the fund (recorded before running)

Date: 1 Dec 2026. The current signal earned about 4.5% a year from April 2024 while the E1VFVN30 fund earned 14.7%. This test asks whether any simple, well-known medium-term method beats simply holding the fund. The bar is the fund, not the current version.

## Common rules
Top 100 HOSE stocks by liquidity (point in time, delisted stocks included). Hold 10 stocks, equal weight. Review every 21 sessions (about monthly); keep a held stock while it ranks in the top 30. A score known at the close of session i is traded at the close of session i+1. No buys at the ceiling, no sales at the floor. Cost 0.4% per round trip. Results averaged over 4 start days. Valuation data are point in time and used one session late. Cash earns nothing.

## Scores (8)
| Id | Buy the stocks with the highest | Source |
|---|---|---|
| MOD | current model score (20-session average rank) | live model |
| MOM | 12-month return, skipping the last month | Jegadeesh and Titman (1993) |
| VAL | earnings yield (E/P), profitable firms only | Fama and French (1992) |
| QUA | return on equity, profitable firms only | Novy-Marx (2013), Asness et al. (2019) |
| LV | lowest 250-session volatility | Ang et al. (2006), Frazzini and Pedersen (2014) |
| VM | average rank of VAL and MOM | Asness, Moskowitz and Pedersen (2013) |
| QVM | average rank of QUA, VAL and MOM | |
| QVMM | average rank of QUA, VAL, MOM and MOD | |

Each in two forms: **always invested**, and **with market filter** (the live M4 condition: cash while VN-Index is below its 200-session average and not both above its 50-session average and up over 20 sessions; sell at the next session when it turns off, buy back when it turns on). 16 stock variants.

Fund timing (2): the fund while M4 holds, cash otherwise (F-M4); the fund while VN-Index is above its 200-session average (F-200). Switching costs 0.1%.

18 challengers in all. The current signal (V7 M4-E) is shown for reference.

## Rule
A challenger goes on the site only if all hold:
1. Higher yearly return than **holding the fund** in each of 2019–22, 2023–26 and Apr 2024 to Nov 2026.
2. Worst fall over 2019–26 no worse than the fund's.
3. Paired monthly t against the fund over 2019–26 of at least **2.0** (stricter than before, because 18 are tried).

If several pass, the highest 2019–26 yearly return wins. If none pass, the honest advice stays: holding the fund has been better.

Honest limits: valuation data start in December 2017, so tests begin 2018. With 18 challengers, about one may pass t ≥ 2.0 by luck about a third of the time. Recent years were looked at before this plan, which is why the Apr 2024 period is a required test, not a chosen one.
