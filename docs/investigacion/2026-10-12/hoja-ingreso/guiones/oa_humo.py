#!/usr/bin/env python3
# Prueba de humo de la navegable (ESTADO §7b, 9 oct: «toda maqueta pasa una prueba de humo que abre todas las hojas y pantallas, no solo las cambiadas»).
# Sirve la navegable envuelta como la sirve el visor (servir() y pagina() de O/pub/comun.py, reloj fijo 2026-10-05 15:00) y, con el ejemplo base cargado:
#   nivel 1 · en Hoy, Deudas, Tu plata, Progreso y la página de Ajustes toca cada botón con data-action que se ve (las pestañas también);
#   nivel 2 · en lo que se abrió (la hoja, o la pantalla si cambió, como Armá tu plan o una pantalla de Ajustes) toca cada botón con data-action que se ve;
#   bienvenida · con datos borrados, toca cada botón de la primera pantalla (nivel 1).
# Antes de cada toque vuelve al mismo punto (cierra hojas y confirmaciones, sale de Armá tu plan, carga otra vez el ejemplo base) y repite el camino.
# Falla con cualquier error de página o de consola y con «undefined», «NaN», «[object Object]» o un {marcador} sin llenar visible (en el texto o en un campo).
# No toca botones de la confirmación (no borra ni carga nada de verdad), ni la barra ni el panel de la maqueta.
# Uso: PUBG=…/maq-O-pub-guiones python3 oa_humo.py [--romper] [--rapido]   (LANGS=es,en  TEMAS=light,dark  ANCHO=390  MOTOR=chromium|webkit)
#   --bienvenida: solo la bienvenida (cada botón de la primera pantalla y el recorrido hasta la pregunta del salario, donde se lee la nota de la quincena).
#   --romper: ¿Y si…? revienta (shWhatIf lanza un error, el error del 9 oct), la cajita «Salario escolar» de la hoja A dice «undefined» y la nota de la quincena
#   en inglés vuelve a «every two weeks»: tiene que fallar.
import os, sys, json, time
sys.path.insert(0, os.environ['PUBG'])
from comun import *   # servir(), pagina(), PUB, CHROME
ROMPER = '--romper' in sys.argv; RAPIDO = '--rapido' in sys.argv; SOLO_BIEN = '--bienvenida' in sys.argv; NOTAS3 = []
LANGS = os.environ.get('LANGS', 'es,en').split(','); TEMAS = os.environ.get('TEMAS', 'light').split(','); W = int(os.environ.get('ANCHO', '390')); MOTOR = os.environ.get('MOTOR', 'chromium')
SABOTAJE = "shWhatIf=function(){throw new Error('sabotaje: ¿Y si…? revienta')};const _iv=ingV;ingV=k=>k==='esc'?undefined:_iv(k);"
BOTONES = """(donde)=>{const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'&&!e.closest('[hidden]')};
 const sh=document.getElementById('sheet'),abierta=sh.classList.contains('open');const raiz=donde==='hoja'?sh:document;
 return [...raiz.querySelectorAll('[data-action]')].filter(e=>vis(e)&&!e.closest('#mqBar,#mqPanel,#mqVeil,#confirm')&&(donde==='hoja'||!e.closest('#sheet'))).map((e,i)=>({i,a:e.dataset.action,d:JSON.stringify(e.dataset),t:(e.innerText||e.getAttribute('aria-label')||'').replace(/\\s+/g,' ').trim().slice(0,36)}))}"""
TOCAR = """([donde,i])=>{const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'&&!e.closest('[hidden]')};
 const sh=document.getElementById('sheet');const raiz=donde==='hoja'?sh:document;
 const L=[...raiz.querySelectorAll('[data-action]')].filter(e=>vis(e)&&!e.closest('#mqBar,#mqPanel,#mqVeil,#confirm')&&(donde==='hoja'||!e.closest('#sheet')));if(!L[i])return 'no está';L[i].click();return 'ok'}"""
