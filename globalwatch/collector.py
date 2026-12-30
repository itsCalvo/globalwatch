"""RSS collection, filtering and deduplication."""

from datetime import datetime, timezone, timedelta
from email.utils import parsedate_to_datetime
import re
import feedparser

from .config import FEEDS, KEYWORDS, MAX_AGE_HOURS, MAX_POSTS_PER_RUN


def _published(entry):
    value = entry.get("published") or entry.get("updated")
    if value:
        try:
            dt = parsedate_to_datetime(value)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return dt.astimezone(timezone.utc)
        except (TypeError, ValueError, OverflowError):
            pass
    parsed = entry.get("published_parsed") or entry.get("updated_parsed")
    if parsed:
        return datetime(*parsed[:6], tzinfo=timezone.utc)
    return None


def _clean(value):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", value or "")).strip()


def _category(text):
    lowered = text.lower()
    for category, words in KEYWORDS.items():
        if any(word in lowered for word in words):
            return category
    return None


def collect(seen):
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(hours=MAX_AGE_HOURS)
    candidates = []

    for source in FEEDS:
        try:
            parsed = feedparser.parse(source["url"])
            if parsed.bozo and not parsed.entries:
                print(f"Feed unavailable: {source['name']}: {parsed.bozo_exception}")
                continue
            for entry in parsed.entries:
                link = (entry.get("link") or "").strip()
                title = _clean(entry.get("title"))
                if not link or not title or link in seen:
                    continue
                published = _published(entry)
                if published is None or published < cutoff or published > now + timedelta(minutes=10):
                    continue
                summary = _clean(entry.get("summary"))
                category = _category(f"{title} {summary}")
                if not category:
                    continue
                candidates.append({
                    "source": source["name"],
                    "title": title,
                    "link": link,
                    "published": published,
                    "category": category,
                })
        except Exception as exc:
            print(f"Feed error ({source['name']}): {exc}")

    candidates.sort(key=lambda item: item["published"], reverse=True)
    selected = []
    selected_links = set()
    for item in candidates:
        if item["link"] in selected_links:
            continue
        selected.append(item)
        selected_links.add(item["link"])
        if len(selected) >= MAX_POSTS_PER_RUN:
            break
    return selected
