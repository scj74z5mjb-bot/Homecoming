"""restando · v7.114 · spec 6bn.7 («restando»; Wilmer, 11 nov 01:50:48Z: «Si la tomo»): a la deuda el aguinaldo nunca le sugiere más de lo que le falta
después del pago del mes, y lo que sobra del tope va a «Para vos».

Regla del spec (no del JS de la app):
    deuda = min(round(saldo), round(resto × 7/10), lo que falta);  «Para vos» = resto − deuda;  la suma de las tres filas es el aguinaldo.
    «lo que falta» = lo que queda de la deuda después de su fila de este mes. Si es 0 (el plan de este mes la termina y ninguna otra tiene falta), la fila
    «A {name}» no sale (6bn.6, contestada por 6bn.7). Lo que sobra NO va a otra deuda ni al ahorro.

«Lo que falta» se calcula AQUÍ, sin copiar la app, desde los datos que se escriben: saldo + saldo × tasa ÷ 1200 − su fila del mes. Su fila del mes se arma a mano
en cada caso (mínimo más lo que le toca del pago al mes, o saldo + interés si el plan la termina); los montos son enteros y las tasas dan interés entero (0, 12, 24, 30 %
con saldos múltiplos de 100) para que no haya duda de redondeo. Además, cada caso donde la deuda sale se cruza con lo que ¿Y si…? «Pongo un pago extra» muestra para esa
deuda («₡X a {name}»): es la misma cuenta que dice el spec (6bn.2 y 6bn.7), y X tiene que ser igual a lo calculado a mano.

Casos (se corren en ES y EN; SOLO=nombre corre uno):
  a_*  · a la deuda le falta MENOS que el 70 % del resto: «A {name}» = lo que falta y «Para vos» se lleva el sobrante (sin interés, con interés, con ahorro, dos deudas
         con bola de nieve, avalancha). Falla con c9643d7c (da el 70 % o el saldo).
  b_*  · el plan del mes termina la deuda (una, dos en cascada, con interés): no sale ninguna fila «A …»; las filas son «A tu ahorro» y «Para vos» y suman el aguinaldo.
  c_*  · control: le falta MÁS que el 70 % (o justo igual, o 1 más): igual que antes; pasa con las dos apps.
  d_*  · en dólares ($): un caso de cada tipo.
Lo que ¿Y si…? muestra se lee en la pantalla (Deudas → ¿Y si…? → «Pongo un pago extra» con un monto muy grande): fuente usada para el cruce.
Usa assert; imprime un JSON por caso; SOLO=caso. Reloj fijo 5 dic 2026. App: primer argumento o APP=.
"""
import asyncio, os, re, sys
from fractions import Fraction as F

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, '..', 'v766'))
from _v766 import estado, deuda, poner, a_pestana, reloj_de, fecha, esperar  # noqa: E402,F401
from _v764 import async_playwright, CHROME, hacer_nueva, correr_casos  # noqa: E402,F401
import aguinaldo as AG  # noqa: E402  (T, LEE_HOJA, abrir_hoja, ref_sug, cur_txt; su main está protegido)

RELOJ = reloj_de(fecha('2026-12-05'))
TIPS = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}


def D(id_, nombre, saldo, minimo, apr=0, tipo='card'):
    return dict(id=id_, name=nombre, bal=saldo, mn=minimo, apr=apr, tipo=tipo)


def falta(d, fila):
    """Lo que queda de la deuda después de su fila del mes: saldo + interés del mes − fila (por cuenta propia; sin céntimos en estos casos)."""
    f = F(d['bal']) + F(d['bal']) * F(str(d['apr'])) / 1200 - F(fila)
    assert f.denominator == 1, 'el caso tiene céntimos: no es de esta prueba'
    return max(0, int(f))


