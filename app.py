from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json, re, os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
def classify(t):
    rules=[('Waste management',r'garbage|waste|trash|कचरा|सफाई|ಕಸ|ತ್ಯಾಜ್ಯ'),('Road maintenance',r'road|pothole|सड़क|गड्ढ|ರಸ್ತೆ|ಗುಂಡಿ'),('Water supply / drainage',r'water|drain|sewage|पानी|नाली|ನೀರು|ಚರಂಡಿ'),('Street lighting',r'street.?light|lamp|बत्ती|ಬೀದಿ ದೀಪ')]
    return {'category':next((name for name,pattern in rules if re.search(pattern,t,re.I)), 'Other civic issue'),'priority':'Needs prompt attention' if re.search(r'overflow|flood|blocked|बाढ़|जलभराव|ಪ್ರವಾಹ',t,re.I) else 'Routine'}
class Handler(SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path != '/api/classify': self.send_error(404); return
        try:
            n=int(self.headers.get('Content-Length',0))
            if not 0<n<=65536: raise ValueError()
            t=json.loads(self.rfile.read(n))['problem']
            if not isinstance(t,str): raise ValueError()
            data=json.dumps(classify(t)).encode()
        except (ValueError,KeyError,TypeError): self.send_error(400); return
        self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(data))); self.end_headers(); self.wfile.write(data)
if __name__=='__main__':
    port=int(os.environ.get('PORT',8000)); print(f'VoiceJanSeva: http://localhost:{port}',flush=True); ThreadingHTTPServer(('0.0.0.0',port),Handler).serve_forever()
