import requests
import folium

# ===== 1️⃣ 設定 Access Token =====
access_token = "eyJhbGciOiJSUzI1NiIsInR5cCIgOiAiSldUIiwia2lkIiA6ICJER2lKNFE5bFg4WldFajlNNEE2amFVNm9JOGJVQ3RYWGV6OFdZVzh3ZkhrIn0.eyJleHAiOjE3NTY3MDUzODMsImlhdCI6MTc1NjYxODk4MywianRpIjoiODhmYTYyMWQtYzI2ZS00NDgxLTk2YWQtYjMzNDAwNjZhMjRiIiwiaXNzIjoiaHR0cHM6Ly90ZHgudHJhbnNwb3J0ZGF0YS50dy9hdXRoL3JlYWxtcy9URFhDb25uZWN0Iiwic3ViIjoiZWI1MTdmZGMtMmQ5YS00NGQ2LWFhNTAtNmMwYjkzMGZjMjVlIiwidHlwIjoiQmVhcmVyIiwiYXpwIjoiaHVrYWlqaWUwODYtMzExMzQ0YzctMWJjMS00ODA2IiwiYWNyIjoiMSIsInJlYWxtX2FjY2VzcyI6eyJyb2xlcyI6WyJzdGF0aXN0aWMiLCJwcmVtaXVtIiwicGFya2luZ0ZlZSIsIm1hYXMiLCJhZHZhbmNlZCIsImdlb2luZm8iLCJ2YWxpZGF0b3IiLCJ0b3VyaXNtIiwiaGlzdG9yaWNhbCIsImN3YSIsImJhc2ljIl19LCJzY29wZSI6InByb2ZpbGUgZW1haWwiLCJ1c2VyIjoiZjhmZWU2ODYifQ.gW7syI99u_yQ3Te7Ysfs7HwHxbr-F7TgyTX9CnS556broEaQwHe7035R-UDJYORKefInA3PYwnCyu9JOc71IsoB88WFwLoZpMzQQewm5feYBmvSXiRY8jQiNwf-OZMS3YGfgTSZ0OibsOEZUcoqOWPe_Td1QpMnMj93ngNKcbpXh5AoKipwU8RYMIMFjmfxH2b7WMeIV7DakR6zoT_eVqYGGZzeb0mQoPapN-xSlpg4fNK4HK4eLJzbPu71sn1LzVVXF4oHdz9f9-wX8HVELogkFsQ_CR50NnUKDvrVLyrOm2T9e2okt0htq-QuNi6ZXI2net4R_7k-giHoW763goA"  # 你的 token


# ===== 2️⃣ 抓取台北公車即時資料 =====
url = "https://tdx.transportdata.tw/api/basic/v2/Bus/RealTimeByFrequency/City/Taipei?$format=JSON"
headers = {"Authorization": f"Bearer {access_token}"}
response = requests.get(url, headers=headers)

if response.status_code != 200:
    print("抓取資料失敗:", response.text)
    exit()

buses = response.json()
print("公車數量:", len(buses))
print("範例公車資料:", buses[0])

# ===== 3️⃣ 在 Folium 地圖上標示 =====
m = folium.Map(location=[25.033, 121.565], zoom_start=13)

for bus in buses:
    lat = bus["BusPosition"]["PositionLat"]
    lon = bus["BusPosition"]["PositionLon"]
    folium.Marker(
        location=[lat, lon],
        popup=f'{bus["PlateNumb"]} - {bus["RouteName"]["Zh_tw"]}'
    ).add_to(m)

# ===== 4️⃣ 存成 HTML =====
m.save("taipei_buses.html")
print("地圖已生成: taipei_buses.html")
