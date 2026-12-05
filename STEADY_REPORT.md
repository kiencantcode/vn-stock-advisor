# V3: steady suggestions held one week or more

25 November 2026. Plan: [PREREGISTRATION_V3.md](PREREGISTRATION_V3.md). Code: `research/lab_steady.py`, `research/eval_steady.py`, `research/churn_live.py`. Not investment advice.

**Verdict: best candidate, not proven. Paper only.**

## The problem

The live 31-stock, 5-session model keeps 58% of its top 6 from one day to the next and 40% after five sessions (2023-26 walk-forward).

## The choice

240 settings; 153 met the steadiness rule (85% one-day overlap). Chosen on 2018-22: **LightGBM with a 20-session label, 20-session average rank, top 100 liquid stocks, review every 20 sessions, 10 stocks, sell below rank 30.** Top-10 overlap: 93% after one day, 74% after five sessions (2018-26). Turnover 4.6 times a year.

## Results after 0.4% costs

| | 2018-22 per year | Worst fall | 2023-26 per year | Worst fall |
|---|---|---|---|---|
| Chosen model | 25% | -59% | 14% | -28% |
| Equal weight, 100 stocks | 4% | -58% | 12% | -25% |
| E1VFVN30 fund | 1% | -48% | 18% | -16% |

- 2023-26: t = 0.17 against equal weight and -0.25 against the fund. At 0.8% cost: 11% a year.
- Start day alone moves 2023-26 between 10% and 17% a year.
- By year, model / fund: 2018 -6/-12, 2019 18/3, 2020 54/22, 2021 165/44, 2022 -34/-33, 2023 30/12, 2024 44/21, 2025 -6/54, 2026 -7/-10 (%).
- Picks beating the median stock after 5, 10, 20 sessions: 54, 55, 57% (2018-22); 53, 53, 52% (2023-26). Rank IC at 20 sessions 0.110 (t 5.4), then 0.035 (t 1.5).
- PBO 0.22. Deflated Sharpe 0.75 (below 0.95).
- The order of settings in 2018-22 says nothing about their order in 2023-26 (rank correlation 0.03). 86% of eligible settings beat equal weight in 2023-26 and 36% beat the fund, none of which was used to change the choice.
- Steadier lists were weaker in 2023-26: average yearly return fell from 18% with no averaging to 14% with 20 sessions. Steadiness is a trade-off.

## Limits

2023-26 was seen in earlier work. Further searching on it would only find luck. The live log is the clean test; judge it after about 120 sessions.

## Addendum, 25 November 2026: prices (after seeing the results above)

- **Exits and cheaper entries** (`research/exits.py`, 16 variants of stop, take-profit, trailing stop and waiting for a dip): none had a higher return than rank-based exits in either period. A 10% trailing stop cut the 2018-22 worst fall to -37% from -59%, but barely helped in 2023-26 (-25% from -28%).
- **20-session price range** shown on the page: 10th and 90th percentile of past-year outcomes scaled by volatility; held 79% of outcomes in 2023-26 (target 80%).
- **One buy price** (`research/entry_price.py`), chosen on 2018-22: last close. Steady list: limit at the last close, else buy at the session's close. Fills 91%; gain over buying at the close 0.13 points per trade in 2018-22 (t 2.9) and 0.02 in 2023-26 (t 0.5). Daily ranking: limit at the last close for 3 sessions, fills 92-93%; mean net result per order +0.19% in 2018-22 and -0.11% in 2023-26. A 2% lower limit filled 41-49%.

# V4: all 16,800 combinations (replaces V3 live)

Plan: [PREREGISTRATION_V4.md](PREREGISTRATION_V4.md). Code: `research/lab_all.py`, `research/eval_all.py`, `research/stress_v4.py`. The first run used one start day for weekly review and overstated it; the corrected rerun is reported.

10,710 of 16,800 settings were steady enough. Walk-forward results, each year's setting chosen on earlier data only:

| | 2020-26 per year | 2023-26 per year | Worst fall 2020-26 | t vs fund 2023-26 |
|---|---|---|---|---|
| A best return | 15.0% | 13.7% | -61% | -0.35 |
| B best Sharpe | 18.8% | 8.8% | -38% | -1.02 |
| **C plateau (primary)** | **14.5%** | **14.6%** | **-62%** | **-0.25** |
| V3 (its choice used 2018-22) | 22.3% | 14.0% | -60% | -0.22 |
| E1VFVN30 fund | 12.1% | 17.6% | -42% | |
| Equal weight, 100 stocks | 11.3% | 12.5% | -58% | |

C beat the V3 figure in 2023-26 (14.6% against 14.0%), a margin well within luck, so by the rule its pick goes live: **LightGBM 20-session label, 20-session average rank, top 100, review every 5 sessions, 6 stocks, keep to rank 18, limit buy at the last close (else the next close), no price exits.**

That setting with hindsight: 28% (2018-22), 19% (2023-26), worst fall -60%; 2023-26 t = 0.20 against the fund. Five start days, 2023-26: 16.5-21%. At 0.6 / 0.8 / 1.0% cost: 17 / 15 / 13%. Buying at the close: 18%. Trailing stop 10%: 17%, worst fall -54%. Ten stocks: 16%. Top 50 liquid only: 12%. Overlap 91% after a day, 70% after five sessions.

PBO 0.15; reality check against the fund p = 0.10; deflated Sharpe of the best 0.47; 10% of eligible settings beat the fund in 2023-26. **Verdict: not proven, paper only.**

# V5: foreign flows, financial results, richer volume (result: keep V4)

Plan: [PREREGISTRATION_V5.md](PREREGISTRATION_V5.md), recorded before running. Code: `research/extra_data.py`, `research/lab_v5.py`; results in `research/v5_results.json`.

| Set | IC 2019-22 | IC 2023-26 | Per year 2019-22 | Per year 2023-26 | Worst fall 2019-26 | Weeks beating fund 2023-26 |
|---|---|---|---|---|---|---|
| B current | 0.079 | 0.055 | 46% | 18.2% | -64% | 41% |
| V + volume | 0.106 | 0.065 | 39% | 19.0% | -63% | 38% |
| F + foreign | 0.081 | 0.065 | 33% | 21.6% | -53% | 44% |
| K + financial results | 0.092 | 0.053 | 34% | 21.3% | -56% | 43% |
| A all | 0.110 | 0.075 | 44% | 18.6% | -48% | 45% |
| E1VFVN30 fund | | | 4.9% | 17.6% | -42% | |

Rule check: no set has a higher return than B in both periods; paired t against B is negative for all four (-0.28 to -0.85). **B stays live.** The new data makes the whole ranking more accurate (IC of A is 0.093 vs 0.067 over 2019-26, t 5.6), but the top 6 do not earn more, and none beats the fund clearly in 2023-26 (t 0.13-0.57). Most useful new inputs by model gain: earnings change over 63 and 250 sessions, E/P, foreign room left, sales growth.

# V6: "buy only when everything looks good" (result: not useful)

Plan: [PREREGISTRATION_V6.md](PREREGISTRATION_V6.md). Code: `research/lab_v6.py`; results in `research/v6_results.json`. None of the 10 variants passed.

| Variant | Signals per month | Per year 2019-22 | Per year 2023-26 | Worst fall 2019-22 | Worst fall 2023-26 | Signals beating avg stock 2023-26 |
|---|---|---|---|---|---|---|
| A-S1 model top 10 only | 15 | 52% | 19.5% | -50% | -26% | 49% |
| A-S2 + VN-Index above MA200 | 10 | 48% | 7.5% | -18% | -29% | 50% |
| A-S3 + price above MA50 | 8 | 45% | 11.2% | -19% | -23% | 50% |
| A-S4 + profitable, earnings up | 6 | 38% | 9.9% | -19% | -25% | 49% |
| A-S5 all good (+ foreigns buying, up-day volume) | 3 | 31% | 7.0% | -23% | -19% | 46% |
| B-S5 all good, current model | 4 | 26% | 9.5% | -21% | -20% | 49% |
| E1VFVN30 fund | | 4.9% | 17.6% | -42% | -16% | |

