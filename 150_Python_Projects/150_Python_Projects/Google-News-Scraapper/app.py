import feedparser
import pandas as pd

def fetch_news_articles(query, number_of_articles):
    feed_url = f'http://news.google.com/news?q={query}&output=rss'
    feed = feedparser.parse(feed_url)

    titles = []
    links = []

    for entry in feed.entries[:number_of_articles]:
        titles.append(entry.title)
        links.append(entry.link)

    return titles, links

if __name__ == '__main__':
    search_query = input("Enter the news keyword: ")
    article_limit = int(input('Enter the number of articles to retrieve: '))

    titles, links = fetch_news_articles(search_query, article_limit)

    news_data = {'Title': titles, 'Link': links}
    df = pd.DataFrame(news_data, columns=['Title', 'Link'])
    df.to_excel(f'{search_query}_news_articles.xlsx', index=False)

    print(f"Saved {len(titles)} articles to {search_query}_news_articles.xlsx")
