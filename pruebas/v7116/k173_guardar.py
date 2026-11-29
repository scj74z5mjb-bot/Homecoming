"""K173 (spec 6v8.103; 6v8.1 fila 22 punto 6, «un solo botón albaricoque: el que guarda»), 29 nov 2026.

En cinco hojas con campos el botón que guarda era azul (`btn wide`, 52 px, radio 13, 600): «Cuánto pago al mes» (budget-save),
lo básico (ess-save), la hoja de una deuda (debt-save), el gasto del año (yearly-save) y el ahorro (fund-save). Con la capa
v8/css/99k-guardar-albaricoque.css es como «Anotar el pago» de «Ya pagué» (pay-confirm): el mismo fondo y la misma letra que
pay-confirm medidos en la misma página, 56 px, píldora, 700 17 px.

Por hoja, a 320, 360, 390 y 440, de día y de noche, en español (y en inglés a 320 y 440):
  - fondo, color de la letra, alto, radio y letra iguales a los de pay-confirm (control: pay-confirm y extra-confirm siguen así);
  - deshabilitado, el mismo fondo y la misma letra que pay-confirm deshabilitado;
  - un solo botón albaricoque visible en la hoja;
  - nada cambia de lugar contra la misma hoja con la capa apagada (<html data-k173="no">): el botón y todo lo que está arriba de
    él quedan en el mismo lugar respecto al borde de arriba de la hoja, con el mismo ancho; el texto del botón no cambia;
  - el botón cabe: dentro de la pantalla, sin texto cortado, y el centro del botón es el botón (nada lo tapa);
  - sin errores de consola.
Controles: la capa apagada sí deja el botón azul de 52 px (si no, la comparación «nada cambia» no mide nada).

Uso: APPDIR=<app> python3 v7116/k173_guardar.py. SOLO=w320 corre uno. MUTANTE=1 apaga la capa desde el arranque: tiene que fallar.
Con aa4b3ba8 falla (los cinco botones azules).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C

HOJAS = [('budget-save', "shBudget()"), ('ess-save', "shEss()"), ('debt-save', "shDebt('a')"), ('yearly-save', "shYearly()"),
         ('fund-save', "shFund('add')")]
CONTROLES = [('pay-confirm', "shPay('a')"), ('extra-confirm', "shExtra('a')")]
INIT = ("document.addEventListener('DOMContentLoaded',()=>{document.documentElement.dataset.k173='no'})",) if os.environ.get('MUTANTE') == '1' else ()

MEDIR = """(a)=>{const s=document.querySelector('#sheet.open');if(!s)return {error:'sin hoja'};const x=s.querySelector('[data-action="'+a+'"]');
  if(!x)return {error:'sin botón'};const S=s.getBoundingClientRect(),r=x.getBoundingClientRect(),c=getComputedStyle(x);
  const vis=e=>{const q=e.getBoundingClientRect();return e.offsetParent&&q.width>0&&q.height>0};
  const arriba=[...s.querySelectorAll('#sheetBody *')].filter(e=>e!==x&&!x.contains(e)&&vis(e)&&e.getBoundingClientRect().bottom<=r.top+.5)
    .map(e=>{const q=e.getBoundingClientRect();return [e.tagName+(e.id?'#'+e.id:''),Math.round((q.top-S.top)*2)/2,Math.round(q.left*2)/2,Math.round(q.width*2)/2]});
  const cx=r.left+r.width/2,cy=r.top+r.height/2;x.scrollIntoView({block:'nearest'});const r2=x.getBoundingClientRect();
  const enC=document.elementFromPoint(r2.left+r2.width/2,r2.top+r2.height/2);
  const bot=[...s.querySelectorAll('button')].filter(vis).map(b=>getComputedStyle(b).backgroundColor);
  const des=(()=>{const v=x.disabled;x.disabled=true;const q=getComputedStyle(x).backgroundColor+'|'+getComputedStyle(x).color;x.disabled=v;return q})();
  return {des,bg:c.backgroundColor,color:c.color,h:Math.round(r.height*2)/2,radio:c.borderRadius,peso:c.fontWeight,talla:c.fontSize,
    top:Math.round((r.top-S.top)*2)/2,left:Math.round(r.left*2)/2,w:Math.round(r.width*2)/2,texto:x.textContent.trim(),arriba,
    fuera:r.left<-.5||r.right>innerWidth+.5,cortado:x.scrollWidth>x.clientWidth+1,tapado:!(enC===x||x.contains(enC)),botones:bot}}"""


async def hoja(pg, js, a, apagar=False):
    await pg.evaluate("(n)=>{if(n)document.documentElement.dataset.k173='no';else if(document.documentElement.dataset.k173==='no'&&!%s)delete document.documentElement.dataset.k173}" % ('true' if INIT else 'false'), apagar)
    await pg.evaluate("()=>{try{closeSheet()}catch(e){}}"); await C.esperar(pg, 450)
    e = await pg.evaluate("(h)=>{try{eval(h)}catch(e){return String(e)}}", js); await C.esperar(pg, 650)
    m = await pg.evaluate(MEDIR, a)
    if e:
        m['eval'] = e
    return m


def caso(W, temas=('light', 'dark'), lang='es'):
    async def fn(b):
        R = {}
        for tema in temas:
            ctx, pg, errs = await C.abrir(b, C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 300000, 15000, 20, apr=36)]), lang=lang, W=W,
                                          H=740 if W < 390 else 844, tema=tema, init=INIT)
            p = f'{W}_{tema}_{lang}'
            ref = await hoja(pg, "shPay('a')", 'pay-confirm')
            C.ok(R, f'control_{p}_pay_confirm_albaricoque_56', not ref.get('error') and ref['h'] == 56 and ref['radio'] == '999px', ref)
            ctl = await hoja(pg, "shExtra('a')", 'extra-confirm')
            C.ok(R, f'control_{p}_extra_confirm_igual_a_pay', not ctl.get('error') and (ctl['bg'], ctl['color'], ctl['h']) == (ref['bg'], ref['color'], ref['h']), ctl)
            for a, js in HOJAS:
                k = f'{p}_{a}'
                m = await hoja(pg, js, a)
                if m.get('error'):
                    C.ok(R, k + '_abre', False, m); continue
                C.ok(R, k + '_fondo_y_letra_de_pay', (m['bg'], m['color']) == (ref['bg'], ref['color']), [m['bg'], m['color'], ref['bg'], ref['color']])
                C.ok(R, k + '_56_pildora_700_17', (m['h'], m['radio'], m['peso'], m['talla']) == (ref['h'], '999px', '700', '17px'),
                     [m['h'], m['radio'], m['peso'], m['talla']])
                C.ok(R, k + '_deshabilitado_como_pay', m['des'] == ref['des'], [m['des'], ref['des']])
                C.ok(R, k + '_un_solo_albaricoque', m['botones'].count(ref['bg']) == 1, m['botones'])
                C.ok(R, k + '_cabe', not m['fuera'] and not m['cortado'] and not m['tapado'], {x: m[x] for x in ('fuera', 'cortado', 'tapado', 'left', 'w')})
                o = await hoja(pg, js, a, apagar=True)
                C.ok(R, f'control_{k}_apagada_azul_52', not o.get('error') and o['h'] == 52 and o['bg'] != ref['bg'], {x: o.get(x) for x in ('h', 'bg', 'error')})
                if o.get('error'):
                    continue
                C.ok(R, k + '_mismo_lugar', (m['top'], m['left'], m['w']) == (o['top'], o['left'], o['w']), [[m['top'], m['left'], m['w']], [o['top'], o['left'], o['w']]])
                dif = [x for x, y in zip(m['arriba'], o['arriba']) if x != y]
                C.ok(R, k + '_lo_de_arriba_igual', len(m['arriba']) == len(o['arriba']) and not dif and len(m['arriba']) > 0,
                     {'n': [len(m['arriba']), len(o['arriba'])], 'dif': dif[:3]})
                C.ok(R, k + '_mismo_texto', m['texto'] == o['texto'] and m['texto'], [m['texto'], o['texto']])
                await pg.evaluate("()=>{delete document.documentElement.dataset.k173}") if not INIT else None
            R[f'errores_{p}'] = errs
            await ctx.close()
        return R
    return fn


CASOS = [('w320', caso(320)), ('w360', caso(360)), ('w390', caso(390)), ('w440', caso(440)),
         ('en320', caso(320, ('light',), 'en')), ('en440', caso(440, ('dark',), 'en'))]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/k173_guardar')
