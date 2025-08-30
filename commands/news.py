import requests

def get_news():
    """ Günlük haberleri getirir. """
    url = "https://newsapi.org/v2/top-headlines?country=us&apiKey=bf7cff4c557449039e2d29dc8d9264fc"
    response = requests.get(url)
    if response.status_code == 200:
        news_data = response.json()["articles"][:5]  # İlk 5 haberi al
        headlines = [news["title"] for news in news_data]
        return headlines
    else:
        return ["I couldn't fetch the news. Please check your internet connection."]
