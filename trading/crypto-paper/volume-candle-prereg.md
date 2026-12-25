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
