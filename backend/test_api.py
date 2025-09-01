import requests

url = "https://tdx.transportdata.tw/api/basic/v2/Bus/RealTimeByFrequency/City/Taipei?$format=JSON"
r = requests.get(url, headers=get_auth_header())

print(r.status_code)  # 正確應該 200
print(r.text[:500])   # 應該開始是 JSON

