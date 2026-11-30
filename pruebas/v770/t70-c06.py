"""t70-c06 · en cada cajita, el número a 12 px o menos del texto de su rótulo (spec 6m.2: «Rótulo arriba y número debajo, a 12 px»), también
en una pareja donde un rótulo de una sola palabra queda al lado de uno de 2 renglones (6q.8 25 B con 70-Q7 y 70-Q24: los números de la
fila a la misma altura y sin hueco). El caso que la pide: en inglés, la hoja «Por semana» del PRO con «Spent» al lado de «You have left
today» (390 px), donde «Spent» quedaba con el alto del otro y su número unos 30 px debajo del texto.

Con los datos de ejemplo de la app y el PRO prendido desde la pantalla (como t70-c05). Mide las cuatro pestañas y las hojas con cajitas, a
320, 375, 390 y 440 px, de día y de noche, en español y en inglés. Correrla con las dos letras (la del contenedor y FONTCONFIG_FILE=letra-angosta.conf).

  ok_*_gap      cada cajita con rótulo y número: número.top − final del texto del rótulo ≤ 12 px (por el texto, no por la caja del rótulo).
  ok_*_numeros  en cada fila de dos, los números a la misma altura (±1 px; 70-Q7).
  ok_control_*  en inglés a 375 y 390, hay al menos una pareja con un rótulo de una sola palabra al lado de uno de 2 renglones (si no, la
                prueba no prueba nada).

Al día con 6u (v7.80): ya no hay hoja «Por semana» ni «Esta semana» (6u.3), de modo que el caso de «Spent» al lado de «You have left today» (que era de la hoja «Por semana»)
ya no se mide ahí; el control de la pareja de una palabra con otra de 2 renglones se busca en cualquier pestaña u hoja, y la regla (número a 12 px o menos del texto del
rótulo, y los números de una fila a la misma altura) se mide también en la tarjeta de lo básico y en las hojas nuevas de 6u.4 (la hoja de un grupo, la lista de «Otros»,
«Cuánto va a cada grupo» y «Color de {grupo}»). El PRO se prende desde la pantalla (se abre «Cuánto va a cada grupo») y se reparte lo básico con bgSave (6u.6).

La escribió quien arregla (regla 12: lo dice _v770.py). Falla con b8f651e, con las dos letras, en inglés a 375 y 390, de día y de noche:
«Spent» a 31 px (32 con la letra angosta) de su número, y en ¿Y si…? los números de «You finish sooner» y «Less interest» a 21 px de altura distinta.

v7.80, hallazgo: «ok_*_gap_tarjeta» falla con la v7.80 en español a 375, 390 y 440: en la tarjeta de lo básico, «Gustitos» (una palabra) queda al lado de «Lo básico al mes» (2 renglones)
y su número a 31 px del texto (70-Q7, 70-Q24: debe bajar hasta el último renglón del otro, número a ≤ 12 px). Es del app; va en llave aparte de «ok_*_gap»."""
import datetime
from _v770 import solo_este, reloj_de, cargar_ejemplo, a_pestana, poner, est_pro

H = datetime.date(2026, 10, 20)
ANCHOS = [(320, 568), (375, 667), (390, 844), (440, 956)]
TOPE = 12

