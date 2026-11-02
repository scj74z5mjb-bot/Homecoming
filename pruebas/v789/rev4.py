"""v789/rev4.py · spec 6ac (revisión 4 de la fila de emojis de la hoja «Color y emoji de {grupo}»): una prueba por hallazgo.

La escribió un agente que NO hizo los arreglos (regla 12). Cada caso falla con 368f711c (antes de los cuatro arreglos) y pasa con 13c6ab6a.
Uso:  cd pruebas && CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v789/rev4.py ../app      (SOLO=h_a corre uno)
Imprime una línea JSON por caso con ok_* por comprobación (los ok_control_* pasan en las dos versiones) y termina con assert.

  h_a  6ac.2 «hasta 32 unidades de largo»: un emoji de 17 a 32 unidades UTF-16 (👨🏽‍👩🏽‍👧🏽‍👦🏽 y 🧑🏻‍🧑🏻‍🧒🏻‍🧒🏻, 19 cada uno) escrito
       en «Otro emoji» de una vez (keyboard.insert_text: lo que hace el teclado de emojis del teléfono o «Pegar»; respeta maxlength como una
       persona) y pegado con Ctrl+V desde el portapapeles: queda escogido (bgCSel, la fila con él en el centro, la muestra), sin sacudida, y
       «Listo» › «Guardar» lo deja en localStorage. A 320 y 440 px. Control: 👨‍👩‍👧‍👦 (11 unidades) entra en las dos versiones.
  h_b  6ac «Con el teclado ... las flechas izquierda y derecha mueven el escogido», con movimiento normal: después de cada flecha la fila
       se MUEVE (scrollLeft cambia) y el botón escogido queda a 2 px o menos del centro de la fila (medido en la pantalla), con el foco en él;
       también con tres flechas seguidas rápido. A 320 y 440 px. Control: lo mismo con «reducir movimiento» (pasa en las dos).
  h_c  tocar (dedo) el emoji que ya está en el centro y después desplazar la fila por programa (scrollLeft, sin dedo, como lo haría un
       lector de pantalla o el imán al cambiar el ancho): el escogido sigue al centro (bgCSel, aria-pressed y la muestra). Se lee también el
       r.__to de la fila (info). A 320 y 440 px. Controles: tocar un vecino y esperar a que llegue, o tocar el del centro con «reducir
       movimiento», y después el mismo desplazamiento: sigue al centro en las dos versiones.
  h_e  la cadena del RegExp de BG_EMO_RX no lleva U+FE0F, U+20E3 ni U+200D literales (ni otro carácter invisible): se mira el archivo y
       BG_EMO_RX.source en Chromium. El comportamiento es el mismo que el de 368f711c (sacado con git show del repo): bgEmoOk de la app
       contra la regla de 368f711c construida en la misma página, en ~70 000 cadenas (todas las de 1 a 3 piezas de un grupo de 35, más
       20 000 al azar de 4 a 7, semilla fija). Controles: regla.cjs pasa (node) y los emojis de iOS 17–18 se aceptan en Chromium.

EL RELOJ FIJO (léase antes de cambiar un caso): _e789.abrir fija el reloj (clock.set_fixed_time), así que Date.now() no avanza. La fila
guarda r.__ptr = Date.now() en cada pointerdown/touchstart/wheel, y el focusin ignora el foco si Date.now() − r.__ptr < 600 ms. Con el
reloj fijo esa resta queda en 0 para siempre después del primer toque: un caso que toca y DESPUÉS enfoca no vería nunca el focusin. Por eso
h_b no toca la fila con el dedo nunca (el foco entra con .focus() de DOM sobre el que ya está en el centro, y después solo teclas), y h_c,
que sí toca, no depende del foco después del toque (solo del evento scroll). h_a toca «Otro emoji», que está fuera de la fila.
No comprobado en iPhone: el teclado de emojis de iOS, el pegado de Safari ni el deslizamiento con imán de WebKit; todo es Chromium.
"""
import asyncio, json, os, random, subprocess, sys, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _e789 import (abrir, abrir_split, abrir_color, est, grp_con, fila, idx, listo, guardar, grp_guardado, ok, correr, F, FUENTE)  # noqa: E402
from _comun import esperar  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..', '..'))
VIEJA = '368f711c'
ANCHOS = [(320, 568), (440, 956)]
FAMILIA_TONOS = '\U0001F468\U0001F3FD‍\U0001F469\U0001F3FD‍\U0001F467\U0001F3FD‍\U0001F466\U0001F3FD'   # 👨🏽‍👩🏽‍👧🏽‍👦🏽
FAMILIA_TONOS2 = '\U0001F9D1\U0001F3FB‍\U0001F9D1\U0001F3FB‍\U0001F9D2\U0001F3FB‍\U0001F9D2\U0001F3FB'  # 🧑🏻‍🧑🏻‍🧒🏻‍🧒🏻
FAMILIA = '\U0001F468‍\U0001F469‍\U0001F467‍\U0001F466'                                                 # 👨‍👩‍👧‍👦 (11)


