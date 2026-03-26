# crawler lay tin tu bao vnepress
#====================================
import requests
from bs4 import BeautifulSoup

def crawl_vnexpress():
    """
    Ham nay se:
    1. Gui yeu cau HTTP den trang chu cua VnExpress
    2.Nhan XML ve
    3. Phan tich xml de lay danh sach bai bao (title, description, link)
    4. Tra ve danh sach cac bai bao
    """

    # url rss chinh thuc cua vnexpress (dang xml)
    url = "https://vnexpress.net/rss/tin-moi-nhat.rss"
    # gui yeu cau get den server -> server tra ve noi dung xml
    response = requests.get(url)
    # chuyen xml text thanh soup de de truy xuat
    soup = BeautifulSoup(response.text, 'xml')

    # tim tat ca ca the <item> (moi item la 1 bai bao)
    items = soup.find_all('item')

    articles = [] # list danh sach chua cac bai bao

    # lap tung bai bao trong rss
    for item in items:
        # lay tieu de bai bao trong the <title>
        title = item.title.text
        # lay link bai bao trong the <link>
        link = item.link.text

        # lay mo ta ngan trong the <description>
        summary = item.description.text
        # dua du lieu thanh dang dictionary 
        articles.append({
            "title": title,
            "link": link,
            "summary": summary
        })

    # tra du lieu cho api backend
    return articles