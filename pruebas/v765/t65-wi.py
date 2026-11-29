"""t65-wi · spec 6n.11 (6m.2 c; Q18; 17b; LENGUAJE 18) con la A de 65-P2 y 65-P3 (Wilmer, 20 oct, 01:56:57Z): ¿Y si…? con cajitas (tabla T5).

Cada fila de T5 en ES y EN: la línea de arriba, las cajitas (rótulo → número, y la bajada donde T5 la pone) y lo de abajo, en ese orden:
  - pago extra que no termina ninguna deuda: «Va a {name}.»; «Terminás antes» → los meses (solo si son más de 0; «1 mes» con 1);
    «Menos intereses» → lo que baja, o «Más intereses» → el número sin signo cuando los intereses suben (8e.8); sin cajita de intereses
    cuando el número redondeado da ₡0 (tasa 0); si los meses son 0, abajo «El mes en que terminás todo no cambia.»;
  - solo compras a cuotas: sin línea y sin cajita de intereses;
  - termina una o varias, con o sin sobrante: «{name} queda pagada.», «Quedan pagadas {names}.», y las dos frases unidas en una clave
    (wi_c_paid1_next, wi_c_paidn_next); abajo, además, la instrucción wi_extra_how (la misma de la v7.64);
  - termina todas: «Quedan pagadas todas tus deudas.» o wi_c_all_fund, sin cajitas, y wi_extra_how;
  - Me entra más: «Más al mes», «Va al plan», «Para vos» y «Terminás antes» (solo si son más de 0 meses; si no, «El mes en que terminás todo no cambia.»);
  - gasto sorpresa que el ahorro cubre: «Tu ahorro lo cubre entero. El plan no se mueve.», «Te quedan», «Alcanzan para» con «de lo básico»;
  - gasto sorpresa a medias: «Tu ahorro cubre», «Sale de tus pagos», «Terminás después» (solo si son más de 0 meses);
  - sin ingreso, con ahorro: «Tu ahorro cubre» con «lo básico y tus pagos», y abajo wi_job_t.
Los nombres van con esc() y en <strong>.

Los números: R5 pide que cada cajita muestre el mismo número que hoy dice la frase (6n.11 d: ninguna cuenta nueva). Por eso salen de las
frases de la v7.64 (wi_v764.json: el estado, el monto y lo que la v7.64 dibujó en #wRes, en ES y EN, sacado con GENERAR=1 contra la v7.64).
No es un modelo aparte: que esos números sean ciertos lo prueban las pruebas de la v7.61 (ysi_azar, mathcheck) y la revisión R5 en xhigh.
Los textos se copian del spec (tablas T2 y T3), no de la app.

Presentación V8 (6v8.1 fila 33): la prueba lee `.ys-res`, no las cajitas viejas escondidas. La cajita «Terminás antes/después»,
o la primera si no sale, es la respuesta grande; las demás son filas con rótulo a la izquierda y número a la derecha. A 320, 390 y 440,
la grande y las filas tienen el mismo ancho, ninguna se sale de la pantalla y los números no se cortan; la grande queda arriba y las filas
van una por renglón. Con una sola cifra, la grande ocupa todo el ancho de `.ys-res`.
Control: la v7.64 dibuja una frase con los mismos números (el fixture se lee bien) y la hoja abre con el monto.
Con la v7.64 falla: no hay cajitas. Las cifras esperadas no cambiaron con la presentación V8.
Mutantes: «Menos intereses» con el número de un caso que sube; «Terminás antes · 0 meses»; «Menos intereses ₡0» con solo compras a cuotas;
`k6/t65_wi_mutante.py` cambia una cifra de la respuesta grande en `va_meses` y esta prueba tiene que fallar.
(«1 meses» no se puede armar en la app: plural() de t() lo cambia a «1 mes» desde la v7.50; la prueba igual lo busca.)

Uso: python3 v765/t65-wi.py [app]  ·  GENERAR=1 python3 v765/t65-wi.py ruta/a/la/v764  (rehace wi_v764.json; solo con la v7.64)
"""
import html as H, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, esperar  # noqa: E402
from _v764 import con_estado  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.join(AQUI, 'wi_v764.json')

