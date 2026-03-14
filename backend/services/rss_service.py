import feedparser


def fetch_rss_feed(url: str):
    feed = feedparser.parse(url)
    articles = []

    for entry in feed.entries[:5]:

        article = {
            "title": entry.title,
            "link": entry.link,
            "published": entry.get("published", "")
        }

        articles.append(article)
    
    return articles