def u16(s):
    return len(s.encode('utf-16-le')) // 2


async def estado(pg):
    """Lo escogido según la app (bgCSel), la muestra, los aria-pressed y lo que se ve en el centro de la fila (medido en la pantalla)."""
    f = await fila(pg)
    a = await pg.evaluate("""()=>{const r=document.querySelector('[data-e789=fila]'),a=document.activeElement;
      return {sel:typeof bgCSel!=='undefined'&&bgCSel?bgCSel.e:null,muestra:(document.getElementById('bgCSm')||{}).textContent||'',
        foco:a&&r&&r.contains(a)?a.textContent.trim():null,to:r?(r.__to===undefined?'undefined':r.__to):'sin fila'}}""")
    return f, a


def centrado(f, i):
    return bool(f.get('ok')) and f['centro'] == i and abs(f['dx']) <= 2 and f['pressed'] == [i]


async def sacudidas(pg):
    return await pg.evaluate("()=>window.__e789sh?window.__e789sh.n:-1")


# ================================================================ h_a
async def h_a(b):
    R = {}
    for W, H in ANCHOS:
        for nombre, emo, modo in (('tonos_teclado', FAMILIA_TONOS, 'insertar'), ('tonos2_teclado', FAMILIA_TONOS2, 'insertar'),
                                  ('tonos_pegado', FAMILIA_TONOS, 'pegar'), ('control_familia', FAMILIA, 'insertar')):
            k = f'{nombre}_{W}'
            ctx, pg, errs = await abrir(b, W, H, est_=est(grp=grp_con({'gustos': '🎉'})), movimiento='no-preference')
            await pg.evaluate("()=>window.__e789.sacudidas()")
            await abrir_split(pg); await abrir_color(pg, 'gustos')
            o = pg.locator('#sheet button').filter(has_text='Otro emoji')
            await o.first.click(); await esperar(pg, 500)
            campo = pg.locator('#sheet').get_by_role('textbox', name='Otro emoji')   # el campo, por su nombre (6ac: aria-label = bg_emo_otro)
            ok(R, f'control_{k}_campo_abierto', await campo.count() == 1 and await campo.first.is_visible())
            await campo.first.focus()
            n0 = await sacudidas(pg)
            if modo == 'pegar':
                await ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin=pg._base)
                await pg.evaluate("t=>navigator.clipboard.writeText(t)", emo)
                await pg.keyboard.press('ControlOrMeta+V')
            else:
                await pg.keyboard.insert_text(emo)
            await esperar(pg, 800)
            n1 = await sacudidas(pg)
            f, a = await estado(pg)
            i = idx(f, emo)
            pre, nm = '', k   # el nombre del control ya empieza con control_
            R[f'info_{nm}_unidades'] = u16(emo)
            ok(R, f'{pre}{nm}_sin_sacudida', n1 == n0, [n0, n1])
            ok(R, f'{pre}{nm}_escogido', a['sel'] == emo, a)
            ok(R, f'{pre}{nm}_en_la_fila_despues_del_interrogacion_y_en_el_centro', i == 1 and centrado(f, 1),
               {'i': i, 'centro': f.get('centro'), 'dx': f.get('dx'), 'pressed': f.get('pressed'), 'fila': [x['t'] for x in f.get('botones') or []][:3]})
            ok(R, f'{pre}{nm}_muestra', F(emo) in F(a['muestra']), a['muestra'])
            await listo(pg)
            ok(R, f'{pre}{nm}_listo_en_el_borrador', await pg.evaluate("e=>!!bgDraft&&bgDraft.find(g=>g.id==='gustos').e===e", emo))
            await guardar(pg)
            G = await grp_guardado(pg)
            ok(R, f'{pre}{nm}_guardado', any(x['id'] == 'gustos' and x['e'] == emo for x in (G['ls'] or [])), G['ls'])
            R[f'errores_{k}'] = errs
            await ctx.close()
    return R


