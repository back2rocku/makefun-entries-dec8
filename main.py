"""Solana research formula emitter: saves the daily-loop spec for the judge."""

# Four steps: ingest, score, alert, fail-safe — run every morning UTC.
TEXT = '06:00 UTC daily. 1) Ingest: Birdeye + DexScreener (new pairs, price, liquidity), Helius RPC (holders, top-10 concentration), TokenUnlocks (unlocks), LunarCrush (social velocity). 2) Score in pandas: liquidity ≥$100k, volume/liquidity >3x, top-10 holders <35%, no unlock >5% supply in 7d, social +50% WoW → rank 0–100. 3) Alert Telegram + Slack only at score ≥80 or volume >5x with price +8%; dedupe 6h per token, max 5/day, chart + thesis attached. 4) Fail-safe: backoff retries, last-good-snapshot fallback, stale banner past 30min, healthchecks.io ping each run; missed ping pages ops.'


def main():
    try:
        with open('/output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(TEXT)
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        with open('output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(TEXT)
    print(TEXT)


if __name__ == '__main__':
    main()