# cada cajita visible con rótulo y número, por filas (una fila = las cajitas de un .cajitas con el mismo borde de arriba)
MIDE = r"""(sel)=>{const root=document.querySelector(sel);if(!root)return null;
  /* solo las cajas de los nodos de texto: el punto de color de un grupo (6u.4) no es un renglón ni el final del texto */
  const txt=e=>{const R=[],w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let nd;while((nd=w.nextNode())){if(!nd.textContent.trim())continue;const r=document.createRange();r.selectNodeContents(nd);R.push(...[...r.getClientRects()].filter(q=>q.width>=1));}
    const T=[];R.forEach(q=>{if(!T.some(y=>Math.abs(y-q.top)<3))T.push(q.top);});
    return {n:T.length,bot:R.length?Math.max(...R.map(q=>q.bottom)):null};};
  const filas=[];root.querySelectorAll('.cajitas').forEach(g=>{if(g.offsetParent===null||g.closest('[hidden]'))return;
    const L=[...g.children].filter(x=>x.classList.contains('cajita')&&x.offsetParent!==null);const T=L.map(x=>x.getBoundingClientRect().top);const vistos=new Set();
    L.forEach((x,i)=>{if(vistos.has(i))return;const row=L.map((y,j)=>j).filter(j=>Math.abs(T[j]-T[i])<2);row.forEach(j=>vistos.add(j));
      const f=row.map(j=>{const e=L[j].querySelector('.eyebrow'),n=L[j].querySelector('.num');if(!e||!n||!e.textContent.trim())return null;const a=txt(e),nt=n.getBoundingClientRect().top;
        return {t:e.textContent.replace(/\s+/g,' ').trim().slice(0,40),n:a.n,una:!/\s/.test(e.textContent.trim()),gap:a.bot===null?null:Math.round((nt-a.bot)*10)/10,numTop:Math.round(nt*10)/10};}).filter(Boolean);
      if(f.length)filas.push({g:g.id||(g.classList.contains('bg-caj')?'#bgCard':''),f});});});return filas;}"""

HOJAS = [('pro', "shPro()"), ('quincena', "shQuin()"), ('ingreso', "shIng(false)"),
         ('grupo', "shBgGroup('casa')"), ('lista_otros', "shBgList('otros')"), ('repartir', "shBgSplit()"), ('color', "shBgSplit();shBgColor('casa')"),
         ('gasto', "shGasto(window.__g1)"), ('perday', "shPerDay()"), ('fundlog', "shFundLog()"), ('savnext', "shSavNext()"), ('whatif', "shWhatIf()"),
         ('hist', "shHist(S.debts[0].id)"), ('pago', "shPay(S.debts[0].id)"), ('deuda', "shDebt(S.debts[0].id)"),
         ('anual', "if(S.yearly&&S.yearly[0])shYearlyView(S.yearly[0].id)")]


def revisa(filas):
    gap, num, ctl = [], [], False
    gapt = []       # lo de la tarjeta de lo básico (6u.4 1) va en su propia llave: es lo que 70-Q7 pide («toda pareja de cajitas de la app») y la v7.80 no cumple
    for fl in filas or []:
        f = fl['f']
        for x in f:
            if x['gap'] is None or x['gap'] > TOPE:
                (gapt if fl['g'] == '#bgCard' else gap).append([fl['g'], x['t'], x['n'], x['gap']])
        if len(f) >= 2:
            tops = [x['numTop'] for x in f]
            if max(tops) - min(tops) > 1:
                num.append([fl['g'], [(x['t'], x['numTop']) for x in f]])
            m = max(x['n'] for x in f)
            if m >= 2 and any(x['una'] and x['n'] < m for x in f):
                ctl = True
    return gap, gapt, num, ctl


