import os
import requests
import json
from datetime import datetime
from flask import Flask, jsonify, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

TDX_APP_ID = os.getenv("TDX_APP_ID")
TDX_APP_KEY = os.getenv("TDX_APP_KEY")

TOKEN_URL = "https://tdx.transportdata.tw/auth/realms/TDXConnect/protocol/openid-connect/token"
BUS_URL = "https://tdx.transportdata.tw/api/basic/v2/Bus/RealTimeByFrequency/City/Taipei?$format=JSON"

LOG_FILE = "bus_log.jsonl"  # 每次請求會往這裡追加寫入

def get_access_token():
    """取得 TDX Access Token"""
    payload = {
        "grant_type": "client_credentials",
        "client_id": TDX_APP_ID,
        "client_secret": TDX_APP_KEY
    }
    try:
        r = requests.post(TOKEN_URL, data=payload, timeout=5)
        if r.status_code != 200:
            return None, f"Token API 回傳非 200: {r.status_code}, {r.text}"
        token_data = r.json()
        return token_data.get("access_token"), None
    except Exception as e:
        return None, f"Token 取得例外: {str(e)}"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/healthz")
def healthz():
    return jsonify({"ok": True})

@app.route("/buses")
def buses():
    token, err = get_access_token()
    if err:
        return jsonify({"error": "無法取得 access token", "detail": err}), 500

    headers = {"Authorization": f"Bearer {token}"}
    try:
        r = requests.get(BUS_URL, headers=headers, timeout=5)
        if r.status_code != 200:
            return jsonify({"error": "API 回傳非 200", "status_code": r.status_code, "content": r.text}), 500

        data = r.json()

        # 精簡成前端好用的格式
        simplified = []
        for bus in data:
            simplified.append({
                "PlateNumb": bus.get("PlateNumb"),
                "RouteName": bus.get("RouteName", {}).get("Zh_tw"),
                "PositionLat": bus.get("BusPosition", {}).get("PositionLat"),
                "PositionLon": bus.get("BusPosition", {}).get("PositionLon"),
                "GPSTime": bus.get("GPSTime"),
            })

        # ✅ 把原始資料存到 log (JSONL)
        try:
            with open(LOG_FILE, "a", encoding="utf-8") as f:
                f.write(json.dumps({
                    "timestamp": datetime.now().isoformat(),
                    "buses": simplified
                }, ensure_ascii=False) + "\n")
        except Exception as e:
            print("[WARN] 無法寫入 log:", str(e))

        return jsonify(simplified)

    except Exception as e:
        return jsonify({"error": "API 請求例外", "detail": str(e)}), 500


if __name__ == "__main__":
    print("[INFO] 啟動 Flask Server...")
    app.run(debug=True)

'''
import os
import requests
from flask import Flask, jsonify, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

TDX_APP_ID = os.getenv("TDX_APP_ID")
TDX_APP_KEY = os.getenv("TDX_APP_KEY")

TOKEN_URL = "https://tdx.transportdata.tw/auth/realms/TDXConnect/protocol/openid-connect/token"
BUS_URL = "https://tdx.transportdata.tw/api/basic/v2/Bus/RealTimeByFrequency/City/Taipei"

def get_access_token():
    """取得 TDX Access Token"""
    payload = {
        "grant_type": "client_credentials",
        "client_id": TDX_APP_ID,
        "client_secret": TDX_APP_KEY
    }
    try:
        print("[DEBUG] 向 TDX 要求 Token...")
        r = requests.post(TOKEN_URL, data=payload, timeout=5)
        print("[DEBUG] Token API 狀態碼:", r.status_code)

        if r.status_code != 200:
            print("[ERROR] Token API 回傳:", r.text[:200])
            return None, f"Token API 回傳非 200: {r.status_code}, {r.text}"

        token_data = r.json()
        print("[DEBUG] 成功取得 Token")
        return token_data.get("access_token"), None
    except Exception as e:
        print("[ERROR] Token 取得例外:", str(e))
        return None, f"Token 取得例外: {str(e)}"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/healthz")
def healthz():
    return jsonify({"ok": True})

@app.route("/buses")
def buses():
    token, err = get_access_token()
    if err:
        return jsonify({"error": "無法取得 access token", "detail": err}), 500

    headers = {"Authorization": f"Bearer {token}"}
    try:
        r = requests.get(BUS_URL, headers=headers, timeout=5)
        if r.status_code != 200:
            return jsonify({"error": "API 回傳非 200", "status_code": r.status_code, "content": r.text}), 500

        data = r.json()

        # 精簡成前端好用的格式
        simplified = []
        for bus in data:
            simplified.append({
                "PlateNumb": bus.get("PlateNumb"),
                "RouteName": bus.get("RouteName", {}).get("Zh_tw"),
                "PositionLat": bus.get("PositionLat"),
                "PositionLon": bus.get("PositionLon"),
                "GPSTime": bus.get("GPSTime"),
            })

        return jsonify(simplified)

    except Exception as e:
        return jsonify({"error": "API 請求例外", "detail": str(e)}), 500


if __name__ == "__main__":
    print("[INFO] 啟動 Flask Server...")
    print("TDX_APP_ID:", TDX_APP_ID)
    print("TDX_APP_KEY:", TDX_APP_KEY)
    app.run(debug=True)
'''