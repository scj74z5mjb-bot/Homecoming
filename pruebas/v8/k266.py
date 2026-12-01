"""v8 · spec 6v8.127 (K266; hallazgo «El paso 5 con la respuesta todavía sin guardar» de la Revisión de matemática,
revision/2026-12-01-k251-construida/INFORME.md; cruce de Tablero, tablero/2026-12-01-k266-empezas-por-respuesta-votos.md: error cubierto
por F6 A, sin tarjeta): en el paso 5 de Armá tu plan, después de contestar «¿A qué deuda fue?» y antes de «Listo», «Empezás por» sale de
la misma respuesta que «Terminás» (g5, more0 y moreTo con {to: wizTo()}, como e5), y nombra la deuda que dicen después de «Listo»
¿Y si…? («Va a»), «Me cayó plata extra» («Te sugiero») y el mismo paso 5.
Estados: el generador de v8/k251.py (semilla 251, reloj 13 nov 2026), con el pago de la bienvenida sin `to`.
  pantalla   por toques: 46 con D1, 155 con D0, 207 con D0, 200 con D1 (el caso de g5), 51 con D1 y 51 con D2, y 179 con D1 de control
             (ya daba bien): «Empezás por» al contestar = «Empezás por», «Va a» y «Te sugiero» después de «Listo»; «Terminás» del paso 5
             igual con y sin la regla (la regla no lo toca). Con aed86806 fallan 46, 155, 207, 200 y 51 (los dos).
  barrido    N estados (300 por defecto), cada respuesta posible donde la app pregunta: lo que el paso 5 calcula con la respuesta
             sin guardar (goneSum, more0 y moreTo con {to}, planEndQ con {to}) contra lo que la app calcula con la respuesta guardada
             (p.to), por dato: more0 y la deuda de «Empezás por» (moreTo; sin more0 no sale de moreTo y es null en los dos);
             «Terminás» y la base de planEndQ (no los toca la regla: control); lo pagado a las quitadas (goneSum).
             Es la cuenta, no la pantalla: con aed86806 (goneSum y moreTo sin opt) fallan la deuda y goneSum.
Mutante: K266=0 (window.__k266 = false al cargar) hace fallar pantalla. Uso (desde pruebas/): CHROME=… python3 v8/k266.py (APPDIR=copia;
SOLO=pantalla; N=40 para un barrido corto). Usa assert; solo Chromium; no comprobado en iPhone.
"""
import copy, json, os, random, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7116')); sys.path.insert(0, AQUI)
import _c116 as C  # noqa: E402
from k251 import gen, RELOJ  # noqa: E402  (el mismo generador, sin cambios)

INIT = ('window.__k266=false',) if os.environ.get('K266') == '0' else ()
N = int(os.environ.get('N', '300'))
PARES = [(46, 'd1'), (155, 'd0'), (207, 'd0'), (200, 'd1'), (51, 'd1'), (51, 'd2'), (179, 'd1')]
CONTROL = {(179, 'd1')}
TXT = "()=>{const s=document.querySelector('.sheet.open')||document.querySelector('.wiz');return s?(s.innerText||'').replace(/\\s+/g,' '):''}"
EMP = r'Empezás por (D\d)'


def estados(hasta):
    rng = random.Random(251); out = []
    for i in range(hasta):
        e = copy.deepcopy(gen(rng))
        for p in e['payments']:
            if p.get('pre'):
                p.pop('to', None)
        out.append(e)
    return out


async def al_paso5(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){};wiz=null;wizOpen()}"); await C.esperar(pg, 400)
    for _ in range(10):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        if st is None or st >= 5:
            break
        bt = pg.locator('.wiz [data-action=wiz-next]').first
        if not await bt.count():
            m = await pg.evaluate('()=>S.method'); bt = pg.locator(f'.wiz [data-action=wiz-choose][data-m={m}]').first
        await bt.click(); await C.esperar(pg, 500)
    return await pg.evaluate("()=>wiz&&wiz.step")


def emp(txt):
    m = re.search(EMP, txt or ''); return m.group(1) if m else None


