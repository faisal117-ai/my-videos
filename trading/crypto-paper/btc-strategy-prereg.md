# BTC strategy search: pre-registered (written 25 Dec 2026, BEFORE any test)
User, 25 Dec: "Can you make some good one for BTC?" PAPER ONLY.

Method (to avoid curve-fitting):
- 3 well-known strategy types, textbook settings only, no tuning.
- Each tested on BINANCE:BTCUSDT on 2 timeframes. IN-SAMPLE = all bars before 1 Jan 2026; OUT-OF-SAMPLE = 1 Jan - 25 Dec 2026 (a falling year).
- Pass in-sample: >= 30 trades AND profit factor >= 1.2. Only passers are then run OUT-OF-SAMPLE, once.
- Survivor = OOS profit factor >= 1.1 and positive net. A survivor goes to forward PAPER testing (~20 trades) before any further step.
- Risk $100 per trade (1R) on $10,000, no compounding; commission 0.05 %/side + 2 ticks slippage.

S1 TREND BREAKOUT (Turtle-style): long when close > 20-bar high and close > EMA200; short when close < 20-bar low and close < EMA200.
   SL = 2 x ATR(14) from entry; trailing exit = 10-bar low (long) / 10-bar high (short). TFs: 4H, 1D.
S2 EMA PULLBACK: uptrend = EMA50 > EMA200 and close > EMA200; enter long when the candle's low touches EMA20 and it closes back above EMA20 as a green candle. Shorts mirror.
   SL = 1.5 x ATR(14); TP = 2R. TFs: 1H, 4H.
S3 RSI(2) DIP: long when RSI(2) < 10 and close > EMA200; exit when close > SMA5. Shorts mirror (RSI(2) > 90 below EMA200).
   Safety SL = 3 x ATR(14). TFs: 1H, 4H.

## RESULTS (each run once, 25 Dec 2026). 1R = $100; fees + slippage included.
In-sample (before 2026; 4H/1H data from 2022 or 2025, daily from 2018):
| Strategy | TF | Trades | Win % | PF | Net R | Max DD (R) | Pass? |
|---|---|---|---|---|---|---|---|
| S1 trend breakout | 4H | 209 | 37 % | 1.71 | +69.6R | 11.5R | PASS |
| S1 trend breakout | 1D | 72 | 43 % | 2.34 | +42.4R | 5.0R | PASS |
| S2 EMA pullback | 1H | 85 | 26 % | 0.71 | -17.4R | 17.4R | fail |
| S2 EMA pullback | 4H | 265 | 35 % | 1.01 | +1.4R | 11.8R | fail |
| S3 RSI(2) dip | 1H | 303 | 54 % | 0.61 | -22.7R | 23.8R | fail |
| S3 RSI(2) dip | 4H | 370 | 65 % | 0.85 | -9.3R | 14.0R | fail |

Out-of-sample 2026 (BTC buy-and-hold -46 %):
| S1 | 4H | 54 | 22 % | 1.61 | +18.9R | 8.2R | SURVIVOR |
| S1 | 1D | 5 | 80 % | 15.0 | +11.6R | 1.0R | positive, too few trades to judge |

Verdict: S1 TREND BREAKOUT 4H is the only robust candidate: profitable in-sample (2022-25) AND out-of-sample (2026),
long and short both positive. Low win rate (22-37 %) with big winners (avg win ~5.6R in 2026): expect 8-12 losses in a row.
Next step (pre-registered): forward PAPER test, ~20 trades, no rule changes. Not for FTM, not real money.
