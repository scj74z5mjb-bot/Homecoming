# Página mínima: ¿se dispara `change` al salir de un campo cuyo `input` reescribe el value? (crítica, 8 oct). Uso: python t.py   (no hace falta la app)
import asyncio, http.server, threading, functools, socketserver, os
AQUI=os.path.dirname(os.path.abspath(__file__))
CHROME=os.environ.get('CHROME','/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
from playwright.async_api import async_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory=AQUI)
class Q(H.func):
    def log_message(s,*a): pass
srv=socketserver.TCPServer(('127.0.0.1',0),functools.partial(Q,directory=H.keywords['directory'])); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
async def main():
    async with async_playwright() as p:
        for nombre,lanz in (('chromium',lambda: p.chromium.launch(executable_path=CHROME)),('webkit',lambda: p.webkit.launch())):
            b=await lanz(); pg=await b.new_page(); await pg.goto(f'http://127.0.0.1:{port}/t.html')
            for id_ in 'abc':
                await pg.click('#'+id_); await pg.keyboard.type('1234')
                await pg.evaluate("(i)=>document.getElementById(i).blur()", id_)
                await pg.wait_for_timeout(100)
            print(nombre, await pg.evaluate("()=>LOG"), '| valores', await pg.evaluate("()=>[a.value,b.value,c.value]"))
            await b.close()
asyncio.run(main())