def caso(nombre, deudas, budget, agu, nom=None, fila=None, ess=0, fund=0, method='snowball', cur='₡', quiere=None):
    """nom: la deuda que el aguinaldo nombra (la primera del camino que el plan del mes no termina); None si no hay (el plan las termina todas).
    fila: su fila del mes (mínimo + lo que le toca de lo de más). quiere: 'tope' (el tope de lo que falta actúa), 'libre' (no actúa), 'sin_fila' (falta 0)."""
    d = next((x for x in deudas if x['name'] == nom), None)
    fal = falta(d, fila) if d else 0
    esp = AG.ref_sug(F(agu), F(ess), F(fund), F(d['bal']) if d else None, fal if d else None)
    ah, de, vos = esp
    return dict(nombre=nombre, deudas=deudas, budget=budget, agu=agu, nom=nom, fal=fal, ess=ess, fund=fund, method=method, cur=cur, esp=esp, quiere=quiere)


def est(c, lang):
    return estado([deuda(d['id'], d['name'], d['tipo'], d['bal'], d['mn'], 10 + 5 * k, apr=d['apr']) for k, d in enumerate(c['deudas'])],
                  salary=2000000 if c['cur'] == '₡' else 4000, essentials=c['ess'], budget=c['budget'], method=c['method'], payday=30, hours=173,
                  fund={'balance': c['fund'], 'monthly': 0}, aguinaldo=c['agu'], aguiYear=2026, lang=lang, theme='light', cur=c['cur'], name='Ana',
                  tips=TIPS, toured=True)


YSI = r"""()=>{const e=document.getElementById('wRes');return e?e.innerText.replace(/[  ]/g,' ').replace(/\s+/g,' ').trim():null}"""


async def ysi_parte(pg, c, lang):
    """Lo que ¿Y si…? «Pongo un pago extra» dice que va a la deuda nombrada, con un monto enorme (alcanza para todo): el número de «{amount} a {name}»; None si no sale."""
    await a_pestana(pg, 'debts'); await esperar(pg, 300)
    if not await pg.query_selector('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'):
        return None
    await pg.click('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'); await esperar(pg, 350)
    chips = await pg.evaluate("()=>[...document.querySelectorAll('#sheet [data-action=whatif][data-k]')].map(b=>b.dataset.k)")
    txt = None
    if 'extra' in chips and await pg.query_selector('#wAmt'):
        await pg.fill('#wAmt', '90000000'); await esperar(pg, 350)
        txt = await pg.evaluate(YSI)
    await pg.evaluate("()=>closeSheet(true)"); await esperar(pg, 200)
    return txt


def hacer(c):
    async def corre(nueva):
        R = {'info_esperado': c['esp'], 'info_falta_calculada': c['fal']}
        cur = c['cur']
        for L in ('es', 'en'):
            t = AG.T[L]
            ctx, pg, errs = await nueva(390, 844, locale='es-CR' if L == 'es' else 'en-US', reloj=RELOJ)
            await poner(pg, est(c, L), espera=300)
            await AG.abrir_hoja(pg, L)
            lee = await pg.evaluate(AG.LEE_HOJA)
            ah, de, vos = c['esp']
            esperadas = [(t['fund'], AG.cur_txt(cur, ah))]
            if de > 0:
                esperadas.append((t['debt'].replace('{name}', c['nom']), AG.cur_txt(cur, de)))
            esperadas.append((t['you'], AG.cur_txt(cur, vos)))
            vistas = [(x['l'], x['v']) for x in lee['sug']] if lee else None
            R[f'info_{L}_filas'] = vistas
            R[f'ok_{L}_filas_son_las_del_spec'] = vistas == esperadas
            suma = sum(AG.num(v) for _, v in vistas) if vistas else None
            R[f'ok_{L}_suma_es_el_aguinaldo'] = suma == c['agu']
            if c['quiere'] == 'sin_fila':
                R[f'ok_{L}_no_hay_fila_de_deuda'] = bool(vistas) and len(vistas) == 2 and not any(re.match(r'(A|To) ', l) and l not in (t['fund'],) for l, _ in vistas)
            # cruce con ¿Y si…? (solo si la deuda tiene falta: si no, «Pongo un pago extra» no sale)
            if c['nom'] and c['fal'] > 0:
                txt = await ysi_parte(pg, c, L)
                R[f'info_{L}_ysi'] = txt
                m = re.search(r'([₡$][\d,]+) (?:a|to) ' + re.escape(c['nom']), txt or '')
                R[f'ok_{L}_ysi_dice_lo_mismo_que_falta'] = bool(m) and m.group(1) == AG.cur_txt(cur, c['fal'])
            R[f'errores_{L}'] = errs
            await ctx.close()
        return R
    return corre


