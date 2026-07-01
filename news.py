import requests
from config import NEWS_API
def get_news():
    url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWS_API}"
    response = requests.get(url)
    data = response.json()
    articles = data["articles"]
    news = []
    for article in articles[:5]:
        news.append(article["title"])
    return news