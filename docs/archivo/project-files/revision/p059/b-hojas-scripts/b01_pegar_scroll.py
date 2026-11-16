"""b01 · «Pegar lo del banco»: deslizar hacia abajo DENTRO del cuadro de texto (para volver al principio de un mensaje largo) arrastra y cierra
la hoja; lo pegado se pierde. Spec 4423: «las hojas se cierran arrastrándolas hacia abajo»; aquí la persona no arrastra la hoja, desliza el texto.
Control: el mismo gesto con un texto corto (el cuadro no se desliza) es arrastrar la hoja, y cerrar ahí sí es lo esperado."""
import asyncio
from _b import *  # noqa

LARGO = ('BAC Credomatic: Transaccion aprobada por CRC 12,500.00 en AUTOMERCADO ESCAZU el 28/10/2026 a las 10:01. '
         'Tarjeta ****1234. Si no reconoce esta transaccion llame al 2295-9797. ') * 4


async def caso(b, W, H, texto, nombre):
    nueva = hacer_nueva(b)
    ctx, pg, errs = await nueva(W=W, H=H, est=est_base(grp=grp_de(MAQUETA_A)))
    await pg.evaluate("()=>{tab='savings';render(true)}"); await esperar(pg, 400)
    await pg.evaluate("()=>pfPaste()"); await esperar(pg, 600)
    await pg.fill('#pfTxt', texto)
    # como al pegar: el cursor queda al final y el cuadro se desliza hasta abajo
    await pg.evaluate("()=>{const t=document.getElementById('pfTxt');t.focus();t.setSelectionRange(t.value.length,t.value.length);t.scrollTop=t.scrollHeight;}")
    await esperar(pg, 200)
    m = await pg.evaluate("()=>{const t=document.getElementById('pfTxt'),r=t.getBoundingClientRect(),sh=document.getElementById('sheet');return {x:r.left+r.width/2,y:r.top+12,h:r.height,sh:t.scrollHeight,ch:t.clientHeight,st:t.scrollTop,shTop:sh.scrollTop}}")
    d = Dedo(pg)
    await d.arrastrar(m['x'], m['y'], m['x'], m['y'] + 130, pasos=14)
    await esperar(pg, 700)
    e = await ver(pg)
    queda = await pg.evaluate("()=>{const t=document.getElementById('pfTxt');return t?{len:t.value.length,st:t.scrollTop}:null}")
    imprimir(nombre, {'W': W, 'H': H, 'cuadro': m, 'despues': {'abierta': e['abierta'], 'k': e['k']}, 'texto_despues': queda,
                      'MALO_se_cerro_con_texto_largo': (m['sh'] > m['ch'] + 4) and not e['abierta'], 'errores': errs})
    await ctx.close()


async def main():
    async with async_playwright() as p:
        b = await navegador(p)
        for W, H in ((440, 956), (390, 844), (320, 568)):
            await caso(b, W, H, LARGO, 'largo')
        await caso(b, 440, 956, 'corto', 'control_corto')
        await b.close()

asyncio.run(main())
