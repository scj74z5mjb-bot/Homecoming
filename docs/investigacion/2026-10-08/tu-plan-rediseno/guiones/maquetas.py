# Maquetas de las opciones de «Tu plan» (Deudas), versión 2 (después de la revisión independiente).
# HTML propio con la hoja de estilos real de la app v7.60 (tokens de día en :root.light y de noche en :root)
# y unas pocas reglas propias que solo usan var(--…). Una imagen por opción, caso (b), solo la parte de la tarjeta que cambia.
# Los números salen de la app real (verificacion/datos/*.json, reloj fijo 8 oct 2026). Nada aquí calcula plata.
# Las fechas son las de una simulación con los saldos del inicio del mes (no saltan al pagar; ver meta.py y estable.py).
# Uso: python3 -I maquetas.py <carpeta-salida>
import os, sys, html
AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1]); os.makedirs(OUT, exist_ok=True)
CSS = open(os.path.join(AQUI, '..', 'src', 'app.css'), encoding='utf8').read()

EXTRA_CSS = r"""
body{background:var(--ink)}
.mq-top{padding:18px 20px 0}
.mq-t{font:700 var(--t-titulo)/1.2 var(--serif);letter-spacing:-.03em;color:var(--text)}
.mq-s{font-size:var(--t-rotulo);color:var(--muted);margin-top:4px;line-height:1.4}
main{padding:14px 20px 24px}
/* cajitas dentro de la tarjeta */
.cjs{display:grid;grid-template-columns:1fr;gap:10px;margin:16px 0 4px}
.cj{position:relative;border-radius:16px;padding:12px 14px 13px;min-width:0;text-align:left;width:100%;font:inherit;color:inherit}
.cj.celeste{background:var(--accent-soft)}
.cj.blanca{background:var(--card);border:1px solid var(--hair)}
.cj .l{font-size:var(--t-rotulo);font-weight:650;color:var(--muted);line-height:1.3;padding-right:18px;display:block}
.cj .v{font:700 var(--t-titulo)/1.2 var(--ui);letter-spacing:-.02em;color:var(--text);margin-top:6px;overflow-wrap:anywhere;display:block}
.cj .f{font-size:var(--t-rotulo);color:var(--muted);margin-top:3px;line-height:1.35;display:block}
.cj .chev{position:absolute;top:10px;right:12px;color:var(--accent);font-size:1.375rem;line-height:1}
/* lista «Cuándo queda en cero cada una»: filas planas */
.zl{margin:8px 0 6px}
.zr{display:flex;align-items:center;gap:10px;width:100%;min-height:44px;padding:10px 0;border-bottom:1px solid var(--hair);font-size:var(--t-lectura);text-align:left}
.zr:last-child{border-bottom:0}
.zr .n{flex:1;min-width:0;overflow-wrap:anywhere;color:var(--text)}
.zr .n small{display:block;font-size:var(--t-rotulo);color:var(--muted);margin-top:1px}
.zr .chev{flex:none;color:var(--muted);font-size:1.375rem;line-height:1}
/* hojas quietas para la captura */
.sheet.mq{position:relative;left:auto;right:auto;bottom:auto;transform:none;transition:none;max-height:none;overflow:visible;border-bottom:1px solid var(--hair);border-radius:24px;padding-bottom:22px;margin:16px 0 8px;z-index:auto}
.toca{margin:16px 0 0;font-size:var(--t-rotulo);color:var(--muted)}
"""

