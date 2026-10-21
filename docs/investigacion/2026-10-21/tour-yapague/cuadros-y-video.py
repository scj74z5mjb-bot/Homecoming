"""Cuadros y video del prototipo «tour y Ya pagué» (borrador del 21 oct). 440×956 (iPhone de Wilmer), de día y de noche, datos de ejemplo.
Uso: CHROME=... python typ_cuadros.py <carpeta-app> <salida>"""
import asyncio, json, os, sys, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wTourYP', 'pruebas', 'tourYP'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wTourYP', 'pruebas', 'v764'))
import typtest as T  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

OUT = sys.argv[2]
W, H, DPR = 440, 956, 2
D, DEL = 3200, 500
# (ms desde que empieza, número, texto)
CUADROS = [(0, 'La fila, como siempre'), (DEL + .10 * D, 'El dedo se apoya en la fila'), (DEL + .24 * D, 'Se desliza a la izquierda'),
           (DEL + .42 * D, 'Aparece «Ya pagué»'), (DEL + .51 * D, 'Toca «Ya pagué» (de mentira: no anota nada)'),
           (DEL + .69 * D, 'La fila se cierra sobre el botón'), (None, 'Vuelve a como estaba')]
FB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
FR = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'


def fuente(p, n):
    try:
        return ImageFont.truetype(p, n)
    except Exception:
        return ImageFont.load_default()


def rotular(png, n, total, txt, tema, out):
    im = Image.open(png).convert('RGB')
    w, h = im.size
    band = 116
    noche = tema == 'dark'
    bg, fg, mu, ln = ((22, 26, 36), (240, 236, 228), (170, 176, 188), (60, 66, 80)) if noche else ((246, 241, 231), (37, 43, 58), (96, 102, 116), (214, 208, 196))
    c = Image.new('RGB', (w, h + band), bg)
    c.paste(im, (0, band))
    d = ImageDraw.Draw(c)
    # cajita del número
    d.rounded_rectangle((28, 26, 28 + 64, 26 + 64), radius=16, outline=fg, width=3)
    fn = fuente(FB, 34)
    s = str(n)
    bw = d.textlength(s, font=fn)
    d.text((28 + 32 - bw / 2, 26 + 12), s, font=fn, fill=fg)
    d.text((112, 30), txt, font=fuente(FB, 30), fill=fg)
    d.text((112, 70), f'Cuadro {n} de {total} · {"noche" if noche else "día"} · 440 × 956', font=fuente(FR, 22), fill=mu)
    d.line((0, band - 1, w, band - 1), fill=ln, width=2)
    c.save(out)
    return out


async def preparar(b, tema, video=None):
    est = T.EJEMPLO('es', tema)
    o = dict(viewport={'width': W, 'height': H}, device_scale_factor=DPR if not video else 1, locale='es-CR', service_workers='block',
             timezone_id='America/Costa_Rica', reduced_motion='no-preference', color_scheme=tema)
    if video:
        o.update(record_video_dir=video, record_video_size={'width': W, 'height': H})
    ctx = await b.new_context(**o)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.clock.install(time=T.RELOJ)
    await pg.goto(T.BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [T.KEY_POR_DEFECTO, json.dumps(est)])
    await pg.goto(T.APP)
    await pg.wait_for_selector('.tabs [data-tab=debts]', state='visible')
    return ctx, pg, errs


