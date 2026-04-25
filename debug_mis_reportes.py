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

# Obtener la página de mis reportes
req_page = urllib.request.Request('http://127.0.0.1:5000/mis-reportes')
res_page = opener.open(req_page)
html = res_page.read().decode('utf-8')

print('HTML content:')
print(html)

if 'Puerta del salón 205 rota' in html:
    print('SUCCESS: Reportes encontrados en la página HTML')
else:
    print('ERROR: Reportes no encontrados en la página HTML')

print('HTML length:', len(html))
