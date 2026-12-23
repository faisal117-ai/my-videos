# XAUUSD baseline (user's FTM 1-Step $5,000 challenge)

Set 17 Dec 2026 from the user's Weekly, Daily, 4H and 1H TradingView screenshots (price ≈ 3,680).
The user asked to keep this as the BASELINE for every future chart they send: compare new charts against it,
update the "Update log" at the bottom, and plan trades with the FTM rules below. My own levels, not the user's drawn lines.
Not financial advice.

## 1. Structure, top down

| Timeframe | Structure | Bias |
|---|---|---|
| Weekly | Rally from ~2,670 (Jan 2025) to the ATH 5,598.75 (Feb 2026), then lower highs (~5,380 Mar, ~4,880 May, ~4,700 Sep, ~4,150 Nov) and lower lows. Nov 2026 broke the Jun–Aug floor (~3,960–4,000) and fell to 3,426. Price is under the weekly 10-EMA (≈3,720). Long-term MA ≈3,067, far below. 3,427–3,560 = top of the 2025 base, where the Sep 2025 breakout started = big weekly demand. | DOWN, but sitting on weekly demand |
| Daily | Lower highs on a falling trendline from the Mar 2026 high (now ≈4,200, far above). Nov breakdown 4,000 → 3,426, bounce to 3,850 (10 Dec) = a lower high, now fading. Looks like a bear-flag bounce inside the downtrend. Trend changes only with a daily close above 3,850, then 4,000. | DOWN |
| 4H | Higher lows from 3,426 (3,570 on 2 Dec, 3,615 on 16 Dec) vs lower highs from 3,850 (3,760, 3,725, 3,699). A squeeze/triangle between 3,615 and 3,725, apex now. | RANGE, breakout due |
| 1H | Range 3,649–3,699 on 17 Dec; price testing the falling line from 3,850. | Neutral |

**Overall:** the higher timeframes are bearish and the lower ones are neutral. So: sell resistance first, buy only at strong support with
smaller size and quick targets, and follow the break of the 3,615–3,725 range.

## 2. Levels (mine)

| Zone | Level | Why |
|---|---|---|
| R5 | 3,960–4,000 | Jun–Aug 2026 floor, broken in Nov → major resistance |
| R4 | 3,865–3,905 | Nov breakdown shelf |
| R3 | 3,834–3,850 | Dec 10 high; a daily close above = higher high, trend change |
| R2 | 3,790–3,800 | mid-range, prior 4H supply |
| **R1** | **3,700–3,725** | range top + weekly 10-EMA (3,720): the main SELL zone |
| — | 3,680 | price on 17 Dec |
| S1 | 3,640–3,655 | intraday shelf (16–17 Dec lows) |
| **S2** | **3,610–3,625** | Dec 16 low + rising 4H line: the main BUY zone |
| S3 | 3,565–3,578 | Dec 2 higher low |
| S4 | 3,530–3,545 | 4H base |
| **S5** | **3,427–3,460** | Nov 26 low = top of the 2025 base: WEEKLY DEMAND |
| S6 | ~3,300 | middle of the 2025 base (only if S5 breaks) |

Trendlines: daily falling line from the Mar 2026 high (≈4,200 now); 4H falling line from 3,850 (≈3,665–3,680 now, falling ~$12 a day);
4H rising line from 3,426 through 3,615 (≈3,626 now, rising ~$7 a day).

## 3. Scenarios

- **A, bearish (favoured, ~55 %):** rejection at R1 3,700–3,725 → 3,640 → 3,615. A 4H close below 3,610 → 3,570 → 3,540 → 3,430–3,460.
- **B, bullish:** a daily close above 3,725 → 3,795–3,800 → 3,834–3,850. Only a daily close above 3,850 turns the daily trend up (→ 3,900, 4,000).
- **C, range:** until A or B triggers, trade the edges 3,615–3,725 and never the middle (3,650–3,690).

## 4. Trade plans (FTM sizing; risk ≈ $20–25)

| # | Setup | Entry | SL | TP1 / TP2 | R:R | Lot |
|---|---|---|---|---|---|---|
| 1 | Sell R1 (with the trend) | 3,712–3,720 after a 1H rejection | 3,738 | 3,670 / 3,625 | 1:2.2 / 1:4 | 0.01 |
| 2 | Buy S2 (counter-trend, quick) | 3,620–3,625 after a 1H rejection | 3,603 | 3,665 / 3,700 | 1:2 / 1:3.5 | 0.01 |
| 3 | Breakdown sell | 4H close < 3,610, sell the retest 3,612–3,618 | 3,635 | 3,575 / 3,540 | 1:2 / 1:4 | 0.01 |
| 4 | Breakout buy | daily close > 3,730, buy the retest 3,725 | 3,700 | 3,795 / 3,845 | 1:2.8 / 1:4.8 | 0.01 |
| 5 | Weekly demand buy (swing) | 3,440–3,460 with a 4H bullish close | 3,415 | 3,540 / 3,620 | 1:2 / 1:4 | 0.01 |

Close half at TP1 and move the SL to entry. One trade open at a time. Weekly/Daily set the direction, 4H the zones, 1H/15m the trigger
(rejection wick, engulfing, or the Target Trend indicator flipping the same way).

**Plan 6 – Williams 9 am PKT breakout (daily, any direction; tested 2025–26: 3.3 trades/week, +0.11R, win 52 %, max DD 10R).**
Script: gold-research `pine/gold_williams_vb_v1.pine` v1.1, Mode = "9 am PKT", 15m chart, Risk per trade = $20 (= 0.01 lot).
1. 09:00 PKT: anchor = price then; range = yesterday's gold-day high − low (alert gives the numbers).
2. Buy stop = anchor + ½ range; sell stop = anchor − ½ range; SL for both = the anchor; no TP. Expiry 01:00 PKT.
3. First one filled is the day's only trade: delete the other order. Close at 01:00 PKT if still open.
4. Lot: always 0.01 on FTM (TradingView backtest 20 Dec: max DD $247 at 0.01 lot fits the $300 limit; 0.02 ≈ $495 does not).
5. Counts toward the daily limit: no other trade after a −$90 day.

**Lot size from 20 Dec (user): 0.02 lot (≈ $44 risk on a $22 stop); 0.01 when the stop is wider than $22.**

## 5. FTM challenge rules (user's account: $5,000, 1-Step, bought 17 Dec)

