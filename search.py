from http.server import BaseHTTPRequestHandler
import urllib.request
import urllib.parse
import json

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            parsed = urllib.parse.urlparse(self.path)
            params = urllib.parse.parse_qs(parsed.query)

            client_id = params.get('clientId', [''])[0]
            client_secret = params.get('clientSecret', [''])[0]
            query = params.get('query', [''])[0]
            start = params.get('start', ['1'])[0]
            display = params.get('display', ['100'])[0]
            sort = params.get('sort', ['sim'])[0]
            filter_val = params.get('filter', [''])[0]

            naver_params = urllib.parse.urlencode({
                'query': query,
                'start': start,
                'display': display,
                'sort': sort,
                **(({'filter': filter_val}) if filter_val else {})
            })

            url = f'https://openapi.naver.com/v1/search/shop.json?{naver_params}'
            req = urllib.request.Request(url)
            req.add_header('X-Naver-Client-Id', client_id)
            req.add_header('X-Naver-Client-Secret', client_secret)

            with urllib.request.urlopen(req) as response:
                data = response.read()

            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(data)

        except urllib.error.HTTPError as e:
            error_body = e.read().decode('utf-8')
            self.send_response(e.code)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(error_body.encode())
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps({'errorMessage': str(e)}).encode())

    def log_message(self, format, *args):
        pass