# job_t: desde 6v8.76 (Wil 24 nov 19:00:47Z, «Los tres cambios») dice «quien te prestó» / «whoever lent you the money» en vez de «el banco»
TX = {'es': dict(goes='Va a {name}.', paid1='{name} queda en cero.', paidn='Quedan en cero {names}.', all='Quedan pagadas todas tus deudas.',
                 c_paid1_next='{name} queda en cero. Los otros {rest} van a {next}.', c_paidn_next='Quedan en cero {names}. Los otros {rest} van a {next}.',
                 c_all_fund='Quedan pagadas todas tus deudas. Los otros {rest} son tuyos: ponelos en tu ahorro.',
                 sooner='Terminás antes', int='Menos intereses', more_int='Más intereses', same='El mes en que terminás todo no cambia.',
                 more='Más al mes', plan='Va al plan', yours='Para vos', cover='Tu ahorro cubre', rest='Sale de tus pagos', later='Terminás después',
                 left='Te quedan', lasts='Alcanzan para', of_ess='de lo básico', cover_t='Tu ahorro lo cubre entero. El plan no se mueve.',
                 job_sub='lo básico y tus pagos',
                 job_t='Pagás solo lo básico y tus pagos, sin nada de más. Hablá con quien te prestó antes de fallar un pago: casi siempre quedan más opciones.',
                 how='Anotalo en Hoy, en «Anotar un pago extra», una vez por deuda: {parts}.',
                 m1='1 mes', mn='{n} meses', ess=r'\((.+?) de lo básico\)'),
      'en': dict(goes='It goes to {name}.', paid1='{name} gets paid off.', paidn='{names} get paid off.', all='All your debts get paid off.',
                 c_paid1_next='{name} gets paid off. The other {rest} goes to {next}.', c_paidn_next='{names} get paid off. The other {rest} goes to {next}.',
                 c_all_fund='All your debts get paid off. The other {rest} is yours: put it in your savings.',
                 sooner='You finish sooner', int='Less interest', more_int='More interest', same='The month you finish everything stays the same.',
                 more='More a month', plan='Goes to the plan', yours='For you', cover='Your savings cover', rest='Comes out of your payments', later='You finish later',
                 left='You have left', lasts='Enough for', of_ess='of essentials', cover_t='Your savings cover it all. The plan does not move.',
                 job_sub='essentials and your payments',
                 job_t='You pay only essentials and your payments, nothing extra. Talk to whoever lent you the money before you miss a payment: there are almost always more options.',
                 how='Log it on Today, in “Log an extra payment”, once per debt: {parts}.',
                 m1='1 month', mn='{n} months', ess=r'\((.+?) of essentials\)')}
NOMBRES = ['Visa Roja', 'Banco Azul', 'Moto Verde', 'Tienda']
ESC = 'Mamá <b>&</b>'      # un nombre que esc() tiene que dejar como texto

SPY = "()=>{if(window.__spy)return;window.__spy=1;const t0=t;window.__k=[];t=function(k,v){__k.push(k);return t0(k,v)};}"
ABRIR = """([k,v])=>{closeSheet(true);if(window.__k)__k.length=0;shWhatIf(k);if(window.__k&&v!==null)__k.length=0;const i=document.getElementById('wAmt');
  if(i&&v!==null){i.value=String(v);i.dispatchEvent(new Event('input',{bubbles:true}));}return !!document.getElementById('wRes')}"""
