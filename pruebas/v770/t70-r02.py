"""t70-r02 · spec 6q.2 R2 (T2 A, T3 A, P4 A) y N1: el monto y el comercio de un aviso pegado, y el grupo que viene marcado.

Al día con 6u (v7.80): el monto y el comercio no cambian; el grupo que viene marcado (proLastK) ahora es uno de los 6 k (B3) y, sin un gasto anterior del
mismo comercio, «Otros» (6u.3: la pista pf_a_hint dice «Si no elegís grupo, va a «Otros»» y B3 pasa '' a 'otros'). Lo único que cambia es `ok_ultimo`.

Casos fijos: las 18 filas de pro-reglas (l. 432–449) y los de C1 del borrador («₡6,50» → 7, «₡ 6 450» con espacio duro, «colones 3 200»,
«Pagó en colones.», «₡1,000,000,000,000» justo, «₡999,999,999,999», un texto de 5,000 caracteres), cada uno con su número escrito a mano;
el comercio de cuatro avisos; proLastK (el grupo del último gasto del mismo comercio). Y 400 avisos al azar (semilla 7702) contra pro_ref.monto
y pro_ref.comercio (el modelo lee el texto con otra forma, por pedazos).
Falla con la v7.66 (no hay proParse). Mutantes: m29 (el número de antes primero, M2), m30 («colon» sin número antes, M3), m31 (pegado a «/» o «:», M4),
m32 (Math.floor, M5), m33 (tope 10¹³, M7), m34 (el comercio sin cortar en « el {número}»).
"""
import json, os, random
from _v770 import solo_este, est_pro, gasto, M

NB = ' '
C = [("Compra por ₡3 200 en SODA", 3200), ("CRC 12 500,00 en X", 12500), ("3 200 colones en X", 3200), ("6450 colón en X", 6450),
     ("Pagó ₡6.450.", 6450), ("¢4.500 en X", 4500), ("₡6,450.00", 6450), ("₡6.450,00", 6450), ("CRC 12500", 12500), ("₡6,45", 6),
     ("Compra aprobada el 05/10/2026 CRC 6,450.00 en SODA X", 6450), ("Tarjeta 4321 ₡6,450 en X", 6450),
     ("Compra 6,450.00 CRC 05/10/2026 SODA X", 6450), ("Compra 6,450.00 CRC 14:32 en X", 6450),
     ("Compra en AUTOMERCADO PASEO COLON 2 por CRC 6,450.00", 6450), ("₡0", 0), ("sin marca 500", 0), ("₡6,50", 7),
     (f"₡{NB}6{NB}450", 6450), ("colones 3 200", 3200), ("Pagó en colones.", 0), ("₡1,000,000,000,000", 0), ("₡999,999,999,999", 999999999999),
     ("… 14:32 CRC", 0), ("… 05/10/2026 colones", 0), ("x" * 4990 + " ₡6,450", 6450), ("Compra por ₡6,450.00 en X", 6450),
     ("6450colones", 6450), ("Colón 500", 0), ("crcX 500", 0), ("₡-500", 0), ("₡ 1.5", 2), ("Monto: CRC6450,5 en X", 6451)]
COM = [("Compra por ₡3 200 en SODA", "SODA"), ("Compra aprobada el 05/10/2026 CRC 6,450.00 en SODA X", "SODA X"),
       ("Compra en AUTOMERCADO PASEO COLON 2 por CRC 6,450.00", "AUTOMERCADO PASEO COLON 2 POR CRC 6,450.00"),
       ("Compra por ₡6,450 en Super Ñandú. Gracias", "SUPER ÑANDÚ"), ("Compra en soda la esquina el 05/10 por ₡2,000", "SODA LA ESQUINA"),
       ("sin comercio ₡500", ""), ("Compra en " + "A" * 80, "A" * 60)]

PIEZAS_ANTES = ['', 'Compra ', 'BAC: ', 'Tarjeta 4321 ', 'Compra aprobada el 05/10/2026 ', '14:32 ', 'Ref 99 ', 'Pagó ']
MARCAS = ['₡', '¢', 'CRC', 'crc', 'colones', 'Colones', 'colón', 'colon', 'COLÓN', '']
SEPS = ['', ' ', NB, ' ']


