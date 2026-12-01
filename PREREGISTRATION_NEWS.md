# News plan: does news add anything? (recorded before running)

Date: 1 Dec 2026. Data: VNDirect news titles tagged with stock codes (`research/news_data.py`, `data/cache/news.pkl.gz`). The tagged archive only starts in January 2024, so the test covers **April 2024 to 23 Nov 2026** (about 32 months, after a 60-session warm-up). Same stocks, scores and trading rules as the live site (steady list and V7 M4-E signal). Earlier test results do not apply here, since this is a different, shorter period.

## Timing (no peeking)
A news item dated d counts for session d if published before 18:00, otherwise for the next session. Weekend news counts for the next session. A score made at the close of session i is traded at the close of session i+1, as on the site.

## Five news measures, fixed keyword lists (`research/lab_news.py`)
| Id | Measure | Window |
|---|---|---|
| N1 | Attention: number of press items (stock_news, company_news) on the stock | 20 sessions |
| N2 | Insiders: filings that say "đăng ký mua"/"đã mua" minus those that say "đăng ký bán"/"đã bán" | 60 sessions |
| N3 | Tone: press titles, good words minus bad words | 20 sessions |
| N4 | Earnings surprise: analyst notes tagged above forecast or beat (+1) minus below forecast or missed (-1) | 60 sessions |
| N5 | Serious bad news flag: any title with a fine, prosecution, warning or control list, suspension, delisting, late payment or audit exception | 20 sessions |

## Stage 1: information
For each measure, monthly (first session of each month) rank correlation with the next 20-session return among the top 100 stocks. Also the partial correlation after removing the current steady score. **A measure passes if its partial correlation has t of at least 2.0** (five measures, so stricter than 1.65), in the expected direction (N5 negative).

## Stage 2: use
- **Steady list** (6 stocks, review every 5 sessions, keep to rank 18): S0 current. S-X drops stocks flagged by N5. For each measure passing stage 1, S-Nk ranks by 0.75 × current score + 0.25 × news rank.
- **Signal** (V7 M4-E, 7 conditions, fund parking): G0 current. G-X adds "no serious bad news". For each measure passing stage 1, G-Nk adds "news rank in the top half of the top 100".

## Rule
A variant replaces the current version only if all hold:
1. Higher yearly return in **both** halves, Apr 2024 to Jun 2025 and Jul 2025 to Nov 2026.
2. Worst fall over the whole period no more than 3 points worse.
3. Paired monthly t against the current version of at least 1.65.

If several pass, the highest whole-period return wins. Otherwise nothing changes.

Honest limits: only about 32 months, so even a real effect may fail to show, and a lucky one may pass. The keyword lists are mine and simple. VNDirect's coverage may change over time.