NEED = "(n)=>{const pl={};monthPayments().forEach(x=>{pl[x.d.id]=x;});const a=wiOrder().filter(i=>liveName(S.debts[i])).map(i=>wiNeed(S.debts[i],pl)).filter(x=>x>0);return (n==='all'?a:a.slice(0,+n)).reduce((s,x)=>s+x,0)}"
LEER = r"""()=>{const R=document.getElementById('wRes');if(!R)return null;const n=x=>(x||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const box=(c,u=c.querySelector('.num'),e=c.querySelector('.eyebrow'),s=c.querySelector('.sub'),et)=>{const r=c.getBoundingClientRect();return {eb:n(et===undefined?(e||{}).textContent:et),num:n((u||{}).textContent),sub:n((s||{}).textContent),
    l:r.left,r:r.right,t:r.top,b:r.bottom,w:r.width,corta:u?u.scrollWidth>u.clientWidth+1:null}};
  const leerRespuesta=Y=>{const out=[],g=Y.querySelector('.ys-g');if(g)out.push(box(g,g.querySelector('.ys-n'),g.querySelector('.eyebrow'),g.querySelector('.ys-s')));
    for(const r of Y.querySelectorAll('.ys-f .runway')){const sp=r.querySelector('span'),sub=sp?sp.querySelector('.mx-sub'):null,et=sp?[...sp.childNodes].filter(x=>x!==sub).map(x=>x.textContent).join(''):'';out.push(box(r,r.querySelector('strong'),null,sub,et));}return out};
  const respuesta=R.querySelector('.ys-res'),seq=[];for(const e of R.children){const Y=e.classList.contains('ys-res')?e:e.querySelector('.ys-res');if(Y)seq.push({caj:leerRespuesta(Y)});
    else if(!respuesta&&(e.querySelector('.cajita')||e.classList.contains('cajita')))seq.push({caj:(e.classList.contains('cajita')?[e]:[...e.querySelectorAll('.cajita')]).map(c=>box(c))});
    else if(!e.querySelector('.cajita')&&n(e.textContent))seq.push({p:n(e.textContent),strong:[...e.querySelectorAll('strong')].map(s=>n(s.textContent))});}
  /* texto suelto (sin etiqueta) directo en #wRes, como la frase de la v7.64 */
  const suelto=n([...R.childNodes].filter(x=>x.nodeType===3||(x.nodeType===1&&x.tagName==='STRONG')).map(x=>x.textContent).join(''));
  const cs=getComputedStyle(R),ys=respuesta?getComputedStyle(respuesta):null;return {seq,suelto,texto:n(R.textContent),html:R.innerHTML,b:R.querySelectorAll('b').length,ancho:innerWidth,wres_w:R.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight),res_w:respuesta?respuesta.clientWidth-parseFloat(ys.paddingLeft)-parseFloat(ys.paddingRight):null}}"""


def strongs(h):
    return [H.unescape(re.sub(r'<[^>]+>', '', x)) for x in re.findall(r'<strong>(.*?)</strong>', h)]


def entero(x):
    return int(re.match(r'\d+', x).group())


def fin(keys):
    l = [k for k in keys if k not in ('wi_months', 'wi_part', 'wi_extra_how', 'month_one') and not k.startswith('wi_extra_gain')]
    return l[-1] if l else 'gain:' + '|'.join(k for k in keys if k.startswith('wi_extra_gain'))


