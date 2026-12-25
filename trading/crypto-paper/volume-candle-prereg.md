# "Volume candle" strategy (CoinDCX podcast): pre-registered backtest
Written 25 Dec 2026 BEFORE any test. Each run once; results reported as they come, good or bad. PAPER research only.

Claim tested: "1:5 and it never fails", "90% success with min 1:2".

Fixed definitions (my reading of his rules, no hindsight):
- Volume candle (VC) = volume >= 2.0 x the average volume of the previous 20 candles; dojis (close = open) ignored.
- 5m CONTRARIAN: green VC -> SELL stop at its low; red VC -> BUY stop at its high. SL = the other end of the VC.
- 30m WITH-VOLUME: green VC -> BUY stop at its high; red VC -> SELL stop at its low. SL = other end.
- Setup valid 20 candles; a newer VC replaces it; one position at a time.
- TP = fixed R multiple (5R or 2R/3R by run). Any new VC while in a trade -> exit at that candle's close (his rule).
- Range filter not tested (subjective). Optional ADX(14) >= 20 filter in one run.
- Risk $100 per trade on $10,000 (no compounding); commission 0.05% per side.
Data: BINANCE:BTCUSDT (and one ETHUSDT check), last 6 months (25 Jun - 25 Dec 2026), Deep Backtesting.

Runs: R1 5m contrarian TP5 | R2 5m contrarian TP2 | R3 5m contrarian TP5 + ADX | R4 30m with TP2 | R5 30m with TP3 | R6 ETH 5m contrarian TP5.
Pass bar for his claim: win rate >= 90% (TP2) or clearly positive expectancy after costs.

## RESULTS (run once each, 25 Dec 2026)
Deep Backtesting (6-month window) is not on the user's TradingView plan, so each run used the bars the plan gives:
5m = 16 Nov - 25 Dec 2026 (~5.5 weeks); 30m = 1 Jan - 25 Dec 2026 (~12 months). Risk $100 = 1R; commission included.

| Run | Market / TF | Rule | Trades | Win % | Profit factor | Net | Net R |
|---|---|---|---|---|---|---|---|
| R1 | BTC 5m | contrarian, TP 5R | 35 | 34.3 % | 0.84 | -$283 | -2.8R |
| R2 | BTC 5m | contrarian, TP 2R | 34 | 35.3 % | 0.69 | -$517 | -5.2R |
| R3 | BTC 5m | contrarian, TP 5R + ADX>=20 | 34 | 32.4 % | 0.81 | -$329 | -3.3R |
| R4 | BTC 30m | with volume, TP 2R | 295 | 46.1 % | 0.92 | -$622 | -6.2R |
| R5 | BTC 30m | with volume, TP 3R | 287 | 45.3 % | 0.91 | -$640 | -6.4R |
| R6 | ETH 5m | contrarian, TP 5R | 59 | 50.8 % | 1.35 | +$497 | +5.0R |

Verdict: the claim ("never fails", 90% wins, 1:5) is FALSE in every run: best win rate 51 %, and most trades end on the
"new volume candle -> exit" rule long before 5R. BTC lost in all 5 runs, including 12 months / ~290 trades on 30m.
ETH 5m was positive but only 59 trades in 5 weeks (could be luck) and still far from 90 %.
Decision: NOT adopted. Not for FTM, not for real money. ETH 5m could be re-checked forward on paper only if the user asks.
