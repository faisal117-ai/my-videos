# Pre-registration: 9/21 EMA crossover on XAUUSD 15m (27 Dec 2026)
Source: Groww/Raahi Bhushan podcast (Nifty options, PF 1.14, best of many combos, no out-of-sample test).
Fixed BEFORE running, run once, report honestly.

- Symbol OANDA:XAUUSD, 15m, all available history.
- Long when EMA9 crosses above EMA21 on a candle close; short when it crosses below. Entry next open. Opposite cross = exit and reverse.
- Entries only 05:00–22:00 PKT (no Asian dead hours after 22:00); every trade closed at 02:45 PKT (flat before the 03:00 FTM reset).
- Size 1 lot (100 oz). Costs: $0.20/oz per side (= $40 per lot round trip, spread + commission) + 2 ticks slippage.
- V1 = pure cross (as in the podcast). V2 = only longs above EMA200 and only shorts below (one trend filter, the only change).
- Split: first 60 % of the available history = in-sample, last 40 % = out-of-sample (date set from the first run's range).
- Pass = profit factor ≥ 1.3 after costs in BOTH samples, with ≥ 50 trades out-of-sample. Otherwise rejected.
- First run: 0 trades (1 lot needs margin above the $50K test capital); fixed with margin 1 % (leverage like a CFD account), no rule change.
- Range served: 1 Jul – 24 Dec 2026 (15m history on this plan) → 60/40 split = OOS from 16 Oct 2026.

## RESULTS (run once, 27 Dec; per 1 lot, after $40/lot costs + slippage)
| Test | Trades | Win % | PF | Net | Max DD |
|---|---|---|---|---|---|
| V1 pure, in-sample (1 Jul–15 Oct) | 243 | 31.7 | 1.13 | +$26,599 | $39,741 |
| V1 pure, OUT-of-sample (16 Oct–24 Dec) | 132 | 30.3 | **0.93** | **−$8,325** | $30,615 |
| V2 EMA200, in-sample | 122 | 31.1 | 1.14 | +$14,241 | $39,707 |
| V2 EMA200, OUT-of-sample | 71 | 29.6 | **0.96** | **−$2,607** | $26,356 |
Verdict: FAIL both (PF < 1.3 everywhere, loses out-of-sample). Not adopted.
No stop loss: largest single loss $68.6 move (−$6,859/lot) → 0.20 lot = −$1,372 floating, breaks the FTM Shield (−$500).
OOS shorts alone looked good (PF 1.37 / 1.45) only because gold fell Oct–Dec: picking that after the fact is the podcast's mistake; not used.