async def pantalla(b):
    R = {'errores': []}; E = estados(max(i for i, _ in PARES) + 1)
    for i, x in PARES:
        ctx, pg, errs = await C.abrir(b, E[i], reloj=RELOJ, fijo=True, init=INIT)
        r = {'paso': await al_paso5(pg)}
        q = pg.locator(f'.wiz [data-action=wiz-pre][data-id="{x}"]'); r['pregunta'] = await q.count() > 0
        if r['pregunta']:
            await q.first.click(); await C.esperar(pg, 600)
        t5 = await pg.evaluate(TXT); r['antes'] = emp(t5)
        fin = pg.locator('.wiz [data-action=wiz-finish]')
        if await fin.count():
            await fin.first.click(); await C.esperar(pg, 900)
            r['to_guardado'] = await pg.evaluate("()=>S.payments.filter(p=>p.pre).map(p=>p.to||null)")
            await pg.evaluate("()=>{try{closeSheet(true)}catch(_){};shWhatIf('extra')}"); await C.esperar(pg, 500)
            r['ysi'] = (re.search(r'Va a (D\d)', await pg.evaluate(TXT)) or [None, None])[1]
            await pg.evaluate("()=>{try{closeSheet(true)}catch(_){};shExtra()}"); await C.esperar(pg, 500)
            r['extra'] = (re.search(r'Te sugiero (D\d)', await pg.evaluate(TXT)) or [None, None])[1]
            await al_paso5(pg); r['despues'] = emp(await pg.evaluate(TXT))
        k = f'{i}_{x}'; R[k] = r
        C.ok(R, f'{k}{"_control" if (i, x) in CONTROL else ""}_misma_deuda',
             r['pregunta'] and r['to_guardado'] == [x] and r['antes'] is not None and r['antes'] == r['despues'] == r['ysi'] == r['extra'], r)
        R['errores'] += errs[:3]; await ctx.close()
    # «Terminás» del paso 5 no cambia con la regla: el mismo par con __k266=false en la misma página
    for i, x in PARES[:4]:
        ctx, pg, errs = await C.abrir(b, E[i], reloj=RELOJ, fijo=True)
        tt = []
        for apaga in (False, True):
            await pg.evaluate(f"()=>{{window.__k266={'false' if apaga else 'undefined'}}}")
            await al_paso5(pg)
            q = pg.locator(f'.wiz [data-action=wiz-pre][data-id="{x}"]')
            if await q.count():
                await q.first.click(); await C.esperar(pg, 600)
            tt.append(await pg.evaluate("()=>{const a=[...document.querySelectorAll('.wiz .wz-top .wz-v')].map(e=>e.textContent);return a}"))
        C.ok(R, f'{i}_{x}_terminas_igual_sin_la_regla', tt[0] == tt[1] and len(tt[0]) == 2, tt)
        R['errores'] += errs[:3]; await ctx.close()
    return R


LEER = """(X)=>{const ds=S.debts,b=S.budget,m=S.method,p=S.payments.find(x=>x.pre),R=simulate(ds,b,m);if(!R.ok)return {sinplan:1};
 const o={to:X},e=planEndQ(ds,b,m,R,monthPayments(ds,b,m,o),o),g=goneSum(ds,b,o),m0=more0(e.q?e.E:k179With(o,()=>f5Base(ds,b,m,g)),b,g);
 const sg={more0:m0,emp:m0?(moreTo(ds,b,m,o).map(i=>ds[i].name)[0]||null):null,meses:[e.m,e.sh],base:(e.E||[]).map(d=>Math.round(d.balance*100)),g};
 p.to=X;let gd;try{const g2=goneSum(ds,b),P=planEndQ(ds,b,m,R,monthPayments()),m1=more0(P.q?P.E:f5Base(ds,b,m,g2),b,g2);
  gd={more0:m1,emp:m1?(moreTo(ds,b,m).map(i=>ds[i].name)[0]||null):null,meses:[P.m,P.sh],base:(P.E||[]).map(d=>Math.round(d.balance*100)),g:g2};}finally{delete p.to;}
 return {sg,gd};}"""
ASK = "()=>{const D=d1State(S.debts,S.budget);return {mode:D.mode,A:D.A.map(d=>d.id)}}"


async def barrido(b):
    R = {'errores': []}; E = estados(N); n = 0; mal = []; cnt = {}
    ctx, pg, errs = await C.abrir(b, C.estado([], []), reloj=RELOJ, fijo=True, init=INIT)
    for i, e in enumerate(E):
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [C.KEY, json.dumps(e, ensure_ascii=False)])
        await pg.reload(); await pg.wait_for_function("()=>typeof S==='object'&&S&&S.debts"); await pg.wait_for_timeout(120)
        a = await pg.evaluate(ASK)
        if a['mode'] != 'ask':
            continue
        for X in a['A']:
            r = await pg.evaluate(LEER, X)
            if r.get('sinplan'):
                continue
            n += 1
            for k in ('more0', 'emp', 'meses', 'base', 'g'):
                if r['sg'][k] != r['gd'][k]:
                    cnt[k] = cnt.get(k, 0) + 1
            if r['sg'] != r['gd']:
                mal.append([i, X, r])
    await ctx.close()
    R['info_respuestas'] = n; R['info_distintas_por_dato'] = cnt; R['info_mal'] = mal[:6]
    C.ok(R, 'empezas_por_igual_a_guardada', n > 0 and not cnt.get('more0') and not cnt.get('emp'), f"more0 {cnt.get('more0', 0)}, deuda {cnt.get('emp', 0)} de {n}")
    C.ok(R, 'terminas_y_base_iguales', n > 0 and not cnt.get('meses') and not cnt.get('base'), f"meses {cnt.get('meses', 0)}, base {cnt.get('base', 0)} de {n}")
    C.ok(R, 'lo_de_las_quitadas_igual', n > 0 and not cnt.get('g'), f"goneSum {cnt.get('g', 0)} de {n}")
    R['errores'] += errs[:3]
    return R


if __name__ == '__main__':
    C.correr([('pantalla', pantalla), ('barrido', barrido)], 'k266')
