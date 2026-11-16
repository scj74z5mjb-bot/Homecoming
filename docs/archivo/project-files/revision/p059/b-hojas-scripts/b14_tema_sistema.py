"""b14 · Tema «Automático» y el teléfono cambia de claro a oscuro (iOS lo hace solo al atardecer con «Apariencia: Automático»), mientras la persona
escribe: (a) Armá tu plan, paso de deudas, nombre y saldo escritos sin guardar; (b) la bienvenida, primera pregunta de plata escrita sin Enter.
Spec v7.12 (línea 4411): «cambiar tema o idioma, recargar o tocar dos veces nunca saca de la bienvenida ni del armado del plan, y lo que el usuario
escribió se conserva al cambiar el tema». Control: el botón de tema del encabezado sí lo conserva (b05).
Causa sospechada: app/index.html línea 4022, matchMedia(...).addEventListener('change',()=>{applyTheme();render(true);}) sin guardar los campos."""
import asyncio, re
from _b import *  # noqa

N = lambda s: re.sub(r'[,\s]', '', s or '')


async def main():
    async with async_playwright() as p:
        b = await navegador(p)
        nueva = hacer_nueva(b)
        for W, H in ((440, 956), (390, 844), (320, 568)):
            # (a) Armá tu plan
            for como in ('sistema', 'boton_control'):
                ctx, pg, errs = await nueva(W=W, H=H, est=est_base(grp=grp_de(MAQUETA_A)))
                await pg.evaluate("()=>{S.theme='auto';save(true);applyTheme();S.planDone=false;S.debts=[];save(true);wizOpen();}"); await esperar(pg, 700)
                await pg.locator('#view [data-action="wiz-next"]').first.click(); await esperar(pg, 700)
                await pg.fill('#wName', 'Tarjeta Prueba'); await pg.fill('#wBal', '250000'); await esperar(pg, 100)
                d0 = await pg.evaluate("()=>isDark()")
                if como == 'sistema':
                    await pg.emulate_media(color_scheme='dark')
                else:
                    await pg.locator('header [data-action=theme]').first.click()
                await esperar(pg, 900)
                r = await pg.evaluate("()=>({dark:isDark(),wiz:wiz&&wiz.step,n:(document.getElementById('wName')||{}).value,b:(document.getElementById('wBal')||{}).value})")
                perdido = r['n'] != 'Tarjeta Prueba' or N(r['b']) != '250000'
                imprimir(f'wiz_{como}', {'W': W, 'oscuro_antes': d0, 'despues': r, 'MALO_perdio_lo_escrito': perdido, 'errores': errs})
                await ctx.close()
            # (b) la bienvenida
            ctx, pg, errs = await nueva(W=W, H=H, est=None)
            await pg.goto(V.APP); await esperar(pg, 800)
            await pg.evaluate("()=>{S.theme='auto';applyTheme();}")
            for _ in range(6):
                if await pg.locator('#onbIn').count() and await pg.locator('#onbIn').is_visible():
                    break
                nx = pg.locator('[data-action=onb-next]:visible').first
                if not await nx.count():
                    break
                await nx.click(); await esperar(pg, 600)
            if await pg.locator('#onbIn').count():
                await pg.fill('#onbIn', '4500000'); await esperar(pg, 100)
                s0 = await pg.evaluate("()=>onbStep")
                await pg.emulate_media(color_scheme='dark'); await esperar(pg, 900)
                r = await pg.evaluate("()=>({dark:isDark(),step:onbStep,v:(document.getElementById('onbIn')||{}).value,onb:onb()})")
                imprimir('bienvenida_sistema', {'W': W, 'paso': s0, 'despues': r, 'MALO_perdio_lo_escrito': N(r['v']) != '4500000' or r['step'] != s0, 'errores': errs})
            else:
                imprimir('bienvenida_sistema', {'W': W, 'falta': '#onbIn'})
            await ctx.close()
        await b.close()

asyncio.run(main())
