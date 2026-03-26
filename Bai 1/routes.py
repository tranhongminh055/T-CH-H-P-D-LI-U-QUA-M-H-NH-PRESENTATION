# routes.py - chua cac api backend tra du lieu cho frontend

# blue print : cho phep tao nhom api rieng, giup to chuc backend thanh module
from flask import Blueprint, jsonify

# import 2 crawler de goi khi api duoc goi
from vnexpress_crawler import crawl_vnexpress
from thanhnien_crawler import crawl_thanhnien

# tao blue print ten "news"
# url_prefix: tat ca api trong blue print nay se co duong dan bat dau bang "/news"
news_bp = Blueprint("news", __name__)
# api1: lay tin vnexpress
@news_bp.route("/vnexpress")
def api_vnexpress():
    """
    khi frontend goi /api/news/vnexpress:
    1. ham nay chay
    2. goi crawler de lay du lieu
    3. tra ve json
    """

    articles = crawl_vnexpress() # lay bai bao
    return jsonify(articles) # chuyen thanh json gui ve fe

# api2: lay tin thanh nien
@news_bp.route("/thanhnien")
def api_thanhnien():

    articles = crawl_thanhnien() # lay bai bao
    return jsonify(articles) # chuyen thanh json gui ve fe