# Gold signal strategy as Pine code: rules v1 (DRAFT, waiting for the user's OK)

User, 28 Dec: "The strategy which are using. Need to built a pine code for that." → "Start".
Pre-registered: these rules are fixed BEFORE any backtest. The test runs ONCE on these rules; the result is reported as it comes, good or bad.
No tuning after seeing results (a change = v2, tested on fresh data only). V16 and Willy are NOT changed or merged.

## Market and chart
- OANDA:XAUUSD, run on the 15m chart; higher timeframes read with request.security (no lookahead: only CLOSED HTF bars).
- Trading window 05:00–22:00 PKT (00:00–17:00 UTC). Flat by 02:45 PKT. No entries 02:00–04:00 PKT.

## 1. Bias (points a)
- Trend of each TF = close vs its EMA50 AND EMA50 slope (up / down / flat). TFs: 1W, 1D, 4H, 1H.
- Point (a) = 1 when 1D, 4H and 1H agree with the trade direction (1W only shown, not required).

## 2. Levels (key S/R)
- Previous day high / low / close; previous week high / low.
- 4H and 1H swing highs/lows (pivot 5 bars left / 5 right), last 6 of each.
- Round numbers every $10.
- Levels closer than $3 merge into one zone (zone = ± $2).

## 3. Entry trigger (point b)
BUY: a 15m candle's low touches a support zone, closes back ABOVE the zone, and is either
  - a rejection candle: lower wick ≥ 50 % of the range and close in the top 40 %, or
  - a bullish engulfing.
SELL: mirror image at a resistance zone.
Entry = market at that candle's close (next bar open in the backtest). Never chase: skip if the close is ≥ $8 past the level.
Point (b) = 1 when the trigger is at a 1D/4H level (1H-only levels and round numbers give 0).

## 4. Stop and targets
- SL = beyond the trigger candle's wick ± $1.5, minimum $5, maximum $20 (wider → no trade).
- TP1 = $0.5 before the next opposite level; TP2 = the level after that.
- Point (d) = 1 when R:R to TP1 ≥ 2. If R:R to TP1 < 2 → NO TRADE (the plan's minimum 1:2), so (d) is always 1 on a taken trade.
- Management: close half at TP1, SL to entry, rest to TP2; SL never widened.

## 5. News (point c)
- Pine has no calendar. v1: point (c) = 1 except in fixed blocks (no entries): 18:15–18:45 PKT on weekdays (US 8:30 ET data) and
  Wednesdays 23:45–00:30 PKT around FOMC days only if listed in an input box (dates typed by me). Real news checks stay manual.

## 6. Reversal rule
- A 1D or 4H pin bar / hammer / engulfing, or a double bottom/top (two lows within $4, ≥ 3 bars apart), at a key level
  blocks trades AGAINST it until its extreme breaks.

## 7. Grade and filter
- Grade = a + b + c + d: 4 = A+, 3 = A, 2 = B, < 2 = none.
- $50K signals: A+ / A only. $5K: A+ / A / B.

## 8. Risk (shown on the chart label, used in the backtest)
- $50K: lot = 250 ÷ (SL × 100), max 0.20, lot × SL ≤ $400. $5K: 0.02 lot (0.01 if SL > $22).
- One position at a time. Daily stop: −$500 or 2 losses ($50K); profit stop +$1,000.
- Backtest: $50,000 start, commission/spread $0.30 per oz round trip assumed, slippage 2 ticks.

## 9. Outputs
- Labels on the chart: BUY/SELL, grade, entry, SL, TP1, TP2, lots for both accounts.
- alertcondition: one alert message with all of the above (for TradingView phone alerts).
- Strategy version for the backtest: 2024-01-01 → today, out-of-sample check 2026 only.

## 10. Pass / fail (decided now)
- PASS = profit factor ≥ 1.3, ≥ 100 trades, max drawdown ≤ $3,000 on $50K, and 2026 alone also positive.
- Otherwise FAIL → we keep trading manually from the hourly signals, and the script is used only as a level/grade helper.

## RESULT of the one pre-registered run (28 Dec 2026, ~16:15 PKT)
- Script saved in TradingView: "Gold Signals v1" (USER;4840df1546994115ad21fff9e6d1cc46), code in trading/pine/gold_signals_v1.pine.
- Deep Backtesting (date range) is not on the user's TradingView plan, so the run covered the chart history the plan gives:
  30 Jun 2026 → 28 Dec 2026 (6 months of 15m), not 2024 →.
- **0 trades. v1 = FAIL (cannot trade by construction).** Cause, found from the rules, not from results:
  rule 2 makes every $10 round number a level, so TP1 (next level − $0.5) is never more than ~$9.5–10 away,
  while rule 4's minimum SL is $5 → reward ÷ risk can never reach 2. The same squeeze is why the manual signals
  said "R:R < 2" all day today.
- Not changed in v1 (pre-registered). A v2 needs the user's choice (asked in chat).

## v2 (user, 28 Dec: "Option 1"): TP1 >= 1:1, TP2 >= 1:2 (ftm-50k-plan rule 7); nothing else changed
Script "Gold Signals v2" (USER;6e87cdd27d9747deab0c2824a00ba50e, v2.0), code trading/pine/gold_signals_v2.pine.
Two CODE bugs fixed before the counted run (not rule changes): (1) margin 100 % rejected 0.20-lot orders on $50K → margin 1 % (1:100, like FTM);
(2) a trade that opened and closed inside one 15m bar left the script thinking it was still in a trade → end detected by the closed-trade count.
Counted run, OANDA:XAUUSD 15m, 30 Jun → 28 Dec 2026 (all the plan allows):
- 18 trades (36 legs: half at TP1 + half to TP2/BE), 6 won / 12 lost by trade; 30 legs short, 6 long.
- Net −$150 on $50K, profit factor 0.89, max drawdown $661, avg win leg $102 vs avg loss leg $57.
- Real risk per trade only ~$110–160 (SLs $5–8 hit the 0.20-lot cap), not $250.
- **FAIL** against the pre-registered bar (≥ 100 trades, PF ≥ 1.3, 2026 positive). 18 trades are also too few to prove anything either way.
- Per rule 10: keep trading from the hourly signals; the script stays only as a level/grade helper on the chart. No further tuning on this data.
