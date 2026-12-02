from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path=self.path.split('?')[0]; status=200
        if path=='/health': data={'status':'ok'}
        elif path=='/products': data=[{'id':1,'name':'Hammer','price':12.5},{'id':2,'name':'Saw','price':20}]
        elif path=='/products/1': data={'id':1,'name':'Hammer','price':12.5}
        elif path=='/account':
            if self.headers.get('Authorization')=='Bearer demo-token': data={'id':1,'role':'customer'}
            else: status=401; data={'error':'unauthorized'}
        else: status=404; data={'error':'not found'}
        self.send_response(status); self.send_header('Content-Type','application/json'); self.send_header('X-Content-Type-Options','nosniff'); self.end_headers(); self.wfile.write(json.dumps(data).encode())
if __name__=='__main__': ThreadingHTTPServer(('127.0.0.1',8765),Handler).serve_forever()