The filters halved the worst fall in 2019-22 (they kept out of most of 2022), but in 2023-26 every filtered variant earned far less than the fund, mostly because the market filter missed the 2025 rally (fund +54%; filtered variants 2-20%). Signals that met every condition beat the average stock less than half the time in 2023-26.

## V6 on the site (paper only)

The site now shows the B-S5 signal ("all good", current model) as the tab "Tín hiệu MUA/BÁN": `advisor/signals.py`, data in `advisor/extra.py`. B-S5 was picked over A-S5 because it earned more in 2023-26 (9.5% vs 7.0% a year) and reuses the live model. Each session's signals for the top 100 are saved to `output/history/signals.csv` before 9:00 the next session; the paper portfolio is rebuilt only from that log. On 26 Nov 2026 VN-Index was 8.5% below its 200-session average, so there were no buy signals.

# V7: market condition and idle cash (applied)

Plan: [PREREGISTRATION_V7.md](PREREGISTRATION_V7.md). Code: `research/lab_v7.py`; results in `research/v7_results.json`.

| Variant | Per year 2019-22 | Per year 2023-26 | Worst fall 2019-26 | t vs live | t vs fund 2023-26 |
|---|---|---|---|---|---|
| M0-C live (MA200, cash) | 25.6% | 9.5% | -21% | | -0.81 |
| **M4-E** (MA200, or MA50 and up over 20 sessions; idle money in the fund when healthy) | **33.3%** | **16.0%** | -22% | 1.79 | -0.16 |
| M2-E (MA50; fund) | 30.5% | 13.9% | -21% | 1.01 | -0.38 |
| M7-E (no market condition; fund) | 25.0% | 21.5% | -45% | 1.06 | 0.51 |
| E1VFVN30 fund | 4.9% | 17.6% | -42% | | |

Only M4-E passed the rule, so it is now live. With 15 challengers about 0.75 would pass by luck, and the search was shaped by knowing 2025 hurt, so the gain may be smaller in future. 2022: -13% (fund -33%); 2025: +21% (fund +54%). It still does not beat the fund in 2023-26. The signal log restarted with a new id on 27 Nov 2026.

## News test (PREREGISTRATION_NEWS.md)

Data: 260,000 VNDirect news titles tagged with stock codes. The tagged archive only starts in January 2024, so the test runs from April 2024 to 23 Nov 2026 (31 monthly checks). Script: `research/lab_news.py`; results: `research/news_results.json`.

Stage 1, rank correlation with the next 20-session return among the top 100 (partial = after removing the current steady score):

| Measure | Correlation | t | Partial | t partial | Months with news |
|---|---|---|---|---|---|
| N1 attention | -0.012 | -0.47 | -0.010 | -0.38 | 77% |
| N2 insiders buy minus sell | -0.001 | -0.05 | 0.023 | 1.09 | 0.5% |
| N3 press tone | 0.033 | 2.06 | 0.027 | 1.66 | 51% |
| N4 earnings surprise | 0.012 | 0.69 | 0.004 | 0.23 | 20% |
| N5 serious bad news | 0.009 | 0.44 | 0.008 | 0.42 | 4% |

No measure reached t 2.0 on the partial correlation. Press tone came closest: it helps a little on its own, but most of what it says is already in the current score. Insider filings with clear buy or sell words in the title are rare among the top 100 stocks (most are for small stocks).

Stage 2, only the always-run bad-news filter (Apr 2024 to Nov 2026, yearly):

| | Apr 24 to Jun 25 | Jul 25 to Nov 26 | Whole | Worst fall | t vs current |
|---|---|---|---|---|---|
| Steady list, current | 27.7% | -7.7% | 7.5% | -27.7% | |
| Steady, drop bad news | 20.7% | -7.1% | 5.1% | -26.8% | -1.52 |
| Signal, current | 8.5% | 1.6% | 4.8% | -17.3% | |
| Signal, no bad news | 11.2% | 1.6% | 6.0% | -17.3% | 0.85 |
| E1VFVN30 fund | 11.6% | 17.6% | 14.7% | -15.9% | |

**Result: nothing passes; nothing changes.** The bad-news filter helped the signal a little in the first half and changed nothing in the second (t 0.85, well short of 1.65). Over this short period both the steady list and the signal trailed the fund by a wide margin.

