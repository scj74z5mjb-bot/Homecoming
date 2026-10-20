"""t65-rojo · spec «Rojo de noche y peso (20 oct)» (Wilmer, 03:04:04Z, «A: rojo vivo»): el rojo de noche pasa de #F08A82 a #E32C1E.

Qué mide (colores leídos de la página con getComputedStyle, fórmula WCAG 2.1):
  - de noche, --red es #E32C1E;
  - de noche, el botón rojo de la confirmación (hoja de una deuda → «Quitar» → la pregunta; es el mismo botón de las 4
    confirmaciones rojas) tiene 4,5:1 o más entre su letra y su fondo, y 3:1 o más entre su fondo y el panel #confirm;
  - de día, --red sigue en #B3261E y el botón da lo mismo que antes (la letra y el fondo no cambian).
Control: la confirmación se abre y su botón tiene la clase danger.
Con la v7.64 falla: de noche --red es #F08A82 y el botón da 2,42:1 con la letra blanca.
Mutante que tiene que agarrar: un rojo un poco más claro (#E8402F), que pasa contra el panel pero no llega a 4,5:1 con la letra.
La medida es la de Diseño (/mnt/project-files/diseno/rojo-noche-20oct/scripts/medir.py), que no escribí yo; aquí se repite con assert.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, estado, deuda, esperar  # noqa: E402


def _rgb(s):
    n = [float(x) for x in re.findall(r'[\d.]+', s)[:3]]
    return n


def _lum(c):
    def ch(v):
        v = v / 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(x) for x in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(a, b):
    la, lb = _lum(_rgb(a)), _lum(_rgb(b))
    hi, lo = max(la, lb), min(la, lb)
    return round((hi + 0.05) / (lo + 0.05), 2)


BOTON = """()=>{const y=document.getElementById('confirmYes'),f=document.getElementById('confirm');if(!y||!f)return null;
  const cs=getComputedStyle(y);return {danger:y.classList.contains('danger'),color:cs.color,background:cs.backgroundColor,
  panel:getComputedStyle(f).backgroundColor,abierta:f.getBoundingClientRect().height>0}}"""



async def medir(nueva, tema):
    e = estado([deuda('d1', 'Tarjeta', 'card', 300000, 15000, 5)], name='Ana', nameAsked=True)
    e['theme'] = tema
    ctx, pg, errs = await nueva(440, 956, est=e)
    tok = (await pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--red')")).strip().upper()
    await pg.evaluate("closeSheet(true);tab='debts';render();shDebt('d1')"); await esperar(pg, 400)
    await pg.evaluate("document.querySelector('[data-action=debt-remove]').click()"); await esperar(pg, 700)
    b = await pg.evaluate(BOTON)
    await ctx.close()
    return tok, b, errs


async def caso(nueva):
    R = {}
    tok_n, bn, e1 = await medir(nueva, 'dark')
    tok_d, bd, e2 = await medir(nueva, 'light')
    R['ok_control_confirmacion_noche'] = bool(bn) and bn['danger'] and bn['abierta']
    R['ok_control_confirmacion_dia'] = bool(bd) and bd['danger'] and bd['abierta']
    R['info_noche'] = {'token': tok_n, **(bn or {})}
    R['info_dia'] = {'token': tok_d, **(bd or {})}
    if bn:
        R['info_noche_letra'] = contraste(bn['color'], bn['background'])
        R['info_noche_panel'] = contraste(bn['background'], bn['panel'])
        R['ok_noche_token_E32C1E'] = tok_n == '#E32C1E'
        R['ok_noche_letra_4_5'] = R['info_noche_letra'] >= 4.5
        R['ok_noche_panel_3'] = R['info_noche_panel'] >= 3.0
    if bd:
        R['info_dia_letra'] = contraste(bd['color'], bd['background'])
        R['ok_dia_token_B3261E'] = tok_d == '#B3261E'
        R['ok_dia_boton_igual'] = _rgb(bd['background']) == [179.0, 38.0, 30.0] and R['info_dia_letra'] >= 4.5
    R['errores'] = e1 + e2
    return R


if __name__ == '__main__':
    solo_este('t65-rojo', caso)