ESTADO = "()=>({hoja:document.getElementById('sheet').classList.contains('open'),h3:((document.querySelector('#sheet.open h3')||{}).textContent||''),vista:(document.getElementById('view').innerText||'').replace(/\\s+/g,' ').slice(0,160),conf:document.getElementById('confirm').classList.contains('open')})"
RARO = r"""()=>{const quita=new Set([...document.querySelectorAll('#mqBar,#mqPanel')]);let t=document.body.innerText;for(const q of quita)t=t.split(q.innerText).join(' ');
 const v=[...document.querySelectorAll('input,textarea')].filter(i=>!i.closest('#mqPanel')).map(i=>i.value).join(' ');const m=(t+' '+v).match(/undefined|NaN|\[object Object\]|\{[a-z_]+\}/g);return m?[...new Set(m)]:[]}"""
def reset_js(lang, tema, lugar):
    ir = {'ajustes': "tab='today';render();shSettings();"}.get(lugar, f"tab='{lugar}';render();")
    return ("()=>{try{if(document.getElementById('confirm').classList.contains('open'))document.getElementById('confirmNo').click()}catch(e){}"
            "try{if(tourI>=0)endTour()}catch(e){}try{closeSheet(true)}catch(e){}setScr=null;wiz=null;"
            f"loadDemo('base');S.lang='{lang}';S.theme='{tema}';S.name='Wilmer';S.toured=true;S.tips={{debts:1,progress:1,money:1}};save();applyTheme();{ir}window.scrollTo(0,0)}}")
FALLAS = []; CUENTA = {'toques': 0, 'hojas': set(), 'pantallas': set()}
def mira(pg, camino, n0):
    raro = pg.evaluate(RARO); err = pg.errs[n0:]
    if err or raro: FALLAS.append({'camino': camino, 'errores': err[:3], 'visible': raro})
