import urllib.request
import http.cookiejar
import json

cj = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
url = 'http://127.0.0.1:5000/api/login'
data = json.dumps({'numero_control': '22230726', 'password': '22230726'}).encode('utf-8')
req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
res = opener.open(req)
print('login status', res.status)
print(res.read().decode())
res2 = opener.open('http://127.0.0.1:5000/api/reportes')
print('api reportes status', res2.status)
print(res2.read().decode())
