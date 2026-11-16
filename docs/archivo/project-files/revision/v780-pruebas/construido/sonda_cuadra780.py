# Revisión de la cuenta v7.80 (spec 6u @ 83a5c65c) · sonda: que todas las pantallas digan el mismo «Lo que te queda» con todo junto
# (deudas a medias, ahorro a medias, gasto del año, X < 0, «Otros», la quincena) y casos de borde de B8 (dólares) y B0.
# Solo lee. Uso: CHROME=... python sonda_cuadra780.py <carpeta-de-la-app> <salida.json>
import asyncio, copy, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
PRUEBAS = os.environ.get('PRUEBAS') or os.path.join(AQUI, '..', 't', 'pruebas')
sys.path.insert(0, os.path.join(PRUEBAS, 'v764')); sys.path.insert(0, os.path.join(PRUEBAS, 'lista6l'))
from _v764 import EST_PAGOS, hacer_nueva, CHROME, FUENTE, a_pestana, esperar  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

SALIDA = sys.argv[2]
RELOJ = '2026-10-28T10:00:00-06:00'
GRP = [('casa', 200000), ('comida', 100000), ('pasajes', 50000), ('familia', 30000), ('gustos', 20000)]
COL = {'casa': 'dorado', 'comida': 'verde', 'pasajes': 'celeste', 'familia': 'rosado', 'gustos': 'violeta'}


def gasto(i, d, a, k):
    return {'id': f'g{i}', 'd': d, 'a': a, 'k': k, 'g': 'q' if k == 'otros' else 'b', 'm': '', 'src': 'mano'}


def base(**k):
    e = EST_PAGOS()
    e['fund']['log'] = e['fund']['log'] + [{'id': 'f2', 'date': '2026-10-05', 'amount': 10000}]
    e['essentials'] = 400000
    e['pro'] = {'on': True, 'q': {'on': True, 'a': 450000}, 'grp': [{'id': i, 'n': '', 'a': a, 'c': COL[i]} for i, a in GRP],
                'g': [gasto(1, '2026-10-01', 200000, 'casa'), gasto(2, '2026-10-20', 150000, 'comida'), gasto(3, '2026-10-18', 60000, 'gustos'),
                      gasto(4, '2026-10-17', 30000, 'otros'), gasto(5, '2026-09-29', 50000, 'casa'), gasto(6, '2026-10-29', 70000, 'comida')]}
    e.update(k)
    return e


LEE = r"""()=>{const n=s=>String(s||'').replace(/\s+/g,' ').trim(),o={};
 const B=bgState();o.bg={ok:B.ok,M:B.M,X:B.X,Sg:B.Sg,O:B.O,G:B.G,grp:B.grp.map(g=>[g.id,g.a,g.s,g.r])};
 o.free=freeCash();o.left=leftNow();o.dia=dayAmount();o.dias=paydays().days;o.p=monthParts();o.ess=S.essentials;
 const q=proQuin();o.quincena=q?{h:q.h,I:q.I,Bh:q.Bh,Qh:q.Qh,Gh:q.Gh,eh:q.eh,q1:q.q1,q2:q.q2,qhp:q.qhp}:null;
 const mc=document.querySelector('#moneyCard');o.moneyCard=mc?{eyebrow:n((mc.querySelector('.eyebrow')||{}).textContent),big:n((mc.querySelector('.big')||{}).textContent)}:null;
 o.rows=[...document.querySelectorAll('#payOrder .row-btn')].map(b=>{const nm=b.querySelector('.name'),sm=nm&&nm.querySelector('small');return {id:b.id||null,nombre:n([...nm.childNodes].filter(x=>x.nodeType===3).map(x=>x.textContent).join('')),chica:sm?n(sm.textContent):null,monto:n((b.querySelector('.amt')||{}).textContent)}});
 const tot=document.querySelector('#mnTot');o.total=tot?{nombre:n((tot.querySelector('.name')||{}).textContent),monto:n((tot.querySelector('.amt')||{}).textContent)}:null;
 const d=document.querySelector('#mnDay');o.porDia=d?n(d.textContent):null;
 const c=document.querySelector('#bgCard');o.tarjeta=c?{big:n((c.querySelector('.big')||{}).textContent),money:n((c.querySelector('p.money')||{}).textContent),
   cajas:[...c.querySelectorAll('[data-g]')].map(x=>n(x.textContent)),otros:n((document.querySelector('#bgOther')||{}).textContent)}:null;
 const pq=document.querySelector('#pfQuin');o.quinPantalla=pq?n(pq.textContent):null;
 return o}"""


async def main():
    R = {'app': os.path.basename(os.path.abspath(FUENTE))}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        nueva = hacer_nueva(b)

        async def caso(nombre, e, despues=None, reloj=RELOJ):
            ctx, pg, errs = await nueva(390, 844, est=copy.deepcopy(e), reloj=reloj)
            if despues:
                R[nombre + '_accion'] = await pg.evaluate(despues)
                await esperar(pg, 300)
            await a_pestana(pg, 'savings')
            o = await pg.evaluate(LEE)
            await a_pestana(pg, 'today')
            o['hoy_until'] = await pg.evaluate("()=>{const u=document.querySelector('#untilCard');return u?u.textContent.replace(/\\s+/g,' ').trim():null}")
            await a_pestana(pg, 'savings')
            try:
                await pg.click('#mnDay'); await esperar(pg, 500)
                o['hoja_por_dia'] = await pg.evaluate("()=>{const s=document.querySelector('#dayRows');return s?s.textContent.replace(/\\s+/g,' ').trim():null}")
            except Exception as ex:
                o['hoja_por_dia'] = 'sin cajita: ' + type(ex).__name__
            o['errores'] = errs
            R[nombre] = o
            await ctx.close()

        await caso('todo_junto', base())
        e = base(); e['pro']['g'] = [x for x in e['pro']['g'] if x['k'] != 'comida' or x['d'] != '2026-10-20']
        await caso('sin_pasarse', e)
        # B8 en dólares: tres grupos de $100.40 por bgSave (como «Guardar»)
        e = base(cur='$', salary=3000, essentials=500, budget=300)
        e['pro']['grp'] = [{'id': i, 'n': '', 'a': a, 'c': COL[i]} for i, a in zip(COL, [100, 100, 100, 100, 100])]
        e['pro']['g'] = []; e['debts'] = []; e['payments'] = []; e['fund'] = {'balance': 0, 'monthly': 0}; e['yearly'] = []
        await caso('dolares_100_40', e, "()=>{const r=bgSave({casa:100.4,comida:100.4,pasajes:100.4,familia:0,gustos:0});render(true);return {r,ess:S.essentials,grp:S.pro.grp.map(g=>g.a),ok:bgState().ok}}")
        await caso('dolares_850_50', e, "()=>{const r=bgSave({casa:850.5,comida:0,pasajes:0,familia:0,gustos:0});render(true);return {r,ess:S.essentials,grp:S.pro.grp.map(g=>g.a),ok:bgState().ok}}")
        # B0 por Ajustes: lo básico con céntimos (₡400,000.40): ¿quedan grupos? (p.ess redondea)
        e = base(essentials=400000.40)
        await caso('ess_con_centimos', e)
        await b.close()
    json.dump(R, open(SALIDA, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('listo', SALIDA)

asyncio.run(main())