T = {
 'es': dict(plan='Tu plan', mes='al mes, a tus deudas', pagos='Tus pagos', mas='Lo de más', tot='Al mes, en total',
            eb='Cuál va primero', snow='La más pequeña primero', aval='La más cara primero', why='¿Por qué este orden?',
            ahorro='Si pagás primero la más cara, pagás <strong>{x}</strong> menos de intereses en total.',
            cuo='Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.',
            more_to='Lo de más va a <strong>{n}</strong>.', end_about='Terminás todo en unos {m}.',
            c_to='Lo de más va a', c_zero='en cero en unos {m}', c_end='Terminás todo en', c_about='unos {m}',
            zero_h='Cuándo queda en cero cada una', zero_row='en unos {m}', gets='recibe lo de más', ok='Entendido'),
 'en': dict(plan='Your plan', mes='a month, to your debts', pagos='Your payments', mas='On top', tot='Each month, in total',
            eb='Which goes first', snow='Smallest first', aval='Most expensive first', why='Why this order?',
            ahorro='If you pay the most expensive first, you pay <strong>{x}</strong> less interest in total.',
            cuo='Your installment purchases charge no interest: they end on their own, with their installment.',
            more_to='What you add on top goes to <strong>{n}</strong>.', end_about='Everything is paid in about {m}.',
            c_to='What you add on top goes to', c_zero='at zero in about {m}', c_end='Everything is paid in', c_about='about {m}',
            zero_h='When each one reaches zero', zero_row='in about {m}', gets='gets what you add on top', ok='Got it'),
}
# casos (de la app): b = Tarjeta ₡900,000 36 % + Préstamo ₡450,000 18 %, pago ₡120,000, la más pequeña primero; g = préstamo 0 % + Ropa y Tele
CASO = {
 'b': dict(budget='₡120,000', pagos='₡70,000', mas='₡50,000', meta='Préstamo', ahorro='₡46,940', cuotas=False, chips=True,
           meta_m={'es': '7 meses', 'en': '7 months'}, fin_m={'es': '14 meses', 'en': '14 months'},
           fin={'es': '14 meses (noviembre de 2027)', 'en': '14 months (November 2027)'}, fin_f={'es': 'noviembre de 2027', 'en': 'November 2027'},
           filas=[('Préstamo', {'es': '7 meses (abril de 2027)', 'en': '7 months (April 2027)'}, True),
                  ('Tarjeta', {'es': '14 meses (noviembre de 2027)', 'en': '14 months (November 2027)'}, False)],
           cap={'es': 'Caso (b): tarjeta + préstamo, la más pequeña primero',
                'en': 'Case (b): card + loan, smallest first'}),
 'g': dict(budget='₡150,000', pagos='₡95,000', mas='₡55,000', meta='Préstamo', ahorro=None, cuotas=True, chips=False,
           meta_m={'es': '5 meses', 'en': '5 months'}, fin_m={'es': '5 meses', 'en': '5 months'},
           fin={'es': '5 meses (febrero de 2027)', 'en': '5 months (February 2027)'}, fin_f={'es': 'febrero de 2027', 'en': 'February 2027'},
           filas=[('Tele', {'es': '2 meses (noviembre de 2026)', 'en': '2 months (November 2026)'}, False),
                  ('Ropa', {'es': '3 meses (diciembre de 2026)', 'en': '3 months (December 2026)'}, False),
                  ('Préstamo', {'es': '5 meses (febrero de 2027)', 'en': '5 months (February 2027)'}, True)],
           cap={'es': 'Caso (g): préstamo al 0 % + dos compras a cuotas',
                'en': 'Case (g): 0% loan + two installment purchases'}),
 'largo': dict(budget='₡1,250,000', pagos='₡835,500', mas='₡414,500', meta='Préstamo hipotecario del Banco Popular', ahorro='₡1,204,330', cuotas=False, chips=True,
           meta_m={'es': '11 meses', 'en': '11 months'}, fin_m={'es': '128 meses', 'en': '128 months'},
           fin={'es': '128 meses (mayo de 2037)', 'en': '128 months (May 2037)'}, fin_f={'es': 'mayo de 2037', 'en': 'May 2037'},
           filas=[('Préstamo hipotecario del Banco Popular', {'es': '11 meses (agosto de 2027)', 'en': '11 months (August 2027)'}, True),
                  ('Tarjeta', {'es': '128 meses (mayo de 2037)', 'en': '128 months (May 2037)'}, False)],
           cap={'es': 'Solo para medir: nombre largo y montos de siete cifras', 'en': 'Check only: long name and 7-figure amounts'}),
}