def esperado(c, lang):
    """De la frase de la v7.64 (sus números) a lo que T5 pide: [línea?, cajitas, abajo…] como secuencia de textos."""
    T = TX[lang]; h = c['html_' + lang]; keys = c['keys_' + lang]; F = fin(keys)
    cuerpo, _, resto = h.partition('<p class="hint"'); s = strongs(cuerpo)
    # la instrucción: el texto nuevo de 65-P3 (T2) con las partes que dice la v7.64 («₡a a X y ₡b a Y»)
    how = H.unescape(re.sub(r'<[^>]+>', '', '<p class="hint"' + resto)).strip() if resto else None
    if how:
        how = T['how'].format(parts=re.search(r'(?:una vez por deuda|once per debt): (.*)\.$', how).group(1))
    mo = lambda n: T['m1'] if n == 1 else T['mn'].format(n=n)
    linea, caj, abajo = None, [], []
    def extra(dm, di, mas, cuo):
        if dm > 0:
            caj.append((T['sooner'], mo(dm), ''))
        if not cuo and re.sub(r'[^\d]', '', di).strip('0') != '':
            caj.append((T['more_int'] if mas else T['int'], di, ''))
        if dm <= 0:
            abajo.append(T['same'])
    mas = F.endswith('_more') or any(k.endswith('_more') for k in keys if k.startswith('wi_extra_gain'))
    if F in ('wi_extra_r', 'wi_extra_r_more'):
        name, m, di = s; linea = T['goes'].format(name=name); extra(entero(m), di, mas, False)
    elif F in ('wi_extra_none', 'wi_extra_none_more'):
        name, di = s; linea = T['goes'].format(name=name); extra(0, di, mas, False)
    elif F.startswith('gain:'):
        if len(s) == 2: extra(entero(s[0]), s[1], mas, True)
        else: extra(0, s[0], mas, True)
    elif F in ('wi_extra_paid1', 'wi_extra_paidn'):
        nm = s[1]; linea = T['paid1' if F == 'wi_extra_paid1' else 'paidn'].format(name=nm, names=nm)
        if len(s) == 4: extra(entero(s[2]), s[3], mas, False)
        else: extra(0, s[2], mas, False)
    elif F.startswith('wi_extra_spill'):
        nm, rest, nx = s[1], s[2], s[3]; linea = T['c_paidn_next' if F.startswith('wi_extra_spill_n') else 'c_paid1_next'].format(name=nm, names=nm, rest=rest, next=nx)
        if len(s) == 6: extra(entero(s[4]), s[5], mas, False)
        else: extra(0, s[4], mas, False)
    elif F == 'wi_extra_all':
        linea = T['c_all_fund'].format(rest=s[1])
    elif F == 'wi_extra_all_exact':
        linea = T['all']
    elif F == 'wi_raise_r':
        amt, half, m = s; n = entero(m)
        caj += [(T['more'], amt, ''), (T['plan'], half, ''), (T['yours'], half, '')] + ([(T['sooner'], mo(n), '')] if n > 0 else [])
        if n <= 0: abajo.append(T['same'])
    elif F == 'wi_surprise_cover':
        left = s[0]; meses = re.search(T['ess'], H.unescape(re.sub(r'<[^>]+>', '', cuerpo))).group(1)
        linea = T['cover_t']; caj += [(T['left'], left, ''), (T['lasts'], meses, T['of_ess'])]
    elif F == 'wi_surprise_part':
        cov, rest, m = s; caj += [(T['cover'], cov, ''), (T['rest'], rest, ''), (T['later'], mo(entero(m)), '')]
    elif F == 'wi_surprise_same':
        cov, rest = s; caj += [(T['cover'], cov, ''), (T['rest'], rest, '')]; abajo.append(T['same'])
    elif F == 'wi_job_r':
        caj.append((T['cover'], s[0], T['job_sub'])); abajo.append(T['job_t'])
    else:
        raise ValueError('caso sin fila en T5: ' + F)
    if how:
        abajo.append(how)
    if caj:
        principal = next((i for i, b in enumerate(caj) if b[0] in (T['sooner'], T['later'])), 0)
        caj = [caj[principal]] + caj[:principal] + caj[principal + 1:]
    seq = ([('p', linea)] if linea else []) + ([('caj', caj)] if caj else []) + [('p', a) for a in abajo]
    return seq, F