async def cuadros(b, tema):
    ctx, pg, errs = await preparar(b, tema)
    await T.abrir_consejos(pg)
    assert await T.ir_al_paso(pg, T.TX['es']['t'])
    await pg.evaluate(T.GRABAR)
    await pg.wait_for_function("()=>window.__yp&&window.__yp.done", timeout=10000)
    # la primera pasada ya terminó (y las animaciones de la tarjeta también); se vuelve a poner la misma demostración y se congela en cada momento
    hechos = []
    for i, (ms, txt) in enumerate(CUADROS, 1):
        if ms is None:
            await pg.evaluate("()=>swTourStop()")
        else:
            await pg.evaluate("(ms)=>{swTourGo();swTourA.forEach(a=>{a.pause();a.currentTime=ms;})}", ms)
        await pg.evaluate("()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
        raw = os.path.join(OUT, 'crudo', f'{tema}-{i:02d}.png')
        await pg.screenshot(path=raw)
        hechos.append(rotular(raw, i, len(CUADROS), txt, tema, os.path.join(OUT, f'{"noche" if tema == "dark" else "dia"}-{i:02d}.png')))
    caja = await pg.evaluate("()=>{const r=document.querySelector('#view .sw-row').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]}")
    await pg.evaluate("()=>swTourStop()")
    await ctx.close()
    return hechos, caja, errs


def tira(paths, out, ancho=300, gap=16, bg=(232, 228, 220)):
    ims = [Image.open(p) for p in paths]
    k = ancho / ims[0].width
    ims = [i.resize((ancho, round(i.height * k)), Image.LANCZOS) for i in ims]
    h = max(i.height for i in ims)
    c = Image.new('RGB', (len(ims) * ancho + (len(ims) + 1) * gap, h + 2 * gap), bg)
    for j, i in enumerate(ims):
        c.paste(i, (gap + j * (ancho + gap), gap))
    c.save(out)


def tira_fila(raws, caja, out, tema, gap=16):
    """Acercamiento a la fila (la misma de los cuadros), uno debajo del otro, con su número."""
    x0, y0, x1, y1 = [round(v * DPR) for v in caja]
    pad = 18 * DPR
    trozos = [Image.open(p).crop((0, max(0, y0 - pad), Image.open(p).width, y1 + pad)) for p in raws]
    noche = tema == 'dark'
    bg, fg = ((22, 26, 36), (240, 236, 228)) if noche else ((246, 241, 231), (37, 43, 58))
    lab = 300
    w = trozos[0].width + lab
    h = sum(t.height for t in trozos) + gap * (len(trozos) + 1)
    c = Image.new('RGB', (w, h), bg)
    d = ImageDraw.Draw(c)
    y = gap
    for i, (t, (_, txt)) in enumerate(zip(trozos, CUADROS), 1):
        c.paste(t, (lab, y))
        d.rounded_rectangle((24, y + t.height / 2 - 30, 84, y + t.height / 2 + 30), radius=14, outline=fg, width=3)
        f = fuente(FB, 30); s = str(i)
        d.text((54 - d.textlength(s, font=f) / 2, y + t.height / 2 - 19), s, font=f, fill=fg)
        # texto en dos renglones si hace falta
        f2 = fuente(FR, 22); palabras = txt.split(); lineas = ['']
        for p_ in palabras:
            if d.textlength((lineas[-1] + ' ' + p_).strip(), font=f2) > lab - 110:
                lineas.append(p_)
            else:
                lineas[-1] = (lineas[-1] + ' ' + p_).strip()
        yy = y + t.height / 2 - len(lineas) * 14
        for l_ in lineas:
            d.text((98, yy), l_, font=f2, fill=fg); yy += 28
        y += t.height + gap
    c.save(out)


async def video(b, tema, carpeta):
    tmp = os.path.join(carpeta, 'tmp-' + tema)
    ctx, pg, errs = await preparar(b, tema, video=tmp)
    await T.abrir_consejos(pg)
    await pg.wait_for_timeout(900)   # solo para que el video muestre el paso 1 un momento (no es una prueba)
    assert await T.ir_al_paso(pg, T.TX['es']['t'])
    await pg.evaluate(T.GRABAR)
    await pg.wait_for_function("()=>window.__yp&&window.__yp.done", timeout=10000)
    await pg.wait_for_timeout(700)
    await pg.click('#tourNext')
    await pg.wait_for_function("()=>document.getElementById('tour').hidden", timeout=5000)
    await pg.wait_for_timeout(900)
    v = pg.video
    await ctx.close()
    p = await v.path()
    dst = os.path.join(carpeta, f'demo-{"noche" if tema == "dark" else "dia"}.webm')
    shutil.move(p, dst); shutil.rmtree(tmp, True)
    return dst, errs


async def main():
    os.makedirs(os.path.join(OUT, 'crudo'), exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        res = {}
        for tema in ('light', 'dark'):
            hechos, caja, errs = await cuadros(b, tema)
            nombre = 'noche' if tema == 'dark' else 'dia'
            tira(hechos, os.path.join(OUT, f'tira-{nombre}.png'))
            tira_fila([os.path.join(OUT, 'crudo', f'{tema}-{i:02d}.png') for i in range(1, len(CUADROS) + 1)], caja, os.path.join(OUT, f'fila-de-cerca-{nombre}.png'), tema)
            res[nombre] = {'cuadros': hechos, 'errores': errs}
            try:
                v, e2 = await video(b, tema, OUT)
                res[nombre]['video'] = v; res[nombre]['errores_video'] = e2
            except Exception as ex:
                res[nombre]['video_fallo'] = str(ex)[:300]
        await b.close()
    print(json.dumps(res, ensure_ascii=False, indent=1))

asyncio.run(main())
