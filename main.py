# The Daily Solana Research Formula
# make.fun competition: u-cukimbekk-the-daily-solana-research-formula-6210d10f
# Writes the formula to /output/entry.txt (1-600 chars, UTF-8).
# Judge (quantitative researcher, pairwise) rewards specificity: named sources,
# named tools, real thresholds, and a loop that survives a quiet Sunday and a
# violent day. Brief rewards, in order: named data, the order of daily checks,
# signals that separate noise from action, and alert raising/routing/dedupe.
#
# Winner-bar (same format's prior winner, Shorts Formula q=79.2): a dense,
# concrete spec with named tools and real numbers. This formula's angle vs the
# field's timed-loop majority ("06:55 UTC loop, scored signals, Friday
# self-grading"): a triage scorecard — three buckets (ACT/WATCH/IGNORE) with
# hard numeric cutoffs and a circuit-breaker mode for violent days.

import os

FORMULA = (
    "Daily Solana triage, 07:00 UTC. READ: Jupiter price, Birdeye volume, "
    "Helius wallet flows, Dexscreener new pairs, X sentiment. SCORE 0-10: "
    "volume >3x 30d median +3; dev wallet sold >10% of supply -4; new-pair liquidity "
    "<$50k -5; funding <-0.05% +2; whale inflow >$500k +3. BUCKETS: >=7 ACT "
    "(one Telegram alert, mint+signal dedupe 24h); 4-6 WATCH (log only); <=3 "
    "IGNORE. Violent day (SOL >5% in 1h): alerts to #urgent, re-run hourly. "
    "Quiet Sunday: thresholds x1.5. Friday: drop signals with <50% weekly "
    "hit rate. Tools: Jupiter, Birdeye, Helius, Solscan, Telegram."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters, not
# only white space — exactly ONE text. Fail loudly instead of writing an
# invalid entry.
chars = len(FORMULA)
if chars < 1 or chars > 600 or not FORMULA.strip():
    raise SystemExit(f"formula is {chars} chars; must be 1-600 non-blank chars")
if "\n" in FORMULA or "\r" in FORMULA:
    raise SystemExit("formula must be a single text (no newline characters)")
# Rubric self-check: the formula must name its sources, a scoring rule with
# real thresholds, the alert routing + dedupe, and both the quiet-day and
# violent-day modes — a formula missing any of these fails its own brief.
for required in ("Jupiter", "Birdeye", "Helius", "SCORE", "dedupe",
                 "Violent day", "Quiet Sunday", "Friday"):
    if required not in FORMULA:
        raise SystemExit(f"formula is missing required element: {required}")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(FORMULA)
print(FORMULA)