def varios():
    out = []
    # ---- a) le falta MENOS que el 70 % del resto
    # a1: 100,000 sin interés, mínimo 20,000 = pago del mes: fila 20,000, falta 80,000. Aguinaldo 200,000 (sin lo básico: nada al ahorro): 70 % = 140,000 > 80,000.
    out.append(('a1_sin_interes', caso('a1', [D('t', 'Tarjeta', 100000, 20000)], 20000, 200000, nom='Tarjeta', fila=20000, quiere='tope')))
    # a2: con interés 30 % (₡2,500 al mes): falta 100,000 + 2,500 − 20,000 = 82,500
    out.append(('a2_con_interes', caso('a2', [D('t', 'Tarjeta', 100000, 20000, 30)], 20000, 200000, nom='Tarjeta', fila=20000, quiere='tope')))
    # a3: con ahorro: lo básico ₡100,000 (3 meses = 300,000) y ahorro ₡100,000: tope 200,000; la mitad de 300,000 = 150,000 → resto 150,000; 70 % = 105,000; falta 100,000
    out.append(('a3_con_ahorro', caso('a3', [D('t', 'Tarjeta', 200000, 100000)], 100000, 300000, nom='Tarjeta', fila=100000, ess=100000, fund=100000, quiere='tope')))
    # a4: dos deudas, bola de nieve: se nombra a la más chica (Chica, 60,000); falta 50,000; lo que sobra del 70 % NO va a Grande
    out.append(('a4_dos_deudas', caso('a4', [D('c', 'Chica', 60000, 10000), D('g', 'Grande', 900000, 30000)], 40000, 300000, nom='Chica', fila=10000, quiere='tope')))
    # a5: avalancha: Banco (45 %: 468,000... con tasa 24: 480,000 × 24 ÷ 1200 = 9,600) al frente por tasa; fila 30,000; falta 480,000 + 9,600 − 30,000 = 459,600; aguinaldo 800,000 → 70 % = 560,000
    out.append(('a5_avalancha', caso('a5', [D('v', 'Visa', 3000000, 50000, 12), D('b', 'Banco', 480000, 30000, 24, 'loan')], 80000, 800000, nom='Banco', fila=30000, method='avalanche', quiere='tope')))
    # a6: lo que le toca de lo de más: pago al mes 60,000 con mínimo 20,000: fila 60,000 (la primera del camino lo recibe todo); falta 100,000 − 60,000 = 40,000; aguinaldo 100,000 → 70,000
    out.append(('a6_con_lo_de_mas', caso('a6', [D('t', 'Tarjeta', 100000, 20000)], 60000, 100000, nom='Tarjeta', fila=60000, quiere='tope')))
    # ---- b) el plan del mes termina la deuda: no hay fila «A …»
    # b1: 50,000 con mínimo 10,000 y pago al mes 60,000: la fila es 50,000, falta 0. Lo básico ₡100,000 sin ahorro: A tu ahorro 100,000 (la mitad de 200,000), resto 100,000 → Para vos 100,000
    out.append(('b1_termina', caso('b1', [D('c', 'Chica', 50000, 10000)], 60000, 200000, nom=None, ess=100000, quiere='sin_fila')))
    # b2: dos deudas, el plan las termina a las dos en cascada: Chica 50,000 (min 10,000), Media 100,000 (min 10,000); pago 160,000
    out.append(('b2_cascada', caso('b2', [D('c', 'Chica', 50000, 10000), D('m', 'Media', 100000, 10000)], 160000, 200000, nom=None, ess=100000, quiere='sin_fila')))
    # b3: con interés 24 % (₡1,000): la fila es 51,000 y la termina
    out.append(('b3_interes', caso('b3', [D('c', 'Chica', 50000, 10000, 24)], 60000, 200000, nom=None, ess=100000, quiere='sin_fila')))
    # ---- c) control: le falta más que el 70 % (igual que antes)
    # c1: falta 80,000 (como a1) y aguinaldo 100,000: 70 % = 70,000 < 80,000
    out.append(('c1_falta_mas', caso('c1', [D('t', 'Tarjeta', 100000, 20000)], 20000, 100000, nom='Tarjeta', fila=20000, quiere='libre')))
    # c2: falta 70,000 justo igual al 70 % de 100,000
    out.append(('c2_justo', caso('c2', [D('t', 'Tarjeta', 90000, 20000)], 20000, 100000, nom='Tarjeta', fila=20000, quiere='libre')))
    # c3: falta 70,001: manda el 70 %
    out.append(('c3_uno_mas', caso('c3', [D('t', 'Tarjeta', 90001, 20000)], 20000, 100000, nom='Tarjeta', fila=20000, quiere='libre')))
    # ---- d) dólares
    out.append(('d1_dolares_tope', caso('d1', [D('t', 'Tarjeta', 1000, 200)], 200, 2000, nom='Tarjeta', fila=200, cur='$', quiere='tope')))
    out.append(('d2_dolares_termina', caso('d2', [D('c', 'Chica', 500, 100)], 600, 2000, nom=None, ess=1000, cur='$', quiere='sin_fila')))
    out.append(('d3_dolares_control', caso('d3', [D('t', 'Tarjeta', 1000, 200)], 200, 1000, nom='Tarjeta', fila=200, cur='$', quiere='libre')))
    return out


