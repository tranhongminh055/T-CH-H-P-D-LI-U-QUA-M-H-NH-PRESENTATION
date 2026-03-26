# app.py - ung dung flask chinh (entry point)

#flask: framework tao web server
# render_template: dung de render file html trong thu muc /templates/
from flask import Flask, render_template
# import blue print chua cac api
from routes import news_bp

# tao ung dung flask chinh
app = Flask(__name__)
# dang ky blue print voi ung dung
# moi api trong news_bp se co duong dan bat dau bang "/api/news"
app.register_blueprint(news_bp, url_prefix="/api/news")

# route trang chu
@app.route("/")
def home():
    """ khi nguoi dung truy cap http://localhost:5000/ se chay ham nay va render file index.html """
    return render_template("dashboard.html") # tra giao dien fe

# chay ung dung flask
if __name__ == "__main__":
    # debug true: khi code thay doi se tu dong tai lai server, va hien loi chi tiet neu co loi xay ra
    app.run(debug=True)