# ================================================================ h_b
async def flecha(pg, tecla, veces=1, entre=0):
    for _ in range(veces):
        await pg.keyboard.press(tecla)
        if entre:
            await pg.wait_for_timeout(entre)
    await esperar(pg, 1100)


async def h_b(b):
    R = {}
    for mov in ('no-preference', 'reduce'):
        pre = '' if mov == 'no-preference' else 'control_reduce_'
        for W, H in ANCHOS:
            ctx, pg, errs = await abrir(b, W, H, est_=est(grp=grp_con({'gustos': '🐶'})), movimiento=mov)
            await abrir_split(pg); await abrir_color(pg, 'gustos')
            f, a = await estado(pg)
            i = idx(f, '🐶')
            ok(R, f'control_{mov}_{W}_abre_con_el_perro_en_el_centro', i is not None and centrado(f, i), {'i': i, 'centro': f.get('centro'), 'dx': f.get('dx')})
            # el foco entra por DOM al que ya está en el centro (sin dedo: ver EL RELOJ FIJO)
            await pg.evaluate("i=>document.querySelector('[data-e789=b'+i+']').focus()", i)
            await esperar(pg, 400)
            pasos = [('ArrowRight', 1, 0, +1), ('ArrowRight', 1, 0, +1), ('ArrowLeft', 1, 0, -1), ('ArrowRight', 3, 90, +3), ('ArrowLeft', 3, 90, -3)]
            esperado = i
            for n, (tecla, veces, entre, d) in enumerate(pasos):
                f0, _ = await estado(pg)
                await flecha(pg, tecla, veces, entre)
                esperado += d
                f, a = await estado(pg)
                L = [x['t'] for x in f['botones']]
                k = f'{pre}{W}_paso{n + 1}_{tecla}{"x3_rapido" if veces > 1 else ""}'
                ok(R, f'{k}_la_fila_se_mueve', f['ok'] and abs(f['scrollLeft'] - f0['scrollLeft']) >= 20,
                   {'antes': f0.get('scrollLeft'), 'despues': f.get('scrollLeft')})
                ok(R, f'{k}_escogido_en_el_centro', centrado(f, esperado),
                   {'esperado': L[esperado], 'en_el_centro': L[f['centro']] if f.get('ok') else None, 'dx': f.get('dx'), 'pressed': f.get('pressed')})
                ok(R, f'{k}_bgCSel_y_foco', F(a['sel']) == F(L[esperado]) and F(a['foco']) == F(L[esperado]), {'sel': a['sel'], 'foco': a['foco']})
            R[f'errores_{mov}_{W}'] = errs
            await ctx.close()
    return R


# ================================================================ h_c
async def mover_por_programa(pg, j):
    """Desplaza la fila (sin dedo) hasta que el botón j quede en el centro: scrollLeft + lo que le falta al botón para el centro."""
    f = await fila(pg)
    d = f['botones'][j]['cx'] - f['cx']
    await pg.evaluate("l=>{document.querySelector('[data-e789=fila]').scrollLeft=l}", f['scrollLeft'] + d)
    await esperar(pg, 700)


