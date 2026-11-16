# Revisor D · servidor local que imita Netlify (ETag + max-age=0, must-revalidate) con modos: normal, goteo (index nuevo a 400 KB/s), portal (200 con HTML ajeno), caido (cierra la conexión).
import http.server, os, sys, time, hashlib
RAIZ = sys.argv[1]; MODO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rd-modo.txt')
def modo():
    try: return open(MODO).read().strip()
    except Exception: return 'normal'
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        m = modo(); p = self.path.split('?')[0]
        if p in ('/', '/index.html') and m == 'caido':
            self.connection.close(); return
        if p in ('/', '/index.html') and m == 'portal':
            b = b'<!doctype html><title>Wi-Fi gratis</title><p>Acepte los terminos</p>'
            self.send_response(200); self.send_header('Content-Type', 'text/html'); self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b); return
        f = os.path.join(RAIZ, 'index.html' if p == '/' else p.lstrip('/'))
        if not os.path.isfile(f): self.send_response(404); self.end_headers(); return
        b = open(f, 'rb').read()
        if p in ('/', '/index.html') and m == 'goteo':
            b = b.replace(b'<head>', b'<head><meta name="rd-version" content="2">', 1)
        et = '"' + hashlib.md5(b).hexdigest() + '"'
        if self.headers.get('If-None-Match') == et:
            self.send_response(304); self.send_header('ETag', et); self.end_headers(); return
        ct = 'text/html; charset=utf-8' if f.endswith('.html') else 'application/javascript' if f.endswith('.js') else 'image/png' if f.endswith('.png') else 'image/webp' if f.endswith('.webp') else 'application/manifest+json' if f.endswith('.webmanifest') else 'application/octet-stream'
        self.send_response(200); self.send_header('Content-Type', ct); self.send_header('Content-Length', str(len(b))); self.send_header('ETag', et); self.send_header('Cache-Control', 'public, max-age=0, must-revalidate'); self.end_headers()
        if p in ('/', '/index.html') and m == 'goteo':
            for i in range(0, len(b), 40000):
                try: self.wfile.write(b[i:i+40000]); self.wfile.flush()
                except Exception: return
                time.sleep(0.1)
        else:
            try: self.wfile.write(b)
            except Exception: pass
http.server.ThreadingHTTPServer(('127.0.0.1', 8751), H).serve_forever()
