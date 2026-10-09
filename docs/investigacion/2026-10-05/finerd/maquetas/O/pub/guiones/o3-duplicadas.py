# O3 (9 oct) · P1: funciones con el mismo nombre en N y en O (pxMini, pxDuo) tumbaban «¿Y si…?», la bienvenida 2 y el paso 3 de Armá tu plan.
# Falla con cualquier error de página, error de consola, el texto «undefined»/«NaN» visible, o una función definida dos veces en el HTML.
# Uso: python3 o3-duplicadas.py   (APP=O por defecto)
import sys, os, re, asyncio
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o_comun import *
APP = os.environ.get('APP', 'O')
MAL = re.compile(r'undefined|NaN|\[object')
async def main(b):
    fallas = []; casos = 0
    # 1) funciones duplicadas en el HTML (sin la línea WEBP)
    src = open(f'{SP}/maq-{APP}/index.sinwebp.html', encoding='utf-8').read()
    cuenta = {}
    for m in re.finditer(r'(?:^|[;{}\s])(?:async\s+)?function\s+([A-Za-z_$][\w$]*)\s*\(', src): cuenta[m.group(1)] = cuenta.get(m.group(1), 0) + 1
    dup = sorted(k for k, v in cuenta.items() if v > 1)
    if APP == 'O':  # shMonth: la de O reemplaza a propósito la de N (única excepción conocida y comprobada)
        dup = [k for k in dup if k != 'shMonth']
    if dup: fallas.append('funciones duplicadas: ' + ', '.join(dup))
    for W in (390, 320):
      for tema in ('light', 'dark'):
        for lang in ('es', 'en'):
            ctx, pg = await abrir(b, APP, W, 844, tema, lang=lang, pildora=False)
            async def ev(js):
                try: return await pg.evaluate(js)
                except Exception as e: fallas.append(f'{W}/{tema}/{lang} {js[:50]!r}: {str(e).splitlines()[0][:110]}')
            async def ver(nom, js, raiz):
                nonlocal casos
                await ev(js); await pg.wait_for_timeout(350); casos += 1
                txt = await pg.evaluate("(r)=>{const e=document.querySelector(r);return e?e.innerText:'<<vacío>>'}", raiz)
                if txt == '<<vacío>>' or MAL.search(txt): fallas.append(f'{nom} {W}/{tema}/{lang}: {txt[:80]!r}')
                return txt
            # 2) ¿Y si…? los 4 caminos, con monto
            for k in ('extra', 'raise', 'surprise', 'job'):
                await ev("closeSheet(true);tab='debts';render()")
                await ev(f"shWhatIf('{k}')"); await pg.wait_for_timeout(300)
                await ev("(()=>{const i=document.getElementById('wAmt');if(i){i.value='300000';i.dispatchEvent(new Event('input',{bubbles:true}));}})()")
                await ver('whatif-' + k, "0", '#wRes')
                n = await pg.evaluate("document.querySelectorAll('#wRes .mini').length")
                if k in ('raise', 'job') and n < 1: fallas.append(f'whatif-{k} {W}/{tema}/{lang}: sin cajitas ({n})')
            await ev("closeSheet(true)")
            # 3) bienvenida 1, 2 y 3
            for n in (1, 2, 3):
                await ev(f"document.body.classList.remove('bienv-1','bienv-2','bienv-3');document.body.classList.add('bienv-{n}');S.onboarded=false;onbStep=0;render()")
                await ver(f'bienvenida-{n}', "0", '#view')
                if n == 2:
                    c = await pg.evaluate("document.querySelectorAll('#view .bv2 .mini').length")
                    if c != 4: fallas.append(f'bienvenida-2 {W}/{tema}/{lang}: {c} cajitas (deben ser 4)')
            # 4) onboarding: revelación (paso 4 → ver)
            await ev("document.body.classList.remove('bienv-1','bienv-2','bienv-3');onbData.debt=1800000;onbData.pay=120000;onbData.sal=900000;onbStep=5;S.onboarded=false;render()")
            await ver('revelacion', "0", '#view')
            # 5) Armá tu plan, paso 3 (cajita de «lo que te queda»)
            await ev("S.onboarded=true;onbStep=0;render();closeSheet(true);tab='debts';render();wizOpen()"); await pg.wait_for_timeout(300)
            await ev("wiz.step=3;render()"); await pg.wait_for_timeout(300)
            await ev("(()=>{const i=document.getElementById('wFund');if(i){i.value='50000';wizFundPreview();}})()")
            txt = await ver('arma-plan-3', "0", '#view')
            c = await pg.evaluate("document.querySelectorAll('#view .mini').length")
            if c < 1: fallas.append(f'arma-plan-3 {W}/{tema}/{lang}: sin cajita ({c})')
            if pg.errs: fallas.append(f'{W}/{tema}/{lang} errores: ' + ' | '.join(sorted(set(pg.errs))[:3]))
            await ctx.close()
    print('copia:', APP, '| casos:', casos, '| fallas:', len(fallas))
    for f in fallas[:30]: print('  FALLA', f)
    print('OK' if not fallas else 'FALLA')
    return not fallas
ok = asyncio.run(con_navegador(main))
sys.exit(0 if ok else 1)
