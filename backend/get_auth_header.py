import datetime, hmac, hashlib, base64, os

def get_auth_header():
    APP_ID = os.getenv("TDX_APP_ID")
    APP_KEY = os.getenv("TDX_APP_KEY")

    x_date = datetime.datetime.utcnow().strftime('%a, %d %b %Y %H:%M:%S GMT')
    hashed = hmac.new(APP_KEY.encode('utf-8'), f'x-date: {x_date}'.encode('utf-8'), hashlib.sha1)
    signature = base64.b64encode(hashed.digest()).decode()

    return {
        'Authorization': f'hmac username="{APP_ID}", algorithm="hmac-sha1", headers="x-date", signature="{signature}"',
        'x-date': x_date,
        'Accept-Encoding': 'gzip'
    }

import requests

url = "https://tdx.transportdata.tw/api/basic/v2/Bus/RealTimeByFrequency/City/Taipei?$format=JSON"
r = requests.get(url, headers=get_auth_header())

print(r.status_code)  # 正確應該 200
print(r.text[:500])   # 應該開始是 JSON