CASOS = [(n, hacer(c)) for n, c in varios()]


async def caso_modelo_propio(nueva):
    """La referencia misma: los números que salen a mano (para que la prueba no pueda pasar con una referencia equivocada)."""
    R = {}
    m = dict(varios())
    R['ok_a1'] = m['a1_sin_interes']['esp'] == (0, 80000, 120000) and m['a1_sin_interes']['fal'] == 80000
    R['ok_a2'] = m['a2_con_interes']['esp'] == (0, 82500, 117500)
    R['ok_a3'] = m['a3_con_ahorro']['esp'] == (150000, 100000, 50000)
    R['ok_a4'] = m['a4_dos_deudas']['esp'] == (0, 50000, 250000)
    R['ok_a5'] = m['a5_avalancha']['esp'] == (0, 459600, 340400)
    R['ok_a6'] = m['a6_con_lo_de_mas']['esp'] == (0, 40000, 60000)
    R['ok_b'] = all(m[k]['esp'][1] == 0 for k in ('b1_termina', 'b2_cascada', 'b3_interes', 'd2_dolares_termina'))
    R['ok_b1'] = m['b1_termina']['esp'] == (100000, 0, 100000)
    R['ok_c'] = m['c1_falta_mas']['esp'] == (0, 70000, 30000) and m['c2_justo']['esp'] == (0, 70000, 30000) and m['c3_uno_mas']['esp'] == (0, 70000, 30000)
    R['ok_d1'] = m['d1_dolares_tope']['esp'] == (0, 800, 1200)
    return R


CASOS.insert(0, ('modelo_propio', caso_modelo_propio))

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'restando v7.114'))