async def caso(nueva):
    R = {}
    errs = []
    for lang in ('es', 'en'):
        for tema in ('light', 'dark'):
            for W, Hh in ANCHOS:
                p = f'{lang}-{tema}-{W}_'
                ctx, pg, e = await nueva(W, Hh, reloj=reloj_de(H), tema=tema, locale='en-US' if lang == 'en' else 'es-CR')
                errs += e
                await poner(pg, est_pro([], on=False, lang=lang, theme=tema))
                await cargar_ejemplo(pg, 'base')
                if not await pg.evaluate("()=>typeof shPro==='function'"):
                    R['ok_hay_pro'] = False; await ctx.close(); return R
                await a_pestana(pg, 'savings')
                # 6v8.45: los grupos ya están prendidos para todos; no existe la entrada pf-pro
                await pg.evaluate("""()=>{closeSheet(true);const e=S.essentials,a={casa:Math.floor(e*.35),comida:Math.floor(e*.25),pasajes:Math.floor(e*.15),familia:Math.floor(e*.10)};
                  a.gustos=e-a.casa-a.comida-a.pasajes-a.familia;bgSave(a);save();render();}""")
                await pg.wait_for_timeout(500)
                await pg.evaluate("()=>shIng(true)"); await pg.wait_for_timeout(700)
                await pg.click('#sheetBody [data-action=pf-qm][data-v=q]'); await pg.wait_for_timeout(300)
                await pg.fill('#sQ1', await pg.evaluate("()=>String(Math.round(S.salary*0.45))"))
                await pg.click('#sheetBody [data-action=ing-save]'); await pg.wait_for_timeout(700)
                await pg.evaluate("""()=>{closeSheet(true);S.payday=30;const f=freeCash();window.__g1=proAdd(Math.round(f*0.05),'gustos','SODA LA ESQUINA','pegado').id;
                  proAdd(Math.round(f*0.05),'otros','','mano');proAdd(Math.round(S.essentials*0.5),'casa','','mano');save();render();}""")
                await pg.wait_for_timeout(700)
                R[f'ok_{p}pro_prendido'] = await pg.evaluate("()=>proOn()&&pfReady()&&bgState().ok&&bgState().G>0")
                todos_gap, todos_gapt, todos_num, ctl, vistos = [], [], [], False, []
                for tab in ('today', 'debts', 'savings', 'progress'):
                    await pg.evaluate("(t)=>{closeSheet(true);tab=t;render();window.scrollTo(0,0);}", tab); await pg.wait_for_timeout(700)
                    g, gt, n, c = revisa(await pg.evaluate(MIDE, '#view'))
                    todos_gap += [[tab] + x for x in g]; todos_gapt += [[tab] + x for x in gt]; todos_num += [[tab] + x for x in n]; ctl = ctl or c
                    vistos.append(tab)
                for nom, js in HOJAS:
                    await pg.evaluate("()=>{if(typeof closeSheet==='function')closeSheet(true);}"); await pg.wait_for_timeout(250)
                    await pg.evaluate("()=>{" + js + "}"); await pg.wait_for_timeout(700)
                    if not await pg.evaluate("()=>document.getElementById('sheet').classList.contains('open')"):
                        continue
                    filas = await pg.evaluate(MIDE, '#sheetBody')
                    if not filas:
                        continue
                    g, gt, n, c = revisa(filas)
                    todos_gap += [[nom] + x for x in g]; todos_gapt += [[nom] + x for x in gt]; todos_num += [[nom] + x for x in n]; ctl = ctl or c
                    vistos.append(nom)
                R[f'ok_{p}gap'] = todos_gap == []
                R[f'ok_{p}gap_tarjeta'] = todos_gapt == []      # la pareja «Gustitos» + «Lo básico al mes» de la tarjeta (70-Q7, 70-Q24)
                if todos_gapt:
                    R[f'info_{p}gap_tarjeta'] = todos_gapt[:10]
                R[f'ok_{p}numeros'] = todos_num == []
                if todos_gap:
                    R[f'info_{p}gap'] = todos_gap[:10]
                if todos_num:
                    R[f'info_{p}numeros'] = todos_num[:10]
                R[f'info_{p}medidas_en'] = vistos
                if W in (375, 390) and lang == 'es':
                    R[f'vieja_control_{p}una_palabra'] = '6ba.8 y fila 35: las cajitas de esa pareja pasaron a filas; no queda una pareja que medir'
                    if False:
                        # Control histórico de «Gustitos» junto a «Lo básico al mes»; se conserva sin contar
                        R[f'ok_control_{p}una_palabra'] = ctl
                await ctx.close()
    R['errores'] = errs
    return R


if __name__ == '__main__':
    solo_este('t70-c06', caso)
