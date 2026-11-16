# Shim mínimo de playwright.async_api sobre Playwright de Node (puente.cjs). Solo lo que usa pruebas/mathcheck.py.
import asyncio, json, os, subprocess, math
_P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'puente.cjs')
def _dec(o):
    if isinstance(o, dict) and set(o) == {'__num'}: return float(o['__num'].replace('Infinity','inf'))
    return o
class _Bridge:
    def __init__(self):
        env = dict(os.environ); env['NODE_PATH'] = env.get('NODE_PATH') or subprocess.check_output(['npm','root','-g'],text=True).strip()
        self.p = subprocess.Popen(['node', _P], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, env=env, bufsize=1)
    def call(self, **q):
        self.p.stdin.write(json.dumps(q) + '\n'); self.p.stdin.flush(); r = json.loads(self.p.stdout.readline())
        if not r['ok']: raise RuntimeError(r['e'])
        r = r['r']
        if isinstance(r, dict) and '__raw' in r: return json.loads(r['__raw'], object_hook=_dec)
        return r
class Page:
    def __init__(s, b): s.b = b
    async def goto(s, url): s.b.call(op='goto', url=url)
    async def wait_for_timeout(s, ms): s.b.call(op='wait', ms=ms)
    async def evaluate(s, src, arg=None): return s.b.call(op='eval', src=src, arg=arg)
class Browser:
    def __init__(s, b): s.b = b
    async def new_page(s): s.b.call(op='page'); return Page(s.b)
    async def close(s): s.b.call(op='close')
class _Chromium:
    def __init__(s, b): s.b = b
    async def launch(s, executable_path=None, **k): s.b.call(op='launch'); return Browser(s.b)
class _PW:
    async def __aenter__(s): s.b = _Bridge(); s.chromium = _Chromium(s.b); return s
    async def __aexit__(s, *a):
        try: s.b.p.kill()
        except Exception: pass
def async_playwright(): return _PW()
