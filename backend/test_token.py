import os
import requests

# ===== Step 1: 從系統環境變數取得 TDX AppID / AppKey =====
APP_ID = os.environ.get("TDX_APP_ID")
APP_KEY = os.environ.get("TDX_APP_KEY")

if not APP_ID or not APP_KEY:
    raise ValueError("請先在系統環境變數中設定 TDX_APP_ID 與 TDX_APP_KEY")

# ===== Step 2: 取得 Access Token =====
token_url = "https://tdx.transportdata.tw/auth/realms/TDXConnect/protocol/openid-connect/token"
payload = {
    "grant_type": "client_credentials",
    "client_id": APP_ID,
    "client_secret": APP_KEY
}

token_response = requests.post(token_url, data=payload)
token_response.raise_for_status()
access_token = token_response.json()["access_token"]
print("取得 Token 成功！")

# ===== Step 3: 呼叫台北公車即時班次 API =====
url = "https://tdx.transportdata.tw/api/basic/v2/Bus/RealTimeByFrequency/City/Taipei"
params = {
    "$top": 30,
    "$format": "JSON"
}
headers = {
    "accept": "application/json",
    "Authorization": "Bearer " + access_token
}

response = requests.get(url, headers=headers, params=params)
response.raise_for_status()
bus_data = response.json()

# ===== Step 4: 印出前10筆資料，包含座標 =====
for i, bus in enumerate(bus_data[:500]):
    route_name = bus.get("RouteName", {}).get("Zh_tw", "未知路線")
    stop_name = bus.get("StopName", {}).get("Zh_tw", "未知站牌")
    estimate_time = bus.get("EstimateTime", "未知時間")

    # 偵測是否有座標資訊
    stop_lat = bus.get("StopPosition", {}).get("PositionLat", "未知")
    stop_lon = bus.get("StopPosition", {}).get("PositionLon", "未知")

    print(f"{i+1}. 路線: {route_name}, 站牌: {stop_name}, 預估到站時間: {estimate_time} 秒, 座標: ({stop_lat}, {stop_lon})")
