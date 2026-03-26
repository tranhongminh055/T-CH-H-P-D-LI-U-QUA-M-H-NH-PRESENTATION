# crawler lay tin tu bao thanh nien
#====================================

import requests
from bs4 import BeautifulSoup

def crawl_thanhnien():
    """
    Hoat dong giong crawl_vnexpress nhung thay url rss.
    """
    # rss cua bao thanh nien
    url = "https://thanhnien.vn/rss/home.rss"

    # gui yeu cau get
    response = requests.get(url)

    # phan tich xml
    soup = BeautifulSoup(response.text, 'xml')

    # tim daqnh sach bai bao
    items = soup.find_all('item')

    articles = [] # list danh sach chua cac bai bao

    # lap qua tung bai 
    for item in items:
        title = item.title.text
        link = item.link.text
        summary = item.description.text

        articles.append({
            "title": title,
            "link": link,
            "summary": summary
        })
    
    return articles
