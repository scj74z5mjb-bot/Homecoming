# Servidor local del atacante D (solo 127.0.0.1:8604). Sirve una COPIA de app/ (v1 o v2 según version.txt)
# y obedece modo.txt: normal | 500 | 404 | corta (200 con media página y su largo) | cortaconexion (anuncia el largo entero y corta) | portal (200 con otra página)
# Imita Netlify: Cache-Control public, max-age=0, must-revalidate y ETag. /api/... responde un JSON con un contador (para ver si sale de la caché).
import http.server, os, sys, hashlib, json, time
BASE = os.path.dirname(os.path.abspath(__file__))
LOG = open(os.path.join(BASE, 'srv.log'), 'a')
N = {'api': 0}
def leer(n, d=''):
    try: return open(os.path.join(BASE, n)).read().strip()
    except Exception: return d
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=os.path.join(BASE, 'copia', leer('version.txt', 'v1')), **k)
    def log_message(self, f, *a): LOG.write('%s %s %s\n' % (time.strftime('%H:%M:%S'), leer('modo.txt', 'normal'), f % a)); LOG.flush()
    def end_headers(self):
        self.send_header('Cache-Control', 'public, max-age=0, must-revalidate'); super().end_headers()
    def do_GET(self):
        modo = leer('modo.txt', 'normal'); path = self.path.split('?')[0]
        if path.startswith('/api/'):
            N['api'] += 1; b = json.dumps({'n': N['api'], 'modo': modo}).encode()
            self.send_response(200); self.send_header('Content-Type', 'application/json'); self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b); return
        es_app = path in ('/', '/index.html')
        if es_app and modo in ('500', '404'):
            b = ('<!doctype html><title>Error</title><h1>%s</h1>' % modo).encode()
            self.send_response(int(modo)); self.send_header('Content-Type', 'text/html'); self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b); return
        if es_app and modo == 'goteo':
            f = open(os.path.join(self.directory, 'index.html'), 'rb').read()
            self.send_response(200); self.send_header('Content-Type', 'text/html; charset=UTF-8'); self.send_header('ETag', '"goteo-%d"' % time.time()); self.send_header('Content-Length', str(len(f))); self.end_headers()
            try:
                for i in range(0, len(f), 65536): self.wfile.write(f[i:i+65536]); self.wfile.flush(); time.sleep(0.16)
            except Exception: pass
            return
        if es_app and modo in ('corta', 'cortaconexion', 'portal'):
            f = open(os.path.join(self.directory, 'index.html'), 'rb').read()
            if modo == 'portal': b = b'<!doctype html><title>Wi-Fi gratis</title><h1>Acepte los terminos para navegar</h1>'
            else: b = f[:len(f) // 2]
            et = '"' + hashlib.md5(b).hexdigest() + '"'
            self.send_response(200); self.send_header('Content-Type', 'text/html; charset=UTF-8'); self.send_header('ETag', et)
            self.send_header('Content-Length', str(len(f) if modo == 'cortaconexion' else len(b))); self.end_headers()
            try: self.wfile.write(b); self.wfile.flush()
            except Exception: pass
            if modo == 'cortaconexion': self.close_connection = True
            return
        # normal: archivo con ETag del contenido
        fp = self.translate_path(path if path != '/' else '/index.html')
        if os.path.isfile(fp):
            b = open(fp, 'rb').read(); et = '"' + hashlib.md5(b).hexdigest() + '"'
            if self.headers.get('If-None-Match') == et:
                self.send_response(304); self.send_header('ETag', et); self.end_headers(); return
            self.send_response(200); self.send_header('Content-Type', self.guess_type(fp)); self.send_header('ETag', et); self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b); return
        self.send_error(404)
http.server.ThreadingHTTPServer(('127.0.0.1', 8604), H).serve_forever()