async def generar(nueva):
    """Solo con la v7.64: abre cada caso en ES y EN, guarda lo que dibujó #wRes y qué claves usó."""
    fx = json.load(open(FIX, encoding='utf-8'))
    for nom, c in fx['casos'].items():
        for lang in ('es', 'en'):
            est = dict(c['est'], lang=lang)
            ctx, pg, errs = await nueva(390, 844, est=est)
            await pg.evaluate(SPY)
            v = c['v']
            if isinstance(v, str) and v.startswith('need:'):
                v = await pg.evaluate(NEED, v[5:]); c['v'] = v
            await pg.evaluate(ABRIR, [c['k'], v if c['k'] != 'job' else None]); await esperar(pg, 250)
            c['html_' + lang] = await pg.evaluate("()=>document.getElementById('wRes').innerHTML")
            c['keys_' + lang] = await pg.evaluate("()=>window.__k.slice()")
            assert not errs, errs
            await ctx.close()
    fx['generado'] = 'con la v7.64 (' + os.path.abspath(sys.argv[1]) + ')'
    json.dump(fx, open(FIX, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return {'casos': len(fx['casos'])}


def iguales(a, b):
    return abs(a - b) < 1


async def caso(nueva):
    fx = json.load(open(FIX, encoding='utf-8'))
    R = {}
    for lang in ('es', 'en'):
        for nom, c in fx['casos'].items():
            seq, F = esperado(c, lang)
            R[f'info_{lang}_{nom}_v764'] = {'fin': F, 'frase': re.sub(r'<[^>]+>', '', c['html_' + lang]), 'esperado': seq}
            for W, Hh in ((320, 568), (390, 844), (440, 956)):
                kk = f'{lang}_{nom}_{W}'
                ctx, pg, errs = await nueva(W, Hh, est=dict(c['est'], lang=lang))
                ok = await pg.evaluate(ABRIR, [c['k'], c['v'] if c['k'] != 'job' else None]); await esperar(pg, 300)
                x = await pg.evaluate(LEER)
                R[f'ok_control_{kk}_hoja_abierta'] = bool(ok and x)
                if not x:
                    await ctx.close(); continue
                got = []
                for e in x['seq']:
                    got.append(('caj', [(b['eb'], b['num'], b['sub']) for b in e['caj']]) if 'caj' in e else ('p', e['p']))
                if W == 390:
                    R[f'info_{kk}'] = {'seq': got, 'suelto': x['suelto']}
                R[f'ok_{kk}_linea_cajitas_y_abajo_como_T5'] = got == [(a, b) for a, b in seq] and not x['suelto']
                R[f'ok_{kk}_sin_1_meses_ni_0_meses'] = not re.search(r'(^|[^\d.,])(1 meses|1 months|0 meses|0 months)', x['texto'])
                R[f'ok_{kk}_nombres_como_texto'] = x['b'] == 0
                if seq and seq[0][0] == 'p' and nom.startswith(('va_', 'paga', 'pagan', 'tasa')):
                    p0 = x['seq'][0] if x['seq'] and 'p' in x['seq'][0] else {'strong': []}
                    nombres = [d['name'] for d in c['est']['debts'] if d['name'] in seq[0][1]]
                    R[f'ok_{kk}_nombres_en_strong'] = bool(nombres) and all(any(nm in s_ for s_ in p0['strong']) for nm in nombres)
                cajs = [b for e in x['seq'] if 'caj' in e for b in e['caj']]
                if cajs:
                    R[f'ok_{kk}_cajitas_del_mismo_ancho'] = all(iguales(b['w'], cajs[0]['w']) for b in cajs)
                    R[f'ok_{kk}_cajitas_dentro_de_la_pantalla'] = all(b['l'] >= -.5 and b['r'] <= x['ancho'] + .5 for b in cajs)
                    R[f'ok_{kk}_numeros_sin_cortar'] = all(b['corta'] is False for b in cajs)
                    if len(cajs) == 1:   # fila 33: la respuesta grande ocupa el ancho de .ys-res
                        ancho_res = x['res_w'] if x['res_w'] is not None else x['wres_w']
                        R[f'ok_{kk}_una_sola_a_todo_el_ancho'] = iguales(cajs[0]['w'], ancho_res)
                    if W < 360:
                        R[f'ok_{kk}_en_columna_debajo_de_360'] = all(cajs[i]['t'] >= cajs[i - 1]['b'] - .5 for i in range(1, len(cajs)))
                    elif len(cajs) >= 2:
                        fila = all(cajs[i]['t'] >= cajs[i - 1]['b'] - .5 and iguales(cajs[i]['l'], cajs[0]['l']) for i in range(1, len(cajs)))
                        R[f'ok_{kk}_grande_arriba_y_una_fila_por_renglon'] = fila
                R[f'errores_{kk}'] = errs; await ctx.close()
    # la tabla entera: cada fila de T5 tiene al menos un caso
    filas = {esperado(c, 'es')[1] for c in fx['casos'].values()}
    R['info_filas'] = sorted(filas)
    R['ok_control_todas_las_filas_de_T5'] = {'wi_extra_r', 'wi_extra_none', 'gain:wi_extra_gain', 'gain:wi_extra_gain_same', 'wi_extra_paid1', 'wi_extra_paidn',
                                             'wi_extra_spill', 'wi_extra_spill_n', 'wi_extra_all', 'wi_extra_all_exact', 'wi_raise_r', 'wi_surprise_cover',
                                             'wi_surprise_part', 'wi_surprise_same', 'wi_job_r'} <= filas and any(f.endswith('_more') for f in filas)
    return R


if __name__ == '__main__':
    solo_este('t65-wi', generar if os.environ.get('GENERAR') else caso)
