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
| 28 Dec | 05:16 | A 3/4 | BUY | 15 | 3,620.49 | 3,604 → 3,614 (06:01) | 3,653 | 3,613.83 SL 06:47 | −0.40R | −$100 (−$106 with fees) | ran to 3,643.4 (+$23), reversed; SL tightened under the 1H hammer low was hit |
| 28 Dec 19:02 PKT | BUY LIMIT 20 oz @ 3,589.5 (order 3992176110) | SL 3,583.5 / TP 3,603 | grade A 3/4, retest of the reclaimed 3,591 after the 18:30 news hammer | working; cancel 20:15, on TP-first, or 15m close < 3,584 |
| 28 Dec ~19:30 PKT | FILLED long 20 oz @ 3,589.25 (order 3992176110) | SL 3,583.5 / TP 3,603 | grade A 3/4 | open |
| 28 Dec ~19:38 PKT | STOPPED long 20 oz @ 3,583.5 (entry 3,589.25) | — | grade A | −$115 (paper loss 1 of the day) |
| 29 Dec 11:16 PKT | BUY LIMIT 20 oz @ 3,614 (order 3995092062; SL 3995092063 / TP 3995092064) | SL 3,604 / TP 3,636 | grade A 3/4, retest-hold of the 3,612–3,615 breakout | working; cancel on 15m close < 3,610, > 3,622 unfilled, or 13:15 |
| 29 Dec ~11:25 PKT | FILLED long 20 oz @ 3,613.97 (order 3995092062) | SL 3,604 / TP 3,636 | grade A 3/4 | open |
| 29 Dec 12:16 PKT | SL moved 3,604 → 3,609 (toward profit) | SL 3,609 / TP 3,636 | — | open |
| 29 Dec 13:01 PKT | CLOSED long 20 oz @ 3,612.655 (order 3995340215), early exit: 1H failed breakout | — | A 3/4 | −$26.30 (−0.13R) |
| 29 Dec 15:46 | BUY LIMIT 20 oz @ 3,588.5 | SL 3,581.5 | TP 3,603 | A 3/4 | working (order 3995746125) |
| 29 Dec 16:46 | BUY LIMIT 20 oz @ 3,588.5 | — | — | A 3/4 | CANCELLED unfilled (order 3995746125), $0 |
| 29 Dec 19:46 | SELL LIMIT 20 oz @ 3,584.5 | SL 3,590.5 | TP 3,572 | A+ 4/4 | working (order 3996596651) |
| 29 Dec 20:26 | SELL LIMIT 20 oz @ 3,584.5 | — | — | A+ 4/4 | CANCELLED unfilled (order 3996596651; price ran to 3,561 without a retest), $0 |
| 29 Dec 21:31 | SELL LIMIT 20 oz @ 3,561 | SL 3,567 | TP 3,549 | A+ 4/4 | working (order 3997271484) |
| 29 Dec 21:46 | SELL LIMIT 20 oz @ 3,561 | — | — | A+ 4/4 | CANCELLED unfilled at 21:45 (order 3997271484), $0 |
| 30 Dec 10:30 | SELL LIMIT 20 oz @ 3,565.5 | SL 3,572.5 | TP 3,551.5 | A 3/4 | working (order 3999149374) |
| 30 Dec 10:34 | SELL 20 oz filled @ 3,565.51 | SL 3,572.5 | TP 3,551.5 | A 3/4 | CLOSED 11:16 @ 3,568.95 (exit rule: 15m close 3,569.55 > 3,568), −$68.70 (−0.49R) |
| 30 Dec 13:13 | SELL LIMIT 20 oz @ 3,566.5 (order 3999530579) | SL 3,573.5 | TP 3,552.5 | A 3/4 | working; cancel if 3,555 trades first, 15m close > 3,569, or 15:00 PKT |
| 30 Dec 13:13 | (order 3999530579) | | | | CANCELLED 14:01 — 3,555 traded first, never filled |
| 30 Dec 14:01 | SELL LIMIT 20 oz @ 3,556.5 (order 3999651392) | SL 3,562 | TP 3,545.5 | A+ 4/4 | working; cancel if 3,546 trades first, 15m close > 3,562, or 17:00 PKT |
| 30 Dec 14:05 | FILLED SELL 20 oz @ 3,557.0 (order 3999651392; 14:05 5m high 3,557.4) | SL 3,562 | TP 3,545.5 | A+ 4/4 | open |
| 30 Dec ~15:55 | TP HIT: SHORT 20 oz @ 3,557.0 closed at TP 3,545.5 (order 3999651394) | +$230.00 (+1.9R; A+ 4/4 14:01 signal) |
| 30 Dec 17:01 | SELL LIMIT 20 oz @ 3,539.5, SL 3,544.5, TP 3,531 (order 4000060550), one-time A 3/4 1.7R breakdown retest (user OK) | working |
| 30 Dec 17:31 | Old SELL LIMIT 3,539.5 (4000060550) CANCELLED (3,531 traded before fill) | - |
| 30 Dec 17:31 | A+ 4/4 SELL LIMIT 20 oz @ 3,531.5, SL 3,536.5, TP 3,521 (order 4000147037) | working |
| 30 Dec ~17:38 | FILLED SELL 20 oz @ 3,531.64 (A+ 4000147037), SL 3,536.5, TP 3,521 | open |
| 30 Dec 18:01 | +1R reached (3,525.5): SL moved to 3,531.5 (entry) | open, +$123 |
| 30 Dec ~18:35 | STOPPED at trailed SL 3,530.5 (5m spike high 3,530.8; TP 3,521 missed by 54c at 18:20) | +$22.80 (full 20 oz; no partial on paper) |
