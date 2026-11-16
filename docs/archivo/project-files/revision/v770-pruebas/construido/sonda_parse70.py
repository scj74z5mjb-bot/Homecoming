# Sonda C1 · el monto de un aviso pegado (R2, 70-Q16). Mi lector, escrito desde la letra de R2 y 70-Q16, contra proParse de la app.
# Del lado de la app solo se usa numS (R2: «se lee con numS») para pasar el pedazo elegido a número. Casos fijos de C1 y avisos al azar.
# Uso: APP_HTML=… CHROME=… python3 -I sonda_parse70.py [N [SEMILLA]]
import os, sys, re, json, random
from playwright.sync_api import sync_playwright
N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000; rnd = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 7016)
SP = '   '                      # espacio, espacio duro (R2) y espacio duro angosto (lo usa la app: ver nota)
NUM = re.compile(r'(?:\d{1,3}(?:[.,   ]\d{3})+|\d+)(?:[.,]\d{1,2})?')
def letra(c): return bool(c) and c.lower() != c.upper()
def cifra_o_letra(c): return bool(c) and (c.isdigit() and c in '0123456789' or letra(c))
def malo(c): return cifra_o_letra(c) or c in ('/', ':', '-')
def despues(s, j):
    while j < len(s) and s[j] in SP: j += 1
    mejor = None
    for e in range(1, min(80, len(s) - j) + 1):
        v = s[j:j + e]
        if not NUM.fullmatch(v): continue
        c = s[j + e] if j + e < len(s) else ''
        if malo(c): continue
        if c in '.,' and j + e + 1 < len(s) and s[j + e + 1] in '0123456789': continue    # un punto o coma con cifra después sí es del número
        mejor = v
    return mejor
def antes(s, i):
    k = i
    while k > 0 and s[k - 1] in SP: k -= 1
    mejor = None
    for a in range(max(0, k - 80), k):
        v = s[a:k]
        if not NUM.fullmatch(v): continue
        c = s[a - 1] if a > 0 else ''
        if malo(c): continue
        if c in '.,' and a >= 2 and s[a - 2] in '0123456789': continue
        mejor = v; break                                                              # el primero desde la izquierda es el más largo
    return mejor
def marcas(s):
    n = ''.join(ch.lower() if len(ch.lower()) == 1 else ch for ch in s); n = re.sub('[óòô]', 'o', n)
    out = []; i = 0
    while i < len(n):
        w = None
        if n[i] in '₡¢': w = ('s', 1)
        elif not (i > 0 and letra(n[i - 1])):
            for k in ('colones', 'colon', 'crc'):
                if n.startswith(k, i) and not (i + len(k) < len(n) and letra(n[i + len(k)])): w = (k, len(k)); break
        if w: out.append((i, w[0], w[1])); i += w[1]
        else: i += 1
    return out
def elegir(s):
    for i, k, L in marcas(s):
        v = None if k == 'colon' else despues(s, i + L)
        if v is None: v = antes(s, i)
        if v is not None: return v
    return None

FIJOS = ['₡6,50', '₡ 6 450', '₡ 6 450', 'colones 3 200', 'Pagó en colones.', 'x' * 5000 + ' ₡6,450', '₡1,000,000,000,000', '₡999,999,999,999',
         'Compra por ₡6,450.00 en X', 'Tarjeta 4321 ₡6,450', 'PASEO COLON 2', 'Paseo Colón 2 ₡5,000', '₡ 14:32', '12/10 ₡3,000', '₡3,000/mes', '₡-500',
         'colones 3 200 0007', '14:32 200.001,99CRC', '6.450,00 colones', '6450 colón', 'CRC6450', 'crcx 50', '₡6,450. Gracias', '₡6,450.', '₡1,234.567',
         'El monto es 2,500 CRC y no 3,000', '₡0', '₡0,40', '₡0,50', 'compra ¢12.000 en Super', 'Compra 25,000.00 colones en BAR el 12/10', '₡  7 500', '¢', '',
         'ñ₡500', '₡500ñ', '₡1.2345', 'Retiro ₡20 000,5', '₡12,34', '₡12,345,67', 'Colones: 5', 'monto: 5 colones']
def azar():
    piezas = ['₡', '¢', 'CRC', 'colones', 'Colón', 'colon', ' ', ' ', ' ', '.', ',', ':', '/', '-', 'en', 'ñ', 'é', 'BAR', 'el', '$']
    t = []
    for _ in range(rnd.randint(1, 14)):
        u = rnd.random()
        if u < .45: t.append(rnd.choice(['1', '12', '123', '1,234', '6.450', '6 450', '6 450', '200.001,99', '3 200', '0007', '45,5', '99', '1,000,000', '12,34', '2026']))
        else: t.append(rnd.choice(piezas))
    return ''.join(t)
CASOS = FIJOS + [azar() for _ in range(N)]
mis = [elegir(s) for s in CASOS]
JS = """([cs,vs])=>cs.map((s,i)=>{const v=vs[i];let m=0;if(v!=null){const a=Math.round(numS(v.replace(/[ \\u00a0\\u202f]/g,'')));m=a>=1&&a<1e12?a:0;}return [proParse(s),m];})"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME')); pg = b.new_page()
    pg.goto('file://' + os.path.abspath(os.environ['APP_HTML'])); pg.wait_for_timeout(300)
    R = pg.evaluate(JS, [CASOS, mis]); b.close()
dif = [{'aviso': CASOS[i][:120], 'app': R[i][0], 'mio': R[i][1], 'pedazo': mis[i]} for i in range(len(CASOS)) if R[i][0] != R[i][1]]
print(json.dumps({'avisos': len(CASOS), 'distintos': len(dif), 'con_monto': sum(1 for r in R if r[0] > 0),
                  'fijos': [[CASOS[i][:60], R[i][0]] for i in range(len(FIJOS))], 'detalle': dif[:30]}, ensure_ascii=False, indent=1))
