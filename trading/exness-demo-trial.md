> SUPERSEDED 27 Dec by trading/tv-paper-trial.md (MetaApi is paid). Kept for reference.

# Exness MT5 DEMO trial: Claude places the graded signals (user, 27 Dec: "Yes set up the Exness demo trial")
DEMO ONLY. FTM accounts stay manual (third-party/EA rules unknown). Real money only after the review AND a new explicit yes from the user.

## Link (no password ever in chat)
Exness MT5 demo ($50,000) → MetaApi (metaapi.cloud) → Claude via the MetaApi REST API.
User enters the demo login/password at MetaApi only; the API token goes in through the secure credential form (header auth-token), never pasted in chat.

## Rules for every demo order (same as the $50K plan)
- Only graded A+/A signals from the daily picture / hourly / 5m checks; B = skipped.
- Risk $250; lot = 250 ÷ (SL × 100), max 0.20, lot × SL ≤ $400; SL AND TP sent with the order (never a naked order).
- One position at a time; daily stop −$500 or 2 losses; no entries ±15 min of high-impact news; flat by 02:45 PKT.
- SL only moves toward profit. Every order, change and close logged below and in xauusd-baseline.md, and reported in chat.
- If the API fails or I can't confirm the SL is on, I close the trade and stop for the day.

## Review: after ~20 demo trades, compare with the user's manual FTM trades (win %, R, rule breaks).

## Demo trades
| Date | Grade | Dir | Lot | Entry | SL | TP | Exit | R | Note |
|---|---|---|---|---|---|---|---|---|---|
