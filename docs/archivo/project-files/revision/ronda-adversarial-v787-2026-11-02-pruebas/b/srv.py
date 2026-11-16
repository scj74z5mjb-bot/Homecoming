# servidor local que imita Netlify (max-age=0, must-revalidate, ETag, 304); la carpeta servida se lee de W/srv_current en cada pedido
import http.server,os,sys,hashlib,email.utils
W=os.path.dirname(os.path.abspath(__file__))
LOG=open(os.path.join(W,'srv_requests.log'),'a')
class H(http.server.SimpleHTTPRequestHandler):
  def translate_path(self,path):
    root=open(os.path.join(W,'srv_current')).read().strip()
    rel=path.split('?',1)[0].split('#',1)[0].lstrip('/')
    p=os.path.join(root,rel)
    if os.path.isdir(p): p=os.path.join(p,'index.html')
    return p
  def send_head(self):
    p=self.translate_path(self.path)
    try:
      dl=float(open(os.path.join(W,'srv_delay')).read().strip() or 0)
    except Exception: dl=0
    if dl and p.endswith('index.html'):
      import time; time.sleep(dl)
    if not os.path.isfile(p):
      self.send_error(404); return None
    st=os.stat(p); et='"%s"'%hashlib.md5(('%s-%s-%s'%(p,st.st_size,st.st_mtime)).encode()).hexdigest()
    if self.headers.get('If-None-Match')==et:
      self.send_response(304); self.send_header('ETag',et); self.send_header('Cache-Control','public, max-age=0, must-revalidate'); self.end_headers(); return None
    f=open(p,'rb'); self.send_response(200)
    self.send_header('Content-Type',self.guess_type(p)); self.send_header('Content-Length',str(st.st_size))
    self.send_header('ETag',et); self.send_header('Last-Modified',email.utils.formatdate(st.st_mtime,usegmt=True))
    self.send_header('Cache-Control','public, max-age=0, must-revalidate'); self.end_headers(); return f
  def log_message(self,fmt,*a):
    LOG.write('%s %s\n'%(open(os.path.join(W,'srv_current')).read().strip()[-6:],fmt%a)); LOG.flush()
http.server.ThreadingHTTPServer(('127.0.0.1',int(sys.argv[1])),H).serve_forever()
