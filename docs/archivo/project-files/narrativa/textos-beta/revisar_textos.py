"""Prueba de los textos de la beta. Falla (código 1) si un texto rompe una regla.
Uso: python3 revisar_textos.py [textos.json]"""
import json, re, sys
ruta = sys.argv[1] if len(sys.argv) > 1 else 'textos.json'
d = json.load(open(ruta, encoding='utf-8'))
fallas = []
op = {o['id']: o for g in d['grupos'] for o in g['opciones']}
F_BANCO = 'Sin conectar tu banco, sin cuenta, en colones.'
F_AHORRO = 'Se puede ahorrar, pagar menos intereses y vivir mejor.'
F_PRO = 'te podemos acompañar y corregir para que no pierdas el rumbo a casa y puedas traer tus horas y tu dinero de vuelta'
# 1. Frases clave de Wil, tal cual
for i in ['WA-1', 'WA-2', 'RD-1', 'RD-2']:
    if F_BANCO not in op[i]['texto']: fallas.append(f'{i}: falta «{F_BANCO}»')
todo = '\n'.join(o['texto'] for o in op.values())
if F_AHORRO not in todo: fallas.append('ninguna opción trae la frase del ahorro')
if F_PRO not in todo: fallas.append('ninguna opción trae la frase del PRO')
# 2. Voseo: nada de tuteo (salvo «pierdas» y «puedas», que son palabras de Wil)
TUTEO = r'\b(tú|puedes|tienes|quieres|sabes|eres|abre|usa|úsala|cuéntame|escríbeme|descarga|ayudas|entiendes|entiendas|mándamelo|mándalo|sigue|ábrela|empieza|prueba|pagas|pagues|debes|anotas|cuadre|ganas)\b'
for i, o in op.items():
    for m in re.finditer(TUTEO, o['texto'], re.I):
        fallas.append(f'{i}: tuteo «{m.group(0)}»')
# 3. Marcas, promesas y lo que la beta no tiene
PROHIBIDO = [r'\bBAC\b', r'\bBCR\b', r'\bBN\b', r'Popular', r'Banco Nacional', r'Banco de Costa Rica', r'Davivienda', r'Promerica',
             r'ChatGPT', r'\bGPT\b', r'Claude', r'Google', r'Credix', r'Gollo',
             r'descarg', r'bajala', r'instal', r'tienda', r'app store', r'play store', r'asesor', r'garantiz', r'sal[ií]s? de deudas',
             r'en \d+ meses', r'nadie más', r'—', r'–', r'¡', r'https?://', r'netlify', r'\.app\b', r'www\.']
for i, o in op.items():
    for pat in PROHIBIDO:
        if re.search(pat, o['texto'], re.I): fallas.append(f'{i}: tiene «{pat}»')
# 4. Redes: sin enlace y cortas; WhatsApp con enlace y grupo con enlace y guía
for i in ['RD-1', 'RD-2']:
    t = op[i]['texto']
    if '[enlace' in t: fallas.append(f'{i}: redes no lleva enlace')
    if len(t) > 400: fallas.append(f'{i}: {len(t)} caracteres (tope 400)')
for i in ['WA-2', 'GR-1', 'GR-2']:
    if 'Nunca te voy a pedir claves' not in op[i]['texto']: fallas.append(f'{i}: falta la frase contra la estafa')
    if '[enlace]' not in op[i]['texto']: fallas.append(f'{i}: falta [enlace]')
for i in ['GR-1', 'GR-2']:
    if '[enlace de la guía]' not in op[i]['texto']: fallas.append(f'{i}: falta la guía')
    if 'Capturas, solo a mí por privado.' not in op[i]['texto']: fallas.append(f'{i}: falta lo de las capturas por privado')
    if 'Nunca te voy a pedir claves' not in op[i]['texto']: fallas.append(f'{i}: falta la frase contra la estafa')
    if 'no se cobra nada' not in op[i]['texto']: fallas.append(f'{i}: falta que en la beta no se cobra')
# 7. Mismo verbo en las dos formas no: «entendés» y «entendás» juntos delata descuido
if re.search(r'entendés', todo) and re.search(r'entendás', todo): fallas.append('mezcla «entendés» y «entendás»')
# 5. Una recomendada por grupo
for g in d['grupos']:
    n = sum(o['recomendada'] for o in g['opciones'])
    if n != 1: fallas.append(f'{g["id"]}: {n} recomendadas')
# 6. Frases cortas: ninguna oración de más de 28 palabras, salvo la frase del PRO de Wil
for i, o in op.items():
    for s in re.split(r'[.?!]\s+|\n', o['texto']):
        if F_PRO.split()[0] in s and 'acompañar' in s: continue
        if len(s.split()) > 28: fallas.append(f'{i}: oración de {len(s.split())} palabras: «{s[:50]}…»')
n = len(op)
print(f'Textos revisados: {n} de {n}. Reglas: 7.')
if fallas:
    print(f'FALLA: {len(fallas)} problema(s)'); [print(' -', f) for f in fallas]; sys.exit(1)
print('PASA: 0 problemas')
