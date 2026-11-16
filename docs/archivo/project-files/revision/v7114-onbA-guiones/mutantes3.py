# mutantes3.py · sobre 5cb675c4 (A3snap: L = o0 − p0, p0 = lo pagado a ella al capturar o0): el arreglo f6 (= línea 1, el tope es el saldo de inicio de mes) y tres mutantes de p0.
import os, shutil
AQUI = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(AQUI, 'A3snap'); OUT = os.path.join(AQUI, 'mut3')
s = open(os.path.join(SRC, 'index.html'), encoding='utf-8').read()
TOPE = "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem,"
INI = "cents(rem+monthRegular(o).reduce((t,p)=>t+principalOf(p),advP(o,localISO().slice(0,7))))"
GUARDA = "o.o0-(num0(o.p0)&&o.p0>=0&&o.p0<o.o0?o.p0:"
CAP = "o.m0=o.min;o.p0=cents(paid);}"
M = {
    'f6':           [(TOPE, "const ini=" + INI + ",mn=o.minFix?Math.min(o.min,ini):Math.min(ini,")],
    'p0_sin_guarda': [(GUARDA, "o.o0-(o.p0!=null?(+o.p0||0):")],
    'p0_cero':      [(CAP, "o.m0=o.min;o.p0=0;}")],
    'p0_ignorado':  [(GUARDA, "o.o0-(false?o.p0:")],
}
os.makedirs(OUT, exist_ok=True)
for k, cambios in M.items():
    out = s
    for a, b in cambios:
        assert out.count(a) == 1, (k, a); out = out.replace(a, b)
    d = os.path.join(OUT, 'm_' + k)
    if not os.path.isdir(d): shutil.copytree(SRC, d)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(out); print(k)
# f7 = f6 + a los datos de antes (o0 ya guardado, sin p0) se les fija p0 una vez, con lo pagado con pre:1 en ese momento (H4 para quien ya tenía o0)
s6 = open(os.path.join(OUT, 'm_f6', 'index.html'), encoding='utf-8').read(); a = "o.m0=o.min;o.p0=cents(paid);}"
assert s6.count(a) == 1
d = os.path.join(OUT, 'm_f7')
if not os.path.isdir(d): shutil.copytree(os.path.join(OUT, 'm_f6'), d)
open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s6.replace(a, a + "if(!(num0(o.p0)&&o.p0>=0&&o.p0<o.o0)){const q=cents((S.payments||[]).filter(p=>p&&p.debt===o.id&&p.pre).reduce((a,p)=>a+principalOf(p),0));if(q>=0&&q<o.o0){o.p0=q;ch=true;}}")); print('f7')
# f8 = f7 + Deshacer: si lo pagado a ella baja de p0 (deshiciste un pago de antes de la captura), p0 baja y se queda ahí (Deshacer va del último al primero)
s7 = open(os.path.join(OUT, 'm_f7', 'index.html'), encoding='utf-8').read(); a = "if(q>=0&&q<o.o0){o.p0=q;ch=true;}}"
assert s7.count(a) == 1
d = os.path.join(OUT, 'm_f8')
if not os.path.isdir(d): shutil.copytree(os.path.join(OUT, 'm_f7'), d)
open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s7.replace(a, a + "if(num0(o.p0)&&o.p0>cents(paid)+.005){o.p0=cents(Math.max(0,paid));ch=true;}")); print('f8')
# sin_tope sobre la nueva: sin min(saldo, …) (para ver si mathcheck mira la cola)
s3 = open(os.path.join(SRC, 'index.html'), encoding='utf-8').read()
a = "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem,(S.cur&&S.cur!=='₡'?cents:Math.round)("
assert s3.count(a) == 1
d = os.path.join(OUT, 'm_sin_tope')
if not os.path.isdir(d): shutil.copytree(SRC, d)
open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s3.replace(a, "const mn=o.minFix?Math.min(o.min,rem):Math.min(Infinity,(S.cur&&S.cur!=='₡'?cents:Math.round)(")); print('sin_tope')
# Vuelta f8: f8 sin una de sus tres líneas (sin_l3 es m_f7), para ver que cada prueba falla sin la línea que cuida
s8 = open(os.path.join(OUT, 'm_f8', 'index.html'), encoding='utf-8').read()
L1a = "const ini=" + INI + ",mn=o.minFix?Math.min(o.min,ini):Math.min(ini,"; L1b = "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem,"
L2 = "if(!(num0(o.p0)&&o.p0>=0&&o.p0<o.o0)){const q=cents((S.payments||[]).filter(p=>p&&p.debt===o.id&&p.pre).reduce((a,p)=>a+principalOf(p),0));if(q>=0&&q<o.o0){o.p0=q;ch=true;}}"
for k, (a, b) in {'f8_sin_l1': (L1a, L1b), 'f8_sin_l2': (L2, '')}.items():
    assert s8.count(a) == 1, k
    d = os.path.join(OUT, 'm_' + k)
    if not os.path.isdir(d): shutil.copytree(os.path.join(OUT, 'm_f8'), d)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s8.replace(a, b)); print(k)
