import os
from flask import Flask, render_template, request, jsonify
import requests

# Flaskアプリケーションの初期化
app = Flask(__name__)

# OpenWeatherMap APIキーを設定
# TODO: ここにご自身のAPIキーを入力してください
API_KEY = os.environ.get('OPENWEATHER_API_KEY')

# ルートURL ("/") にアクセスがあったときに呼ばれる関数
@app.route("/")
def index():
    # index.html をブラウザに表示する
    # システム名をテンプレートに渡す
    return render_template("index.html", system_name="RLSS-V1.0")

# "/weather" URLにアクセスがあったときに呼ばれる関数
@app.route("/weather")
def get_weather():
    # ブラウザから送られてきた緯度(lat)と経度(lon)を取得
    lat = request.args.get("lat")
    lon = request.args.get("lon")

    if not lat or not lon:
        return jsonify({"error": "緯度または経度が指定されていません"}), 400

    # APIのエンドポイントURL (緯度・経度で検索)
    url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric&lang=ja"

    try:
        response = requests.get(url)
        response.raise_for_status()  # エラーがあれば例外を発生
        weather_data = response.json()
        return jsonify(weather_data) # 取得した天気データをJSON形式でブラウザに返す
    except requests.exceptions.RequestException as e:
        return jsonify({"error": str(e)}), 500

# このファイルが直接実行されたときにサーバーを起動する
if __name__ == "__main__":
    app.run(debug=True)