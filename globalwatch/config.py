"""Source and publishing configuration for Global Watch."""

FEEDS = [
    {"name": "BBC World", "url": "https://feeds.bbci.co.uk/news/world/rss.xml"},
    {"name": "Al Jazeera", "url": "https://www.aljazeera.com/xml/rss/all.xml"},
    {"name": "UN News", "url": "https://news.un.org/feed/subscribe/en/news/all/rss.xml"},
    {"name": "ReliefWeb", "url": "https://reliefweb.int/updates/rss.xml"},
]

KEYWORDS = {
    "Conflict & Security": (
        "war", "attack", "military", "missile", "drone", "airstrike", "ceasefire",
        "armed", "conflict", "troops", "terror", "hostage", "explosion", "border",
        "security", "coup", "insurgent", "weapons", "navy", "air force",
    ),
    "Geopolitics": (
        "president", "prime minister", "election", "parliament", "sanction",
        "diplomatic", "summit", "government", "minister", "nato", "un security council",
        "treaty", "foreign policy", "protest", "political",
    ),
    "Economy": (
        "economy", "inflation", "central bank", "interest rate", "trade", "oil price",
        "market", "debt", "currency", "tariff", "recession", "gdp", "energy",
    ),
    "Disasters & Humanitarian": (
        "earthquake", "flood", "wildfire", "hurricane", "cyclone", "drought",
        "humanitarian", "refugee", "displaced", "famine", "outbreak", "aid",
    ),
}

MAX_POSTS_PER_RUN = 5
MAX_AGE_HOURS = 18
SEEN_FILE = "data/seen.json"
