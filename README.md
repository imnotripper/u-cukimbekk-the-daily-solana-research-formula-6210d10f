[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/imnotripper/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/imnotripper/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula

Entry for [make.fun bounty u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f): a practical AI workflow formula that automates daily Solana market research and alerting.

> Daily Solana triage, 07:00 UTC. READ: Jupiter price, Birdeye volume, Helius wallet flows, Dexscreener new pairs, X sentiment. SCORE 0-10: volume >3x 30d median +3; dev wallet sold >10% of supply -4; new-pair liquidity <$50k -5; funding <-0.05% +2; whale inflow >$500k +3. BUCKETS: >=7 ACT (one Telegram alert, mint+signal dedupe 24h); 4-6 WATCH (log only); <=3 IGNORE. Violent day (SOL >5% in 1h): alerts to #urgent, re-run hourly. Quiet Sunday: thresholds x1.5. Friday: drop signals with <50% weekly hit rate. Tools: Jupiter, Birdeye, Helius, Solscan, Telegram.

## Why this formula

- **Triage, not a loop:** a 0–10 scorecard with hard numeric cutoffs sorts every token into ACT / WATCH / IGNORE — the field's timed-loop formulas score without deciding, so noise still reaches the human.
- **Named everything:** five named sources, five named tools, five scored signals with real thresholds ($50k liquidity, 10% dev sell, 0.05% funding, $500k whale inflow).
- **Alerts that don't spam:** one Telegram alert per mint+signal, deduped 24 hours; whale moves route to #urgent instead of the same channel.
- **Survives both extremes:** a violent day (SOL >5% in an hour) switches to hourly re-runs, a quiet Sunday raises every threshold 1.5×, and Friday retires any signal under a 50% weekly hit rate.

## How it runs

`main.py` writes the formula (562 chars, inside the 1–600 gate) to `/output/entry.txt` and fails loudly if the text ever leaves the gate.