async def h_c(b):
    R = {}
    for W, H in ANCHOS:
        for nombre, mov, tocar in (('centro', 'no-preference', '🐶'), ('control_vecino', 'no-preference', '🍦'), ('control_centro_reduce', 'reduce', '🐶')):
            k = f'{nombre}_{W}'
            ctx, pg, errs = await abrir(b, W, H, est_=est(grp=grp_con({'gustos': '🐶'})), movimiento=mov)
            await abrir_split(pg); await abrir_color(pg, 'gustos')
            f, _ = await estado(pg)
            it = idx(f, tocar)
            bt = f['botones'][it]
            ok(R, f'control_{k}_se_ve_lo_que_se_toca', bt['visible'], bt)
            await pg.touchscreen.tap(bt['cx'], bt['cy'])
            await esperar(pg, 1300)   # lo que dura el deslizamiento suave al vecino, con margen
            f, a = await estado(pg)
            R[f'info_{k}_r_to_despues_del_toque'] = a['to']
            ok(R, f'control_{k}_tocado_en_el_centro', centrado(f, it) and F(a['sel']) == F(tocar), {'centro': f.get('centro'), 'sel': a['sel']})
            for paso, j in (('1', it + 4), ('2', it - 3)):
                await mover_por_programa(pg, j)
                f, a = await estado(pg)
                L = [x['t'] for x in f['botones']]
                ok(R, f'{k}_por_programa{paso}_el_del_centro_queda_escogido', centrado(f, j) and F(a['sel']) == F(L[j]) and F(L[j]) in F(a['muestra']),
                   {'en_el_centro': L[f['centro']], 'dx': f.get('dx'), 'pressed': f.get('pressed'), 'sel': a['sel'], 'muestra': a['muestra'], 'to': a['to']})
            R[f'errores_{k}'] = errs
            await ctx.close()
    return R


# ================================================================ h_e
INVISIBLES = {'️', '⃣', '‍'}


def regex_literal(html):
    """La cadena que va dentro de new RegExp('...','u') en la línea de BG_EMO_RX, tal como está escrita en el archivo."""
    i = html.find('let BG_EMO_RX')
    if i < 0:
        return None
    a = html.find("new RegExp('", i)
    z = html.find("','u')", a)
    return html[a + len("new RegExp('"):z] if a >= 0 and z > a and z - i < 2000 else None


def raros(s):
    return sorted({f'U+{ord(c):04X}' for c in s if c in INVISIBLES or unicodedata.category(c) in ('Cf', 'Mn', 'Me', 'Cc') or (unicodedata.category(c) == 'Zs' and c != ' ')})


def corpus():
    P = ['🏠', '🍚', '❤', '✈', '☺', '©', '™', '👍', '👨', '👩', '👧', '🧑', '🇨', '🇷', '🏴', '🏳', '#', '1', 'a', '🔥', '🌈', '⚧', '➡', '🦰', '🏽', '🏻',
         '️', '‍', '⃣', '\U000E0067', '\U000E0062', '\U000E007F', '<', ' ', '🫨']
    out = set(P)
    for x in P:
        for y in P:
            out.add(x + y)
            for z in P:
                out.add(x + y + z)
    rnd = random.Random(789)
    for _ in range(20000):
        out.add(''.join(rnd.choice(P) for _ in range(rnd.randint(4, 7))))
    out.update([FAMILIA_TONOS, FAMILIA_TONOS2, FAMILIA, '🇨🇷', '1️⃣', '🏴\U000E0067\U000E0062\U000E0073\U000E0063\U000E0074\U000E007F', '🐦‍🔥', '🍋‍🟩', '⛓️‍💥', '🙂‍↔️'])
    return sorted(out)


