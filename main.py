from pathlib import Path

ENTRY = (
    "06:00 UTC (Airflow): 1) Pyth/Birdeye/Binance: SOL price, volume, funding; "
    "Helius/Flipside: DEX flow, whales, active addresses; LunarCrush/X: sentiment. "
    "2) Python z-scores vs 30d; flag |z|>2.5, \u00b14%/24h, volume>2x median, "
    "funding>0.05%/8h, whale>$1M, DEX inflow>3\u03c3. "
    "3) Claude/GPT writes cited brief only from flags confirmed by 2 sources; "
    "none='no signal'. "
    "4) P1 (\u22653 flags)\u2192Telegram+PagerDuty; else Slack/email digest; "
    "hash-dedupe, 6h cooldown, re-alert if +50% worse. "
    "Same rules weekends; daily API/LLM cost cap. "
    "Retry/backoff, cache last-good; stale>15m/API fail\u2192loud ops alert, never guess."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
