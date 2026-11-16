# Prueba del revisor, ronda 6 (16 oct): sin modelo. Lee la salida de recorrido_azar.py o nombres.py y cuenta si las pantallas de la app nombran la misma deuda
# para la misma plata: la última que nombra Tu plan («Lo de más va a A» o «A y B»), la de ¿Y si…? («Esa plata va a») y la que marca «Me cayó plata extra» (17c).
# Uso: python3 coherencia.py salida.out [salida2.out ...]
import sys, json, re
RX = re.compile(r'(?:Esa plata va a|That money goes to) (.+?)\.(?: |$)')
for f in sys.argv[1:]:
    n = ysi_mal = marca_mal = con_ysi = 0; ej = []
    for l in open(f, encoding='utf8'):
        if not l.startswith('{"k"'): continue
        o = json.loads(l); n += 1
        if not o.get('va'): continue
        ult = o['va'][-1]; m = RX.search(o.get('ysi') or '')
        if m:
            con_ysi += 1
            if m.group(1) != ult: ysi_mal += 1; ej.append((o['k'], o['va'], m.group(1), o.get('extra_marca')))
        if o.get('extra_marca') and o['extra_marca'] != ult: marca_mal += 1
    print(f'{f}: {n} casos; con «Esa plata va a» {con_ysi}; ¿Y si…? nombra otra que Tu plan: {ysi_mal}; «Me cayó plata extra» marca otra: {marca_mal}; ej {ej[:3]}')