IOS17_18 = ['🇨🇷', '🫨', '🩷', '🩵', '🩶', '🪿', '🫏', '🪼', '🪻', '🫚', '🫛', '🪭', '🪮', '🪇', '🪈', '🛜', '🫷🏽', '🫸🏻',
            '🐦‍🔥', '🍋‍🟩', '🍄‍🟫', '🙂‍↔️', '🙂‍↕️', '⛓️‍💥', '🧑‍🧑‍🧒', '🧑‍🧑‍🧒‍🧒', '🚶‍➡️', '🧎🏽‍➡️', '🏃🏽‍♀️‍➡️', '🧑‍🦯‍➡️']


async def h_e(b):
    R = {}
    html = open(os.path.join(FUENTE, 'index.html'), encoding='utf-8').read()
    lit = regex_literal(html)
    ok(R, 'control_hay_la_regla_en_el_archivo', lit is not None)
    lit = lit or ''
    r_lit = raros(lit)
    ok(R, 'archivo_la_cadena_del_regexp_sin_invisibles', not r_lit, r_lit)
    for c, n in (('️', 'FE0F'), ('⃣', '20E3'), ('‍', '200D')):
        ok(R, f'archivo_sin_U+{n}_literal', c not in lit, lit.count(c))
    try:
        vieja = subprocess.run(['git', '-C', REPO, 'show', f'{VIEJA}:app/index.html'], capture_output=True, check=True).stdout.decode('utf-8')
    except Exception:
        vieja = ''
    lit_v = regex_literal(vieja)
    ok(R, f'control_{VIEJA}_disponible', lit_v is not None)
    # regla.cjs con node (la lista de sí y no de 6ac.2, con la bandera tica y los de iOS 17–18)
    p = subprocess.run(['node', os.path.join(AQUI, 'regla.cjs'), os.path.join(FUENTE, 'index.html')], capture_output=True, text=True)
    ok(R, 'control_regla_cjs', p.returncode == 0, (p.stdout + p.stderr)[-600:])
    R['info_regla_cjs'] = p.stdout.strip()[:300]
    W, H = ANCHOS[0]
    ctx, pg, errs = await abrir(b, W, H, est_=est(grp=grp_con()))
    src = await pg.evaluate("()=>typeof BG_EMO_RX!=='undefined'&&BG_EMO_RX instanceof RegExp?BG_EMO_RX.source:null")
    ok(R, 'control_BG_EMO_RX_es_un_RegExp', src is not None)
    r_src = raros(src or '')
    ok(R, 'chromium_source_sin_invisibles', src is not None and not r_src, r_src)
    if lit_v is not None:
        # la cadena de 368f711c, como la lee JS: se evalúa el literal en la página y se construye la regla vieja ahí mismo
        C = corpus()
        R['info_corpus'] = len(C)
        d = await pg.evaluate("""([lit,C])=>{const V=new RegExp(eval("'"+lit+"'"),'u');
          const viejo=e=>typeof e==='string'&&e.length>0&&e.length<=32&&V.test(e);
          const dif=[];for(const e of C){if(bgEmoOk(e)!==viejo(e))dif.push([e,[...e].map(c=>c.codePointAt(0).toString(16)).join(' '),bgEmoOk(e)])}
          return {n:C.length,dif:dif.slice(0,12),ndif:dif.length,si:C.filter(viejo).length}}""", [lit_v, C])
        R['info_aceptadas_por_368f711c'] = d['si']
        ok(R, f'control_igual_que_{VIEJA}_en_el_corpus', d['ndif'] == 0 and d['n'] == len(C), d)
    no = await pg.evaluate("L=>L.filter(e=>!bgEmoOk(e))", IOS17_18)
    ok(R, 'control_ios17_18_aceptados_en_chromium', not no, no)
    R['errores'] = errs
    await ctx.close()
    return R


CASOS = [('h_a', h_a), ('h_b', h_b), ('h_c', h_c), ('h_e', h_e)]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'v789/rev4.py'))
