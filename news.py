import feedparser
from deep_translator import GoogleTranslator

translator = GoogleTranslator(
    source="en",
    target="zh-CN"
)

TECH_RSS = "https://feeds.bbci.co.uk/news/technology/rss.xml"
WORLD_RSS = "https://feeds.bbci.co.uk/news/world/rss.xml"

def get_world_news():

    feed = feedparser.parse(WORLD_RSS)

    news = []

    for i, entry in enumerate(feed.entries[:10], start=1):

        try:
            zh = translator.translate(entry.title)
        except:
            zh = "翻译失败"

        news.append({
            "id": i,
            "title": entry.title,
            "zh": zh,
            "link": entry.link
        })

    return news

def get_tech_news():

    feed = feedparser.parse(TECH_RSS)

    news = []

    for i, entry in enumerate(feed.entries[:10], start=1):

        try:
            zh = translator.translate(entry.title)
        except:
            zh = "翻译失败"

        news.append({
            "id": i,
            "title": entry.title,
            "zh": zh,
            "link": entry.link
        })

    return news