def head(theme, lang):
    cls = ' class="light"' if theme == 'dia' else ''
    return (f'<!doctype html><html lang="{"es-CR" if lang == "es" else "en"}"{cls}><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            f'<title>Tu plan · maqueta</title><style>{CSS}\n{EXTRA_CSS}</style></head><body><div class="app">')
FOOT = '</div></body></html>'

def cabeza(c, L, linea=''):
    return (f'<div id="planHead"><div class="eyebrow">{L["plan"]}</div><div class="big">{c["budget"]}</div><p class="money">{L["mes"]}</p>'
            f'<div class="brk receipt" id="planSum"><div class="brk-row"><span>{L["pagos"]}</span><strong>{c["pagos"]}</strong></div>'
            f'<div class="brk-row"><span>{L["mas"]}</span><strong>{c["mas"]}</strong></div>'
            f'<div class="brk-row tot"><span>{L["tot"]}</span><strong>{c["budget"]}</strong></div></div>{linea}</div>')

def eleccion(c, L):
    if not c['chips']: return ''
    return (f'<div class="eyebrow" style="margin-top:18px">{L["eb"]}</div><div class="chips order">'
            f'<button class="chip on" aria-pressed="true">{L["snow"]}</button><button class="chip" aria-pressed="false">{L["aval"]}</button></div>'
            f'<p class="hint">{L["ahorro"].format(x=c["ahorro"])}</p>'
            f'<button class="door"><span class="dl">{L["why"]}</span><span class="chev" aria-hidden="true">›</span></button>')

def cuo(c, L): return f'<p class="hint">{L["cuo"]}</p>' if c['cuotas'] else ''

def frases(c, L, lang):
    return f'<p class="body" id="planOrder">{L["more_to"].format(n=c["meta"])} {L["end_about"].format(m=c["fin"][lang])}</p>'

def cajitas(c, L, lang, color, flecha):
    ch = '<span class="chev" aria-hidden="true">›</span>' if flecha else ''
    tag = 'button' if flecha else 'div'
    return (f'<div class="cjs" id="planOrder"><{tag} class="cj {color}"><span class="l">{L["c_to"]}</span><span class="v">{c["meta"]}</span>'
            f'<span class="f">{L["c_zero"].format(m=c["meta_m"][lang])}</span>{ch}</{tag}>'
            f'<{tag} class="cj {color}"><span class="l">{L["c_end"]}</span><span class="v">{L["c_about"].format(m=c["fin_m"][lang])}</span>'
            f'<span class="f">{c["fin_f"][lang]}</span>{ch}</{tag}></div>')

def lista(c, L, lang):
    rows = ''.join(f'<button class="zr"><span class="n">{n}<small>{L["zero_row"].format(m=m[lang])}{" · " + L["gets"] if mas else ""}</small></span>'
                   f'<span class="chev" aria-hidden="true">›</span></button>' for n, m, mas in c['filas'])
    return f'<div class="zl">{rows}</div>'

def tarjeta(c, L, cuerpo, lang, linea=''):
    return f'<section class="card" id="planCard">{cabeza(c, L, linea)}{cuerpo}</section>'

# ---------------------------------------------------------------- opciones (caso, idioma) -> (título, subtítulo, cuerpo)
def op0(k, lang):
    c, L = CASO[k], T[lang]
    linea = '<p class="body">Pagás <strong>₡120,000</strong> al mes: <strong>₡50,000</strong> más que tus pagos. Eso de más va a una sola deuda a la vez.</p>'
    cuerpo = ('<p class="body" id="planOrder">Primero Préstamo, la más pequeña. Queda en cero en unos <strong>7 meses</strong> y libera <strong>₡75,000</strong> al mes para <strong>Tarjeta</strong>.</p>'
              f'<div class="eyebrow" style="margin-top:18px">{L["eb"]}</div><div class="chips order"><button class="chip on">{L["snow"]}</button><button class="chip">{L["aval"]}</button></div>'
              '<p class="hint">Si pagás primero la más cara, pagás <strong>₡46,940</strong> menos de intereses en total. La primera en quedar en cero: si pagás primero la más pequeña, <strong>Préstamo</strong> en 7 meses. Si pagás primero la más cara, <strong>Tarjeta</strong> en 12 meses.</p>'
              f'<button class="door"><span class="dl">{L["why"]}</span><span class="chev" aria-hidden="true">›</span></button>')
    return ('0 · La base (ya en construcción)', 'Así queda (b) con v7.60 y los arreglos del cierre: igual que hoy.', tarjeta(c, L, cuerpo, lang, linea))

def op1(k, lang):
    c, L = CASO[k], T[lang]
    return ('1 · Lo que hace el plan', 'Dos frases fijas. Sin el porqué.', tarjeta(c, L, frases(c, L, lang) + cuo(c, L) + eleccion(c, L), lang))

def op2(k, lang):
    c, L = CASO[k], T[lang]
    return ('2 · Cajitas fijas', 'Lo de la 1 en dos cajitas celestes que no se tocan.', tarjeta(c, L, cajitas(c, L, lang, 'celeste', False) + cuo(c, L) + eleccion(c, L), lang))

def op3(k, lang):
    c, L = CASO[k], T[lang]
    cuerpo = f'<div class="eyebrow" style="margin-top:16px">{L["zero_h"]}</div>' + lista(c, L, lang) + cuo(c, L) + eleccion(c, L)
    return ('3 · Cuándo queda en cero cada una', 'Una fila por deuda, en el orden en que quedan en cero.', tarjeta(c, L, cuerpo, lang))

def op4(k, lang):
    c, L = CASO[k], T[lang]
    door = f'<button class="door"><span class="dl">{L["why"]}</span><span class="chev" aria-hidden="true">›</span></button>'
    hoja = ('<p class="toca">Al tocar «¿Por qué este orden?» sube el paso 4, con sus textos de hoy:</p>'
            '<div class="sheet mq open"><div class="sheet-handle"></div><h3>Tu plan empieza por Préstamo</h3>'
            '<p class="body wz-why">Es la más pequeña: la ves en cero en 7 meses. Empezar por la más cara te ahorraría ₡46,940 de intereses, menos de una semana de tu trabajo.</p>'
            '<div class="wz-two"><button class="btn wide">Por Préstamo</button><button class="btn wide soft">Por Tarjeta</button></div>'
            '<div class="doors"><button class="door"><span class="dl">¿Cuál me conviene?</span><span class="chev" aria-hidden="true">›</span></button></div></div>')
    return ('4 · Tarjeta corta, el orden en una hoja', 'Las frases de la 1. Elegir el orden pasa a una hoja.', tarjeta(c, L, frases(c, L, lang) + door, lang) + hoja)

def op5(k, lang):
    c, L = CASO[k], T[lang]
    toca = 'Al tocar «Terminás todo en» sube esta hoja:' if lang == 'es' else 'Tapping «Everything is paid in» opens this sheet:'
    hoja = (f'<p class="toca">{toca}</p><div class="sheet mq open"><div class="sheet-handle"></div><h3>{L["zero_h"]}</h3>'
            + lista(c, L, lang) + cuo(c, L) + '</div>')
    return ('5 · Cajitas con flecha', 'Como Hoy: se tocan. Una abre la deuda; la otra, la lista.',
            tarjeta(c, L, cajitas(c, L, lang, 'blanca', True) + cuo(c, L) + eleccion(c, L), lang) + hoja)

OPS = {'op0': op0, 'op1': op1, 'op2': op2, 'op3': op3, 'op4': op4, 'op5': op5}

def pagina(op, k, lang, theme):
    t, s, cuerpo = OPS[op](k, lang)
    noche = (' · de noche' if lang == 'es' else ' · night') if theme == 'noche' else ''
    return (head(theme, lang) + f'<div class="mq-top"><div class="mq-t">{html.escape(t)}{noche}</div><div class="mq-s">{html.escape(CASO[k]["cap"][lang])}</div></div>'
            f'<main id="view">{cuerpo}</main>' + FOOT)

if __name__ == '__main__':
    # entrega: una por opción (caso b, día), la recomendada en (g) y de noche
    ENTREGA = {f'tuplan-{i}': (f'op{i}', 'b', 'es', 'dia') for i in range(6)}
    ENTREGA['tuplan-rec-g'] = ('op1', 'g', 'es', 'dia')
    ENTREGA['tuplan-rec-noche'] = ('op1', 'b', 'es', 'noche')
    # solo para medir: todas de noche, en inglés las que tienen textos nuevos, y el nombre largo
    for i in range(6): ENTREGA[f'medir-op{i}-noche'] = (f'op{i}', 'b', 'es', 'noche')
    for i in (1, 2, 3, 5):
        ENTREGA[f'medir-op{i}-en'] = (f'op{i}', 'b', 'en', 'dia')
        ENTREGA[f'medir-op{i}-largo-en'] = (f'op{i}', 'largo', 'en', 'dia')
        ENTREGA[f'medir-op{i}-largo-es'] = (f'op{i}', 'largo', 'es', 'dia')
        ENTREGA[f'medir-op{i}-g'] = (f'op{i}', 'g', 'es', 'dia')
    for n, (op, k, lang, th) in ENTREGA.items():
        open(os.path.join(OUT, n + '.html'), 'w', encoding='utf8').write(pagina(op, k, lang, th))
    print('ok', len(ENTREGA))