def numero(rng):
    n = rng.choice([1, 5, 999, 1000, 6450, 12500, 200001, 3200000, 999999999999, 10 ** 12, 0])
    f = rng.choice(['plano', 'coma', 'punto', 'espacio', 'nb'])
    s = str(n)
    if f != 'plano' and n >= 1000:
        sep = {'coma': ',', 'punto': '.', 'espacio': ' ', 'nb': NB}[f]
        g = []
        while s:
            g.insert(0, s[-3:]); s = s[:-3]
        s = sep.join(g)
    if rng.random() < .35:
        s += rng.choice(['.', ',']) + rng.choice(['0', '00', '5', '50', '49', '99', '123'])
    return s


def aviso(rng):
    num = numero(rng)
    marca = rng.choice(MARCAS)
    sep = rng.choice(SEPS)
    cuerpo = (marca + sep + num) if rng.random() < .6 else (num + sep + marca)
    if rng.random() < .1:
        cuerpo = rng.choice(['-', '/', ':', 'a', '7']) + cuerpo
    if rng.random() < .1:
        cuerpo = cuerpo + rng.choice(['-', '/', ':', 'b', '7', '.', '.5', ',', ', '])
    fin = rng.choice(['', ' en SODA', ' en AUTOMERCADO PASEO COLON 2', ' en Super Ñandú. Gracias', ' el 05/10', ' en X el 5 de oct', '.'])
    return rng.choice(PIEZAS_ANTES) + cuerpo + fin


LAST = r"""()=>{S=Object.assign(sample(),{});S.pro={on:true,g:[],q:{on:false,a:0}};proAdd(1000,'comida','SODA','pegado');proAdd(1000,'gustos','SODA','pegado');
  proAdd(1000,'pasajes','BUS','pegado');proAdd(1000,'otros','BUS','pegado');return [proLastK('SODA'),proLastK('BUS'),proLastK('OTRO'),proLastK('')];}"""


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844)
    has = await pg.evaluate("()=>typeof proParse==='function'")
    R['ok_hay'] = has
    if has:
        got = await pg.evaluate("(L)=>L.map(proParse)", [t for t, _ in C])
        R['info_fijos'] = [{'texto': t[:60], 'app': g, 'espera': e, 'modelo': M.monto(t)} for (t, e), g in zip(C, got) if g != e or M.monto(t) != e]
        R['ok_fijos'] = not R['info_fijos']
        gc = await pg.evaluate("(L)=>L.map(proMerchant)", [t for t, _ in COM])
        R['info_comercio'] = [{'texto': t, 'app': g, 'espera': e, 'modelo': M.comercio(t)} for (t, e), g in zip(COM, gc) if g != e or M.comercio(t) != e]
        R['ok_comercio'] = not R['info_comercio']
        R['info_ultimo'] = await pg.evaluate(LAST)
        R['ok_ultimo'] = R['info_ultimo'] == ['gustos', 'otros', 'otros', 'otros']   # el último de SODA; el último de BUS fue «Otros»; sin comercio igual o sin uno anterior: «Otros»
        rng = random.Random(int(os.environ.get('SEMILLA') or 7702))
        avisos = [aviso(rng) for _ in range(int(os.environ.get('AVISOS') or 400))]
        ga = await pg.evaluate("(L)=>L.map(t=>[proParse(t),proMerchant(t)])", avisos)
        malos = [{'texto': t, 'app': g, 'modelo': [M.monto(t), M.comercio(t)]} for t, g in zip(avisos, ga) if g != [M.monto(t), M.comercio(t)]]
        R['info_azar'] = {'vistos': len(avisos), 'con_monto': sum(1 for g in ga if g[0] > 0), 'malos': malos[:8], 'n_malos': len(malos)}
        R['ok_azar'] = not malos and 100 < R['info_azar']['con_monto'] < len(avisos)
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-r02', caso)