def humo(b, url, lang, tema):
    ctx, pg = pagina(b, url, W, 844, tema, webkit=MOTOR == 'webkit')
    pg.add_style_tag(content='.toast{display:none!important}')
    if ROMPER: pg.evaluate(SABOTAJE)
    # bienvenida: datos borrados, cada botón de la primera pantalla
    pg.evaluate("()=>{try{localStorage.clear()}catch(e){}}"); pg.reload(); pg.wait_for_timeout(1500)
    if ROMPER: pg.evaluate(SABOTAJE)
    bien = pg.evaluate(BOTONES, 'todo')
    for x in bien:
        pg.evaluate("()=>{try{localStorage.clear()}catch(e){}}"); pg.reload(); pg.wait_for_timeout(1200)
        if ROMPER: pg.evaluate(SABOTAJE)
        n0 = len(pg.errs); pg.evaluate(TOCAR, ['todo', x['i']]); pg.wait_for_timeout(600); CUENTA['toques'] += 1
        mira(pg, f'{lang}/{tema} bienvenida › {x["a"]} «{x["t"]}»', n0)
    # bienvenida tocada de verdad hasta la pregunta del salario (paso 4): Empezar, Saltar el nombre, deuda y pago; ahí se lee la nota de la quincena
    pg.evaluate("()=>{try{localStorage.clear()}catch(e){}}"); pg.reload(); pg.wait_for_timeout(1200)
    if ROMPER: pg.evaluate(SABOTAJE)
    if ROMPER: pg.evaluate("I18N.en.px_ob_h3note='Paid every two weeks: add both. If it changes, use a slow month.'")   # sabotaje: la frase vieja en la bienvenida
    n0 = len(pg.errs); pg.evaluate(f"S.lang='{lang}';S.theme='{tema}';render()"); pg.wait_for_timeout(400)
    for paso, valor in (('onb-next', None), ('onb-skip', None), ('onb-next', '500000'), ('onb-next', '50000')):
        if valor: pg.fill('#onbIn', valor)
        pg.click(f'[data-action={paso}]'); pg.wait_for_timeout(700); CUENTA['toques'] += 1
    nota = pg.evaluate("(document.querySelector('.onb-note3')||{}).textContent||null"); NOTAS3.append({lang: nota})
    mira(pg, f'{lang}/{tema} bienvenida › Empezar › Saltar › deuda › pago › salario', n0)
    if nota is None or 'every two weeks' in nota: FALLAS.append({'camino': f'{lang}/{tema} bienvenida, pregunta del salario', 'visible': [f'nota de la quincena: {nota!r}']})
    if SOLO_BIEN: ctx.close(); return
    pg.evaluate("()=>{loadDemo('base');save()}"); pg.reload(); pg.wait_for_timeout(1500)
    if ROMPER: pg.evaluate(SABOTAJE)
    for lugar in ('today', 'debts', 'savings', 'progress', 'ajustes'):
        R = reset_js(lang, tema, lugar)
        pg.evaluate(R); pg.wait_for_timeout(700); e0 = pg.evaluate(ESTADO)
        n0 = len(pg.errs); mira(pg, f'{lang}/{tema} {lugar}', n0)
        uno = pg.evaluate(BOTONES, 'todo')
        if RAPIDO: uno = uno[:6]
        for x in uno:
            pg.evaluate(R); pg.wait_for_timeout(350); n0 = len(pg.errs)
            pg.evaluate(TOCAR, ['todo', x['i']]); pg.wait_for_timeout(650); CUENTA['toques'] += 1
            camino = f'{lang}/{tema} {lugar} › {x["a"]} «{x["t"]}»'; mira(pg, camino, n0)
            e1 = pg.evaluate(ESTADO)
            if e1['conf']: continue   # una confirmación: no se toca (no se borra ni se carga nada)
            if e1['hoja']: donde = 'hoja'; CUENTA['hojas'].add(e1['h3'])
            elif e1['vista'] != e0['vista']: donde = 'todo'; CUENTA['pantallas'].add(e1['vista'][:40])
            else: continue
            dos = pg.evaluate(BOTONES, donde)
            if RAPIDO: dos = dos[:3]
            for y in dos:
                pg.evaluate(R); pg.wait_for_timeout(300)
                if pg.evaluate(TOCAR, ['todo', x['i']]) != 'ok': FALLAS.append({'camino': camino, 'visible': ['no se pudo repetir el camino']}); break
                pg.wait_for_timeout(550); n0 = len(pg.errs)
                r = pg.evaluate(TOCAR, [donde, y['i']]); pg.wait_for_timeout(600); CUENTA['toques'] += 1
                if r != 'ok': continue
                mira(pg, f'{camino} › {y["a"]} «{y["t"]}»', n0)
                e2 = pg.evaluate(ESTADO)
                if e2['hoja']: CUENTA['hojas'].add(e2['h3'])
    ctx.close()
t0 = time.time()
srv, url = servir()
with sync_playwright() as p:
    b = p.webkit.launch() if MOTOR == 'webkit' else p.chromium.launch(executable_path=CHROME)
    for lang in LANGS:
        for tema in TEMAS: humo(b, url, lang, tema)
    b.close()
srv.shutdown()
print(json.dumps({'motor': MOTOR, 'ancho': W, 'toques': CUENTA['toques'], 'hojas_distintas': len(CUENTA['hojas']), 'hojas': sorted(CUENTA['hojas']), 'pantallas_distintas': len(CUENTA['pantallas']),
                  'nota_quincena': NOTAS3, 'fallas': len(FALLAS), 'primeras': FALLAS[:12], 'segundos': round(time.time() - t0)}, ensure_ascii=False, indent=1))
print('RESULTADO:', ('fallas: %d' % len(FALLAS)) if FALLAS else 'sin errores de página ni «undefined» visible', '(modo --romper)' if ROMPER else '')
sys.exit(1 if FALLAS else 0)