Per reviews (confirm on the dashboard: Nitro vs Infinity): target 10 % (+$500); daily loss 4 % ($200), Infinity 3 % ($150);
max loss 6 % ($300) TRAILING from the highest balance until +6 % ($5,300), then locked at $5,000; consistency: no day > 50 % of the
target ($250); no minimum days.

My rules for the user:
1. Risk $20 a trade until $5,300; $25–30 after the floor locks at $5,000.
2. Daily stop: −$40 or 2 losses. Daily profit stop: +$200 (consistency rule).
3. Minimum R:R 1:2. Max 2 trades a day. Stop loss on at entry, never widened.
4. Gold lot = risk ÷ (stop in $ × 100): a $20 stop → 0.01; a $10 stop → 0.02; a $5 stop → 0.04.
5. No trades 30 min either side of CPI, NFP, FOMC or Fed speakers. Holiday weeks (21 Dec–2 Jan): thin liquidity, spikes; trade less, or not on 24–26 Dec and 31 Dec–1 Jan.
6. Down 3 % ($150): halve the risk until back above the start. Up 7 %: cut the risk to $15.

## Update log
- 17 Dec 2026: baseline set at ≈3,680 (charts IMG_4677–4680).
- 17 Dec 2026: TradingView strategy of these rules: trading/haq-xauusd-ftm-strategy.pine (update its zone inputs when the baseline changes).
- 18 Dec 2026 11:35 PKT (30m, IMG_4696): low 3,627.6 (dip under S1, $2.6 above S2, briefly under the 4H rising line), bounce to 3,660; price 3,656.6 at the 4H triangle apex (falling line ≈3,678, rising line ≈3,655). Middle of the range = no trade (scenario C). Levels/plans unchanged. Script panel (FTM plan v2.5, gold-research) shows 22 skipped signals: zone-edge stops too wide for $20 risk.
- 20 Dec 2026 03:43 PKT (1H, IMG_4703, Williams Breakout v1 from gold-research): Fri 19 Dec gold day open 3,696.5, SELL STOP 3,663.16 triggered, low 3,627.6 (again $2.6 above S2), closed 17:00 NY ≈3,657 (≈ +$5.7/oz, +0.17R). Week closed 3,657.45 inside the Dec range 3,613–3,737; triangle unresolved. Levels/plans unchanged.
- 20 Dec 2026: added Plan 6 (Williams 9 am PKT breakout) and the user's 0.02-lot size; FTM account FTM-374855 at +$154.60 after a 0.05-lot R1 sell (3,702.16 → 3,671.17, SL 3,724).
- 20 Dec 2026 (TradingView backtest, Gold BO 4H v1 = 1H 8-candle breakout + 4H EMA200, 2 Jan 2025 – 19 Dec 2026, $5K, default settings): +$2,542.81, 379 trades (3.7/wk), win 48.6 %, PF 1.38, max DD $646.77 (9.2 %). Matches my Python test (1H8: 4.1/wk, win 50 %, PF 1.44) and stays positive through 14 Nov – 19 Dec, which my data did not cover. Lot size: the $20 risk rounds to 1 oz (0.01 lot) on nearly every trade. Note: $647 DD is bigger than FTM's $300 trailing limit at 0.01 lot, so this plan needs the lock at $5,000 (balance $5,300) or a smaller lot before it is safe on the challenge.
- 20 Dec 2026 (TradingView backtest, Williams VB v1.1 New York mode, 2 Jan 2025 – 19 Dec 2026, $5K, default $20 risk ≈ 0.01 lot): +$2,262.64, 387 trades (3.8/wk), win 47.0 %, PF 1.43, max DD $404.16 (7.3 %). Matches my Python test (win 47 %, 3.8/wk). Better than Gold BO 4H (PF 1.38, DD $647), but its DD is still over FTM's $300 at 0.01 lot. Advice: on FTM, Plan 6 at 0.01 lot only (not 0.02) until the balance passes $5,300; the user should also backtest the 9 am PKT mode.
- 20 Dec 2026 (TradingView backtest, Williams VB v1.1 9 am PKT mode, same period, 0.01 lot): +$1,417.95, 329 trades (3.2/wk), win 51.4 %, max DD $247.38 (4.2 %). Matches my test (3.3/wk, win 52 %). Only version whose DD fits FTM's $300 → Plan 6 lot changed to 0.01 always (≈ $14/week expected; slow but safe). 0.02 lot stays for the user's manual R1/S1 trades only.
- 20 Dec 2026 (5m, IMG_4724, chart-layout check): market closed for the weekend, last 3,657.9 (Fri day high 3,663.6, low 3,629.9; 5m bounce from 3,630 back to the 5m EMA200 ≈3,656.8), still inside the 4H triangle / Dec range 3,613–3,737. 14 scripts on the chart; recommended keep: Williams v1.1 (9 am PKT), Haq FTM Plan v2.5, Bounce v16, RSI35+EMA200 (15m chart only, its panel shows 'use 15m!' on 5m), new Key Levels & Zones v1; remove from chart the tested-and-failed ones (VA Rejection, SMC 4H, Body Band, VSA No-demand, 5-Step, Target Trend) and the overlapping S/R/volume tools (CPOC, Gold Bias + MTF S/R + OBs, Market Shift Levels); Gold BO 4H optional (DD too big for FTM).
- 2026-12-19/20 TradingView review via connector: Williams 9am PKT (Plan 6) 15m Jul-Dec 2026 = 77 trades +$32.7 PF 1.03 (nearly flat) vs NY mode +$787 PF 1.65; 8 of the user's strategies flagged for removal; ~80 dead alerts; Key Levels v1.1 validated. Details: gold-research journal/tv/2026-12-19-tv-review.md
- 2026-12-20 TradingView: 87 alerts deleted with the user's OK (kept VSA, Body Band, SMC 4H, Gold BO, RSI35 5m); user to add strategy alerts RSI35 15m, Williams 15m, Bounce v16 5m, FTM v2.5 (the connector can't create strategy alerts).
- 2026-12-20 TV alerts check: user's 4 replacements correct (RSI35 15m, Williams 9am 15m, Bounce 5m, FTM v2.5 1H); old 3 deleted; extra Bounce 15m + Williams NY 15m flagged. Log: SMC 4H SELLs 3674.76/3655.73 (risk $87-96 at 0.01), Body Band 11 fires in 3 days.
- 2026-12-20 TV: BTC x2, NASDAQ x2, US500 alerts deleted (user); 11 gold alerts left.
- 2026-12-20 Bounce v16 TV test: 15m = 0 trades (script trades only on 5m, so the 15m alert never fires); 5m 26 Oct-18 Dec at 0.02: default -$72.9 PF 0.82, alert settings (all day) +$45.6 PF 1.08 DD $96.
- 2026-12-20 Williams v1.1 1H 2y (OANDA, 0.01): NY 390 tr +$1,896 PF 1.34 DD $475 (> $300 FTM limit); 9am PKT 338 tr +$1,275 PF 1.34 DD $335.
- 2026-12-20 Williams NY + $45 hard stop: 15m Jul-Dec +$841 PF 1.73 DD $169 (vs +$787/1.65/$220); 1H 2y +$1,561 PF 1.29 DD $498 (vs +$1,896/1.34/$475). Cap kills big single losses, not losing streaks. v1.2 file in gold-research pine/.
- 2026-12-20 Williams 9am PKT + $45 hard stop: 15m Jul-Dec +$45 PF 1.05 DD $254 (vs +$33/1.03/$250); 1H 2y +$991 PF 1.26 DD $346 (vs +$1,275/1.34/$335). Cap = safety only; 9am mode still ~flat recently.
- 2026-12-20 Williams v1.2 updated: alerts show the capped SL ($45 hard stop); TV compile OK, results = cap test. File sent; user uploads/creates alerts.
- 2026-12-20 Williams v1.1 alerts (NY 15m, 9am 15m) deleted (user); v1.2 alerts still to be made; 9 alerts left.
- 2026-12-20 Williams v1.2 alerts verified (NY 15m + 9am PKT 15m, OANDA, hard stop 45). 11 alerts.
- 2026-12-20 TV scalping screen (20 strategies, pre-registered): no scalping edge on gold, spread ($0.30/oz) beats every fast system. Only screen pass is Willy Gold BO 15M, a 00-07 GMT Asian-range breakout (+$1,024 after spread, PF 1.76, 6 mo, 1 oz); Asian Range Breakout is similar (PF 1.54). INFINITYTRADER rejected (repaint). Needs a HistData 2019-26 check before any use. gold-research research/2026-12-20-tv-scalp-screen/RESULT.md
- 2026-12-20 Willy Gold BO 15M Python test (HistData 2019-Nov 2026, pre-registered): PASS but small. A +0.124R, B +0.033R, CI [+0.022,+0.087]; $3,507 at 0.01 lot, 62% of it in 2026; 2019 and 2023 flat or losing; max DD $625 per 0.01 lot (Nov 25-Jan 26), above FTM's $300 limit. Asian Range BO FAIL. Demo only, not for the challenge. gold-research research/2026-12-20-willy-bo/RESULT.md
- 2026-12-20 Saved 'Willy Range Alerts (paper) v1' to TradingView (range 02-09 PKT, stop entries, SL 1%, exit 22:00 PKT); verified on Fri 18 Dec (SELL 3676.46, SL 3713.22). User adds one 'Any alert() function call' alert on the 15m chart. Paper only.
- 2026-12-20 Willy Alerts v2.0: SL on chart labels/lines/panel, TP none (close 22:00 PKT) stated.
- 2026-12-20 Willy + 2R TP test: PASS (A +0.140R, B +0.031R, DD $597) but same as no-TP (diff +0.002R, CI spans 0); TP reached in 3% of trades. Alerts stay no-TP per pre-registered rule.
- 20 Dec 2026: TV mass screen of 133 public gold strategies (89 backtested). 3 passed the screen. On HistData 2019-26: #54 Asia Range BO FAIL, #15 MACD Volume not validatable (needs volume), #56 Aurum Meridian PASS only through its Williams daily-range engine (same idea as Willy). No new strategy for the demo; Willy paper alerts continue. gold-research/research/2026-12-20-tv-mass-screen/RESULT.md
- 19 Dec: TV hidden-code screen: 44 protected gold strategies backtested (15m); 1 screen pass (Blueprint v7, n 42, PF 1.66 after spread) but NOT VERIFIABLE (rules undefined, Deep Backtesting not on plan); GoldGun/Gold Scalp rejected as too-good artifacts. Nothing new; Willy stays the only candidate (gold-research fa3a96f).
- 19 Dec: Blueprint v7 rebuilt from the author's description (user's screenshots), M5 2019–2026: 9,962 trades, −$0.30/oz per trade, lost every year (−3,258 oz); grade-A-only also loses. FAIL. Willy stays the only candidate (gold-research).
- 20 Dec weekly read (connector data): red week C 3,657.9, daily lower highs 3,748→3,713, lows 3,613.6/3,627.8; triangle 3,613–3,713; bias down, sells at 3,700–3,720 favoured; break below 3,613 (4H close) → 3,571/3,540; daily close > 3,750 needed for bulls. Christmas week thin, 25 Dec closed.
- 20 Dec: saved 'Gold Weekly Plan 21-25 Dec' indicator to TradingView (zones, triangle lines, panel); user adds it from My scripts.
- 20 Dec: Weekly Plan indicator v2: trend lines thick + labelled; 4H uptrend from 3,426.8 added. Mon values: triangle top ~3,684, bottom ~3,647, uptrend ~3,654; apex ~Wed 23 Dec -> breakout due early in the week.
- 20 Dec: Willy + top-down SMC filter (prereg, 2019-26): PRIMARY (daily direction + skip breakouts into 4H S/D zones) FAIL, worse than random; zones hurt. Hint (info only): Daily+4H direction agree: +0.08R, DD $197/0.01 lot (random $307), 1.5 trades/wk; not above chance on profit -> track forward.
- 20 Dec: Willy Range Alerts v3.0 saved in TV: every alert/label shows 'D+4H AGREE: YES/NO (Daily x, 4H y)' for forward tracking of the D+H4 hint; no trade filtered. User must re-create the Willy alert (old one keeps v2). Track YES vs NO results in the log.
- 20 Dec: SMC Lecture 11 (fractal/bias/structure/liquidity) tests on Willy (prereg, run once): 4H ITH/ITL bias FAIL and 4H premium/discount FAIL (both ~39th pct of random, need >97.5th); 1H premium/discount hurts. Only recurring hint: trading with structure lowers DD (4H bias $270 vs random $387). Use lecture as chart reading, not an edge.
- 20 Dec: Fibonacci 0.618 pullback in trend (prereg, run once, 2019-26): FAIL. 1H: 2.5/wk, win 38%, -0.09R, -$685, DD $1,421 at 0.01 lot, below random (9th pct); 15m/4H/1.272-extension all lose. Do not trade 0.618 limit entries on gold.
- 20 Dec: Prop-firm 'million in payouts' video reviewed (sales pitch; idea worth taking = Monte Carlo pass odds). Willy on FTM rules (from $5,154.6, target $5,500, $300 trailing): 0.01 lot pass 80% reshuffled / 96% real dates but median 124-296 trades (~6-14 months); 0.02 lot only 61-63%. D+4H YES at 0.02: 68% reshuffled (not validated).
- 20 Dec: User confirmed: manual R1/S1 trades back to 0.02 lot (after the 0.05-lot R1 sell, +$154.60; at 0.05 one SL = -$109 > -$90 daily stop). Willy stays 0.01. Need +$345.40 to $5,500.
- 20 Dec: User reminded: FTM consistency rule, daily profit must not exceed $250 (already rule 5; my profit stop +$200/day). Need +$345.40 -> at least 2 trading days. If a day reaches +$200 closed, no new trades; set TP so an open trade can't push the day over $250.
- 20 Dec: Wyckoff spring/upthrust sweep test (range fake-break with daily trend, 1H, 2019–Nov 2026) FAILED: −0.059R, 1/8 years profitable (only 2025), 41.6th pct of random. 15m/4H also fail. Willy stays the only validated setup. (gold-research/research/2026-12-20-wyckoff-sweep)
- 20 Dec: OWN RESEARCH (no textbook rules; discovery 2019–23, holdout 2024–Nov 2026 run once): 'volatility budget' — when the NY day falls ≥1.25× the 10-day median range below its open, sell, stop 1× range, exit at day close. Holdout PASS but weak: 60 trades, +0.096R, +$305 at 0.01 lot, DD $304, 96th pct of random; stop now ≈$90 at 0.01 lot. Forward paper only. Fading big UP days does NOT work. (gold-research/research/2026-12-20-own-research)
- 21 Dec: DEEP OWN SEARCH — 339 variants of my own ideas (2019–22 discover, 2023 confirm, 2024–Nov 2026 exam once). 15-min crash sell FAILED exam (−$315). 20-DAY HIGH BUY PASSED: first 5-min close above the previous 20 days' high → buy, stop 1× 10-day median daily range, exit after 4 h: 136 trades, 62% win, +$904 at 0.01 lot, DD $82, all 3 years +, beat 100% of random buys. Caveat: trend-only, flat/negative 2026 Q2–Q3 once gold stopped making highs. Paper-track first. (gold-research/research/2026-12-21-deep-search)
- 21 Dec: Saved TradingView indicator 'Gold 20D High Break' (USER;addf5542…, v1.0; pine/gold_20d_high_break.pine): BUY label+alert on first 5m close above 20-day high, SL = 10-day median range, EXIT alert after 4 h. OANDA 20-day high now 3,854.38. User creates the 'Any alert() function call' alert on the 5m chart.
- 21 Dec: 20-DAY LOW BREAK test (user asked): sell 4 h passed 2024–Nov 2026 (39 trades, +$259, 99th pct random) but lost 2019–23 (−$84) → watch only, not traded. Buying a fresh 20-day low lost −$385 over 2019–26: never do it.
- 21 Dec: Ranked all 19 TradingView alerts by evidence (gold-research journal/tv). Trust: Willy strategy alert, 20D High Break. Both Willy Range paper alerts are MISCONFIGURED (plot-cross, not 'Any alert() function call') and won't fire correctly. Nothing deleted.
- 21 Dec: Deleted 3 alerts (2 broken Willy Range Alerts, Bounce v16 15m). Kept RSI35 on Bybit. 16 left.
- 21 Dec: Saved 'Willy Alerts Lite' on TradingView (same rules as Willy Range Alerts, no settings box) so the iPhone app may offer 'Any alert() function call'.
- 21 Dec: Willy Lite alert verified working (Any alert() function call, 15m).
- 20 Dec 23:25 PKT: crypto test retry: Dukascopy connection still fails (tunnel closed; earlier 429). Test not run. Fallback offered: TradingView daily BTC/ETH data for S2 (Donchian) and S4 (RSI2) only.
- 20 Dec: CRYPTO test on TradingView daily BTC/ETH 2017–Nov 2026 (run once): S2 Donchian 20/10 trend PASS (180 trades, +1.08R, 8/10 years, 100th pct random) but profit comes from a few giant trends (2020), weak since 2025 (+0.10R), ~10% stop, ~24-day holds, swap costs not included. S4 RSI2 FAIL. S1/S3 untested (no hourly data). Not for FTM.
- 20 Dec: Saved TradingView indicator 'Crypto Trend 20-10' (USER;d28662617bd84d1b8b83550dcfb62502) = crypto S2 rules with alert() for BUY/SELL, stop, 10-day exit; daily chart. Now: BTC system is SHORT (stop 82,074, exit on close above 10-day high 50,435); ETH flat (buy >1,726, sell <1,243.20). Paper only; check Exness swap.
- 20 Dec: crypto lot size guidance: risk 1% of Exness $908 ≈ $9/trade; lot = $9 ÷ (stop distance × contract size). BTC min 0.01 lot ≈ $45 risk (too big, paper only); ETH ≈ 0.06 ETH. User to check Exness contract size/min lot/swap in MT5 Specification.
- 21 Dec 05:28 PKT (30m chart): Monday open spike 3,657.9 → 3,685.4 (+27.7) into 4H res 3,688.9, thin Christmas-week Asia. Read: inside no-trade zone 3,650–3,690; no buy (counter-trend, at resistance). Plan: wait for SELL at R1 3,700–3,720 only with a 15m/30m rejection, SL 3,740, TP 3,660 / 3,628, 0.02 lot (risk ≈$60). Invalid if daily close > 3,737. Willy range 02–09 PKT will be wide today.
- 21 Dec ~05:35 PKT: user asked about selling now (3,685). Advised: not at 3,685 (SL 3,740 = $110 at 0.02 > daily stop; tight SL sits inside the zone). Sell at 3,705–3,710: SL 3,740 (−$64 at 0.02), TP1 3,660 (+$96), TP2 3,628. Prefer a 15m rejection; a limit order is OK if away, max 1 attempt.
- 21 Dec 05:50 PKT: user placed sell limit 0.01 @3,708 TP 3,660 (+$48) on an account showing balance $531.41 (not FTM $5,154; Exness was ~$908). SL line not visible in screenshot; 2nd order (TP 3,628) not placed. Flagged: confirm SL 3,740; on $531 one 0.01 order risks $32 (6%), don't add the 2nd.
- 21 Dec: confirmed: Exness real account, SL 3,740 set on sell limit 0.01 @3,708 TP 3,660 (risk $32 / 6% of $531). Exness balance now $531.41 (was ~$908).
- 21 Dec: Exness balance drop $908 → $531.41 was a WITHDRAWAL (user), not losses. Exness sizing now on $531: 0.01 lot max per trade (1% ≈ $5; a 0.01 gold trade with a $30 stop = $30).
- 21 Dec 09:03 PKT: Williams v1.2 9am panel showed NaN: normal, levels are set when the 09:00 15m bar CLOSES (09:15 PKT). Expected ≈ anchor 3,657 ± 42.4 (yesterday range 84.85): BUY STOP ≈3,700, SELL STOP ≈3,615, SL = anchor. Day so far H 3,690.2 L 3,643.6; Exness sell limit 3,708 not filled.
- 21 Dec: HARRY SHARP strategy tested on gold 2019–Nov 2026 (run once): A) D+4H candle-colour session bias FAIL (1,972 sessions, −$0.19/trade, 3/8 years); B) full mechanical entry FAIL (344 trades, 45% win at 1:1 not 70%, −0.16R, −$407 at 0.01 lot, worse than random). Not used.
- 21 Dec WILLY (paper, FX_IDC 15m via Willy Lite): range 02–09 PKT 3,643.61–3,690.21; SELL triggered 13:15 PKT at 3,643.61, SL 3,680.05 (1%) never hit; time exit 22:00 PKT ≈3,626.82 → +$16.8 at 0.01 lot. Day low 3,612.45 (tested Dec low 3,613). Exness sell limit 3,708 never filled: delete before 03:00 PKT.
- 21 Dec: user did NOT trade FTM today (choppy). FTM balance unchanged $5,154.60. Willy paper SELL +$16.8 (0.01) logged as a missed signal for forward tracking.
- 21 Dec end: Exness balance $645.89 (was $531.41 this morning, +$114.48; sell limit 3,708 never filled, so a deposit or another trade: asked). FTM no trade, $5,154.60.
- 21 Dec: Exness LONG from 3,612 (buy zone 3,613–3,625, at the Dec low; day low 3,612.45) → +$114.48. Max price after entry ≈3,635.8, so lot was ≥0.05 (above the 0.01 Exness rule on $531). Exit/lot asked. Sell limit 3,708 deleted.
- 22 Dec ~14:15 PKT read (OANDA data): Mon closed 3,619.1; Tue broke the Dec low 3,613 → low 3,588.96, now ≈3,593 = BREAKDOWN of the 3,613–3,737 range (with the 1W/1D downtrend). Old buy zone 3,613–3,625 is now resistance: no buys there. Plan: sell pullbacks 3,610–3,625, SL 3,642, TP1 3,571, TP2 3,540 (0.02 FTM ≈ −$54 / +$88 / +$150). Invalid if 4H closes back above 3,625. Willy (FX_IDC): range 3,603.00–3,629.99, SELL 09:00 PKT at 3,603, SL 3,639.03, open ≈+$10, exit 22:00 PKT.
- 22 Dec ~17:00 PKT news check: today only minor US data (ADP weekly 18:15 PKT, CB Consumer Confidence 20:00 PKT, fc 102 vs 103.3). BIG data is TOMORROW 23 Dec 18:30 PKT: Core PCE (fc 0.2% vs 0.3%), PCE y/y (3.7 vs 3.8), GDP Q3 final (4.3), durables, income, claims. Headlines: gold at a 3-week low on rate-HIKE bets and a firm dollar. Soft PCE = gold-bullish squeeze risk into 3,613–3,625 (the sell zone); hot PCE = toward 3,571/3,540. Rule: no new entries 15 min either side of 18:30 PKT; don't pre-position on a guess. Price ≈3,590, low 3,582.8. Willy sell 3,603 still open (≈+$13), SL 3,639.03, exit 22:00.
- 22 Dec ~17:15 PKT read: ≈3,590.5. 4H lower highs 3,690→3,672→3,660→3,650→3,636→3,630→3,628→3,613→3,595; day low 3,582.8 (London push). Last 2.5 h tight 3,583–3,595 = selling pausing before NY. Day range 47 vs 10-day median ≈88 → NY likely expands. Vol-budget sell trigger (open −1.25×88) ≈3,512, not hit. Plan: (A) sell 15m rejection 3,600–3,605, SL 3,614, TP 3,571/3,555; (B) sell 15m close < 3,582, SL 3,597, TP 3,571/3,555. No buys. Avoid 20:00 CB Confidence spike. Willy sell 3,603 ≈+$12.5, exit 22:00.
- 22 Dec 17:19 PKT: user asked 'keep analysing and alert me'. Created TV price alerts (push, once, expire 22:00 PKT): 6346950472 OANDA:XAUUSD cross up 3,600 (setup A zone), 6346950537 cross down 3,581.5 (setup B). Self check-ins every 30 min until 22:00 PKT.
- 22 Dec 17:29 PKT FTM screenshot: SELL 0.02 3,596.88 → 3,592.15 = +$9.46 (closed 10:13:54 server ≈17:13 PKT). Balance $5,163.92 (deposit 5,000; profit 164.41; commission −0.49). Target 5,500 → $336.08 left. Today +$9.46 (cap +$200 my stop / $250 rule). If max-loss trails the balance high, floor ≈ $4,863.92.
- 22 Dec 18:01 PKT check: 17:45 candle wicked 3,579.67, closed 3,583.05 (B unconfirmed); user skipped B (SL too wide; offered tight SL 3,590). 18:00 candle closed 3,572.3 (−11), low 3,569.35 = TP1 3,571 reached within one bar. Close was below 3,575 → chase rule: no entry. New plan: sell 15m rejection at 3,580–3,585 (broken 3,582), SL 3,591, TP 3,555/3,540. 4H support 3,570 being tested.
- 22 Dec 20:16 PKT: CB Consumer Confidence 92.2 vs fc 102 (prev rev 102.4) = big miss (gold-bullish), yet gold did NOT rally: 19:45 15m shooting star (H 3,621.9, C 3,606.6), 20:00 15m O 3,606.6 H 3,614.4 L 3,604.0 C 3,606.1. SETUP E CONFIRMED (close < 3,613): sell ~3,608, SL 3,616 tight (above 20:00 high) or 3,624, TP 3,595/3,585; 0.02 ≈ −$16 (or −$32) / +$26 / +$46. Sent to user.
- 22 Dec ~20:22 PKT: user TOOK setup E on FTM, SELL 0.02 (entry/SL to confirm; plan SL 3,616 tight or 3,624, TP 3,595/3,585). Price ≈3,611 at entry time.
- 22 Dec 20:23 PKT: FTM setup E SELL 0.02 @ 3,610.73, SL 3,624 (−$26.54), TP1 3,595 (+$31.46, half), TP2 3,585 (+$51.46). Worst day = +9.46 − 26.54 = −$17.08.
- 22 Dec 20:56 PKT: 5m 20:50 C 3,602.2 broke the 3,604 floor (user's double bottom failing); ≈3,601.2, FTM sell 3,610.73 ≈ +$19. Advised: SL 3,624 → 3,616 now (above neckline), BE 3,610.73 at 3,600; TP1 3,595.
- 22 Dec 21:03 PKT: user moved FTM sell SL to breakeven 3,610.73 (after 3,600.36 test). Risk-free; TP1 3,595 half, TP2 3,585.
- 22 Dec ~21:05 PKT: user closed HALF (0.01) of FTM sell 3,610.73 at ≈3,603.7 (≈+$7, exact close price not given); rest 0.01 held with SL at breakeven 3,610.73, targets 3,595/3,585.
- 22 Dec ~21:06 PKT correction: half NOT closed (user couldn't do a partial close on the app); full 0.02 still open, SL breakeven 3,610.73. Sent MT5 iOS partial-close steps.
- 22 Dec 21:06 PKT: user leaves full FTM sell 0.02 @ 3,610.73 with SL breakeven 3,610.73 and TP 3,595 (= +$31.5 auto). Live profit at 21:05 $15.56 (ask 3,602.95). Ticket #31573132.
- 22 Dec ~21:14 PKT: user trailed FTM sell SL 3,610.73 → 3,606 (locks ≈ +$9.5); TP 3,595 kept (user asked about 3,585 and 3,600 SL; advised keep 3,595 and 3,606).
- 22 Dec 21:18 PKT FTM CLOSED (screenshot): sell 0.02 3,610.73 → 3,600.72 = +$20.02; also an extra sell 0.02 3,601.09 → 3,600.67 = +$0.84 (opened+closed within seconds, likely an accidental 'Sell by Market' tap). FTM 22 Dec total = 9.46 + 0.84 + 20.02 = +$30.32. Balance $5,184.50 (profit 185.27, commission −0.77). Target 5,500 → $315.50 left.
- 22 Dec 21:20 PKT LESSON: right after the 21:18 close (+$20.02, on my 'close now' advice), the 21:20 5m candle fell to 3,592.98 → TP 3,595 would have filled (+$31.46): $11.44 left on the table. Rule going forward: once SL locks profit and TP is set, let the plan run; don't switch to closing on intrabar nerves (asked 3 times) — only close early on a confirmed 15m signal against the trade.
- 22 Dec ~21:30 PKT: user reports Exness balance $903 (was $645.89 at end of 21 Dec, +$257.11; cause not stated: deposit or trades). Lot cap stays 0.01 normal / 0.02 max.
- 22 Dec: user confirms Exness +$257.11 (645.89 → 903) came from TRADES today. Gold's whole day range was ~$62 (3,630 → 3,568), so this needed lots well above the 0.01–0.02 cap (≈0.04+) or many trades. Asked for details; lot warning given.
- 22 Dec: Exness Daily Confirmation for server day 21 Dec (A/C ...8329) analysed: 33 closed XAUUSD trades, net +$108.13 (538.55 → 646.68). 19 wins avg +$32.3, 14 losses avg −$36.2, win rate 58%, profit factor 1.21. Lots 0.1–0.29 (10–29x the 0.01 cap); biggest loss −$96.44 (SL, 0.2), three losses of −$73 to −$77 in a row-ish 12:04–12:21; intraday peak-to-trough drawdown $222.72 (~30% of account). Frequent hedging (opening the opposite side while a position was open). Best trade buy 0.29 3,615.74 → 3,619.28 +$102.66. Open AUDUSD sell 0.01 (−$1.08) left over. 22 Dec statement (+$257) still to come.
- 22 Dec 01:31 PKT (23 Dec): set up hourly signals: scheduled task trig_01BWY9SCuCRPV1AxuzMmUznS, 13:01–22:01 PKT Mon–Fri, push + chat + log each 1H close.
- Hourly signals extended to the Asian session: 05:01–22:01 PKT weekdays (Willy levels at 09:01).
- 23 Dec 01:35 PKT: user asked for 5m candle-close reports from 18:00 PKT (PCE day). Chain starts 18:06 PKT via send_later (trig_01UvKRyiEd81kZ6FWpK1Sg4N), every 5 min to 21:56; the hourly task covers :01. Recurring 5-min schedules are refused (1 h minimum), so it is a self-rescheduling chain for today.
- 5m evening reports made daily: trig_01AuFinoL2NW8bjwZs5A8w47 starts the chain 18:06 PKT Mon–Fri (one-off trig_01UvKRyiEd81kZ6FWpK1Sg4N deleted to avoid duplicates).
- 23 Dec ~01:40 PKT: user says they are trading Exness with discipline. Will check against the 22 Dec statement (lots, trade count, SL use, hedging).
- 23 Dec: FTM payout reviews checked: it does pay (Trustpilot ~60% 5-star / ~31% 1-star; self-reported payouts $619k/555 traders in a week to 25 Nov), but complaints are about payouts CUT for rule breaches: Minimum Trade Holding Time, 'sequential trading', copy trading, IP. Flag: the 22 Dec accidental FTM sell (open+close within seconds, +$0.84) may break min hold time. User to read FTM's rules: min hold time, IP/VPN/device, copy trading, news.
- 23 Dec 01:48 PKT FTM dashboard (screenshot): Max DD 6% trailing, floor $4,884.50 (0 used); DAILY DD 4% = $200 from day-start, today's floor $4,954.60; trading days 2 (no minimum); CONSISTENCY 83.98% / ≤50% 'in progress' = best day ≈ $154.94 is 84% of total profit $184.50 → best day must be ≤50% of total profit when the target is hit, so total must reach ≥ $310 (target $500 covers it) and NO future day may exceed 50% of the final total (≤ $250 at $500; keep days ≤ ~$150 to be safe). Day resets 5 PM New York = 03:00 PKT. Health 67 'moderate'.
- 23 Dec 02:05 PKT check: 15m 01:45–02:00 closed O 3,597.0 H 3,600.21 L 3,595.55 C 3,600.08 (bullish close AT the high, into the 3,600 zone) → no sell trigger. 02:00 5m dipping to 3,598.4. Sell only if the 02:15 candle rejects 3,603–3,606 and closes < 3,598; else no trade tonight (rollover 02:45–03:15).
- 23 Dec 02:08 PKT BTC check (user asked): 01:00 PKT 1H candle +$1,600 (45,443 → 47,055, vol ~4x avg), now ~47,180 (+5% from the 44,640 low). Broke the 45k–45.9k range; next resistance 47,440–47,480 (18–19 Dec highs), 48,000 (top of Wintermute's 42.5k–48k range), 48,745. Headlines: 'climbs above $46,000 but sustained rebound remains elusive' (Dow Jones); ETF outflows near $2bn this month. No clear single catalyst. Crypto stays PAPER ONLY; don't chase the spike.
- 23 Dec 02:17 PKT: gold 15m 02:00–02:15 closed O 3,600.15 H 3,600.68 L 3,598.0 C 3,599.73 → never reached 3,603–3,606, no rejection → NO TRADE tonight (rollover 02:45–03:15). Price stuck at 3,600.
- 23 Dec 02:31 PKT BTC (paper): 15m 02:15–02:30 closed O 47,464 H 47,938 L 47,133 C 47,800 (6th green 15m, close near high) → no sell trigger; now 47,937 testing 48,000. A 15m close > 48,000 cancels the sell idea. Waiting saved the user from shorting into the move (an early sell at 47,200 would be −$7 at 0.01).
- 23 Dec: Exness statement 22 Dec analysed: 35 closed trades, +$275.77 (646.68 → 922.45; equity 920.16 with the old AUDUSD 0.01 sell still open −$2.29). 24 wins avg +$17.75 / 11 losses avg −$13.65, win rate 69%, profit factor 2.84 (21 Dec: 1.21), max intraday drawdown $72 (21 Dec: $223). Lots: 19 trades at 0.1–0.5 made +$263; 16 at 0.01–0.05 made +$13. By PKT session: 09–13 +$189 (10 trades), 13–18 +$38 (11), 18–22 +$49 (14). Best +$88.79 (0.1 buy 3,608.5 → 3,617.4 on the 19:45 PKT spike), +$64.32 (0.2 sell 3,580.9 → 3,577.6). Worst −$50.53 (14:30 PKT), −$30.09 and −$42.36 back to back 20:53–20:56 PKT (hedged). AUDUSD 0.5 lot −$15.50. Clear improvement; still oversized lots, no SLs, some hedging. 2 days: 68 trades, +$383.90.
- 23 Dec 05:01 PKT hourly: 1H 04–05 PKT O 3,603.8 H 3,608.0 L 3,601.8 C 3,606.3 (reopened above 3,600 after the break; Asia range 3,602–3,608). NO TRADE. Watch: sell a 15m rejection at 3,612–3,615 (under the 3,615.6/3,621.9 highs), SL 3,623, TP 3,603/3,598; skip a 15m close > 3,616. Willy range forming 02–09 PKT. PCE 18:30 PKT.
- 23 Dec 06:01 PKT hourly: 1H 05–06 O 3,606.3 H 3,607.6 L 3,599.6 C 3,605.0 (inside 3,600–3,608 Asia range, dip to 3,599.6 bought). NO TRADE; sell watch at 3,612–3,615 unchanged.
- 23 Dec 07:01 PKT hourly: 1H 06–07 O 3,605.1 H 3,610.3 L 3,593.8 C 3,599.0, vol 28k (Tokyo open). 06:00 15m spiked to 3,610.3 and closed 3,598.9 = strong rejection, just short of the 3,612 trigger zone (too far to chase). Lower high → bearish. Signal: sell a retest of 3,603–3,606 on a 15m rejection, SL 3,611, TP 3,594/3,588 (0.02: risk ~$14, reward $20/$32).
- 23 Dec 08:01 PKT hourly: 1H 07–08 O 3,598.9 H 3,612.2 L 3,598.1 C 3,607.1. The 3,603–3,606 retest idea was voided (07:00 15m closed 3,609 > 3,608). Then 3,612.2 tagged twice (07:15 & 07:30 15m wicks) = double top under 3,615; now ~3,604.9. Signal: SELL only on a 15m close < 3,603, SL 3,613, TP 3,594/3,588 (0.02: risk ~$20, reward $18/$30); skip on a 15m close > 3,613. Willy at 09:01.
- 23 Dec 09:01 PKT: WILLY final range: BUY STOP 3,612.19 (SL 3,576.07) / SELL STOP 3,593.49 (SL 3,629.42), 0.01, exit 22:00 (PCE 18:30 inside the hold; rules unchanged). Gold 3,595.2, $1.7 above the sell stop. Hourly: 1H 08–09 fell 3,607 → 3,595; the 08:01 conditional sell fired (08:15 15m closed 3,601.2 < 3,603) → entry ~3,601–3,603, SL 3,613, TP1 3,594 now about reached (+$7–8/oz). If taken: take TP1 / SL to 3,604; if not taken: don't chase (entry $6+ past).
- 23 Dec ~09:05 PKT: user did NOT take the 08:30 sell. Gold 3,596 (low 3,594.3), Willy sell stop 3,593.49 not yet hit. Next: sell a pullback to 3,600–3,603 on a 15m rejection (SL 3,610, TP 3,590/3,585).
- 23 Dec 10:01 PKT hourly: 1H 09–10 O 3,595.4 H 3,597.3 L 3,582.8 C 3,583.9 (strong down). Willy SELL STOP 3,593.49 triggered ~09:30 (0.01, SL 3,629.42) → ~+$9.6 now. The 3,600 pullback never came. Signal: don't chase at 3,584; sell a pullback to 3,590–3,593 (broken Willy level) on a 15m rejection, SL 3,599, TP 3,578/3,572 (0.02: risk ~$16, reward $26/$38). Skip on a 15m close > 3,596.
- 23 Dec 11:01 PKT hourly: 1H 10–11 O 3,583.8 H 3,599.9 L 3,583.1 C 3,596.4 (V-bounce). The 3,590–3,593 pullback sell was cancelled (10:45 15m closed 3,596.4 > 3,596). Willy sell (3,593.49) ≈ flat. NO TRADE mid-range (3,583–3,600). Watch: sell a 15m rejection at 3,600–3,603, SL 3,610, TP 3,588/3,584; skip on a 15m close > 3,606.
- 23 Dec 12:01 PKT hourly: 1H 11–12 O 3,596.5 H 3,597.0 L 3,589.0 C 3,594.8 (range 3,583–3,600, now 3,597). NO TRADE; sell watch at 3,600–3,603 unchanged. Willy sell ≈ −$0.4.
- 23 Dec 12:26 PKT (time corrected): user asked for a setup now + 5m reports. Gold 3,603.2 (two strong green 5m: 3,593.7 → 3,602.7) → inside the 3,600–3,606 sell zone, no rejection yet. SELL only on a 15m rejection close < 3,599, SL 3,610, TP 3,588/3,584; skip on a 15m close > 3,606. 5m chain 12:31–17:56 via send_later (then the 18:06 evening chain).
- 23 Dec 12:46 PKT: 15m 12:30–12:45 closed 3,607.96 (H 3,608.1) > 3,606 → 3,600–3,606 sell CANCELLED. New setup: sell a 15m rejection of today's highs 3,610–3,613 (close < 3,607), SL 3,617, TP 3,598/3,592; 15m close > 3,614 → no sells until 3,620–3,622. No buys (4H trend). Willy sell ≈ −$14.
- 23 Dec 13:01 PKT hourly (London open): 1H 12–13 O 3,594.8 H 3,611.1 L 3,593.0 C 3,610.3 (strong up into today's 3,610–3,612 highs). 15m 12:45–13:00 closed 3,610.3 (no rejection). London's first minutes: 3,610.3 → 3,605.6. SELL ARMED: if the 13:00–13:15 15m closes < 3,607 (upper wick at 3,610+), sell ~3,606, SL 3,617, TP 3,598/3,592 (0.02: risk ~$22, reward $16/$28). Willy status: SELL 3,593.49 open, ≈ −$12 at 0.01, SL 3,629.42, exit 22:00.
- 23 Dec 13:16 PKT: 15m 13:00–13:15 O 3,610.3 H 3,610.4 L 3,604.2 C 3,607.15 → missed the < 3,607 sell trigger by $0.15 → NO entry (rule kept). Price bounced to 3,608.4. Sell stays armed for later 15m closes (< 3,607 with a wick at 3,610+; SL 3,617, TP 3,598/3,592; cancel on a 15m close > 3,614).
- 23 Dec 13:31 PKT SELL SIGNAL CONFIRMED: 15m 13:15–13:30 O 3,607.1 H 3,609.35 L 3,603.07 C 3,605.71 (< 3,607, lower high under 3,610.4). Signal: sell ~3,604.4 at market, SL 3,617, TP1 3,598, TP2 3,592 (0.02: risk ~$25, reward ~$13/$25). Awaiting the user's confirmation of entry. Willy sell ≈ −$11.
- 23 Dec 13:38 PKT: USER TOOK the 13:31 sell ("I took it"), entry 3,603.735 on FTM 0.02 (user confirmed 13:42; risk ≈ $26.5, TP1 ≈ +$11.5, TP2 ≈ +$23.5), SL 3,617, TP1 3,598, TP2 3,592. Price 3,602.9 → ≈ +$3 at 0.02.
- 23 Dec ~13:35 PKT (user, 13:44): before the sell, the user opened a WRONG trade by mistake on FTM and closed it at −$4.24 → balance ≈ $5,180.26 (target $5,500: $319.74 left; day P/L −$4.24 + open sell). Second mistaken open/close in 2 days (22 Dec too): a very short trade may count against FTM's minimum-holding-time rule — check the order side and lot on the confirm screen before tapping.
- 23 Dec ~13:49 PKT: user moved the FTM sell's SL 3,617 → 3,613.5 (above today's 3,612.2 high + spread buffer); risk now ≈ $19.5 at 0.02. TP1 3,598 / TP2 3,592 unchanged; close by hand on a 15m close > 3,610.
- 23 Dec 14:01 PKT hourly: 1H 13–14 O 3,610.3 H 3,610.8 L 3,602.4 C 3,608.4 (long lower wick); 15m 13:45–14:00 closed 3,608.4 (< 3,610 → no hand-close). Then 14:00–14:01 spiked to 3,613.65 (OANDA) → the FTM sell's SL 3,613.5 (my suggestion, moved from 3,617) was very likely HIT ≈ −$19.5 (user to confirm). If hit: day ≈ −$23.8, balance ≈ $5,160.7, $339.3 to target. Lesson: SL $1.3 above the day's high is inside gold's spike range at the hourly open; stops at the hour turn need ≥ $3 beyond the extreme, or keep the original planned SL. Signal now: NO TRADE (price 3,610.9 inside the highs; sell only a 15m rejection of 3,620–3,622 after a 15m close > 3,614; no revenge trade). Willy sell ≈ −$17.
- 23 Dec 14:05 PKT (user: "Moving SL was a bad option"): agreed, my mistake. RULE from now: never tighten an SL in a losing trade just to cut the $ risk; set the SL once at entry (≥ $3 beyond the swing high/low that defines the setup, ≤ $15–20) and only move it toward profit (break-even after TP1 or +$6). If the risk feels too big, use a smaller lot at entry, not a tighter stop later.
- 23 Dec 15:01 PKT hourly: 1H 14–15 O 3,608.4 H 3,613.6 L 3,602.45 C 3,603.1 (long upper wick = stop hunt above the highs, bearish close). 4H 11–15 PKT closed 3,603.1 (H 3,613.6, < 3,632 → trend down). Signal: NO TRADE mid-range (3,602–3,608); SELL only a 15m rejection of 3,608–3,610 (close < 3,607): entry ~3,607, SL 3,617, TP 3,598/3,592 (0.02: risk ~$20, reward $18/$30); or after a 15m close > 3,614, a rejection of 3,620–3,622 (SL 3,628). Max one more FTM trade today. PCE 18:30 → no entry 18:15–18:45. Willy sell ≈ −$10.
- 23 Dec 15:31 PKT SELL SIGNAL CONFIRMED: 15m 15:15–15:30 O 3,607.7 H 3,608.4 L 3,602.8 C 3,603.4 (rejection of 3,608–3,610 after the 14:00 stop hunt). Signal: sell ~3,604 at market, SL 3,617 (set once; ≥ $3 above the 3,613.6 spike), TP1 3,598, TP2 3,592 (0.02: risk ≈ $26, reward ≈ $12/$24). Last FTM trade allowed today. Awaiting the user's confirmation. Willy sell ≈ −$10.
- 23 Dec ~15:38 PKT: USER SOLD FTM at 3,606.53 (market, not the 3,608 limit; 0.02 assumed), SL 3,617, TP1 3,598, TP2 3,592 (risk ≈ $21, reward ≈ $17/$29). Last FTM trade today. Price 3,605.9 → ≈ +$1.
