"""Run the Global Watch RSS-to-Telegram publisher."""

import argparse
import json
import os
from pathlib import Path

from .collector import collect
from .config import SEEN_FILE
from .publisher import send_message

ROOT = Path(__file__).resolve().parents[1]
STATE_PATH = ROOT / SEEN_FILE


def format_post(item):
    return (
        f"🌍 GLOBAL WATCH | {item['category'].upper()}\n\n"
        f"{item['title']}\n\n"
        f"Source: {item['source']}\n"
        f"Original report: {item['link']}\n\n"
        "Status: REPORTED — see the linked source for the original reporting."
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    if STATE_PATH.exists():
        seen = set(json.loads(STATE_PATH.read_text(encoding="utf-8")))
    else:
        seen = set()

    items = collect(seen)
    print(f"Collected {len(items)} candidate posts.")

    for item in items:
        post = format_post(item)
        if args.dry_run:
            print("\n" + post + "\n" + "-" * 60)
        else:
            if not os.environ.get("TELEGRAM_BOT_TOKEN"):
                raise RuntimeError("Missing TELEGRAM_BOT_TOKEN secret.")
            send_message(post)
            print(f"Published: {item['title']}")
        seen.add(item["link"])

    # Persist links only after successful publication (or a deliberate dry run
    # is never persisted). This avoids silently dropping failed Telegram posts.
    if not args.dry_run:
        STATE_PATH.write_text(
            json.dumps(sorted(seen), ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
