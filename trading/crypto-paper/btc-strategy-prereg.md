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
