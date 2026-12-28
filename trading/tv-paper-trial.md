# TradingView PAPER trial: Claude places the graded gold signals himself (user, 27 Dec: "Yes start on TradingView paper")
Replaces the Exness/MetaApi demo idea (MetaApi is paid, from ~$30/month). PAPER ONLY: virtual money. FTM accounts stay manual.
Real money only after the ~20-trade review AND a new explicit yes from the user.

Account: TradingView paper "Gold signals trial", id 41883041, $50,000, leverage 100, $3 commission per order. Symbol OANDA:XAUUSD.
Never touch the Main paper account (41883037).

## Rules for every paper order (same as the $50K plan)
- Only A+/A signals from the hourly / 5m checks (B = skipped). Starts Mon 28 Dec.
- Quantity in ounces = $50K lot × 100 (0.16 lot = 16 oz). Risk $250; max 0.20 lot (20 oz); lot × SL ≤ $400.
- stop_loss AND take_profit on every order. Market order when the trigger confirmed at the candle close; otherwise a limit/stop at the entry, cancelled at the signal's cancel condition.
- Before each order: check paper positions/orders → one position at a time, never a duplicate; state account, side, qty, prices in chat first.
- SL only moves toward profit; daily stop −$500 or 2 losses; no entries ±15 min of high-impact news; everything closed by 02:45 PKT.
- Every order, fill, change and exit logged below + xauusd-baseline.md and reported in chat/push.

Flat check: scheduled task "Gold paper trial 02:41 flat check" (trig_01QgSebo3P8fR82GoB2oZcXt, 02:41 PKT Tue–Sat) closes anything still open.

## Review after ~20 paper trades: compare with the user's manual FTM trades (win %, R, rule breaks, slippage vs signal).

## Paper trades
| Date | Time PKT | Grade | Dir | Oz | Entry | SL | TP | Exit | R | $ | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 28 Dec | 05:16 | A 3/4 | BUY limit | 15 | 3,620.49 (filled 05:16–05:31) | 3,604 | 3,653 | | | | order 3989999197; cancel if unfilled by 06:00 1H close / 3,640 first / 15m close < 3,616 |