## V8: medium-term strategies against holding the fund (PREREGISTRATION_V8.md)

18 challengers, top 100 stocks, 10 held, monthly review, 0.4% cost; script `research/lab_v8.py`, results `research/v8_results.json`. Yearly return and worst fall:

| | 2019-22 | 2023-26 | Apr 24 to Nov 26 | 2019-26 | Worst fall | t vs fund |
|---|---|---|---|---|---|---|
| **Fund, buy and hold** | 4.9% | 17.6% | 14.7% | 11.0% | -42% | |
| Value + momentum (VM) | 16.9% | 20.9% | 13.5% | 18.9% | -62% | 1.33 |
| Value (VAL) | 16.4% | 23.9% | 11.1% | 20.0% | -59% | 1.43 |
| Model score (MOD) | 32.2% | 14.0% | 2.9% | 22.9% | -57% | 1.61 |
| Momentum (MOM) | 5.8% | 13.1% | 6.5% | 9.3% | -63% | 0.11 |
| Quality (QUA) | -0.3% | 7.7% | -6.3% | 3.6% | -53% | -0.76 |
| Low volatility (LV) | 9.4% | 7.6% | 7.8% | 8.5% | -31% | -0.63 |
| QVM | 15.9% | 15.1% | 1.8% | 15.5% | -61% | 0.94 |
| VM with market filter | 33.0% | 7.2% | 1.9% | 19.6% | -24% | 1.04 |
| Fund with market filter (F-M4) | 14.3% | 12.0% | 10.0% | 13.2% | -16% | 0.21 |
| Fund above 200-session average (F-200) | 12.8% | 11.6% | 10.0% | 12.2% | -16% | -0.01 |
| Current signal (reference) | 33.3% | 16.0% | 4.5% | 24.5% | -22% | 1.63 |

**Result: none passes; nothing changes.** No method beat the fund in all three periods with t ≥ 2.0. Value + momentum came closest (ahead in 2019-22 and 2023-26, 1.2 points behind since April 2024) but fell 62% at worst against the fund's 42%. Every stock-picking method that beat the fund over 2019-26 did so mainly in 2020-21 and fell behind in 2025, when the fund rose 54%. Market filters cut the worst fall sharply but cost return in 2023-26. Fund with the market filter earned more than holding the fund over 2019-26 (13.2% against 11.0%) with a far smaller worst fall (-16% against -42%), but less since 2023, and the difference is not significant.

## V9: mixing the fund with the model (PREREGISTRATION_V9.md)

Script `research/lab_v9.py`, results `research/v9_results.json`. Monthly rebalancing, 0.15% cost on the amount moved. Yearly return:

| | 2019-26 | 2019-22 | 2023-26 | Apr 24 to Nov 26 | Worst fall |
|---|---|---|---|---|---|
| Fund | 11.0% | 4.9% | 17.6% | 14.7% | -42% |
| Signal | 24.5% | 33.3% | 16.0% | 4.5% | -22% |
| Steady list | 31.6% | 46.0% | 18.2% | 6.2% | -64% |
| B1 50% fund, 50% signal | 18.1% | 19.1% | 17.1% | 9.8% | -29% |
| **B2 70% fund, 30% signal** | **15.3%** | **13.4%** | **17.4%** | **11.8%** | **-34%** |
| B3 50% fund, 50% steady | 21.9% | 25.4% | 18.4% | 10.9% | -52% |
| B4 70% fund, 30% steady | 17.7% | 17.2% | 18.2% | 12.5% | -48% |
| B5 50% fund, 25% each | 20.4% | 22.9% | 17.9% | 10.4% | -41% |
| B6 30% fund, 35% each | 24.1% | 30.5% | 17.8% | 8.6% | -41% |

**Result: B2 (70% fund, 30% signal) is the only mix that passes**, and only just: it trails the fund by 2.9 points a year since April 2024 against a 3-point limit. The mixes with the steady list fell further than the fund at worst; the others trailed the fund by more than 3 points since April 2024. The signal tab now shows B2 as the suggested split, with the signal's buy amounts scaled to its 30% share. The mix inherits the signal's selection bias.
