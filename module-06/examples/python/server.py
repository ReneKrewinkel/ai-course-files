import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from service_core import Lab, LabError

lab=Lab(os.getenv('LAB_REVIEW_TOKEN',''))
class Handler(BaseHTTPRequestHandler):
    def setup(self):
        super().setup()
        self.connection.settimeout(15)

    def send_json(self,status,data):
        body=json.dumps(data,ensure_ascii=False).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type','application/json; charset=utf-8')
        self.send_header('Content-Length',str(len(body)))
        self.send_header('Cache-Control','no-store')
        self.end_headers();self.wfile.write(body)

    def log_message(self,format,*args):
        pass  # Geen payloads of credentials loggen.

    def do_GET(self):
        if self.path=='/health':
            self.send_json(200,{'status':'ok','mode':'fixture'})
        else:
            self.send_json(404,{'error':{'code':'ROUTE_NOT_FOUND'}})

    def do_POST(self):
        try:
            if not self.headers.get('Content-Type','').lower().startswith('application/json'):
                raise LabError('CONTENT_TYPE',415)
            try:
                size=int(self.headers.get('Content-Length',''))
            except ValueError:
                raise LabError('INVALID_LENGTH')
            if size<0 or size>32768:
                raise LabError('BODY_TOO_LARGE',413)
            try:
                body=json.loads(self.rfile.read(size),parse_constant=lambda _: (_ for _ in ()).throw(ValueError()))
            except (ValueError,UnicodeError):
                raise LabError('INVALID_JSON')
            self.send_json(200,lab.handle(self.path,body,{'x-review-token':self.headers.get('X-Review-Token')}))
        except LabError as e:
            self.send_json(e.status,{'error':{'code':str(e)}})
        except Exception:
            self.send_json(500,{'error':{'code':'INTERNAL_ERROR'}})

if __name__=='__main__':
    HTTPServer((os.getenv('HOST','127.0.0.1'),int(os.getenv('PORT','8080'))),Handler).serve_forever()
